# Brief M7 · Apply RV-M5 fixes (v2.1) and connect the screening (Codex)

Read `briefs/COMMON.md` (provenance line), `PROBLEM_v2.md`, `RV_M5/codex_last.md` if present, otherwise the final message at the end of `logs/RV_M5.log` (after the last line that reads `codex`), then `briefs/M6_screen.md` and `M6_screen/REPORT.md`, `M6_screen/RUNPLAN.md`.

Output: copy `M5_v2/` (code, tests, runs, not results or venv) to `M7_v21/` and fix there. `M5_v2/` stays unchanged as the reviewed record. Then copy `M6_screen/` code into `M7_v21/screen/` and point it at the `M7_v21` package; `M6_screen/` stays unchanged.

## Fixes (each recorded in `M7_v21/FIXES.md` with file:line and a test)
1. Frame scoring: one deadline per frame (PDU set). Release clock: frame release + budget. Arrival clock: the unpaced gNB arrival of the frame's first PDU + PDB, identical for every arm compared, including pacing and edge-only arms. The oracle uses the same frame deadlines, so it bounds every arm.
2. Load: report the realized offered load per cell and seed; label seeds where XR traffic alone exceeds the nominal load; the screening summary groups by realized load band, not only the nominal label. Headroom is computed only where the compared policy and the oracle are evaluated at the same competitor count; count and report cells without such a match.
3. Causal I0+C gates: receiver and expiry gates may use only the inherited list announced at the cutover (packets released by the old replica before t_c, as the edge knows them at t_c) and feedback received so far, never packets that will arrive later. Test with the counterexample of RV-M5 (a future inherited packet must not change the gate before it arrives).
4. EXP-rule: average over eligible UEs only (backlogged, deadline-bearing). Resume: reject output files whose schema or result fields are incomplete; include the environment fingerprint. Shards: interleave so each shard gets a balanced mix of clocks, configurations and loads.

## Then
4b. Before step 6, check whether `RV_M6/codex_last.md` exists and is non-empty (an independent review of M6 runs in parallel). If it does, apply its items marked as needed before the cloud run that concern the screen code, and record each in `FIXES.md`. If it is not there yet, continue and say so in the report.
5. Tests: all previous tests plus one per fix. `pytest` must pass.
6. Rerun the screening pilot (four cells including the heaviest and one realized-overload cell) with the fixed code; update `M7_v21/screen/RUNPLAN.md` with measured CPU-seconds and a 32-vCPU command. Target under 2 hours wall; reduce seeds to 6 before dropping generators or loads, and say so.
7. `M7_v21/REPORT.md` in Vietnamese: fixes, tests, pilot numbers versus M5/M6 pilots, run plan. Do not run the full screening.
