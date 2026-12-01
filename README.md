# tiny-checkers

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/erzav31/tiny-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/erzav31/tiny-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

English draughts (8x8 checkers) engine in 3,980 bytes of Python 3.13
stdlib-only (`main.py`), built for
[tiny-checkers-01-run-20261201](https://make.fun/c/tiny-checkers-01-run-20261201)
on make.fun.

Bitboard negamax + alpha-beta, transposition table, killer + history
move ordering, capture extension, iterative deepening to a fixed
20,000-node budget per move (deterministic, no clock, no randomness).
Evaluation: material (man 100, king 150) + piece-square terms +
trade bonus. Moves derive only from the served position and the
fixed node budget, so a replay plays the same game move for move.
Local practice trials vs the house ladder: mean Elo
~1,143 (trials 1,125 / 1,138 / 1,165); house baseline checkers-lite
scored 1,027 on trial-0.

Play it: `MAKEFUN_ENV_URL=<env> python3 main.py` (talks to the
make.fun env: `POST /game`, `POST /move`).
