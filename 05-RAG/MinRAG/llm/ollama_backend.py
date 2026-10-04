"""Way #1: Ollama server over its REST API. Handles both chat and embeddings."""
import json
import os
from typing import Iterator

import requests

from .base import LLMBackend


class OllamaBackend(LLMBackend):
    def __init__(self):
        self.host = os.getenv("OLLAMA_HOST", "http://localhost:11434")
        self.model = os.getenv("OLLAMA_MODEL", "qwen2.5:0.5b")
        self.embed_model = os.getenv("OLLAMA_EMBED_MODEL", "nomic-embed-text")
        self.num_ctx = int(os.getenv("OLLAMA_NUM_CTX", 4096))
        self.embedder_id = f"ollama:{self.embed_model}"

    def _post(self, path: str, model: str, **kwargs):
        try:
            resp = requests.post(f"{self.host}{path}", timeout=120, **kwargs)
        except requests.ConnectionError:
            raise RuntimeError(f"Can't reach Ollama at {self.host}. Is it running?") from None
        if resp.status_code == 404:
            raise RuntimeError(f"Ollama doesn't have the model '{model}'. Run: ollama pull {model}")
        resp.raise_for_status()
        return resp

    def stream(self, messages, temperature=0.1, max_tokens=300) -> Iterator[str]:
        resp = self._post(
            "/api/chat",
            self.model,
            stream=True,
            json={
                "model": self.model,
                "messages": messages,
                "stream": True,
                "options": {"temperature": temperature, "num_predict": max_tokens, "num_ctx": self.num_ctx},
            },
        )
        for line in resp.iter_lines():
            if not line:
                continue
            chunk = json.loads(line)
            if chunk.get("done"):
                break
            yield chunk["message"]["content"]

    def embed(self, texts):
        resp = self._post("/api/embed", self.embed_model, json={"model": self.embed_model, "input": texts})
        return resp.json()["embeddings"]
