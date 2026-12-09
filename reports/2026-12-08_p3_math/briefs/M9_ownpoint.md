# Brief M9 · Own-point estimator, configuration switching, then the cloud command (Codex)

Read `briefs/COMMON.md`, `PROBLEM_v2.md`, `M7_v21/REPORT_M8.md`, `M7_v21/FIXES.md`, `M7_v21/screen/`. Copy `M7_v21/` (code, tests, screen code, requirements; not venv, not raw pilot outputs) to `M9_v22/` and work only there. `M7_v21/` stays frozen: an independent review (RV-M8) reads it in parallel. Record each change in `M9_v22/FIXES.md` (section "M9") with file:line and a test.

## Why
M8's floor rule leaves most levels without a configuration (at floor S: I0 0/12, I2 2/12 cell-windows) and about half of the test pairs below the floor. It also excludes by construction a policy that gives competitors a little less during the cutover (EDF-drop@1 sets floor D in its control branch and misses it in the cutover branch). In G4 arrival, E pace-2x raises "Other" frames from 45 to 74/91, so part of E's gain may be a normal-operation effect of pacing on shed, not a cutover effect.

## Estimator
1. Gap at the configuration's own point. For each seed, branch b and configuration c (policy × weight, plus the E variants): g_b(c) = O_b(C_b(c)) − P_b(c), with P_b, C_b the protected and competitor window frames met and O_b(C) the oracle frontier (maximum protected met subject to competitor met ≥ C). Exact MILP where possible, otherwise bracketed by the witness and the upper bound as now. For selection on train seeds you may bracket O_b(C) from a grid of solved C values using that O_b is nonincreasing in C. Test values of the selected configurations are solved at their exact C.
2. Per level L (I0, I0+C, I1, I2, E, and all levels together), on train seeds: c_ctrl = argmin of mean g_ctrl (the best configuration in normal operation) and c_cut = argmin of mean g_cut (the best configuration of that level during the cutover). Ties: higher mean protected met in control, then name.
3. On test seeds, in frames per cutover and pp of protected window frames, with RBG bounds:
   - H_fixed(L) = mean[g_cut(c_ctrl) − g_ctrl(c_ctrl)], the cutover-specific headroom of the normally deployed configuration;
   - H_switch(L) = mean[g_cut(c_cut) − g_ctrl(c_ctrl)], what remains if the level switches to its best cutover configuration at t_c (a weight change or an edge action at t_c is itself a cutover-aware action);
   - the absolute gaps, protected and competitor met per branch, and the identities of c_ctrl and c_cut.
   Every test pair counts. Keep M8's floor table as a secondary output.
4. Add an E variant that paces in both branches ("pace-always"), so that a normal-operation benefit of pacing can be chosen as c_ctrl.
5. Keep the G4 tags; add tag counts for c_ctrl and c_cut of each level and for the oracle at their C.
6. Screening flag printed in the summary: a cell is flagged for a deep-dive if the smallest H_switch over levels is at least 10 pp of window protected frames at W=200 and at W=100, with the lower RBG bound above 0. State that this is a screening flag, not the PROBLEM_v2 stop rule.

## Then
7. Tests for 1–6; full `pytest` passes.
8. Pilot on the six M8 cells (10 train + 10 test seeds); compare with M8. Update `M9_v22/screen/RUNPLAN.md` for n2-highcpu-32 (32 vCPU, 32 GB) with 6+6 seeds. If the projection exceeds 120 minutes wall, use 5+5 seeds, then drop W=100 tag outputs before dropping any cell; say so.
9. `M9_v22/REPORT.md` in Vietnamese. Do not run the full screening.
