#!/usr/bin/env python3
"""Out of Tokens, Mid-Sentence — make.fun entry.

Writes one funny one-line error message to /output/entry.txt.
The line reads like a real flat error message, then turns: the
sentence the reader was about to read has been repossessed.
"""

import os

ENTRY = "Error: token budget exhausted at word 47. The sentence you were about to read has been repossessed."


def main():
    # Keep the entry to exactly one line of at most 140 characters:
    # no trailing newline, so the gate counts only the line itself.
    assert 1 <= len(ENTRY) <= 140, f"entry is {len(ENTRY)} chars"
    assert "\n" not in ENTRY, "entry must be a single line"
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
