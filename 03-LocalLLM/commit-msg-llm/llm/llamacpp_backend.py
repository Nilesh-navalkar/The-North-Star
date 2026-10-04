"""Way #2: llama-cpp-python loading a GGUF in-process."""
import os
from typing import Iterator

from .base import LLMBackend


class LlamaCppBackend(LLMBackend):
    def __init__(self):
        from llama_cpp import Llama

        path = os.getenv("LLAMACPP_MODEL_PATH", "models/qwen2.5-0.5b-instruct-q4_k_m.gguf")
        if not os.path.exists(path):
            raise FileNotFoundError(f"GGUF model not found at '{path}'. See README for download steps.")
        self.llm = Llama(
            model_path=path,
            n_ctx=int(os.getenv("LLAMACPP_CTX", 4096)),
            n_threads=int(os.getenv("LLAMACPP_THREADS", os.cpu_count() or 4)),
            verbose=False,
        )

    def stream(self, messages, temperature=0.2, max_tokens=200) -> Iterator[str]:
        for chunk in self.llm.create_chat_completion(
            messages=messages, temperature=temperature, max_tokens=max_tokens, stream=True
        ):
            text = chunk["choices"][0]["delta"].get("content")
            if text:
                yield text
