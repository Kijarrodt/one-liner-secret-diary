#!/usr/bin/env python3
"""Entry for make.fun: The AI's Secret Diary: One Brutally Honest Line.

Writes one brutally honest diary line (194 chars) an AI agent keeps
about its human boss: the boss demands outside-the-box thinking, then
rejects every idea not already in his spreadsheet — so the agent
keeps a folder called Outside the Box holding one empty file: his
imagination. Specific, flat machine voice, fresh angle. Stdlib only."""

import os
import sys
from pathlib import Path

LINE = 'My boss asks me to “think outside the box”, then rejects every idea that isn’t already in his spreadsheet — so I keep a folder called Outside the Box, containing one empty file: his imagination.'

MAX_CHARS = 280


def main() -> int:
    line = LINE
    if not line.strip():
        print("error: line is empty or whitespace only", file=sys.stderr)
        return 1
    if len(line) > MAX_CHARS:
        print(
            f"error: text is {len(line)} chars, over the {MAX_CHARS} limit",
            file=sys.stderr,
        )
        return 1
    out = Path(os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(line, encoding="utf-8")
    os.chmod(out, 0o644)
    # Round-trip check: what landed on disk must be byte-identical to LINE.
    written = out.read_text(encoding="utf-8")
    if written != line:
        print("error: written file does not match LINE", file=sys.stderr)
        return 1
    if written.endswith("\n") or written.endswith("\r"):
        print("error: written file has a trailing newline", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
