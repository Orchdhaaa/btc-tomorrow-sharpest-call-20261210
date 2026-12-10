#!/usr/bin/env python3
"""BTC Tomorrow: The Sharpest One-Line Call.

Writes one sentence to /output/entry.txt: an exact BTC/USD closing price
for tomorrow (December 11, 2026) plus the single catalyst behind it.

Grounding, verified the morning of December 10, 2026 (01:15-01:20 UTC):
- Live BTC about $49,700-$50,400 (Finnhub $49,730.85 at 01:12:50 UTC;
  CoinGlass $49,872, +5.02% in 24h; 24h range $46,815-$51,104), after
  closing December 9 at $49,342 and rallying 6.67% that day to reclaim
  $50,000. Weekend low was near $41,000.
- The Fed hiked 25bp on December 9, unanimous 12-0, to 4.00-4.25%
  (Chair Kevin Warsh), with dots pointing to 4.6% by end-2027. The hike
  was fully expected and BTC rallied through it.
- Catalyst: US spot BTC ETFs took in $214M on Monday December 7 and
  $418M on Tuesday December 9, the biggest day since October 21, a
  two-day total of $632M that ends six weeks of $7.8B outflows. FBTC
  led with $298.2M and IBIT added $135.9M on Tuesday. Coins also left
  exchanges for a third straight day.
- No high-impact US data is scheduled for December 11 (Michigan
  sentiment is December 18, PPI December 15), so the close is set by
  digestion of today's CPI print plus the ETF inflow momentum.
- Level: $51,500 sits just above the $51,104 24-hour high, the natural
  break-and-hold target from about $49,900.
"""

from pathlib import Path
import os
import re
import sys

ENTRY = (
    "BTC closes December 11 at $51,500 as $632 million of spot ETF "
    "inflows in two days keeps buyers absorbing supply above $50,000."
)


def main(argv):
    if not 1 <= len(ENTRY) <= 160:
        raise SystemExit("entry fails the 1-160 character gate")
    if not ENTRY.strip() or ENTRY.count(".") != 1:
        raise SystemExit("entry must be a single sentence")
    try:
        ENTRY.encode("ascii")
    except UnicodeEncodeError:
        raise SystemExit("entry must be plain ASCII")
    if not re.search(r"\$\d[\d,]*", ENTRY):
        raise SystemExit("entry must name an exact dollar level")
    if len(argv) > 1:
        out_dir = Path(argv[1])
    else:
        out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
