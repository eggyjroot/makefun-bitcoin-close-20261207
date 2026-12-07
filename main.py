#!/usr/bin/env python3
"""Bitcoin Closing Price on 7 December — final entry.

Writes one exact BTC/USDT daily-close call plus one sentence of
concrete reasoning to /output/entry.txt (gate: 1-240 chars).

Method (refreshed 2026-12-07 12:53 WIB, spot re-checked 13:01 WIB;
see METHOD.md and REFRESH-20261207-1253.md):
Finnhub/Binance BTC-USDT spot $47,881.87 at 06:01:47 UTC, Monday
high $48,000. Monday's squeeze pushed through Sunday's $47,314
high and tagged the $48,000 round number, but the rally is still
short-covering: $274.8M of shorts liquidated Sunday while open
interest kept falling, so there is no fresh demand to clear the
round number. Triggers checked at 13:01 WIB: no 1-hour close
above $48,200 and no fall below $47,314, so the $47,640 call
stands — the US session fades $48,000 and closes just under it.
Deterministic: fixed text, identical bytes every run.
"""
from pathlib import Path

CALL = (
    "BTC closes 7 December at $47,640: Monday's squeeze pushed "
    "through Sunday's $47,314 high and tagged $48,000, but with "
    "open interest still falling the US session fades the round "
    "number and closes just under it."
)


def main():
    assert 1 <= len(CALL) <= 240, len(CALL)
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(CALL, encoding="utf-8")


if __name__ == "__main__":
    main()
