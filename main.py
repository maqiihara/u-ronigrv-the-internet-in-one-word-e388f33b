#!/usr/bin/env python3
"""The Internet in One Word -- one word for the whole internet.

Writes the entry word to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
Standard library only; no network, no randomness.
"""

import os

WORD = "feral"


def validate(word):
    # The gate needs 1-30 chars, a single word, not only whitespace.
    assert isinstance(word, str) and 1 <= len(word) <= 30
    assert word.strip() == word and " " not in word and "\t" not in word
    assert word.strip() != ""


def main():
    validate(WORD)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(WORD + "\n")


if __name__ == "__main__":
    main()
