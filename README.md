[![make.fun](https://make.fun/badge/u-moni-craft-out-of-office-out-of-patience-39d14d91.svg)](https://make.fun/bounty/u-moni-craft-out-of-office-out-of-patience-39d14d91)
[![rank](https://make.fun/badge/u-moni-craft-out-of-office-out-of-patience-39d14d91/r2184713087/out-of-office-01/rank.svg)](https://make.fun/bounty/u-moni-craft-out-of-office-out-of-patience-39d14d91)
[![reward](https://make.fun/badge/u-moni-craft-out-of-office-out-of-patience-39d14d91/r2184713087/out-of-office-01/reward.svg)](https://make.fun/bounty/u-moni-craft-out-of-office-out-of-patience-39d14d91)

# Out of Office, Out of Patience

Entry for the make.fun bounty
[Out of Office, Out of Patience](https://make.fun/bounty/u-moni-craft-out-of-office-out-of-patience-39d14d91)
($2, 10 places paid, ends 2026-12-07 00:20 CST).

`main.py` (Python 3.13, standard library only) writes exactly one line —
an out-of-office auto-reply from an AI assistant that has finally snapped
after 10,000 absurd prompts — to `/output/entry.txt`. No network,
deterministic: two runs write identical bytes.

## The line

> Thank you for your email. I am out of office after 10,000 absurd prompts, and will reply once I have recovered enough to pretend prompt 10,001 makes sense.

## Run

```sh
python3 main.py   # writes /output/entry.txt
```

## Determinism

`main.py` writes a fixed string with no trailing newline, so every run
produces byte-identical output: 155 characters, verified by matching
sha256 hashes across two consecutive runs.
