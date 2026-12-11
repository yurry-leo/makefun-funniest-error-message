#!/usr/bin/env python3
"""Funniest Error Message for Real Life Wins.

Writes one single-sentence error message for an everyday human problem
to /output/entry.txt (the file the make.fun gate checks).

The joke: you walk into a room and forget why you went in there.
The error code is deadpan and plausible, and the punchline lands on
the last words.
"""

import os
import sys

# One sentence, 21 words, well under the 180-character gate.
# The punchline gives the forgotten reason agency: it does not merely
# fail to follow you in, it *refuses* to come back.
MESSAGE = (
    "Error 0xROOM404: You entered this room for a reason, "
    "but the reason stayed in the hallway and refuses to come back."
)


def output_path() -> str:
    """Where the entry goes: /output/entry.txt, overridable for local tests."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.txt")


def main() -> int:
    # Guard the gate: one line, 1-180 characters, never only whitespace.
    # A wording slip must fail loudly here, not silently at grading time.
    line = MESSAGE.strip()
    assert "\n" not in line, "entry must be a single line"
    assert 1 <= len(line) <= 180, f"entry is {len(line)} chars, gate allows 1-180"
    assert len(line.split()) <= 25, "entry must be at most 25 words"
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
