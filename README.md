# tiny-checkers

An 8x8 English draughts engine in one file of Python 3.13, `main.py`, inside
4,096 bytes. It talks to the make.fun env at `MAKEFUN_ENV_URL`.

Search: iterative deepening negamax with alpha-beta, principal variation
search, late move reductions, a transposition table, and two killers a side.
Sized by nodes, never by the clock, so a replay plays the same moves.

Rules as OpenSpiel plays them: compulsory captures, a man crowned ends its
move, no legal move loses, 40 quiet plies or 400 plies draw.

MIT licensed.
