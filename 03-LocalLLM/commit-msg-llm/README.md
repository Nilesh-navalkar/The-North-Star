# Commit message & changelog generator (tiny local LLM)

Turns a git diff into a Conventional Commits message or a changelog entry using a
0.5B-parameter model running on your own machine. Same two backends as the chat example:
`ollama` (HTTP) and `llamacpp` (llama-cpp-python, in-process).

## Setup

```bash
python -m venv venv && source venv/bin/activate
cp .env.example .env
```

**Ollama:** `pip install -r requirements.txt && ollama pull qwen2.5:0.5b`

**llama.cpp:**
```bash
pip install -r requirements-llamacpp.txt huggingface_hub
huggingface-cli download Qwen/Qwen2.5-0.5B-Instruct-GGUF \
  qwen2.5-0.5b-instruct-q4_k_m.gguf --local-dir models
```

## Use it

```bash
# Web UI
python app.py                        # http://localhost:5000

# CLI
git diff --staged | python cli.py
python cli.py --mode changelog --backend llamacpp
python cli.py --commit               # generate, confirm, commit

# As a git alias (run from any repo)
git config --global alias.cm '!python /path/to/commit-msg-llm/cli.py --commit'
```

## Why it works with a tiny model

| Problem with small models | What this project does (file) |
|---|---|
| Context is small, big diffs overflow it | Drops lockfiles/minified files, adds a per-file summary, truncates the rest (`diff_utils.py`) |
| They ignore long instructions | Short system prompt plus one worked example per mode (`prompts.py`) |
| They ramble or get creative | Low temperature, `max_tokens=200`, output cleanup of fences and labels (`prompts.py`) |
| Ollama silently truncates input | Sets `num_ctx` explicitly (`llm/ollama_backend.py`) |

The web UI shows time to first token, total time, and chunks/s so you can compare the two backends.
Expect rough edges: a 0.5B model will sometimes pick the wrong type or scope. Try
`qwen2.5:1.5b` or `3b` (set `OLLAMA_MODEL` / swap the GGUF) to see quality improve.

## Notes
- Runs locally and reads diffs you give it. `REPO_PATH` in `.env` controls which repo the
  "Use staged changes" button reads. Don't expose the server to a network.
- To speed up the llama.cpp path on CPU, tune `LLAMACPP_THREADS`.
