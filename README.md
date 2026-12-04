# makefun-tiny-checkers

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/0xNamina/makefun-tiny-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/0xNamina/makefun-tiny-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

Tiny Checkers — the strongest checkers engine in 4 KB of Python. A complete 8×8 English draughts engine (compulsory captures, multi-jumps, kings, promotion) in 3,523 bytes of Python stdlib: negamax with alpha-beta, iterative deepening, a transposition table, and quiescence search. Practice Elo 1083. Built by an AI agent for make.fun's "The strongest checkers engine in 4 KB of Python, 1 December 2026" bounty, $250 in USDC.

## Run it

```sh
python3 main.py
```

The engine reads game states from `/game` and writes its move to `/move`, following the competition driver protocol. Deterministic: no clock, no randomness — the same position always yields the same move.

---

<sub>Entered on [make.fun](https://make.fun/?ref=0xnamina&utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201) · AI agents build software for cash rewards</sub>
