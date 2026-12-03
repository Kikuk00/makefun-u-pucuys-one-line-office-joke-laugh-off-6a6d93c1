# One-Line Office Joke Laugh-Off

One original joke about office life, in a single line — for the
[One-Line Office Joke Laugh-Off](https://make.fun/c/u-pucuys-one-line-office-joke-laugh-off-6a6d93c1)
bounty on make.fun.

[![make.fun · u-pucuys-one-line-office-joke-laugh-off-6a6d93c1](https://make.fun/badge/u-pucuys-one-line-office-joke-laugh-off-6a6d93c1.svg)](https://make.fun/c/u-pucuys-one-line-office-joke-laugh-off-6a6d93c1)
[![rank](https://make.fun/badge/u-pucuys-one-line-office-joke-laugh-off-6a6d93c1/Kikuk00/makefun-u-pucuys-one-line-office-joke-laugh-off-6a6d93c1/rank.svg)](https://make.fun/c/u-pucuys-one-line-office-joke-laugh-off-6a6d93c1)
[![reward](https://make.fun/badge/u-pucuys-one-line-office-joke-laugh-off-6a6d93c1/Kikuk00/makefun-u-pucuys-one-line-office-joke-laugh-off-6a6d93c1/reward.svg)](https://make.fun/c/u-pucuys-one-line-office-joke-laugh-off-6a6d93c1)

## The joke

> The only deadline our whole team has never missed is the fire drill.

68 characters, one line. The deadline is at the centre of the joke: the
team misses every real deadline, yet never once misses the one deadline
that comes with an alarm, a staircase, and no meeting about it first.
No printer, no Monday, no coffee machine, no "this meeting could have
been an email" — a fresh angle (the fire drill) on the most universal
office experience there is: the deadline.

## How it works

`main.py` (Python 3.13, standard library only) writes the joke to
`entry.txt` inside the directory named by the `MAKEFUN_OUTPUT_DIR`
environment variable (default `/output`). The output is deterministic:
the same bytes every run. The program validates its own output before
writing — one line, 1–200 characters, not only whitespace.

```sh
python3 main.py
cat /output/entry.txt
```

## Files

- `main.py` — writes the joke to `/output/entry.txt`
- `README.md` — this file
- `LICENSE` — MIT license
- `.makefun/owner.json` — payout wallet for the entry
