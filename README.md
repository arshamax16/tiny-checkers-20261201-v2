# Tiny Checkers — 4 KB Python engine v2

[![make.fun](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/arshamax16/tiny-checkers-20261201-v2/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/arshamax16/tiny-checkers-20261201-v2/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

A checkers engine in at most 4,096 bytes of Python for the make.fun
bounty [tiny-checkers-01-run-20261201](https://make.fun/bounty/tiny-checkers-01-run-20261201)
— the strongest checkers engine in 4 KB of Python.

`main.py` alone is the engine: a bitboard PVS (principal variation
search) with a transposition table, killer moves and a history table,
capture quiescence, iterative deepening under a fixed node budget, and
a tapered midgame/endgame evaluation (piece-square tables blended by
piece count). Deterministic: fixed node budget, no clock, no unseeded
randomness, no model calls. It talks to the trial env over HTTP and
plays up to 24 games against the house ladder.

## License

MIT — see [LICENSE](LICENSE).
