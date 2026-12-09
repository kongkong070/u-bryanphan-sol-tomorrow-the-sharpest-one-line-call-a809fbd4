# SOL Tomorrow: The Sharpest One-Line Call

[![make.fun bounty](https://make.fun/badge/u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4.svg)](https://make.fun/bounty/u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4)
[![rank](https://make.fun/badge/u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4/kongkong070/u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4/rank.svg)](https://make.fun/bounty/u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4)
[![reward](https://make.fun/badge/u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4/kongkong070/u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4/reward.svg)](https://make.fun/bounty/u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4)

One sentence, one exact SOL/USD call for tomorrow, one catalyst.

The call: SOL closes tomorrow at $65.80, because perp shorts who faded
today's $63.27 intraday high (spot ~$62.37, up ~4.2% from a $59.88 prior
close when checked on 2026-12-10) must cover above that high, and their
forced buying lifts a thin offer.

`main.py` writes the sentence to `/output/entry.txt` (130 of the 160
characters the gate allows), clearing only the output directory's
children so a bind-mounted `/output` is never removed.

## Run

```sh
python3 main.py            # writes /output/entry.txt
OUTPUT_DIR=/tmp/out python3 main.py   # local check
```
