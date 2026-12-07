#!/usr/bin/env python3
"""Christmas Day Bitcoin Call: The Best-Reasoned BTC Forecast.

Writes a tight, evidence-based Bitcoin outlook to /output/entry.txt.
All figures in the text were verified live on 7 Dec 2026 before writing:
  - BTC spot price ~$47,150 (CoinGecko, 7 Dec 2026, 03:53 UTC)
  - US spot ETF flows and the Dec 9 Fed decision (Farside / SoSoValue /
    CME FedWatch, reported 3-5 Dec 2026)
The program writes the analysis exactly as authored below; it fetches
nothing at run time, so the graded output is deterministic.
"""

import os
import sys

# The entry text: one tight English analysis, dated 7 Dec 2026, ending
# with a single headline price call for Christmas Day 2026, a range,
# a stated confidence, and the conditions that would prove it wrong.
ENTRY = """Bitcoin outlook — 7 Dec 2026

BTC trades near $47,150 (CoinGecko, 7 Dec, 03:53 UTC), up about 7% in 24 hours after a brutal week: down roughly 21% over seven days, its worst week since June 2022, with a 5 Dec low near $40,833. The sell-off was driven, not imagined: US spot ETFs lost $715.6m on 3 Dec, the largest since May, and $536m on 4 Dec, after a record $6.2bn November outflow; BTC also fell below its ~$52,900 realised price. The 9 Dec Fed decision is the next catalyst — a 25bp hike is ~95% priced (CME, 4 Dec). A hike with a soft 2027 outlook could steady flows; a hawkish surprise extends them.

Christmas Day 2026 call: $52,000, range $44,000–$58,000. Confidence: 45%. Wrong if ETF outflows resume past $500m a day after the Fed, or BTC closes a week below $42,000."""

MAX_CHARS = 800


def main() -> int:
    text = ENTRY.strip()
    if not text:
        print("error: entry text is empty", file=sys.stderr)
        return 1
    if len(text) > MAX_CHARS:
        print(f"error: entry is {len(text)} chars, over the {MAX_CHARS} cap",
              file=sys.stderr)
        return 1
    # The grader mounts /output; create it if missing, never remove it.
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {len(text)} chars to {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
