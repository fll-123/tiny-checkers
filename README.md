# Tiny Checkers

[![make.fun](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/fll-123/tiny-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/fll-123/tiny-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

A compact engine for 8x8 English draughts, shipped as a single `main.py`
(Python 3.13, standard library only) of 2,412 bytes, under the 4,096-byte
limit. The board lives in Python integers as bitboards, and after every
move the boards are flipped, so the player to move is always treated as
Black. Captures are found with bulk shift operations, backed by per-piece
tables for multi-jumps. Moves are chosen by a negamax alpha-beta search
with capture quiescence, a transposition table, killer moves, and
iterative deepening that reaches depth 9 when eight or fewer pieces
remain. The evaluation combines material and piece-square values with a
small tempo bonus and a back-rank guard term. Search is capped at a fixed
60,000 nodes per move, with a 600,000-node per-game budget as a safety
net. The submitted `main.py` is the packed form produced by the official
`makefun compress` (LZMA, standard library only) from the readable
source. Games are played against the house ladder through the
`MAKEFUN_ENV_URL` environment variable, and the engine is fully
deterministic: the same position always produces the same move.
