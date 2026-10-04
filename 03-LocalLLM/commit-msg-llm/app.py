import os

from dotenv import load_dotenv
from flask import Flask, Response, jsonify, render_template, request, send_from_directory, stream_with_context

load_dotenv()

from diff_utils import prepare, staged_diff  # noqa: E402
from llm import BACKENDS, get_backend  # noqa: E402
from prompts import MODES, build_messages  # noqa: E402

app = Flask(__name__)
REPO_PATH = os.getenv("REPO_PATH", ".")  # repo used by the "Use staged changes" button
MAX_DIFF_CHARS = int(os.getenv("MAX_DIFF_CHARS", 6000))  # ~1.5k tokens: fits a 4k context with the prompt


@app.get("/")
def index():
    return render_template(
        "index.html", backends=list(BACKENDS), default_backend=os.getenv("BACKEND", "ollama"), modes=MODES
    )


@app.get("/api/sample")
def sample():
    return send_from_directory("samples", "example.diff", mimetype="text/plain")


@app.get("/api/staged")
def staged():
    try:
        return jsonify(diff=staged_diff(REPO_PATH))
    except RuntimeError as exc:
        return jsonify(error=str(exc)), 400


@app.post("/api/generate")
def generate():
    data = request.get_json(force=True)
    mode = data.get("mode", "commit")
    raw = data.get("diff", "")
    if mode not in MODES:
        return jsonify(error=f"Unknown mode '{mode}'."), 400
    if not raw.strip():
        return jsonify(error="No diff yet. Paste one, load the sample, or use staged changes."), 400

    try:
        backend = get_backend(data.get("backend", "ollama"))
    except Exception as exc:
        return jsonify(error=str(exc)), 400

    prepared = prepare(raw, MAX_DIFF_CHARS)
    messages = build_messages(mode, prepared.text)

    def stream():
        try:
            yield from backend.stream(messages, temperature=0.2, max_tokens=200)
        except Exception as exc:
            yield f"\n\n[error: {exc}]"

    return Response(
        stream_with_context(stream()),
        mimetype="text/plain",
        headers={"X-Files": str(prepared.files), "X-Truncated": str(prepared.truncated).lower()},
    )


if __name__ == "__main__":
    app.run(debug=True, port=int(os.getenv("PORT", 5000)))
