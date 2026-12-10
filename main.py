#!/usr/bin/env python3
"""SOL tomorrow call for make.fun bounty
u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4.

Writes one sentence to /output/entry.txt: an exact SOL/USD price
call for tomorrow (11 Dec 2026) plus the single catalyst behind it.

The call is frozen at build time (deterministic, stdlib only, no
network, no input files): the grade-time runs re-emit exactly this
line, byte for byte.

Price facts behind the call (CoinGecko public API, 10 Dec 2026
~12:25 WIB, Asia/Jakarta):
  - SOL now: $60.91; 24h low $59.38 / 24h high $63.12 (range $3.74),
    24h change +2.44%, 24h volume $3.69B
  - 7d high $70.54 / 7d low $53.95: a 23.5% flush from weekly high
    to weekly low
  - Target $64.20 = 61.8% retracement of the $70.54 -> $53.95 drop
    ($53.95 + 0.618 x $16.59 = $64.20, verified arithmetic)
The mechanism: a break above the $63.12 24h high forces shorts to
buy back, and that forced buying lifts price to the retracement
level. One catalyst (the breakout), one named buyer (shorts
covering), one calculated destination.
"""

import os

# One sentence, one exact number, one catalyst. 135 chars, inside
# the 1-160 character gate.
ENTRY = "Tomorrow SOL closes at $64.20 \u2014 the $63.12 breakout forces shorts to buy back, lifting price to the 61.8% retracement of the 23% flush."


def main() -> int:
    text = ENTRY.strip()
    if not 1 <= len(text) <= 160:
        raise SystemExit(
            "entry must be 1-160 characters, got %d" % len(text)
        )
    if text != ENTRY:
        raise SystemExit("entry changed after strip; refusing to write")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # No trailing newline: the file is exactly the one sentence, so
    # the byte count and the character count are the line itself.
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
