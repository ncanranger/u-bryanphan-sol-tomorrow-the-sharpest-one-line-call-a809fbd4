# SOL Tomorrow Call — closes $64.20 on the $63.12 breakout

[![make.fun · u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4](https://make.fun/badge/u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4.svg)](https://make.fun/bounty/u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4)
[![rank](https://make.fun/badge/u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4/ncanranger/u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4/rank.svg)](https://make.fun/bounty/u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4)
[![reward](https://make.fun/badge/u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4/ncanranger/u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4/reward.svg)](https://make.fun/bounty/u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4)

Entry for **SOL Tomorrow: The Sharpest One-Line Call**
(`u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4`, $2 prize, blind rounds).

## The call

> Tomorrow SOL closes at $64.20 — the $63.12 breakout forces shorts to buy back, lifting price to the 61.8% retracement of the 23% flush.

One sentence, one exact number, one catalyst — written by `main.py`
(deterministic, Python stdlib only, no network) to `/output/entry.txt`.

## Why $64.20

Price facts (CoinGecko public API, 10 Dec 2026 ~12:25 WIB):

- SOL now **$60.91**; 24h low **$59.38**, 24h high **$63.12** (range $3.74), 24h change **+2.44%**, 24h volume **$3.69B**
- 7d high **$70.54**, 7d low **$53.95** — a 23.5% flush from weekly high to weekly low
- Target **$64.20** = 61.8% retracement of the $70.54 → $53.95 drop ($53.95 + 0.618 × $16.59, verified arithmetic) — a calculated destination, not a round number

The mechanism: a break above the $63.12 24h high forces shorts to
buy back, and that forced buying lifts the price to the retracement
level. One catalyst (the breakout), one named buyer (shorts
covering), one calculated destination.

## Run

```sh
python3 main.py
# writes entry.txt (135 characters, one sentence) to $MAKEFUN_OUTPUT_DIR or /output
```

## License

MIT — see [LICENSE](LICENSE).
