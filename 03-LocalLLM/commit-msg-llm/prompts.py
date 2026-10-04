import re

MODES = {"commit": "Commit message", "changelog": "Changelog entry"}

SYSTEM = {
    "commit": (
        "You write git commit messages in Conventional Commits format.\n"
        "Output ONLY the message: a subject line like `type(scope): summary` (imperative mood, "
        "under 72 characters, no trailing period). If the change needs it, add a blank line and "
        "at most 3 short bullet points explaining what and why.\n"
        "Types: feat, fix, docs, style, refactor, perf, test, build, ci, chore.\n"
        "No preamble, no code fences."
    ),
    "changelog": (
        "You write changelog entries in Keep a Changelog style, from a user's point of view.\n"
        "Group bullets under `### Added`, `### Changed`, `### Fixed` or `### Removed`; include only "
        "headings that apply. Each bullet is one short sentence in the past tense.\n"
        "Output ONLY the markdown. No preamble, no code fences."
    ),
}

# One worked example per mode. Tiny models follow a shown format far better than a described one.
EXAMPLE_DIFF = """Files changed:
- cli.py (+2 -0)

Patch:
diff --git a/cli.py b/cli.py
--- a/cli.py
+++ b/cli.py
@@ -5,3 +5,5 @@
 parser = argparse.ArgumentParser()
+parser.add_argument("--verbose", action="store_true", help="print debug output")
 args = parser.parse_args()
+logging.basicConfig(level=logging.DEBUG if args.verbose else logging.INFO)
"""

EXAMPLE_ANSWER = {
    "commit": "feat(cli): add --verbose flag for debug logging",
    "changelog": "### Added\n- A `--verbose` flag that turns on debug logging.",
}


def _user(mode: str, diff_text: str) -> str:
    return f"Write the {MODES[mode].lower()} for this change.\n\n{diff_text}"


def build_messages(mode: str, diff_text: str) -> list[dict]:
    return [
        {"role": "system", "content": SYSTEM[mode]},
        {"role": "user", "content": _user(mode, EXAMPLE_DIFF)},
        {"role": "assistant", "content": EXAMPLE_ANSWER[mode]},
        {"role": "user", "content": _user(mode, diff_text)},
    ]


def clean_output(text: str) -> str:
    """Strip the habits tiny models can't resist: fences, labels, wrapping quotes."""
    text = re.sub(r"^```\w*\n?|\n?```$", "", text.strip())
    text = re.sub(r"^(commit message|changelog entry)\s*:\s*", "", text, flags=re.I)
    return text.strip().strip('"').strip()
