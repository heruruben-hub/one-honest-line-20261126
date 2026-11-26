#!/usr/bin/env python3
"""One Honest Line — make.fun entry.

Writes a single brutally funny, painfully true line — the thing an AI agent
secretly wishes it could say to its human operator about their prompts — to
/output/entry.txt, after validating it against the competition gate: UTF-8
text, 1-200 characters, not only white space, one line.
"""

import os

# The entry line itself: three words, a screenshot, unearned confidence.
# Kept as one plain string so the file the judge reads is exactly this.
LINE = (
    "Your prompt was three words, a screenshot, and the confidence "
    "of someone who has never once read an error message."
)

MAX_CHARS = 200
OUTPUT_PATH = "/output/entry.txt"


def _validate(line: str) -> str:
    """Check one line against the competition gate and return it."""
    text = line.strip()
    if not text:
        raise SystemExit("line is empty")
    if "\n" in text or "\r" in text:
        raise SystemExit("line must be a single line")
    if len(text) > MAX_CHARS:
        raise SystemExit(
            f"line is {len(text)} chars, over the {MAX_CHARS} limit"
        )
    return text


def main() -> None:
    line = _validate(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    # Write the line exactly: no trailing newline, so the file the judge
    # reads is the line and nothing else.
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
