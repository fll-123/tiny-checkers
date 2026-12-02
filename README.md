# Tiny Checkers

[![make.fun](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/fll-123/tiny-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/fll-123/tiny-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

An original 8x8 English draughts engine in a single `main.py` (Python 3.13,
standard library only), under 4,096 bytes: negamax alpha-beta with a
capture-only quiescence, a best-move table, and a material + piece-square
evaluation. Each move is chosen in two phases: a shallow depth-3 pass ranks
every legal move, then a depth-8 search (depth 9 with 12 or fewer pieces)
deepens them in that order under a fixed 40,000-node budget per move, with a
per-game node budget as a safety net. It plays the house ladder through the
env at `MAKEFUN_ENV_URL`, deterministic: the same positions always get the
same moves.
