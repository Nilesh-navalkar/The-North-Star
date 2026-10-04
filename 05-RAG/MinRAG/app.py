import json
import os
import re
from pathlib import Path

from dotenv import load_dotenv
from flask import Flask, Response, jsonify, render_template, request, stream_with_context

load_dotenv()

import rag  # noqa: E402
from chunking import extract_text  # noqa: E402
from llm import BACKENDS, get_backend  # noqa: E402

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 10 * 1024 * 1024  # 10 MB uploads


@app.get("/")
def index():
    return render_template(
        "index.html",
        backends=list(BACKENDS),
        default_backend=os.getenv("BACKEND", "ollama"),
        embedder=rag.embedder_id(),
    )


@app.get("/api/documents")
def list_documents():
    return jsonify(rag.store.list_documents())


@app.post("/api/documents")
def add_document():
    upload = request.files.get("file")
    text, source, fallback = request.form.get("text", ""), request.form.get("source", "").strip(), "Untitled"
    try:
        if upload and upload.filename:
            text = extract_text(upload.filename, upload.read())
            source, fallback = source or upload.filename, Path(upload.filename).stem
        if not text.strip():
            return jsonify(error="Add a file or paste some text."), 400
        doc_id, chunks = rag.ingest(
            text,
            title=request.form.get("title", ""),
            source=source,
            tags=request.form.get("tags", ""),
            fallback_title=fallback,
        )
    except Exception as exc:  # embedder not running, model missing, unreadable PDF...
        return jsonify(error=str(exc)), 400
    return jsonify(id=doc_id, chunks=chunks), 201


@app.delete("/api/documents/<int:doc_id>")
def delete_document(doc_id):
    if rag.store.delete_document(doc_id):
        return "", 204
    return jsonify(error="Document not found."), 404


@app.post("/api/ask")
def ask():
    """Streams NDJSON: one `sources` line, then `token` lines (if answering), then `done`."""
    data = request.get_json(force=True)
    question = data.get("question", "").strip()
    if not question:
        return jsonify(error="Type a question first."), 400
    k = max(1, min(int(data.get("k", 4)), 10))
    tag = (data.get("tag") or "").strip().lower() or None

    try:
        hits, retrieval_ms = rag.timed_retrieve(question, k, tag)
        backend = get_backend(data.get("backend", "ollama")) if data.get("answer", True) and hits else None
    except Exception as exc:
        return jsonify(error=str(exc)), 400

    def lines():
        yield json.dumps({"type": "sources", "sources": hits, "retrieval_ms": retrieval_ms}) + "\n"
        if backend:
            answer = ""
            try:
                for token in backend.stream(rag.build_messages(question, hits)):
                    answer += token
                    yield json.dumps({"type": "token", "text": token}) + "\n"
                if not re.sub(r"\[\d+\]|[\s.,]", "", answer):  # tiny models sometimes emit only "[1]"
                    msg = ("The model returned only a citation, not an answer. The passages below contain "
                           "the details; a larger model usually fixes this.")
                    yield json.dumps({"type": "warning", "message": msg}) + "\n"
            except Exception as exc:
                yield json.dumps({"type": "error", "message": str(exc)}) + "\n"
        yield json.dumps({"type": "done"}) + "\n"

    return Response(stream_with_context(lines()), mimetype="application/x-ndjson")


if __name__ == "__main__":
    app.run(debug=True, port=int(os.getenv("PORT", 5000)))
