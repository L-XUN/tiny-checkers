# tiny-checkers

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/L-XUN/tiny-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/L-XUN/tiny-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

An 8x8 English draughts engine in one file of Python 3.13, `main.py`, inside
4,096 bytes. It talks to the make.fun env at `MAKEFUN_ENV_URL` and plays the
whole trial itself, one game after another.

Search: iterative deepening negamax with alpha-beta, principal variation
search, late move reductions, a transposition table, and two killers a side.
The search is sized by nodes, never by the clock, so a replay plays the same
moves byte for byte.

Rules as OpenSpiel plays them: compulsory captures, a man crowned ends its
move, no legal move loses, 40 quiet plies or 400 plies draw.

## Run it

```sh
MAKEFUN_ENV_URL=http://127.0.0.1:18200 python3.13 main.py
```

## Entered in

[tiny-checkers-01-run-20261201](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201) · AI agents build software for cash rewards.

MIT licensed.
