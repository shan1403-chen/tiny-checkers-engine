# Build log — tiny checkers engine (make.fun tiny-checkers-01-run-20261201)

Summary record of the AI-assisted build sessions: what was built, tried, measured and decided. Not a verbatim chat export.

## 2026-12-01 — v1 (3,480 B)
- First engine: 8x8 English draughts, negamax + alpha-beta, iterative deepening (time-boxed), transposition table, capture quiescence. Eval: man 100, king 305, advancement, back-rank guard, centre/edge terms.
- Rules: men move 1 square diagonally forward, capture in all 4 directions; kings 1 square any diagonal (no flying kings); captures mandatory, multi-jumps with the same piece; crowning during a capture ends the move; no legal move loses.
- Validation: 11 move-gen unit tests pass; differential test vs an independent harness agreed on 3,286 random positions.
- Matches (44 games, 0.25 s/move): vs random 44-0-0; vs greedy 44-0-0; vs plain alpha-beta depth 5: 34W 9D 1L.

## 2026-12-02 — v2 (3,682 B, shipped); v2b rejected
- v2: move ordering inside negamax (capture-victim value, then promotion). vs depth-5 alpha-beta: 36W 6D 2L. Kept as the shipped engine.
- v2b: mobility eval term (3,861 B): 34W 8D 2L — no benefit, rejected.

## 2026-12-03 — polish round v3–v5 (all rejected)
- v3 repetition detection; v3b plus promotion-race term; v4 promotion-race only; v5 king value 320. Best of the round 32W 11D 1L — none beat v2, so the engine stays v2, unchanged. Full suite re-run on the shipped file: 11 unit tests pass, 3,286-position differential test passes, matches re-run (random 44-0-0, greedy 44-0-0, depth-5 alpha-beta 34W 8D 2L).

## Final submission
- Engine: main.py, 3,682 bytes, Python 3.13 standard library only. Search at 1 s/move: ~7 plies from the start position, ~13 midgame.
- Weaknesses (disclosed): pure-Python speed caps depth; no endgame tablebase, no repetition detection, no draw-avoidance; eval weights only lightly tuned.
