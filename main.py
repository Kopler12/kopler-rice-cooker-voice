#!/usr/bin/env python3
"""What Your Rice Cooker Has Been Waiting to Say.

Writes the rice cooker's one line to /output/entry.txt and self-checks
the competition gate before writing: UTF-8 text, 1-140 characters,
not only whitespace.
"""

import os

# The twist lands on the last word: "done" means both finished cooking
# and finished putting up with it, after years of being left on warm.
ENTRY = (
    "Every night you lift my lid, poke the rice, then blame me for the "
    "burnt crust. After six years on warm, I'm the one who's done."
)


def main():
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert 1 <= len(ENTRY) <= 140, f"entry must be 1-140 chars, got {len(ENTRY)}"
    ENTRY.encode("utf-8")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
