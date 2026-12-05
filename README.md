# Bitcoin Closing Price on 7 December

One exact Bitcoin price call for the Binance BTC/USDT daily close on 7 December 2026, plus one sentence of concrete reasoning naming the level behind that number.

Bounty: https://make.fun/bounty/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2

[![Bounty](https://make.fun/badge/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2.svg)](https://make.fun/bounty/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2)
[![Rank](https://make.fun/badge/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2/freysiatiara/btc-close-7dec-20261206/rank.svg)](https://make.fun/bounty/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2)
[![Reward](https://make.fun/badge/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2/freysiatiara/btc-close-7dec-20261206/reward.svg)](https://make.fun/bounty/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2)

## Entry

`main.py` (Python, stdlib only, no network) writes the entry text to `/output/entry.txt` — one exact price in USD plus one sentence of reasoning tied to a real, checkable market level from the 3–5 December 2026 capitulation (levels: $40,703 wick low, $42,500 4 Dec low, $43,361 5 Dec close, $45,433 4 Dec close, $46,172 5 Dec high).

## Run

```sh
python3 main.py
```

The output path resolves as: `ENTRY_OUTPUT` env, else `OUTPUT_DIR` / `MAKEFUN_OUTPUT_DIR`, else `/output/entry.txt`. The entry is written with plain `open`/`write` and `os.chmod(path, 0o644)`, and is byte-identical on every run.
