"""Way #1: Ollama server over its REST API."""
import json
import os
from typing import Iterator

import requests

from .base import LLMBackend


class OllamaBackend(LLMBackend):
    def __init__(self):
        self.host = os.getenv("OLLAMA_HOST", "http://localhost:11434")
        self.model = os.getenv("OLLAMA_MODEL", "qwen2.5:0.5b")
        # Ollama's default context window is small and it truncates silently, so set it explicitly.
        self.num_ctx = int(os.getenv("OLLAMA_NUM_CTX", 4096))

    def stream(self, messages, temperature=0.2, max_tokens=200) -> Iterator[str]:
        resp = requests.post(
            f"{self.host}/api/chat",
            json={
                "model": self.model,
                "messages": messages,
                "stream": True,
                "options": {"temperature": temperature, "num_predict": max_tokens, "num_ctx": self.num_ctx},
            },
            stream=True,
            timeout=120,
        )
        resp.raise_for_status()
        for line in resp.iter_lines():
            if not line:
                continue
            chunk = json.loads(line)
            if chunk.get("done"):
                break
            yield chunk["message"]["content"]
