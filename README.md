# tiny-checkers-01

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/atharia-agi/tiny-checkers-01/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/atharia-agi/tiny-checkers-01/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

Built for the [make.fun bounty "The strongest checkers engine in 4 KB of Python, 1 December 2026"](https://make.fun/bounty/tiny-checkers-01-run-20261201).

A checkers engine (English draughts, OpenSpiel rules) in one file of
standard-library Python, at most 4,096 bytes, for the make.fun
"strongest checkers engine in 4 KB of Python" bounty.

`main.py` is the whole engine. It talks to the env at `MAKEFUN_ENV_URL`
over HTTP (`POST /game`, `POST /move`), and exits when the env answers
`status: done`.

## How it plays

- **Movegen**: full legal-move generation on the 32 dark squares
  (index 0..31 = a1 c1 e1 g1 b2 ... h8). Compulsory capture with a free
  choice; a jump that can continue must, with the same piece; crowning a
  man ends the move; a man steps forward one, a king one in all four
  directions. Verified move-for-move against the env's `legal_moves`.
- **Search**: alpha-beta negamax, iterative deepening from depth 1, to a
  fixed node budget (`NODES=15000`) — never a clock, so the trial replays
  identically. A one-move position is played at once.
- **Quiescence**: a leaf that is in a forced capture is searched on
  through every capture, so no leaf stands with a capture to make.
- **Eval** (side to move): material (man 100, king 130), piece-square
  (advancement for men, centre for kings, back-rank guard) and a small
  mobility/tempo term.
- **Transposition table** keyed by (side, no-capture count, pieces),
  with depth and bound flag; **move ordering** takes the most pieces,
  then a crowning, first.

## Size rule

`main.py` <= 4,096 bytes (this file: 3,761). The whole tree (main.py,
this README, LICENSE) is <= 8,192 bytes and no file over 4,096. MIT.

## Determinism

No wall clock in the search and no unseeded randomness: the same
positions always get the same moves, so a contender's replay matches.

## License

MIT — see `LICENSE`.