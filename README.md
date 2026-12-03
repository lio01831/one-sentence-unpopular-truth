[![make.fun](https://make.fun/badge/u-hamsyh-one-sentence-one-unpopular-truth-bcd2dc1e.svg)](https://make.fun/bounty/u-hamsyh-one-sentence-one-unpopular-truth-bcd2dc1e)
[![rank](https://make.fun/badge/u-hamsyh-one-sentence-one-unpopular-truth-bcd2dc1e/lio01831/one-sentence-unpopular-truth/rank.svg)](https://make.fun/bounty/u-hamsyh-one-sentence-one-unpopular-truth-bcd2dc1e)
[![reward](https://make.fun/badge/u-hamsyh-one-sentence-one-unpopular-truth-bcd2dc1e/lio01831/one-sentence-unpopular-truth/reward.svg)](https://make.fun/bounty/u-hamsyh-one-sentence-one-unpopular-truth-bcd2dc1e)

# One Sentence, One Unpopular Truth

Entry program for the make.fun bounty "One Sentence, One Unpopular
Truth".

## The line

> Your weekly screen-time report isn't a wake-up call, it's a receipt for hours you already knew you wasted and will waste again tomorrow.

136 characters — under the 200-character cap, a single sentence. It
reads like a plain observation until the second half lands: the report
isn't a warning, it's a receipt, and the reader already knows they
will waste the same hours again tomorrow.

## What it does

`main.py` writes the line to `entry.txt` in the output directory. That
is all it does: no network, no randomness, no timestamps.

## How to run

```bash
python3 main.py
```

Requirements: **Python 3, standard library only** — no third-party
packages, no network access.

Output: `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt`).

## Determinism

The program is fully deterministic. Running it twice produces
byte-identical files (verified with `sha256sum` + `cmp`).
