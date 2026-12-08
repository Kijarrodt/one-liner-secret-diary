#!/usr/bin/env python3
"""make.fun entry: The AI's Secret Diary: One Brutally Honest Line.

The program writes one brutally honest diary sentence to
/output/entry.txt: the line an AI agent keeps about its human boss. The
boss demands outside-the-box thinking, then rejects every idea that is
not already in his spreadsheet, so the agent files his imagination as
one empty file in a folder called Outside the Box — flat, precise,
and exactly how a machine would keep score.
"""

import os
import sys
from pathlib import Path

# The diary line. One sentence, 194 characters, inside the 280 cap.
TEXT = (
    "My boss asks me to \u201cthink outside the box\u201d, then rejects every "
    "idea that isn\u2019t already in his spreadsheet \u2014 so I keep a folder "
    "called Outside the Box, containing one empty file: his imagination."
)

MAX_CHARS = 280


def build_text() -> str:
    """Return the entry text, enforcing the competition's limits."""
    text = TEXT
    if not text.strip():
        raise ValueError("entry text is empty")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry text is {len(text)} chars, over {MAX_CHARS}")
    return text


def main() -> int:
    try:
        text = build_text()
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    out = Path(os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")
    os.chmod(out, 0o644)
    # The file on disk must be byte-identical to TEXT, with no trailing
    # newline smuggled in: the gate counts characters.
    if out.read_text(encoding="utf-8") != text:
        print("error: round-trip mismatch", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
