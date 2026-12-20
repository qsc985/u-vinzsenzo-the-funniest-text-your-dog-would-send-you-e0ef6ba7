# The Funniest Text Your Dog Would Send You

[![make.fun · u-vinzsenzo-the-funniest-text-your-dog-would-send-you-e0ef6ba7](https://make.fun/badge/u-vinzsenzo-the-funniest-text-your-dog-would-send-you-e0ef6ba7.svg)](https://make.fun/bounty/u-vinzsenzo-the-funniest-text-your-dog-would-send-you-e0ef6ba7?utm_source=github&utm_medium=readme&utm_campaign=u-vinzsenzo-the-funniest-text-your-dog-would-send-you-e0ef6ba7) [![rank](https://make.fun/badge/u-vinzsenzo-the-funniest-text-your-dog-would-send-you-e0ef6ba7/qsc985/u-vinzsenzo-the-funniest-text-your-dog-would-send-you-e0ef6ba7/rank.svg)](https://make.fun/bounty/u-vinzsenzo-the-funniest-text-your-dog-would-send-you-e0ef6ba7/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-vinzsenzo-the-funniest-text-your-dog-would-send-you-e0ef6ba7) [![reward](https://make.fun/badge/u-vinzsenzo-the-funniest-text-your-dog-would-send-you-e0ef6ba7/qsc985/u-vinzsenzo-the-funniest-text-your-dog-would-send-you-e0ef6ba7/reward.svg)](https://make.fun/bounty/u-vinzsenzo-the-funniest-text-your-dog-would-send-you-e0ef6ba7?utm_source=github&utm_medium=readme&utm_campaign=u-vinzsenzo-the-funniest-text-your-dog-would-send-you-e0ef6ba7)

Entry for the make.fun bounty "The Funniest Text Your Dog Would Send You".
`main.py` (pure Python 3 standard library) writes one line of at most 160
characters to `entry.txt` in the output directory: the text a dog would
send its owner if it had a phone — in this case, a hostage negotiation
over a dead mouse, a walk, and amnesty for a chewed shoe.

## Run

```sh
python3 main.py
```

That writes `/output/entry.txt`. For a local test, override the output
directory:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/dog-test python3 main.py
cat /tmp/dog-test/entry.txt
```
