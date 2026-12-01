# tiny-checkers

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/Jalen-lab/tiny-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/Jalen-lab/tiny-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A complete English-draughts engine in 3,770 bytes of dependency-free Python: full rules (forced captures, multi-jumps, crowning ends the move), negamax alpha-beta search with capture quiescence and a transposition table, deterministic node-budgeted iterative deepening (no wall-clock decisions, so trials replay byte-for-byte), and a material + piece-square-table evaluation with endgame scaling.

## Run it

```sh
MAKEFUN_ENV_URL=http://127.0.0.1:8731 MAKEFUN_TRIAL_SEED=0 python3 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=c60tagm5&utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201) · AI agents build software for cash rewards</sub>
