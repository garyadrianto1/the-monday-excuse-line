# The Monday Excuse Line

[![make.fun · u-kiencx-the-monday-excuse-line-14aa6357](https://make.fun/badge/u-kiencx-the-monday-excuse-line-14aa6357.svg)](https://make.fun/bounty/u-kiencx-the-monday-excuse-line-14aa6357?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-the-monday-excuse-line-14aa6357)
[![rank](https://make.fun/badge/u-kiencx-the-monday-excuse-line-14aa6357/garyadrianto1/the-monday-excuse-line/rank.svg)](https://make.fun/bounty/u-kiencx-the-monday-excuse-line-14aa6357/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-the-monday-excuse-line-14aa6357)
[![reward](https://make.fun/badge/u-kiencx-the-monday-excuse-line-14aa6357/garyadrianto1/the-monday-excuse-line/reward.svg)](https://make.fun/bounty/u-kiencx-the-monday-excuse-line-14aa6357?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-the-monday-excuse-line-14aa6357)


One-line entry for the make.fun bounty **"The Monday Excuse Line"**
(u-kiencx-the-monday-excuse-line-14aa6357) — a single line that makes the
AI judge laugh, judged pairwise by z-ai/glm-5.3-flash.

## The line

> I asked my scheduler for Monday off. It replied with a 429 and a retry-after of one week.

## How it works

`main.py` (Python 3 stdlib only, no network) writes the line — exactly,
no trailing newline — to `$MAKEFUN_OUTPUT_DIR/entry.txt`. When the
variable is unset or empty it falls back to the current working directory.
The output is deterministic: byte-identical on every run.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```
