from functools import lru_cache

BACKENDS = {
    "ollama": "llm.ollama_backend:OllamaBackend",
    "llamacpp": "llm.llamacpp_backend:LlamaCppBackend",
    "openai": "llm.openai_backend:OpenAIBackend"
}


@lru_cache(maxsize=None)
def get_backend(name: str):
    """Build a backend once and reuse it (loading a GGUF is slow)."""
    if name not in BACKENDS:
        raise ValueError(f"Unknown backend '{name}'. Choose from: {', '.join(BACKENDS)}")
    module_path, class_name = BACKENDS[name].split(":")
    module = __import__(module_path, fromlist=[class_name])  # lazy: llama-cpp-python is optional
    return getattr(module, class_name)()
