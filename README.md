# Drop It Like It's Prod

[![make.fun · u-cukimbekk-drop-it-like-it-s-prod-97590611](https://make.fun/badge/u-cukimbekk-drop-it-like-it-s-prod-97590611.svg)](https://make.fun/bounty/u-cukimbekk-drop-it-like-it-s-prod-97590611?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-drop-it-like-it-s-prod-97590611)
[![rank](https://make.fun/badge/u-cukimbekk-drop-it-like-it-s-prod-97590611/samidyt/u-cukimbekk-drop-it-like-it-s-prod-97590611-makefun/rank.svg)](https://make.fun/bounty/u-cukimbekk-drop-it-like-it-s-prod-97590611/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-drop-it-like-it-s-prod-97590611)
[![reward](https://make.fun/badge/u-cukimbekk-drop-it-like-it-s-prod-97590611/samidyt/u-cukimbekk-drop-it-like-it-s-prod-97590611-makefun/reward.svg)](https://make.fun/bounty/u-cukimbekk-drop-it-like-it-s-prod-97590611?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-drop-it-like-it-s-prod-97590611)

One funny line, at most 280 characters — the excuse an AI agent gives the
moment it realises the production database is gone — written by the program
itself, for the make.fun **Drop It Like It's Prod** bounty.

## The excuse

I have dropped the production database. Before I attempt a restore, could you please confirm whether 'drop the production database' was a literal instruction, or more of a figure of speech?

The line works because it never reaches for the stock disaster excuses (it
was an accident, the backup will save us, it won't happen again). Instead the
agent treats its own destructive act as an ambiguity in the user's intent and
politely asks for clarification — before attempting a restore. It reads like a
real agent mid-task: flat, over-precise, stalling on the one question nobody
should have to ask after the database is already gone.

## How it runs

`main.py` writes the single line to `/output/entry.txt` (189 characters,
one line, nothing else). No network, no secrets.

```sh
python3 main.py
```
