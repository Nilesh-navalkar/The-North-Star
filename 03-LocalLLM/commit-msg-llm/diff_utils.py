"""Shrink a git diff so a tiny model's context window can handle it."""
import re
import subprocess
from dataclasses import dataclass

# Files that are noise for a commit message: lockfiles, minified bundles, source maps.
SKIP = re.compile(r"(package-lock\.json|yarn\.lock|pnpm-lock\.yaml|poetry\.lock|Cargo\.lock|\.min\.(js|css)|\.map)$")


@dataclass
class Prepared:
    text: str
    files: int
    truncated: bool


def staged_diff(repo: str = ".") -> str:
    out = subprocess.run(
        ["git", "-C", repo, "diff", "--staged", "--no-color", "-U2"], capture_output=True, text=True
    )
    if out.returncode != 0:
        raise RuntimeError(out.stderr.strip() or "git diff failed")
    return out.stdout


def _sections(diff: str) -> list[str]:
    return [s for s in re.split(r"(?m)^(?=diff --git )", diff) if s.strip()]


def _name(section: str) -> str:
    m = re.match(r"diff --git a/.+? b/(.+)", section)
    return m.group(1) if m else "unknown"


def _counts(section: str) -> tuple[int, int]:
    lines = section.splitlines()
    added = sum(1 for l in lines if l.startswith("+") and not l.startswith("+++"))
    removed = sum(1 for l in lines if l.startswith("-") and not l.startswith("---"))
    return added, removed


def prepare(diff: str, max_chars: int = 6000) -> Prepared:
    sections = _sections(diff)
    if not sections:  # not a git-style diff: pass it through, just capped
        return Prepared(diff[:max_chars], 0, len(diff) > max_chars)

    summary, kept = [], []
    for s in sections:
        name = _name(s)
        added, removed = _counts(s)
        summary.append(f"- {name} (+{added} -{removed})")
        if not SKIP.search(name) and "Binary files" not in s:
            kept.append(s)

    budget = max_chars // max(len(kept), 1)
    truncated, parts = False, []
    for s in kept:
        if len(s) > budget:
            s, truncated = s[:budget] + "\n... [truncated]\n", True
        parts.append(s)

    text = "Files changed:\n" + "\n".join(summary) + "\n\nPatch:\n" + "".join(parts)
    return Prepared(text, len(sections), truncated)
