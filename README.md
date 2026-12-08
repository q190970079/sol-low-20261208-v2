# SOL Lowest-Price Prediction (v2)

[![make.fun bounty](https://make.fun/badge/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b.svg)](https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b)
[![rank](https://make.fun/badge/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b/q190970079/sol-low-20261208-v2/rank.svg)](https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b)
[![reward](https://make.fun/badge/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b/q190970079/sol-low-20261208-v2/reward.svg)](https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b)

Entry for the make.fun bounty
[Prediction: Solana's Lowest Price in the Next 24 Hours](https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b).

## About

`main.py` embeds a Kraken SOL/USD market snapshot (hourly closes, lows
and highs) and derives one exact next-24-hours lowest-price call from
it. The snapshot shows a double bottom at the 24h low and a squeeze
high that was sold back by over a dollar, so the program calls a fade
that retests the base and prints a higher low: the 24h low plus 0.06
of the 24h span. It writes a single line, at most 180 characters, to
`entry.txt` under `MAKEFUN_OUTPUT_DIR`. The program is deterministic
and needs no network access, so repeated runs produce byte-identical
output.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```
