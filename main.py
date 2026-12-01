#!/usr/bin/env python3
"""One Word Monday — v2 (R2) entry program.

Writes exactly one word to /output/entry.txt (or the path given as argv[1]).

Gate (kit RULES): /output/entry.txt must be UTF-8 text of 1 to 16
characters, not only white space. Nothing else is written.
"""

import os
import sys

# Final word — R2 mock-judge winner (see lane SUBMISSIONS.md):
# "mondayitis" beats "mondaze" / "manicmonday" pairwise on the judge's
# criteria in order: single word about Monday, lands the Monday-dread
# feeling at once, fresh coined compound (not the first obvious word),
# witty, stands alone. 10 chars, inside the 1-16 gate.
# R1 word "rebooting" is DEAD (excluded: another account holds it).
WORD = "mondayitis"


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
