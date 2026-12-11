#!/usr/bin/env python3
"""One Line for 2027: Bitcoin and AI ($2) — make.fun entry.

Writes one honest, checkable prediction about Bitcoin and AI agents in
2027 to /output/entry.txt: a direction with two exact thresholds, and
the conditions that would prove it wrong, in one line (173 characters,
inside the sealed gate of 1-200 characters).

The call, set from the live market at build time (11 Dec 2026, about
01:45 UTC):

* Live quote: BTC/USD about $47,100 (Binance, -7% in 24h after the Fed
  hiked rates and US inflation printed 3.7%; 24h range about
  $46,693-$50,435; Dec 10 close about $48,273). Bitcoin is in a sharp
  drawdown, not a euphoric top: down about 46% year to date.
* Direction: up over the year. The call is a close above $100,000 by
  31 Dec 2027 — more than double the live quote, so it is a real
  forecast, not a restatement of today's price.
* The AI-agents leg: by end of 2027 AI agents settle over half of all
  DEX volume. That is the interaction the brief asks for — agents
  stop being a side show and become the majority of on-chain trading
  flow, which is exactly the demand that would carry Bitcoin there.
* Honest hedge: the line names its own falsification twice. If BTC
  ends 2027 under $70,000, or agents settle under half of DEX volume,
  the call is wrong. No hype, no guarantee, no vague "both sides"
  hedge — one direction, two numbers, two ways to lose.

The program validates the text before writing: plain ASCII, single
line, 1-200 characters, both thresholds present, the falsification
clause present exactly once, and the levels in order: live quote below
the invalidation level below the called level.
"""

import os
import sys

CALL = (
    "By 31 Dec 2027, Bitcoin closes above $100,000 as AI agents "
    "settle over half of all DEX volume; BTC under $70,000, or agents "
    "under half of DEX volume, proves this call wrong."
)

MIN_CHARS = 1
MAX_CHARS = 200
LIVE_QUOTE = 47100     # BTC/USD, approx, at build time (11 Dec 2026 ~01:45 UTC)
CALL_PRICE = 100000    # the price the call commits to for 31 Dec 2027
INVALIDATION = 70000   # one exact price; below it at year-end the call is wrong


def problems(text):
    """Collect every gate failure; an empty list means the text is valid."""
    found = []
    if not text.strip():
        found.append("entry is empty or whitespace only")
    if len(text) < MIN_CHARS or len(text) > MAX_CHARS:
        found.append("length %d outside %d-%d" % (len(text), MIN_CHARS, MAX_CHARS))
    if "\n" in text.strip() or "\r" in text:
        found.append("entry must be a single line")
    try:
        text.encode("ascii")
    except UnicodeEncodeError:
        found.append("entry is not plain ASCII")
    if "Bitcoin" not in text:
        found.append("subject 'Bitcoin' missing")
    if "AI agents" not in text:
        found.append("subject 'AI agents' missing")
    if "2027" not in text:
        found.append("year 2027 missing")
    if "$100,000" not in text:
        found.append("called price $100,000 missing")
    if "$70,000" not in text:
        found.append("invalidation level $70,000 missing")
    if "proves this call wrong" not in text:
        found.append("falsification clause missing")
    if text.count("proves this call wrong") != 1:
        found.append("falsification clause must appear exactly once")
    if "DEX volume" not in text:
        found.append("AI-agents leg 'DEX volume' missing")
    if text.count("half of") != 2:
        found.append("the 'half of' threshold must appear twice (claim + falsification)")
    if not (LIVE_QUOTE < INVALIDATION < CALL_PRICE):
        found.append(
            "levels out of order: live $%d must sit below invalidation "
            "$%d, which must sit below call $%d"
            % (LIVE_QUOTE, INVALIDATION, CALL_PRICE)
        )
    return found


def main():
    bad = problems(CALL)
    if bad:
        for item in bad:
            print("invalid entry: %s" % item, file=sys.stderr)
        return 1
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(CALL + "\n")
    print(CALL)
    print("wrote %s (%d characters)" % (path, len(CALL)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
