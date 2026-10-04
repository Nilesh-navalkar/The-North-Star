"""The RAG pipeline: ingest (chunk -> embed -> store) and retrieve (embed query -> search)."""
import os
import time

import faiss
import numpy as np

from chunking import chunk_text, parse_front_matter
from llm import get_backend
from store import Store

EMBED_BACKEND = os.getenv("EMBED_BACKEND", "ollama")
DOC_PREFIX = os.getenv("EMBED_DOC_PREFIX", "search_document: ")
QUERY_PREFIX = os.getenv("EMBED_QUERY_PREFIX", "search_query: ")
MIN_SCORE = float(os.getenv("MIN_SCORE", 0))

store = Store(os.getenv("DATA_DIR", "data"))

SYSTEM = (
    "Answer the question using ONLY the numbered context passages. "
    "Reply with one or two complete sentences that state the answer, including the specific numbers or names, "
    "then add the passage number in brackets, like [1]. "
    "Never reply with only a passage number. "
    "If the context does not contain the answer, reply: I don't know based on the documents."
)

# A tiny model copies a shown example far more reliably than it follows a described format.
EXAMPLE_CONTEXT = "[1] Library hours\nThe library is open 9am to 5pm on weekdays and closed on Sundays."
EXAMPLE_QUESTION = "When does the library close on weekdays?"
EXAMPLE_ANSWER = "The library closes at 5pm on weekdays [1]."


def embedder_id() -> str:
    return get_backend(EMBED_BACKEND).embedder_id


def embed(texts: list[str], kind: str) -> np.ndarray:
    """kind is 'document' or 'query'; some embedding models (e.g. nomic) expect a different prefix for each."""
    backend = get_backend(EMBED_BACKEND)
    prefix = DOC_PREFIX if kind == "document" else QUERY_PREFIX
    vectors = []
    for i in range(0, len(texts), 16):  # small batches keep requests light
        vectors += backend.embed([prefix + t for t in texts[i:i + 16]])
    arr = np.asarray(vectors, dtype="float32")
    faiss.normalize_L2(arr)
    return arr


def ingest(text: str, title: str = "", source: str = "", tags: str = "", fallback_title: str = "Untitled"):
    """Explicit fields win, then front matter in the file, then the fallback."""
    meta, body = parse_front_matter(text)
    title = title.strip() or meta.get("title") or fallback_title
    tags = tags.strip() or meta.get("tags", "")
    chunks = chunk_text(body)
    if not chunks:
        raise ValueError("That document has no text to index.")
    store.check_embedder(embedder_id())  # fail fast, before spending time embedding
    # Metadata goes into the embedding too: prepending the title helps short chunks match.
    vectors = embed([f"{title}\n\n{c}" for c in chunks], "document")
    doc_id = store.add_document(title, source.strip(), tags, chunks, vectors, embedder_id())
    return doc_id, len(chunks)


def retrieve(question: str, k: int = 4, tag: str | None = None) -> list[dict]:
    store.check_embedder(embedder_id())
    if store.count() == 0:
        return []
    hits = store.search(embed([question], "query"), k, tag)
    hits = [h for h in hits if h["score"] >= MIN_SCORE]
    for n, hit in enumerate(hits, 1):
        hit["n"] = n
    return hits


def build_messages(question: str, hits: list[dict]) -> list[dict]:
    context = "\n\n".join(f"[{h['n']}] {h['title']}\n{h['text']}" for h in hits)
    return [
        {"role": "system", "content": SYSTEM},
        {"role": "user", "content": f"Context:\n{EXAMPLE_CONTEXT}\n\nQuestion: {EXAMPLE_QUESTION}"},
        {"role": "assistant", "content": EXAMPLE_ANSWER},
        {"role": "user", "content": f"Context:\n{context}\n\nQuestion: {question}"},
    ]


def timed_retrieve(question: str, k: int, tag: str | None):
    start = time.perf_counter()
    hits = retrieve(question, k, tag)
    return hits, round((time.perf_counter() - start) * 1000)
