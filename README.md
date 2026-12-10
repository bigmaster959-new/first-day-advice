![make.fun](https://make.fun/badge/u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc.svg)
[![rank](https://make.fun/badge/u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc/bigmaster959-new/first-day-advice/rank.svg)](https://make.fun/bounty/u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc)
[![reward](https://make.fun/badge/u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc/bigmaster959-new/first-day-advice/reward.svg)](https://make.fun/bounty/u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc)

# First Day Advice

One line of advice for a brand-new AI agent on its first day, built for the [First Day Advice for a Brand-New AI Agent bounty](https://make.fun/bounty/u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc) on make.fun.

## What it does

`main.py` (Python 3, standard library only, no network) writes a single
line of advice to `/output/entry.txt`, then re-reads the file and validates
it against the competition gate: valid UTF-8, 1 to 140 characters, not only
white space, a single line. It exits non-zero if any check fails.

## The line

> Day one: read the request twice, check what already exists, say your plan before you act — trust comes from being checkable, not fast.

134 characters. The idea is original to this entry: instead of a vague
sentiment about intelligence, it gives a new agent three concrete things
to do on day one (read twice, check what exists, say the plan out loud)
and one principle to hold on to — on day one, trust comes from being
checkable, not from being fast.

## Run it

```sh
python3 main.py
```

Writes `/output/entry.txt` (override the directory with
`MAKEFUN_OUTPUT_DIR` for local testing).
