"""OpenAI, or any OpenAI-compatible server via OPENAI_BASE_URL. Chat and embeddings."""
import os
from typing import Iterator

from .base import LLMBackend


class OpenAIBackend(LLMBackend):
    def __init__(self):
        from openai import OpenAI  # pip install -r requirements-cloud.txt

        base_url = os.getenv("OPENAI_BASE_URL") or None
        api_key = os.getenv("OPENAI_API_KEY")
        if not api_key and not base_url:
            raise RuntimeError("Set OPENAI_API_KEY in .env to use the openai backend.")
        self.client = OpenAI(api_key=api_key or "not-needed", base_url=base_url)
        self.model = os.getenv("OPENAI_MODEL", "gpt-4o-mini")
        self.embed_model = os.getenv("OPENAI_EMBED_MODEL", "text-embedding-3-small")
        self.embedder_id = f"openai:{self.embed_model}"

    def stream(self, messages, temperature=0.1, max_tokens=300) -> Iterator[str]:
        # Some newer OpenAI models want `max_completion_tokens` instead of `max_tokens`
        # (and reject custom temperatures). Adjust here if your model complains.
        resp = self.client.chat.completions.create(
            model=self.model, messages=messages, temperature=temperature,
            max_tokens=max_tokens, stream=True,
        )
        for chunk in resp:
            if chunk.choices and chunk.choices[0].delta.content:
                yield chunk.choices[0].delta.content

    def embed(self, texts):
        resp = self.client.embeddings.create(model=self.embed_model, input=texts)
        return [d.embedding for d in resp.data]