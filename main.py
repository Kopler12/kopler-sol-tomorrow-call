#!/usr/bin/env python3
"""SOL Tomorrow: The Sharpest Call Wins — entry program.

Writes one short Solana price call for tomorrow to /output/entry.txt.
Call built from live market data checked 2026-12-04 ~19:55 WIB:
SOL ~$66.03 (CoinGecko) / $65.74 (Coinbase), +4.7% in 24h, 7-day range
$63.20-$73.87 — rebounding off $63 support after the drop from ~$74.
"""

import os

CALL = (
    "SOL closes tomorrow near $68-$70, extending its rebound off $63 support "
    "as dip-buyers and short-covering chase the 4.7% daily bounce; the call "
    "dies on a daily close below $63, which reopens $58."
)


def main() -> None:
    call = CALL.strip()
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 300 characters,
    # one or two sentences, and nothing but the call.
    assert "\n" not in call, "entry must be a single line"
    assert 1 <= len(call) <= 300, f"entry must be 1-300 chars, got {len(call)}"
    assert call.endswith("."), "entry must end with a period"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(call + "\n")


if __name__ == "__main__":
    main()
