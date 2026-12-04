# Build log — tiny checkers engine (make.fun bounty tiny-checkers-01-run-20261201)

This is a session log of the AI-assisted build of the engine, written from the
build notes and test logs kept during the sessions. It is a summary record of
what was built, tried, measured and decided — not a verbatim chat export.

## Sessions

### 2026-12-01 — v1 (3,480 bytes)
- Built the first engine: 8x8 English draughts, negamax + alpha-beta,
  iterative deepening (time-boxed), transposition table with best-move
  ordering, capture quiescence at leaves. Eval: man 100, king 305,
  advancement 7/row, back-rank guard +8, centre +5/+8, edge penalties.
- Rules implemented: men move 1 square diagonally forward, capture in all 4
  diagonal directions; kings move 1 square any diagonal (no flying kings);
  captures mandatory, multi-jumps continued with the same piece; crowning
  during a capture ends the move; no legal move loses.
- Validation: 11 unit tests on move generation (forced/backward/multi-jump
  capture, crown-stops-jump, non-flying king, blocked side) — all pass.
  Differential test: engine move-gen vs an independent harness move-gen
  agreed on 3,286 random-play positions.
- Matches, 44 games each at 0.25 s/move: vs random 44W 0D 0L; vs greedy
  44W 0D 0L; vs plain alpha-beta depth 5: 34W 9D 1L (87.5%).

### 2026-12-02 — v2 (3,682 bytes, kept) and v2b (rejected)
- v2: added move ordering inside negamax (capture-victim value, then
  promotion). vs plain alpha-beta depth 5: 36W 6D 2L (88.6%). No regression,
  kept as the shipped engine.
- v2b: added a mobility term to the eval (+2 per empty diagonal neighbour
  per piece, 3,861 bytes). vs plain alpha-beta depth 5: 34W 8D 2L (86.4%).
  No benefit, extra eval cost — rejected.

### 2026-12-03 evening — polish round v3–v5 (all rejected)
- v3 (3,759 B): repetition detection (position history, repeat = draw score).
- v3b (3,763 B): repetition detection + promotion-race term.
- v4 (3,686 B): promotion-race term only.
- v5 (3,682 B): king value 305 → 320. Measured vs plain alpha-beta depth 5:
  32W 11D 1L (85.2%), inside timing jitter of v2 — no benefit demonstrated.
- None of the four variants beat the current engine, so the shipped engine
  stays v2, unchanged. Full suite re-run on the shipped file: 11 unit tests
  pass, 3,286-position differential test passes, 44-game matches re-run
  (random 44-0-0, greedy 44-0-0, plain alpha-beta depth 5: 34W 8D 2L, 86.4%).

## Final submission
- Engine: `main.py`, 3,682 bytes, Python 3.13 standard library only.
- Search depth at 1 s/move: ~7 plies from the start position, ~13 midgame;
  ~20–45k nodes/s in pure Python.
- Repository: https://github.com/shan1403-chen/tiny-checkers-engine
  (main.py + MIT LICENSE; total 4,750 bytes, under the 8,192-byte repo cap).
- Known weaknesses (disclosed): pure-Python speed caps depth; no endgame
  tablebase, no repetition detection, no draw-avoidance; eval weights only
  lightly tuned.
