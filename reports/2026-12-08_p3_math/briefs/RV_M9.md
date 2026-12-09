# Brief RV-M9 · Independent review of the M9 own-point estimator (Codex, read-only)

You did not build M9. Read-only: modify nothing; scratch scripts only via stdin or `/dev/shm`. Read `briefs/COMMON.md`, `briefs/M9_ownpoint.md`, `RV_M8/codex_last.md`, `M9_v22/REPORT.md`, `M9_v22/FIXES.md`, the code under `M9_v22/screen/` (`screen.py`, `own_summary.py`, `aggregate.py`, `m8_diagnostics.py`, tests) and `M9_v22/screen/pilot_m9/`. The full screening with this code is about to run on a cloud VM; your review decides whether its raw output can be trusted and re-aggregated.

## Check
1. Own-point gap: recompute g_b(c) = O_b(C_b(c)) − P_b(c) for every configuration of the G4 arrival 1.1/4 cell at W=200 from raw, with your own script, and compare with `own_points.csv`.
2. Train selection with brackets: are c_ctrl and c_cut the argmins as specified, ties as specified? Can a bracketed selection pick a configuration whose true mean gap is worse than another's?
3. H_fixed, H_switch, pp denominators, RBG bounds and the flag: recompute for two cells. Is the flag's "smallest H_switch over levels" computed over the right sets?
4. Decision quantity: H_fixed is exact (one configuration throughout). Argue whether H_fixed of the best level is an upper bound on what a true switch at t_c (state carried over, c_ctrl a candidate) could leave, and whether the from-t0 H_switch can be above or below a true switch. Say which quantity the screening flag should use.
5. Raw completeness: does each raw JSON contain everything needed to recompute every summary (P and C per configuration, seed, branch and window; oracle values and modes at each own C; tags)? If an aggregation bug is found after the cloud run, can it be fixed without rerunning the simulation?
6. MILP time limit (48 nodes, 60,000 edges, 3 s wall): how many test oracle points in the pilot hit a limit and became bounds, and can wall-clock limits make results differ between machines? Propose the smallest change that makes the oracle status deterministic, if needed.
7. pace-always semantics and the E level: as described in the report?
Final message in Vietnamese, first line "**Người thực hiện** Codex (job RV-M9, theo brief do Claude soạn). Tác giả chưa đọc.": a table (check, method, MATCH / MISMATCH with numbers / NOT CHECKED with reason), then problems ranked by severity, and which must be fixed before the cloud run versus fixable after it by re-aggregation.
