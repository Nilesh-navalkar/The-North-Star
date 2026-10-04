"""Text extraction, front matter, and chunking."""
import io
import re
from pathlib import Path


def extract_text(filename: str, data: bytes) -> str:
    if Path(filename).suffix.lower() == ".pdf":
        from pypdf import PdfReader

        return "\n\n".join(page.extract_text() or "" for page in PdfReader(io.BytesIO(data)).pages)
    return data.decode("utf-8", errors="replace")


def parse_front_matter(text: str) -> tuple[dict, str]:
    """Read an optional `---\\nkey: value\\n---` header (title, tags) from markdown files."""
    text = text.replace("\r\n", "\n")
    m = re.match(r"\A---\n(.*?)\n---\n?", text, re.S)
    if not m:
        return {}, text
    meta = {}
    for line in m.group(1).splitlines():
        if ":" in line:
            key, value = line.split(":", 1)
            meta[key.strip().lower()] = value.strip()
    return meta, text[m.end():]


def chunk_text(text: str, size: int = 800, overlap: int = 100) -> list[str]:
    """Pack paragraphs into ~size-character chunks, carrying a short tail into the next chunk."""
    text = text.replace("\r\n", "\n").strip()
    paragraphs = [p.strip() for p in re.split(r"\n\s*\n", text) if p.strip()]
    chunks, current = [], ""
    for para in paragraphs:
        pieces = [para[i:i + size] for i in range(0, len(para), size)] if len(para) > size else [para]
        for piece in pieces:
            if current and len(current) + len(piece) + 2 > size:
                chunks.append(current)
                tail = current[-overlap:] if overlap else ""
                tail = tail[tail.find(" ") + 1:] if " " in tail else ""  # start the tail on a word boundary
                current = f"{tail}\n\n{piece}" if tail else piece
            else:
                current = f"{current}\n\n{piece}" if current else piece
    if current:
        chunks.append(current)
    return chunks
