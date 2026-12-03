# 4 KB checkers

An English draughts engine in 2,745 bytes of Python — no dependencies beyond the
standard library — entered in make.fun's 4 KB checkers bounty.

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/morashad1010/tiny-checkers-4kb/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/morashad1010/tiny-checkers-4kb/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

## What it does

`main.py` speaks the trial environment's HTTP protocol (`POST /game`, `POST /move`,
`POST /resign` at `$MAKEFUN_ENV_URL`) and answers every position with a move from an
alpha-beta search over a fixed node budget.

- Legal move generation with forced captures, maximal-capture chains and promotion.
- Alpha-beta with a fixed 18,000-node budget per move, so the same position always
  yields the same move: the grader's replay matched byte for byte.
- Move ordering by capture length, killer moves and the previous depth's best move.
- Evaluation on material, advancement, back-row defence and a trade bonus.

## Run it

```sh
MAKEFUN_ENV_URL=http://127.0.0.1:8080 python3 main.py
```

The kit's grader measures Elo 993 on the practice window (5 wins, 17 draws, 2 losses
over 24 games) and confirms the run replays identically.

## Licence

MIT. See [LICENSE](LICENSE).
