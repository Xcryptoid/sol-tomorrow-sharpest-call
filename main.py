#!/usr/bin/env python3
"""SOL Tomorrow price call: write the entry to /output/entry.txt.

The entry is one two-sentence call: where SOL lands tomorrow, the market
thesis behind it, and the invalidation level that proves it wrong. The
house gate requires /output/entry.txt to be UTF-8 text of 1 to 300
characters, so the writer checks the length before writing anything.
"""

import os
import sys

# Market levels in the call, all verified 4 Dec 2026 from public sources
# (Finnhub daily candles, CoinGlass, CoinGecko via Bybit): SOL ~$66-67.50
# at writing; 3 Dec flushed to $62.35 and closed $68.76 (+10% off the
# low); 24h high $70.68; 7-day low $64.45. The forecast range and the
# invalidation level are drawn from those prints, not invented.
ENTRY = (
    "SOL closes tomorrow at $68\u2013$70. "
    "The 3 Dec flush to $62.35 was bought hard \u2014 a 10% V-recovery "
    "to $68.76 on heavy volume \u2014 and dip buyers will keep pushing "
    "toward the $70.68 high; a daily close below $64.50 breaks the "
    "bounce and kills the call."
)


def main() -> int:
    if not (1 <= len(ENTRY) <= 300):
        print(f"entry is {len(ENTRY)} characters; gate needs 1-300", file=sys.stderr)
        return 1
    if not ENTRY.strip():
        print("entry is blank", file=sys.stderr)
        return 1
    # The call is exactly two sentences: one sentence separator (". ")
    # between them. Decimal points inside prices ($68.76, $64.50) carry
    # no space after them, so they never count as separators here.
    if ENTRY.count(". ") != 1:
        print("entry must be exactly two sentences", file=sys.stderr)
        return 1
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
