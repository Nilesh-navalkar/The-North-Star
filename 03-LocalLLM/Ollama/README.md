# Ollama

Run an LLM locally and interact with it through the CLI and API.

---

## 1. Install Ollama

Install Ollama from : https://ollama.com/download/windows

Verify:

```bash
ollama --version
```

---

## 2. Download a Model

Pull a model:

```bash
ollama pull llama3.2:1b
```

---

## 3. List Your Models

```bash
ollama list
```

You can now see which models are available locally.

Remove a model you no longer need:

```bash
ollama rm <model>
```

---

## 4. Use the HTTP API
 
 See [`Sample Project`](./Commit-msg-llm).