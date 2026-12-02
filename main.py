#!/usr/bin/env python3
"""Placard from 3026 — a museum wall card for a 2026 household object.

Writes a single deadpan sentence to /output/entry.txt.
Standard library only; no input, no network.
"""

import os

ENTRY = (
    "A lid for a plastic food container whose matching base vanished in 2019, "
    "kept on the shelf above the sink for seven years in case the two were "
    "ever reunited, which they were not."
)


def main():
    # Gate self-check: one line, 1-280 chars, not only whitespace.
    assert 1 <= len(ENTRY) <= 280, "entry length out of gate"
    assert ENTRY.strip() == ENTRY, "entry has leading/trailing whitespace"
    assert "\n" not in ENTRY, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
