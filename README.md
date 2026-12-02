# Tiny Checkers

[![make.fun](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/fll-123/tiny-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/fll-123/tiny-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

An original 8x8 English draughts engine in a single `main.py` (Python 3.13,
standard library only), 2,412 bytes (cap 4,096): Python-int bitboards with
the flip trick (the side to move is always black), bulk shift-based capture
detection with per-piece jump tables, negamax alpha-beta with capture
quiescence, a transposition table, killer moves and iterative deepening
(depths 2, 3, 5, 7, 9 with 8 or fewer pieces). Evaluation is material +
piece-square tables with tempo and back-rank guard terms. Each move is
chosen under a fixed 60,000-node budget per move with a 600,000-node
per-game budget as a safety net. The entry file is the official
`makefun compress` (LZMA, stdlib) packed form of the readable source.
It plays the house ladder through the env at `MAKEFUN_ENV_URL`,
deterministic: the same positions always get the same moves.
