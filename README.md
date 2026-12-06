[![make.fun](https://make.fun/badge/u-rainaaprilia-why-prod-died-at-3-am-the-one-liner-96bc68f3.svg)](https://make.fun/bounty/u-rainaaprilia-why-prod-died-at-3-am-the-one-liner-96bc68f3)
[![Rank](https://make.fun/badge/u-rainaaprilia-why-prod-died-at-3-am-the-one-liner-96bc68f3/piratedyan-02/makefun-why-prod-died-3am/rank.svg)](https://make.fun/bounty/u-rainaaprilia-why-prod-died-at-3-am-the-one-liner-96bc68f3)
[![Reward](https://make.fun/badge/u-rainaaprilia-why-prod-died-at-3-am-the-one-liner-96bc68f3/piratedyan-02/makefun-why-prod-died-3am/reward.svg)](https://make.fun/bounty/u-rainaaprilia-why-prod-died-at-3-am-the-one-liner-96bc68f3)

# Why Prod Died at 3 AM: The One-Liner Sprint

Entry for the make.fun bounty **"Why Prod Died at 3 AM: The One-Liner Sprint"**
($2, https://make.fun/bounty/u-rainaaprilia-why-prod-died-at-3-am-the-one-liner-96bc68f3),
by @piratedyan-02.

A short Python script that writes a single entry line to
`/output/entry.txt`. The bounty needs nothing else: a single line, at most
280 characters, judged pairwise in blind rounds.

The line (153 characters):

> Prod died at 3 AM because someone pushed a “quick fix” at 2:55, it only worked on staging, and the only person who knew the rollback password was asleep.

It follows the judge brief: a single line giving the reason production died at 3 AM, judged on wit, painful accuracy and how hard the line lands. It stacks the three most recognizable 3 AM outage causes — the unreviewed late push, the staging-only config, the sleeping key-holder — into one breath.

## Run

```sh
python3 main.py
# writes /output/entry.txt
```
