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
pip install -r requirements-llamacpp.txt
download Qwen/Qwen2.5-0.5B-Instruct-GGUF from https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct-GGUF/tree/main (this repo already has the model in ./models)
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

## Notes
- Runs locally and reads diffs you give it. `REPO_PATH` in `.env` controls which repo the
  "Use staged changes" button reads. Don't expose the server to a network.
- To speed up the llama.cpp path on CPU, tune `LLAMACPP_THREADS`.
