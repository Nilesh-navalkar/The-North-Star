# Minimal RAG with Flask, FAISS and a tiny local LLM

Add documents (upload or paste, with title / source / tags), then ask questions. You get an
answer from a small local model plus the exact passages it was given, with scores.
Needs Python 3.10+.

```
app.py        Flask routes: documents CRUD, /api/ask (streams NDJSON)
rag.py        The pipeline: ingest (chunk -> embed -> store) and retrieve (embed query -> search)
store.py      FAISS for vectors + SQLite for documents, chunk text and metadata
chunking.py   Text extraction, front matter, paragraph-aware chunking
seed.py       Bulk-add a folder:  python seed.py samples/
llm/          Ollama and llama.cpp backends, each does chat AND embeddings
```

## Setup

```bash
python -m venv venv && source venv/bin/activate
cp .env.example .env
```

**Ollama (chat and embeddings):**
```bash
pip install -r requirements.txt
ollama pull qwen2.5:0.5b
ollama pull nomic-embed-text
```

**llama.cpp:** set `EMBED_BACKEND=llamacpp` (and optionally `BACKEND=llamacpp`) in `.env`, then
```bash
pip install -r requirements-llamacpp.txt huggingface_hub
huggingface-cli download Qwen/Qwen2.5-0.5B-Instruct-GGUF qwen2.5-0.5b-instruct-q4_k_m.gguf --local-dir models
huggingface-cli download nomic-ai/nomic-embed-text-v1.5-GGUF nomic-embed-text-v1.5.Q4_K_M.gguf --local-dir models
```
You can mix them: embed with Ollama and answer with llama.cpp, or the reverse.

## Run

```bash
python seed.py samples/     # three fictional company-policy docs
python app.py               # http://localhost:5000
```

Try: "How many PTO days do I get?", "What's the daily meal cap when travelling?",
"Can I work from another country?". The facts are made up, so a correct answer can only come from retrieval.

## How it works

1. **Ingest:** text is split into ~800-character chunks on paragraph boundaries (with a little overlap).
   Each chunk is embedded as `title + chunk`, so the title acts as extra context.
2. **Store:** vectors go into FAISS (`IndexFlatIP` on normalised vectors = cosine similarity).
   Each chunk's SQLite row id doubles as its FAISS id, so a hit maps straight back to its
   text, title, source and tags.
3. **Retrieve:** the question is embedded, FAISS returns the nearest chunk ids, SQLite supplies the details.
4. **Generate:** the top passages are numbered `[1]..[n]` in the prompt and the model is told to answer only from them.

**Sources are shown from retrieval, not from the model.** They're always accurate. Inline `[1]` citations
written by a 0.5B model are best-effort; sometimes it skips them or cites the wrong number. Untick
"Generate an answer" to see retrieval on its own.

## Things worth knowing

- **One embedder per index.** Vectors from different models can't be compared. The embedder name is stored
  with the index and the app refuses to mix them. To switch models, delete `data/` and re-ingest.
- **Prefixes matter.** nomic models expect `search_document:` / `search_query:` prefixes (set in `.env`).
  Models like all-minilm don't, so blank them.
- **Tuning `MIN_SCORE`.** Scores are visible on each source card. Ask something unrelated, note the top score,
  and set `MIN_SCORE` just above it so the app says "no matching passages" instead of answering from noise.
- **Tag filter limits.** FAISS can't filter by metadata, so the store over-fetches (5x) and filters afterwards.
  A rare tag can return fewer than k results. Chroma, sqlite-vec and Qdrant filter natively.
- **Not transactional.** SQLite and the FAISS file are written separately (the index file is replaced atomically).
  Fine here; a production system would rebuild the index from stored data.
- **Scale.** `IndexFlatIP` is exact brute force, which is fine up to hundreds of thousands of chunks.
  Beyond that, FAISS offers HNSW and IVF indexes; only `store.py` would change.
- **Local only.** There's no auth. Don't expose the server to a network.
