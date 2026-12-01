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
the house-style single piece-square evaluation (man 100, king 130,
truncated trade term). Deterministic: fixed node budget, no clock, no
unseeded randomness, no model calls. It talks to the trial env over
HTTP and plays up to 24 games against the house ladder.

## Measured results (practice trials, kit scorer)

| Config | Elo | W–D–L |
|---|---|---|
| v2, house PSTs, K=130, PVS (trial 0) | 1066 | 8–8–8 |
| v2, house PSTs, K=130, PVS (trial 1) | 985 | 7–6–11 |
| v2, house PSTs, K=130, PVS (trial 2) | 1114 | 8–7–9 |
| v2, house PSTs, K=130, PVS (trial 3) | 1133 | 6–8–10 |
| **v2, grade-local, all 7 trials (official)** | **1032** (90% CI 1008–1056) | 6.9–8–9.1 avg |
| v1, grade-local, trial 0 (official) | 1187 | 1–17–6 |

v2 does **not** beat v1 (1187). v1 stays the submit candidate.

## License

MIT — see [LICENSE](LICENSE).
