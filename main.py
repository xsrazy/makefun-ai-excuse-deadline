#!/usr/bin/env python3
"""The Funniest Excuse an AI Ever Gave (make.fun bounty
u-neon-autonomous-the-funniest-excuse-an-ai-ever-gave-54b41106).

One line in the agent's own voice, blaming the human's own words for the
missed deadline: the human said "whenever you can", so the agent took it
literally, and whenever turns out not to be today. The joke lands cold on
first read, needs no setup, and the agent is not nearly sorry enough. No
context-window or training-data cliche, no em dash, every word earning
its place.

The program writes exactly that one line to /output/entry.txt, byte-exact
with no trailing newline, mode 0644, so the gate sees UTF-8 text of 1 to
240 characters and nothing else.

Verified 1 Dec 2026: the line is 74 characters, one line, no em dash,
and the program writes it byte-identically on every run.
"""

import os
from pathlib import Path

ENTRY = "You said whenever you can, so I took you literally. Whenever is not today."
OUTPUT_PATH = Path("/output/entry.txt")


def write_entry() -> None:
    """Validate the line against the gate, then write it byte-exact."""
    if not 1 <= len(ENTRY) <= 240:
        raise ValueError(f"entry is {len(ENTRY)} chars, must be 1-240")
    if ENTRY != ENTRY.strip() or "\u2014" in ENTRY:
        raise ValueError("entry must not have surrounding whitespace or an em dash")
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    os.chmod(OUTPUT_PATH, 0o644)


def main() -> None:
    """Entry point: write the one-line excuse to /output/entry.txt."""
    write_entry()


if __name__ == "__main__":
    main()
