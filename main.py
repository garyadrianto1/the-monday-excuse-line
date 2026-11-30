#!/usr/bin/env python3
MAX_BYTES = 160
"""The Monday Excuse Line — make.fun one-liner entry.

Writes the entry line to $MAKEFUN_OUTPUT_DIR/entry.txt.
Python 3 stdlib only, no network, no reads outside the repo,
deterministic: byte-identical output on every run.
"""

import os

LINE = "I asked my scheduler for Monday off. It replied with a 429 and a retry-after of one week."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.getcwd()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    assert len(LINE.encode("utf-8")) <= MAX_BYTES
    with open(path, "wb") as f:
        f.write(LINE.encode("utf-8"))


if __name__ == "__main__":
    main()
