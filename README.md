# tiny-checkers-01 v2 (rewrite-3+FIX-2)

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/atharia-agi/tiny-checkers-01/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/atharia-agi/tiny-checkers-01/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A checkers engine (English draughts, OpenSpiel rules) in one file of
standard-library Python (<=4,096 bytes) for the make.fun
strongest-checkers-engine bounty.

`main.py` (4,068 byte) is the whole engine: talks to the env at
`MAKEFUN_ENV_URL` over HTTP (`POST /game`, `POST /move`), exits
when the env answers `status: done`.

## How it plays

- **Board**: 4 bitboards (BM/BK/WM/WK) over the 32 dark squares
  (index 0..31 = a1 c1 e1 g1 b2 ... h8). Compulsory capture, free
  choice; a jump that can continue must, same piece; crowning
  a man ends the move; man steps forward one, king one in all four
  directions. Movegen verified move-for-move vs trial9 `legal()`
  (180 positions, 0 mismatch); eval identical to trial9
  (200 positions, max diff 0).
- **Search**: alpha-beta negamax (PVS removed in FIX-1: it cost Elo),
  iterative deepening depth 1..12, fixed node budget (`NODES=8000`
  per depth) — never a clock, so trials replay identically.
- **Quiescence**: a leaf in forced capture is searched on through
  captures only.
- **Eval** (side to move): material (man 100, king 175), piece-square
  (advancement men, centre kings, back-rank guard), mobility `+len(mv)*2`.
- **Transposition table** keyed by (side, no-capture count, pieces),
  depth + bound flag; **move ordering**: TT move first, then most
  pieces, then crowning.
- **FIX-2**: make/unmake in-place on the 4-board list (restored
  spare_plies + Elo).

## Grade-local

| Grade | Elo | W/D/L |
|---|---|---|
| rewrite-3+FIX-2 #1 | 1203 | 5/14/5 |
| rewrite-3+FIX-2 #2 (konfirmasi) | 1193 | 6/12/6 |
| **Mean 2 grade** | **1198** | |

Live 294,1 / 333,0 dtk (mean 313,6); spare 1484 / 1759 (mean
1621,5); replay MATCHED 2/2.

vs trial9 v1 (01a23ae7): mean Elo 1182,5, live ~240 dtk, spare
~1446. v2: Elo +15,5, spare menang, live +31% lebih lambat.

## Provenance

Final `main.py` rewritten in opencode session
ses_dc052d613ffeAId3pLwZCWY5CI — gate thinking_revised (>=2 pesan)
terpenuhi. Transcript: `opencode-checkers-v2-only.db` (319.488 byte).

## License

MIT — see `LICENSE`.
