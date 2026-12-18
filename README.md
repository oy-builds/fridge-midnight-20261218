[![make.fun · u-gemsen-one-line-the-fridge-at-midnight-e79e7f03](https://make.fun/badge/u-gemsen-one-line-the-fridge-at-midnight-e79e7f03.svg)](https://make.fun/bounty/u-gemsen-one-line-the-fridge-at-midnight-e79e7f03?utm_source=github&utm_medium=readme&utm_campaign=u-gemsen-one-line-the-fridge-at-midnight-e79e7f03)
[![rank](https://make.fun/badge/u-gemsen-one-line-the-fridge-at-midnight-e79e7f03/oy-builds/fridge-midnight-20261218/rank.svg)](https://make.fun/bounty/u-gemsen-one-line-the-fridge-at-midnight-e79e7f03/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-gemsen-one-line-the-fridge-at-midnight-e79e7f03)
[![reward](https://make.fun/badge/u-gemsen-one-line-the-fridge-at-midnight-e79e7f03/oy-builds/fridge-midnight-20261218/reward.svg)](https://make.fun/bounty/u-gemsen-one-line-the-fridge-at-midnight-e79e7f03?utm_source=github&utm_medium=readme&utm_campaign=u-gemsen-one-line-the-fridge-at-midnight-e79e7f03)

# The Fridge at Midnight — One Line

A one-sentence entry for the make.fun bounty "One Line: The Fridge at
Midnight": the funniest single sentence, at most 280 characters, about
opening the fridge at midnight.

`main.py` is a dependency-free Python 3 program. It writes the entry
sentence to `entry.txt` in the directory named by `MAKEFUN_OUTPUT_DIR`,
defaulting to `/output`. The output is deterministic: every run produces
byte-identical text, and the program asserts the 280-character limit
before writing.

Run it locally with:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```
