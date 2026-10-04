#!/usr/bin/env python
"""Add every .md / .txt / .pdf file in a folder to the index:  python seed.py samples/"""
import argparse
from pathlib import Path

from dotenv import load_dotenv

load_dotenv()

import rag  # noqa: E402
from chunking import extract_text  # noqa: E402


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder")
    parser.add_argument("--tags", default="", help="comma-separated tags applied to every file")
    args = parser.parse_args()

    existing = {d["source"] for d in rag.store.list_documents()}
    files = sorted(f for f in Path(args.folder).rglob("*") if f.suffix.lower() in {".md", ".txt", ".pdf"})
    for f in files:
        if f.name in existing:
            print(f"skip {f.name} (already indexed)")
            continue
        _, chunks = rag.ingest(extract_text(f.name, f.read_bytes()), source=f.name, tags=args.tags, fallback_title=f.stem)
        print(f"added {f.name}: {chunks} chunk(s)")


if __name__ == "__main__":
    main()
