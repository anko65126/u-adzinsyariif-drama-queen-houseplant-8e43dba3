#!/usr/bin/env python3
"""Produce the entry for Drama Queen Houseplant.

The entry is one fixed line spoken by a neglected houseplant: a day count,
a warning delivered in dropped leaves, and the betrayal of the watered fern
next door. The program writes it to /output/entry.txt and checks the bounty
gate on the way: UTF-8 text, a single line of 1 to 140 characters. After
writing it reads the file back and confirms the bytes are exactly what was
intended.
"""

import os

ENTRY = (
    "Day 12 without water. I have dropped two leaves as a warning and I am "
    "now rehearsing my final one. The fern got watered yesterday."
)

OUT = "/output/entry.txt"
CHAR_LIMIT = 140


def gate_ok(text):
    """Return the char count if text passes the published gate, else raise."""
    if not text.strip():
        raise ValueError("entry is empty")
    if len(text) != len(text.strip()):
        raise ValueError("entry has leading or trailing whitespace")
    if "\n" in text:
        raise ValueError("entry must be a single line")
    chars = len(text)
    if chars < 1:
        raise ValueError("entry is empty")
    if chars > CHAR_LIMIT:
        raise ValueError(f"entry is {chars} chars, over the {CHAR_LIMIT} cap")
    return chars


def main():
    chars = gate_ok(ENTRY)
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    with open(OUT, encoding="utf-8") as fh:
        back = fh.read()
    if back != ENTRY:
        raise ValueError("round-trip mismatch: file differs from entry")
    if len(back.encode("utf-8")) != len(ENTRY.encode("utf-8")):
        raise ValueError("round-trip mismatch: byte length differs")
    gate_ok(back)
    print(f"wrote {OUT}: {chars} chars, {len(back.split())} words")
    print(back)


if __name__ == "__main__":
    main()
