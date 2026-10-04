"""Way #2: llama-cpp-python, models loaded in-process. Chat and embedding models are separate GGUF files."""
import os
import threading
from typing import Iterator

from .base import LLMBackend


class LlamaCppBackend(LLMBackend):
    def __init__(self):
        self.chat_path = os.getenv("LLAMACPP_MODEL_PATH", "models/qwen2.5-0.5b-instruct-q4_k_m.gguf")
        self.embed_path = os.getenv("LLAMACPP_EMBED_MODEL_PATH", "models/nomic-embed-text-v1.5.Q4_K_M.gguf")
        self.embedder_id = f"llamacpp:{os.path.basename(self.embed_path)}"
        self._chat = None
        self._embed = None
        self._lock = threading.Lock()  # llama.cpp contexts aren't thread-safe; Flask is threaded

    @staticmethod
    def _load(path: str, **kwargs):
        from llama_cpp import Llama  # pip install -r requirements-llamacpp.txt

        if not os.path.exists(path):
            raise FileNotFoundError(f"GGUF model not found at '{path}'. See README for download steps.")
        return Llama(model_path=path, n_threads=int(os.getenv("LLAMACPP_THREADS", os.cpu_count() or 4)),
                     verbose=False, **kwargs)

    def stream(self, messages, temperature=0.1, max_tokens=300) -> Iterator[str]:
        with self._lock:
            if self._chat is None:
                self._chat = self._load(self.chat_path, n_ctx=int(os.getenv("LLAMACPP_CTX", 4096)))
            for chunk in self._chat.create_chat_completion(
                messages=messages, temperature=temperature, max_tokens=max_tokens, stream=True
            ):
                text = chunk["choices"][0]["delta"].get("content")
                if text:
                    yield text

    def embed(self, texts):
        with self._lock:
            if self._embed is None:
                self._embed = self._load(self.embed_path, embedding=True, n_ctx=2048, n_batch=2048)
            return self._embed.embed(texts)
