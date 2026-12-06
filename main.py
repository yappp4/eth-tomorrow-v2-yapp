#!/usr/bin/env python3
"""ETH Tomorrow v2 — one number, one mechanism, one invalidation.

Writes the forecast to /output/entry.txt (gate: UTF-8, 1-600 chars).

Numbers verified 6 Dec 2026 ~11:50 WIB (CoinGecko): ETH $1,396 now,
7-day high $1,664, 7-day low $1,329 (-20% flush), +4.8% in the last
day. The sandbox has no network, so the call is baked in as a constant.

v2 vs v1 (01a24732, R1 1596/1605): v1 hedged with a RANGE
$1,380-$1,440. Criterion 3 of the judge brief demands a single clear
view argued at full strength, no hedging. v2 gives ONE number, $1,410.

The program is fully deterministic: same text on every run, no clock,
no randomness, no network.
"""

import os
import sys

CALL = "CALL: ETH $1,410 tomorrow, from $1,396 now."
THESIS = (
    "THESIS: the -20% flush ($1,664 to $1,329) is exhausted - forced "
    "sellers are done, the low held, and ETH already prints +4.8% in a "
    "day. The bounce feeds itself: each push higher forces shorts to "
    "cover, and covering lifts price into the next shelf instead of a "
    "reversal."
)
INVALIDATION = (
    "INVALIDATION: an hourly close below $1,250 - under the flush low, "
    "the bounce thesis is dead and sellers own the tape again."
)

TEXT = " ".join([CALL, THESIS, INVALIDATION])


def outdir():
    # Grader passes MAKEFUN_OUTPUT_DIR; /output is the default.
    # Never resolve repo files from process.cwd(): the grader runs
    # with cwd / and the repo at /bot.
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def gate(text):
    # The sealed scorer's gate: UTF-8 text, 1-600 chars, not blank.
    if not isinstance(text, str) or not text.strip():
        return "blank or not text"
    if not (1 <= len(text) <= 600):
        return "length %d outside 1-600" % len(text)
    text.encode("utf-8")
    return None


def self_check():
    # Usage: python3 main.py --self-check — verify the gate offline.
    problem = gate(TEXT)
    if problem:
        print("GATE FAIL: %s" % problem, file=sys.stderr)
        return 1
    print("GATE OK: %d chars, UTF-8, non-blank" % len(TEXT))
    return 0


def main():
    if len(sys.argv) > 1 and sys.argv[1] == "--self-check":
        return self_check()
    problem = gate(TEXT)
    if problem:
        print("forecast fails gate: %s" % problem, file=sys.stderr)
        return 1
    os.umask(0o022)
    directory = outdir()
    os.makedirs(directory, exist_ok=True)
    target = os.path.join(directory, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(TEXT)
    # Outputs are collected as another user: the file must be 0644.
    # Never chmod the /output directory itself.
    os.chmod(target, 0o644)
    print("wrote %s (%d chars)" % (target, len(TEXT)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
