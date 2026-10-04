from typing import Iterator


class LLMBackend:
    """A backend can chat (stream text) and embed (text -> vectors)."""

    embedder_id = ""  # identifies the embedding model; stored with the index to catch mix-ups

    def stream(self, messages: list[dict], temperature: float = 0.1, max_tokens: int = 300) -> Iterator[str]:
        raise NotImplementedError

    def embed(self, texts: list[str]) -> list[list[float]]:
        raise NotImplementedError
