# LlamaCPP

Run an LLM locally with `llama-cpp-python` — no server, no daemon, just a Python library you import.

---

## 1. Install `llama-cpp-python`

LlamaCPP is a Python binding. It has no installer — you install the wheel into your venv.

**Recommended (prebuilt wheel, no compile):**

```bash
pip install llama-cpp-python==0.3.2 --extra-index-url https://abetlen.github.io/llama-cpp-python/whl/cpu
```

**Windows / offline (vendored wheel in this repo):**

```bash
pip install -r requirements-llamacpp.txt
```

Verify:

```bash
python -c "import llama_cpp; print(llama_cpp.__version__)"
```

> If the wheel fails, check `python --version`. A `cp310` wheel only installs on Python 3.10.x.

---

## 2. Download a Model

LlamaCPP uses **GGUF** files, not Ollama's registry. Download one from Hugging Face.

Example — [Qwen2.5](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct-GGUF/tree/main)

Put it in a `models/` folder next to your code. Any `*.gguf` file works.

---

## 3. List Your Models

```bash
dir models\*.gguf
```

You can now see which GGUF files are available locally.

Remove a model you no longer need:

```bash
del models\llama-3.2-1b-instruct-q4_k_m.gguf
```

---

## 4. Use the Python API

There is no HTTP server by default — you call it in-process.

```python
from llama_cpp import Llama

llm = Llama(
    model_path="models/llama-3.2-1b-instruct-q4_k_m.gguf",
    n_ctx=2048,
    n_threads=4,
    verbose=False,
)

out = llm.create_chat_completion(
    messages=[{"role": "user", "content": "Say hello in one line."}]
)
print(out["choices"][0]["message"]["content"])
```

Want an HTTP API like Ollama's? Run the bundled server:

```bash
python -m llama_cpp.server --model models/llama-3.2-1b-instruct-q4_k_m.gguf --port 8000
```

It exposes an **OpenAI-compatible** endpoint at `http://localhost:8000/v1`.

---

## 5. See [`Sample Project`](./Commit-msg-llm).
