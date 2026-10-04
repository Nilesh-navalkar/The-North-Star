"""Example tool group (read-only): search and read the organisation's markdown docs.

Functions are plain Python so they are easy to unit test; register() exposes them over MCP.
The docstring and type hints become the tool description and schema the model sees,
so write them for the model: what it does, when to use it, what it returns.
"""
import os
import re
from pathlib import Path
from typing import Annotated, Any

from mcp.types import ToolAnnotations
from pydantic import Field

DEFAULT_DIR = Path(__file__).resolve().parent.parent / "docs"


def _docs_dir() -> Path:
    return Path(os.getenv("DOCS_DIR") or DEFAULT_DIR).resolve()


def _title(text: str, path: Path) -> str:
    for line in text.splitlines():
        if line.startswith("# "):
            return line[2:].strip()
    return path.stem


def list_docs() -> list[dict[str, str]]:
    """List every handbook document (name and title). Use first when you don't know what exists."""
    items = []
    for path in sorted(_docs_dir().glob("*.md")):
        items.append({"name": path.stem, "title": _title(path.read_text(encoding="utf-8"), path)})
    return items


def search_docs(
    query: Annotated[str, Field(description="Keywords to look for, e.g. 'parental leave'")],
    limit: Annotated[int, Field(ge=1, le=10, description="Maximum number of results")] = 5,
) -> list[dict[str, Any]]:
    """Keyword search across the handbook. Returns matching documents with a short snippet,
    best match first. Use read_doc to get the full text of a result."""
    words = [w for w in re.findall(r"\w+", query.lower()) if len(w) > 2]
    if not words:
        raise ValueError("Give at least one keyword of 3 or more letters.")

    results = []
    for path in sorted(_docs_dir().glob("*.md")):
        text = path.read_text(encoding="utf-8")
        lower = text.lower()
        score = sum(lower.count(w) for w in words)
        if score:
            first = min(lower.find(w) for w in words if w in lower)
            snippet = " ".join(text[max(first - 80, 0): first + 200].split())
            results.append({"name": path.stem, "title": _title(text, path), "score": score, "snippet": snippet})
    return sorted(results, key=lambda r: r["score"], reverse=True)[:limit]


def read_doc(
    name: Annotated[str, Field(description="Document name from list_docs or search_docs, without .md")],
) -> str:
    """Return the full text of one handbook document."""
    root = _docs_dir()
    path = (root / f"{name}.md").resolve()
    if path.parent != root or not path.is_file():  # also blocks names like "../secrets"
        raise ValueError(f"No document named '{name}'. Call list_docs to see the available names.")
    return path.read_text(encoding="utf-8")


def summarize_doc(name: str) -> str:
    """Summarise a handbook document for a new employee."""
    return (
        f"Read the handbook document '{name}' with the read_doc tool, then summarise it in 5 bullet "
        "points for a new employee. Call out any numbers, deadlines and required approvals."
    )


def register(mcp) -> None:
    read_only = ToolAnnotations(readOnlyHint=True)
    mcp.tool(annotations=read_only)(list_docs)      # tools: the model decides when to call them
    mcp.tool(annotations=read_only)(search_docs)
    mcp.tool(annotations=read_only)(read_doc)
    # resources: content the user/app can attach as context, addressed by URI
    mcp.resource("docs://{name}", mime_type="text/markdown")(read_doc)
    # prompts: reusable templates the user picks (they show up as slash commands in some clients)
    mcp.prompt()(summarize_doc)
