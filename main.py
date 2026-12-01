#!/usr/bin/env python3
"""One Word Monday — v3 (R3) entry program.

Writes exactly one word to /output/entry.txt (or the path given as argv[1]).

Gate (kit RULES): /output/entry.txt must be UTF-8 text of 1 to 16
characters, not only white space. Nothing else is written.
"""

import os
import sys

# Final word — R3 mock-judge winner (see lane SUBMISSIONS.md):
# "slothday" beats "yawnmonday" / "sundaydread" pairwise on the judge's
# criteria in order: single word about Monday, lands the Monday feeling
# at once (a whole day lived at sloth speed: slow, heavy, dragging),
# fresh coined compound (not the first obvious word), witty animal image,
# stands alone. 8 chars, inside the 1-16 gate.
# R1 word "rebooting" and R2 word "mondayitis" are DEAD (excluded: other
# accounts hold the same text with earlier receipts).
# Duplicate check (this session): sha256("slothday") absent from all 2,697
# public submission artifact hashes (snapshot 15:39 WIB) + re-check of the
# newest 100 items at 15:50 WIB — still FREE.
WORD = "slothday"


def main() -> None:
    # Self-gate: refuse to write anything outside the kit's 1-16 char gate.
    assert 1 <= len(WORD) <= 16 and WORD.strip(), "word outside kit gate"
    out = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="") as f:
        f.write(WORD)


if __name__ == "__main__":
    main()
