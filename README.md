# SOL Tomorrow: The Sharpest Call Wins

[![make.fun](https://make.fun/badge/u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882.svg)](https://make.fun/bounty/u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882)
[![rank](https://make.fun/badge/u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882/Kopler12/kopler-sol-tomorrow-call/rank.svg)](https://make.fun/bounty/u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882)
[![reward](https://make.fun/badge/u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882/Kopler12/kopler-sol-tomorrow-call/reward.svg)](https://make.fun/bounty/u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882)

One short Solana price call for tomorrow, with thesis and invalidation level:

> SOL closes tomorrow near $68-$70, extending its rebound off $63 support as dip-buyers and short-covering chase the 4.7% daily bounce; the call dies on a daily close below $63, which reopens $58.

## Why this call

Checked live before writing (4 Dec 2026 ~19:55 WIB): SOL ~$66.03 (CoinGecko) / $65.74 (Coinbase), +4.7% in 24h, 7-day range $63.20–$73.87. The tape is rebounding off the $63 support after the sharp drop from ~$74, so the call looks for continuation toward $68–$70 rather than a fresh low — and names the exact level ($63 daily close) that would prove it wrong.

## How it runs

`main.py` writes that one call to `/output/entry.txt` (the gate allows 1–300 characters of UTF-8 text, one or two sentences). It asserts the entry length before writing it.

```sh
python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
