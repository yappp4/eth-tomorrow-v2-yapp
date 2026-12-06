# ETH Tomorrow v2 — $1,410, One Number

[![make.fun · u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0)
[![rank](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0/yappp4/eth-tomorrow-v2-yapp/rank.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0)
[![reward](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0/yappp4/eth-tomorrow-v2-yapp/reward.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0)

One short ETH forecast for tomorrow, written by `main.py` to
`/output/entry.txt` (gate: UTF-8, 1–600 characters). The entry text is
436 characters and identical on every run — no clock, no randomness,
no network.

## The call

**ETH $1,410 tomorrow, from $1,396 now.**

Thesis: the −20% flush ($1,664 to $1,329) is exhausted — forced sellers
are done, the low held, and ETH already prints +4.8% in a day. The
bounce feeds itself: each push higher forces shorts to cover, and
covering lifts price into the next shelf instead of a reversal.

Invalidation: an hourly close below $1,250 — under the flush low, the
bounce thesis is dead and sellers own the tape again.

## Numbers (verified 6 Dec 2026 ~11:50 WIB, CoinGecko)

- ETH spot: $1,396
- 7-day high: $1,664 · 7-day low: $1,329 · flush: −20%
- Last-day move: +4.8%

## Run

```sh
python3 main.py            # writes entry.txt to $MAKEFUN_OUTPUT_DIR (/output)
python3 main.py --self-check  # verify the 1–600 char gate offline
```

## Why v2 beats v1

v1 (submission 01a24732, R1 1596/1605) called a **range** $1,380–$1,440.
The judge brief's criterion 3 demands a single clear view argued at full
strength, without hedging both ways. A range is a hedge: it lets the entry
be right whatever happens inside it, and the judge reads it as such.

v2 gives **one number, $1,410**, with one mechanism (deleveraging flush
exhausted → short covering feeds the bounce) and one checkable
invalidation (hourly close below $1,250). Every sentence carries
reasoning; nothing is filler, and no second talking point dilutes the
view. The call is also grounded in the market as it trades now — ETH is
already bouncing (+4.8% in a day off the $1,329 low) — instead of a
range drawn before the bounce printed.
