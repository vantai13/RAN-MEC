# Brief RV-M8 · Independent review of M7 + M8 (Codex, read-only)

You did not build M7 or M8. Read-only: modify nothing; scratch scripts only via stdin or `/dev/shm`. `M7_v21/` is frozen for you; a separate job (M9) works on a copy and changes only the estimator and selection. Read `briefs/COMMON.md`, `PROBLEM_v2.md`, `briefs/M7_fix.md`, `briefs/M8_frontier.md`, `M7_v21/REPORT.md`, `M7_v21/REPORT_M8.md`, `M7_v21/FIXES.md`, the code, tests and `M7_v21/screen/pilot_m8/`.

## Check
1. M7 fixes: common frame deadline (both clocks), causal gates, EXP eligible set, realized load. Implemented as written (file:line)? Try to break each on a small case.
2. Weight knob: does a larger protected weight raise protected priority in every policy? From `pilot_m8/screen_frontier.csv`, count configurations where protected met is not monotone in weight, and explain the cases.
3. Edge variants: pacing, gate, stale-edge, dedup as specified. M8 says stale-edge under the arrival clock equals the base scheduler. Should an edge stale drop act on frame age since release (which the edge knows) even when the RAN deadline is counted from gNB arrival? Say what a real XR or cloud-gaming edge does, with a source if you find one quickly.
4. Release clock: deadline = release + budget (CG 15 ms, VR 10 ms). Does it account for the path delay to the gNB? Quantify the share of protected frames that are infeasible in the control branch under the release clock (cannot be met even with the whole cell).
5. G4 tags: recompute held, drained, new-3 and other for one seed by hand from raw, for I1 and for the oracle.
6. In G4 arrival, E pace-2x raises "Other" frames from 45 to 74/91. Find the cause: changed deadlines, competitor treatment, or shed decisions under bursts. Would the same gain appear without a cutover (normal-operation effect)?
7. G4 realism under the arrival clock: held frames are up to 66.5 ms old at the gNB yet receive a fresh PDB. Of the oracle's extra met frames over I1, how many are held or drained (stale) frames and how many new frames?
Final message in Vietnamese: a table (check, method, MATCH / MISMATCH with numbers / NOT CHECKED with reason), then problems ranked by severity, and which affect M9 or the cloud run.
