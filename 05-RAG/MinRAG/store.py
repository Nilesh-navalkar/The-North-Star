"""Vector store = FAISS (vectors) + SQLite (documents, chunk text, metadata).

FAISS only knows about vectors and integer ids. So each chunk's SQLite rowid is used as its
FAISS id, and everything human-readable (title, source, tags, text) lives in SQLite.
"""
import os
import sqlite3
import threading
from pathlib import Path

import faiss
import numpy as np

SCHEMA = """
CREATE TABLE IF NOT EXISTS documents (
  id INTEGER PRIMARY KEY, title TEXT NOT NULL, source TEXT NOT NULL DEFAULT '',
  tags TEXT NOT NULL DEFAULT '', created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP);
CREATE TABLE IF NOT EXISTS chunks (
  id INTEGER PRIMARY KEY, doc_id INTEGER NOT NULL, idx INTEGER NOT NULL, text TEXT NOT NULL);
CREATE INDEX IF NOT EXISTS chunks_doc ON chunks(doc_id);
CREATE TABLE IF NOT EXISTS settings (key TEXT PRIMARY KEY, value TEXT);
"""


def normalize_tags(tags) -> str:
    items = tags.split(",") if isinstance(tags, str) else tags
    return ",".join(dict.fromkeys(t.strip().lower() for t in items if t.strip()))


class Store:
    def __init__(self, data_dir: str = "data"):
        self.dir = Path(data_dir)
        self.dir.mkdir(parents=True, exist_ok=True)
        self.lock = threading.RLock()
        self.db = sqlite3.connect(self.dir / "rag.db", check_same_thread=False)
        self.db.row_factory = sqlite3.Row
        self.db.executescript(SCHEMA)
        self.index_path = self.dir / "index.faiss"
        self.index = faiss.read_index(str(self.index_path)) if self.index_path.exists() else None

    # -- helpers ---------------------------------------------------------------------------
    def count(self) -> int:
        return self.index.ntotal if self.index is not None else 0

    def check_embedder(self, embedder_id: str) -> None:
        """Vectors from different embedding models aren't comparable, so refuse to mix them."""
        with self.lock:
            row = self.db.execute("SELECT value FROM settings WHERE key='embedder'").fetchone()
            if row and row["value"] != embedder_id:
                raise ValueError(
                    f"This index was built with '{row['value']}' but the current embedder is "
                    f"'{embedder_id}'. Switch back, or delete the data/ folder to start over."
                )

    def _save_index(self) -> None:
        tmp = self.index_path.with_suffix(".tmp")
        faiss.write_index(self.index, str(tmp))
        os.replace(tmp, self.index_path)  # atomic: never leave a half-written index

    # -- writes ----------------------------------------------------------------------------
    def add_document(self, title, source, tags, chunks, vectors, embedder_id) -> int:
        with self.lock:
            self.check_embedder(embedder_id)
            if self.index is not None and self.index.d != vectors.shape[1]:
                raise ValueError(f"Embedding size {vectors.shape[1]} doesn't match the index ({self.index.d}).")
            ids = []
            try:
                cur = self.db.execute(
                    "INSERT INTO documents (title, source, tags) VALUES (?, ?, ?)",
                    (title, source, normalize_tags(tags)),
                )
                doc_id = cur.lastrowid
                for i, text in enumerate(chunks):
                    ids.append(self.db.execute(
                        "INSERT INTO chunks (doc_id, idx, text) VALUES (?, ?, ?)", (doc_id, i, text)).lastrowid)
                if self.index is None:
                    # Inner product on L2-normalised vectors == cosine similarity.
                    self.index = faiss.IndexIDMap2(faiss.IndexFlatIP(vectors.shape[1]))
                self.index.add_with_ids(vectors, np.array(ids, dtype="int64"))
                self._save_index()
                self.db.execute("INSERT OR REPLACE INTO settings VALUES ('embedder', ?)", (embedder_id,))
                self.db.commit()
                return doc_id
            except Exception:
                self.db.rollback()
                if ids and self.index is not None:  # don't leave orphan vectors whose ids may be reused
                    try:
                        self.index.remove_ids(np.array(ids, dtype="int64"))
                    except Exception:
                        pass
                raise

    def delete_document(self, doc_id: int) -> bool:
        with self.lock:
            if not self.db.execute("SELECT 1 FROM documents WHERE id=?", (doc_id,)).fetchone():
                return False
            ids = [r["id"] for r in self.db.execute("SELECT id FROM chunks WHERE doc_id=?", (doc_id,))]
            if ids and self.index is not None:
                self.index.remove_ids(np.array(ids, dtype="int64"))
                self._save_index()
            self.db.execute("DELETE FROM chunks WHERE doc_id=?", (doc_id,))
            self.db.execute("DELETE FROM documents WHERE id=?", (doc_id,))
            self.db.commit()
            return True

    # -- reads -----------------------------------------------------------------------------
    def list_documents(self) -> list[dict]:
        with self.lock:
            rows = self.db.execute(
                "SELECT d.id, d.title, d.source, d.tags, d.created_at, COUNT(c.id) AS chunks "
                "FROM documents d LEFT JOIN chunks c ON c.doc_id = d.id GROUP BY d.id ORDER BY d.id DESC"
            ).fetchall()
        return [{**dict(r), "tags": [t for t in r["tags"].split(",") if t]} for r in rows]

    def search(self, qvec: np.ndarray, k: int = 4, tag: str | None = None) -> list[dict]:
        with self.lock:
            total = self.count()
            if not total:
                return []
            # FAISS can't filter by metadata, so with a tag filter we over-fetch, then filter in Python.
            scores, ids = self.index.search(qvec, min(total, k * 5 if tag else k))
            pairs = [(int(i), float(s)) for i, s in zip(ids[0], scores[0]) if i != -1]
            if not pairs:
                return []
            marks = ",".join("?" * len(pairs))
            rows = {r["id"]: r for r in self.db.execute(
                "SELECT c.id, c.idx, c.text, d.id AS doc_id, d.title, d.source, d.tags "
                f"FROM chunks c JOIN documents d ON d.id = c.doc_id WHERE c.id IN ({marks})",
                [cid for cid, _ in pairs])}

        hits = []
        for cid, score in pairs:
            r = rows.get(cid)
            if r is None:
                continue
            tags = [t for t in r["tags"].split(",") if t]
            if tag and tag not in tags:
                continue
            hits.append({"score": round(score, 3), "doc_id": r["doc_id"], "title": r["title"],
                         "source": r["source"], "tags": tags, "chunk_index": r["idx"], "text": r["text"]})
            if len(hits) == k:
                break
        return hits
