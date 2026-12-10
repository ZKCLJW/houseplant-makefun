#!/usr/bin/env python3
"""The Houseplant's Long Memory - entry program.

Writes one line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
Standard library only; offline; deterministic.
The line is the whole entry: a neglected houseplant leaves a note for the
person who forgot to water it - polite on the surface, cutting underneath.
"""

import os
import sys

# The entry text itself. Do not edit without re-checking the gate:
# 1..200 characters, a single line, not only whitespace.
TEXT = "No rush at all \u2014 my leaves have only been drooping for three weeks, and the soil has learned to wait politely."

LIMIT = 200


def check(text):
    points = len(text)
    if points < 1 or points > LIMIT:
        sys.exit(f"entry.txt must be 1..{LIMIT} characters, got {points}")
    if not text.strip():
        sys.exit("entry.txt must not be only whitespace")
    if "\n" in text or "\r" in text:
        sys.exit("entry.txt must be a single line")
    return points


def main():
    points = check(TEXT)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(f"wrote entry.txt ({points} characters)")


if __name__ == "__main__":
    main()
