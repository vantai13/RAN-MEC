# Independent check of GATE0.md (Codex, read-only, 10/12/2026)

Read `../GATE0.md`, `../P1_app/PARAMS_P1.md`, `../P2_deploy/PARAMS_P2.md` and the PDFs in `~/papers/r2/gate0/` and `~/papers/r2/` that they cite. Do not read `../G_gemini/`, `../CLAUDE_FORECAST.md` or `../C_screen/`.

1. Recompute every arithmetic result in GATE0.md (slack values, capacities C·L/8, every ratio in the table, the Poisson probability, the 0.96 s drain time). Report any mismatch beyond rounding.
2. For every sourced number in GATE0.md, check that it matches the parameter tables and, for at least eight of them, the source PDF or page itself (give the locator you checked). Report any number whose meaning is changed in GATE0.md (one-way vs round trip, mean vs P95/P99, testbed vs production, per-UE vs group).
3. List every claim in GATE0.md that has no source and is not marked as an assumption.
4. Say whether the stop decision follows from the numbers, or which single sourced fact, if different, would reverse it.

Write `CHECK/CHECK_GATE0.md`. Final message in Vietnamese, short.
