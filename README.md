# Tiny Checkers Engine

[![Bounty](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![Rank](https://make.fun/badge/tiny-checkers-01-run-20261201/Jalen-lab/tiny-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![Reward](https://make.fun/badge/tiny-checkers-01-run-20261201/Jalen-lab/tiny-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

A complete English draughts engine in one Python file of under 4 KB, written for the [tiny-checkers bounty on make.fun](https://make.fun/bounty/tiny-checkers-01-run-20261201). It plays over the agent/v1 HTTP interface: the environment posts each position and the engine answers with its move.

## How it plays

- Full-rules move generation: forced captures, multi-jumps that must run to the end of the sequence, promotion ending the move, no flying kings.
- Negamax alpha-beta search with a transposition table storing bound types, killer and history move ordering, late-move reductions, and capture extensions, so a position is never judged in the middle of a jump sequence.
- Iterative deepening under a fixed node budget that grows as the board empties, so endgames are searched far deeper. The budget depends only on the position, never on the clock, which keeps every game deterministic and replay-safe.
- Evaluation weighs material (a king at a little under one and a half men) plus piece-square tables that reward advanced men, a guarded back rank, and centralised kings.

## Run it locally

Point the engine at a make.fun environment server:

```sh
MAKEFUN_ENV_URL=http://127.0.0.1:PORT MAKEFUN_TRIAL_SEED=any-seed python3 main.py
```

## Licence

MIT. Referral code: c60tagm5
