from typing import Iterator


class LLMBackend:
    """Turns OpenAI-style chat messages into a stream of text chunks."""

    def stream(self, messages: list[dict], temperature: float = 0.2, max_tokens: int = 200) -> Iterator[str]:
        raise NotImplementedError

    def complete(self, messages: list[dict], **kwargs) -> str:
        return "".join(self.stream(messages, **kwargs))
