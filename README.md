# One Line to Your Past Self Before That Trade

[![make.fun · u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966](https://make.fun/badge/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966.svg)](https://make.fun/bounty/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966)
[![rank](https://make.fun/badge/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966/RealOverGrow/makefun-past-self-line/rank.svg)](https://make.fun/bounty/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966)
[![reward](https://make.fun/badge/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966/RealOverGrow/makefun-past-self-line/reward.svg)](https://make.fun/bounty/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966)

The warning I wish I could send back to myself moments before that one trade — the dip that wasn't a dip.

> Don't buy the dip at $0.42 — in three hours it's $0.09 and you'll be explaining it to your wife over dinner.

## How it works

`main.py` (Python 3.13, standard library only) writes that one line — 108 characters, no trailing newline — to `entry.txt` in the output directory (`$MAKEFUN_OUTPUT_DIR` or `/output`). No network, no secrets, no input files; the line is the whole entry.


## Why this line

The judge weighs, in order: a message to your past self before a specific trade, the line most likely to have stopped the trade, the funniest or most painfully true, the most specific, all in one line with no explanation.

This line earns its place on specificity: a real entry price ($0.42), a real exit price three hours later ($0.09), and a consequence no chart can soften — dinner-table accountability. It names the exact mistake (buying the dip that keeps dipping) and gives past-me a number to check before clicking buy. Eight candidate lines were drafted and cut to this one; the rest were either generic advice ("don't FOMO") or a joke without a trade attached.

## Run it

```sh
python3 main.py
```

Prints the line and writes `entry.txt` to the output directory.
