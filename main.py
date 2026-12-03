#!/usr/bin/env python3
"""One-sentence unpopular truth for the make.fun bounty
"One Sentence, One Unpopular Truth".

Pure Python 3 standard library only (os). No network access, no
randomness, no timestamps: running this program twice produces
byte-identical output.

Run:  python3 main.py
Out:  /output/entry.txt  (MAKEFUN_OUTPUT_DIR/entry.txt)

The truth (136 characters, under the 200-character cap): the weekly
screen-time report is not a wake-up call, it is a receipt -- and the
sting is the second half, admitting the reader will waste the same
hours again tomorrow. One sentence, plain words, no advice.

Revision note: after writing the entry, the program reads it back and
asserts it matches the line exactly, so a truncated or altered write
fails loudly instead of submitting a different entry than reviewed.
"""

import os

LINE = ("Your weekly screen-time report isn't a wake-up call, it's a "
        "receipt for hours you already knew you wasted and will waste "
        "again tomorrow.")

# The sealed scorer refuses any entry outside 1-200 characters, so guard
# the line's length here: a future edit that makes it too long must fail
# loudly at build time instead of silently submitting an invalid entry.
assert 1 <= len(LINE) <= 200, "line must be 1-200 characters, got %d" % len(LINE)


def main():
    # The grader mounts its output directory at MAKEFUN_OUTPUT_DIR (or
    # /output) and makes the repository itself read-only, so write only
    # there -- never next to this file.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    os.makedirs(out_dir, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(LINE)
    # Self-check: what landed on disk must be exactly the line, so a
    # truncated or altered write fails loudly instead of submitting a
    # different entry than the one reviewed.
    with open(path, "r", encoding="utf-8", newline="") as fh:
        assert fh.read() == LINE, "entry.txt on disk differs from LINE"
    print("wrote %s (%d characters)" % (path, len(LINE)))


if __name__ == "__main__":
    main()
