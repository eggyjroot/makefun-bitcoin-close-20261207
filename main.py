#!/usr/bin/env python3
"""Bitcoin Closing Price on 7 December — final entry.

Writes one exact BTC/USDT daily-close call plus one sentence of
concrete reasoning to /output/entry.txt (gate: 1-240 chars).

Method (refreshed 2026-12-07 12:51 WIB, see METHOD.md):
Finnhub/Binance BTC-USDT spot $47,650.01 at 05:49:49 UTC, Monday
high $48,000. Monday's dip to $45,868 was bought back through
Sunday's $47,314 high, but the $48,000 poke sold back under the
$47,800 resistance zone: the rally is still short-covering
($274.8M of shorts liquidated Sunday, open interest falling),
not fresh spot demand. No 4-hour close above $47,800 and price
holds above Monday's $46,428 open, so the reclaim stands but
the squeeze stalls. Call: the close holds just above the
reclaimed Sunday high, at $47,480. Deterministic: fixed text,
identical bytes every run.
"""
from pathlib import Path

CALL = (
    "BTC closes 7 December at $47,480: Monday's dip to $45,868 was "
    "bought back through Sunday's $47,314 high to a $48,000 poke, "
    "but that poke sold back under $47,800 resistance on "
    "short-covering, so the close holds just above Sunday's high."
)


def main():
    assert 1 <= len(CALL) <= 240, len(CALL)
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(CALL, encoding="utf-8")


if __name__ == "__main__":
    main()
