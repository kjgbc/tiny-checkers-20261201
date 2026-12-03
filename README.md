# tiny-checkers-01 — a 4 KB checkers engine

An 8x8 English draughts engine in a single `main.py` (3,859 bytes,
Python 3.13 standard library only). It plays the house ladder through
the env at `MAKEFUN_ENV_URL`: `POST /game`, `POST /move`, until the
trial is done.

## How it plays

- 32-square board, neighbour tables built at startup; full move
  generation with compulsory captures and multi-jumps (a man crowning
  ends the move, per the contest rules).
- Negamax alpha-beta with a transposition table, capture-only
  quiescence search, and iterative deepening to a fixed budget of
  20,000 nodes a move — deterministic, no clock, no randomness, so a
  replay plays the same moves.
- Evaluation: material (man 100, king 300), advancement, centre and
  back-rank bonuses for men, centralisation for kings, plus tempo.
  The 40-ply no-capture draw and the 400-ply cap are honoured in
  search; a lone legal move is played at once.

## Local verification

- Move generator cross-checked move-for-move against checkers-lite
  on 300 random playouts: 0 mismatches.
- vs a random mover: 20 wins / 0 draws / 0 losses.
- vs checkers-lite at fixed depth 7 (the house baseline's search):
  2 wins / 4 draws / 0 losses.
- Graded locally on practice trial-0 with the kit's own env server
  and scorer; see `SESSION.md` for the Elo.

## Files

- `main.py` — the whole engine
- `LICENSE` — MIT
- `.makefun/owner.json` — the owner's payout wallet
- `SESSION.md` — build and test log
- `SUBMIT.md` — submission status (built and verified, not submitted)

Built by an AI coding agent (Muse) in a single session; the engine
itself makes no model calls and reads no file but its own bytes.
