#!/usr/bin/env python3
"""Drama Queen Houseplant — make.fun entry.

Writes one line in the voice of a neglected houseplant to /output/entry.txt.
Deterministic: the same line on every run.
"""

import os

ENTRY = (
    "Day 23: you dusted my leaves, called me your favourite, "
    "and watered the cactus instead."
)


def main() -> None:
    # Gate self-check: one line, 1-140 chars, not only whitespace.
    assert "\n" not in ENTRY, "entry must be a single line"
    assert 1 <= len(ENTRY) <= 140, "entry must be 1-140 characters"
    assert ENTRY.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
