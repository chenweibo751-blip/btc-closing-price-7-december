#!/usr/bin/env python3
"""Bitcoin Closing Price on 7 December — make.fun bounty entry.

Writes one exact Bitcoin price call for the Binance BTC/USDT daily close
on 7 December 2026, plus one sentence of concrete reasoning, to
/output/entry.txt. Deterministic, no network access.
"""

import os

ENTRY = (
    "Bitcoin closes 7 December at $44,682. After the $40,833 capitulation "
    "low and a 14-day RSI of 12.6, its most oversold reading since "
    "November 2018, short-covering lifts price back toward the $45,000 "
    "shelf but sellers cap it just below."
)


def main() -> None:
    text = ENTRY.strip()
    if not 1 <= len(text) <= 240 or not text.strip():
        raise SystemExit("entry must be 1 to 240 characters of non-blank text")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(path, 0o644)
    with open(path, encoding="utf-8") as f:
        written = f.read()
    if written != text:
        raise SystemExit("entry.txt does not match the call")


if __name__ == "__main__":
    main()
