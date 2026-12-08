# tiny-checkers-01 v2

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/atharia-agi/tiny-checkers-01/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/atharia-agi/tiny-checkers-01/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

One-file checkers engine (English draughts, OpenSpiel rules) in
pure standard-library Python, 4,068 bytes, for the make.fun
strongest-checkers-engine bounty.

`main.py` is the whole engine. It talks to the game server at
`MAKEFUN_ENV_URL` over HTTP (`POST /game`, `POST /move`) and quits
when the server answers `status: done`.

## Gameplay

- **Board**: four bitboards (BM/BK/WM/WK) over the 32 dark squares
  (0..31 = a1 c1 e1 g1 b2 ... h8). Captures are compulsory, free
  choice; a jump that can continue must, same piece; crowning a man
  ends the move; men step one square forward, kings one square in
  any of the four directions. Movegen checked move-for-move vs
  trial9 `legal()` (180 positions, 0 mismatch); eval identical to
  trial9 (200 positions, max diff 0).
- **Search**: alpha-beta negamax, iterative deepening depth 1..12,
  fixed node budget (`NODES=8000` per depth). No clock, so trials
  replay identically. PVS removed in FIX-1: it cost Elo.
- **Quiescence**: when a leaf stands in forced capture, search
  continues through captures alone.
- **Eval** (side to move): material (man 100, king 175),
  piece-square (advancing men, central kings, back-rank guard),
  mobility `+len(mv)*2`.
- **Transposition table** keyed by (side, no-capture count,
  pieces), depth + bound flag; **move ordering**: TT move first,
  then most pieces taken, then crowning.
- **FIX-2**: make/unmake in-place on the four-board list (restored
  spare plies + Elo).

## Measured strength

| Run | Elo | W/D/L |
|---|---|---|
| rewrite-3+FIX-2 run 1 | 1203 | 5/14/5 |
| rewrite-3+FIX-2 #2 | 1193 | 6/12/6 |
| **Mean of 2 runs** | **1198** | |

Live 294.1 / 333.0 s (mean 313.6); spare 1484 / 1759 (mean
1621.5); replay matched 2/2.

vs trial9 v1 (01a23ae7): mean Elo 1182.5, live ~240 s, spare
~1446. v2 gains 15.5 Elo and more spare plies, at 31% slower live.

## Origin

`main.py` came from the build session that wrote rewrite-3 and
FIX-2, header finished in provenance session
ses_dc052d613ffeAId3pLwZCWY5CI. This README was written fresh in
the session that prepared the resubmission.

## Licence

MIT, see the `LICENSE` file.
