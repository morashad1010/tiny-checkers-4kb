# checkers

A checkers engine in under 4 KB of Python for the make.fun 4 KB checkers bounty.

It speaks to the trial env over HTTP: `POST /game`, `POST /move`, `POST /resign` at
`$MAKEFUN_ENV_URL`, and searches to a fixed node budget so its moves are deterministic.
