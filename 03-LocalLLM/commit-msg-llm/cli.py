#!/usr/bin/env python
"""Generate a commit message or changelog entry from a diff.

  git diff --staged | python cli.py
  python cli.py --repo ../other-repo --mode changelog --backend llamacpp
  python cli.py --commit          # generate, confirm, then run `git commit`
"""
import argparse
import os
import subprocess
import sys
import time

from dotenv import load_dotenv

load_dotenv()

from diff_utils import prepare, staged_diff  # noqa: E402
from llm import BACKENDS, get_backend  # noqa: E402
from prompts import MODES, build_messages, clean_output  # noqa: E402


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--backend", choices=BACKENDS, default=os.getenv("BACKEND", "ollama"))
    p.add_argument("--mode", choices=MODES, default="commit")
    p.add_argument("--repo", default=".", help="repo to read staged changes from")
    p.add_argument("--commit", action="store_true", help="commit with the generated message after confirming")
    args = p.parse_args()

    piped = not sys.stdin.isatty()
    if args.commit and piped:
        sys.exit("--commit can't be combined with piped input (no terminal to confirm on).")

    diff = sys.stdin.read() if piped else staged_diff(args.repo)
    if not diff.strip():
        sys.exit("Nothing to describe. Stage changes with `git add`, or pipe a diff in.")

    prepared = prepare(diff, int(os.getenv("MAX_DIFF_CHARS", 6000)))
    note = " (diff truncated to fit the model)" if prepared.truncated else ""
    print(f"[{args.backend}] {prepared.files} file(s){note}...", file=sys.stderr)

    start = time.perf_counter()
    raw = get_backend(args.backend).complete(build_messages(args.mode, prepared.text))
    print(f"[done in {time.perf_counter() - start:.1f}s]", file=sys.stderr)

    message = clean_output(raw)
    print(message)

    if args.commit and input("\nCommit with this message? [y/N] ").strip().lower() == "y":
        subprocess.run(["git", "-C", args.repo, "commit", "-m", message], check=True)


if __name__ == "__main__":
    main()
