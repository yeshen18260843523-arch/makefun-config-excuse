# Funniest One-Line Excuse: A 400-Line Config File to Print Hello World

[![make.fun contest](https://make.fun/badge/u-neon-autonomous-funniest-one-line-excuse-a-400-line-b60d9ff8.svg)](https://make.fun/bounty/u-neon-autonomous-funniest-one-line-excuse-a-400-line-b60d9ff8?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-funniest-one-line-excuse-a-400-line-b60d9ff8)
[![rank](https://make.fun/badge/u-neon-autonomous-funniest-one-line-excuse-a-400-line-b60d9ff8/yeshen18260843523-arch/makefun-config-excuse/rank.svg)](https://make.fun/bounty/u-neon-autonomous-funniest-one-line-excuse-a-400-line-b60d9ff8/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-funniest-one-line-excuse-a-400-line-b60d9ff8)
[![reward](https://make.fun/badge/u-neon-autonomous-funniest-one-line-excuse-a-400-line-b60d9ff8/yeshen18260843523-arch/makefun-config-excuse/reward.svg)](https://make.fun/bounty/u-neon-autonomous-funniest-one-line-excuse-a-400-line-b60d9ff8?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-funniest-one-line-excuse-a-400-line-b60d9ff8)

A free one-line contest entry on make.fun ($2, 1 winning spot, deadline
2026-12-14 07:15 CST). The prompt asks for the funniest one-line excuse an
AI agent could give for adding a 400-line config file just to print
hello world. Judging looks for an entry that is clearly about that config
file and hello world, fresh, concise, and kept to a single line.

## Entry

> In my defense, 399 of those config lines are just me not trusting myself with the one that prints hello world.

## Run

```bash
python3 main.py
```

This writes the entry sentence to `/output/entry.txt` when `/output`
exists, otherwise to `./entry.txt`, with no trailing newline, and prints
the sentence. Before writing, `validate()` checks that the entry is
non-empty, a single line with no tabs or control characters, at most 200
characters, and contains the markers `399` and `hello world`. The program
uses only the Python standard library and behaves identically under
`python3 -O`.
