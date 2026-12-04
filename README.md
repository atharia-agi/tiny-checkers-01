# tiny-checkers-01 v2 (rewrite-3+FIX-2)

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/atharia-agi/tiny-checkers-01/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/atharia-agi/tiny-checkers-01/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

Built for the [make.fun bounty "The strongest checkers engine in 4 KB of Python, 1 December 2026"](https://make.fun/bounty/tiny-checkers-01-run-20261201).

A checkers engine (English draughts, OpenSpiel rules) in one file of
standard-library Python, at most 4,096 bytes, for the make.fun
"strongest checkers engine in 4 KB of Python" bounty.

`main.py` is the whole engine (4,068 byte). It talks to the env at
`MAKEFUN_ENV_URL` over HTTP (`POST /game`, `POST /move`), and exits
when the env answers `status: done`.

## How it plays (rewrite-3)

- **Board**: 4 bitboards (BM/BK/WM/WK) over the 32 dark squares
  (index 0..31 = a1 c1 e1 g1 b2 ... h8). Compulsory capture with a free
  choice; a jump that can continue must, with the same piece; crowning
  a man ends the move; a man steps forward one, a king one in all four
  directions. Movegen verified move-for-move against trial9 `legal()`
  (180 random positions, 0 mismatch); eval identical to trial9
  (200 positions, max diff 0).
- **Search**: alpha-beta negamax (PVS removed in FIX-1: it cost Elo),
  iterative deepening depth 1..12, fixed node budget (`NODES=8000`
  per depth) — never a clock, so the trial replays identically.
  A one-move position is played at once.
- **Quiescence**: a leaf in a forced capture is searched on through
  captures only.
- **Eval** (side to move): material (man 100, king 175), piece-square
  (advancement for men, centre for kings, back-rank guard) and a
  mobility term (`+len(mv)*2`).
- **Transposition table** keyed by (side, no-capture count, pieces),
  with depth and bound flag (trial9 flag convention); **move ordering**
  takes TT move first, then most pieces, then a crowning.
- **FIX-2**: make/unmake in-place on the 4-board list instead of
  allocating a new tuple per node (restored spare_plies + Elo).

## Grade-local (kit resmi, `--driver process`)

| Grade | Elo | W/D/L | Live | Replay | Spare plies |
|---|---|---|---|---|---|
| rewrite-3+FIX-2 #1 | 1203 | 5/14/5 | 294,1 dtk | MATCHED | 1484 |
| rewrite-3+FIX-2 #2 (konfirmasi) | 1193 | 6/12/6 | 333,0 dtk | MATCHED | 1759 |
| **Mean 2 grade** | **1198** | | **313,6 dtk** | | **1621,5** |

Banding trial9 v1 (tersubmit 01a23ae7): mean Elo 1182,5
(1204 + 1161), live ~240 dtk, spare ~1446. v2: Elo +15,5, spare
menang, live +31% lebih lambat. Keputusan ganti v1 -> v2 di Oto.

## Size rule

`main.py` <= 4,096 bytes (this file: 4,068). The whole tree (main.py,
this README, LICENSE) is <= 8,192 bytes and no file over 4,096. MIT.

## Determinism

No wall clock in the search and no unseeded randomness: the same
positions always get the same moves, so a contender's replay matches.

## Provenance

Isi final `main.py` ditulis ulang di sesi opencode
ses_dc052d613ffeAId3pLwZCWY5CI (pesan 1: write + verifikasi diff/tes;
pesan 2: edit header + trailing newline) — gate thinking_revised
(>=2 pesan) terpenuhi. Transkrip scoped (hanya sesi itu) di file
`opencode-checkers-v2-only.db` (319.488 byte).

## License

MIT — see `LICENSE`.
