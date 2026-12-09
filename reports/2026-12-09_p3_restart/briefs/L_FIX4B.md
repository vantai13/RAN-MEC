# Brief L_FIX4B · One correction to L_FIX4: L5 phase costs on the same basis as the other arms

From Claude to Codex, 09/12/2026. Working directory `/home/vantai/brainstorm_idea/r2/reports/2026-12-09_p3_restart/ladder/` (continue in place). Claude snapshotted it to `../ladder_fix4_done/`. Same rules as `../briefs/L_FIX4.md` (VM `dt4n-gcp`, up to 30 workers, no sudo/poweroff/resize, never open `gcp/runs/aborted_decision_v4_main_carmap/`, no test seeds 88000–88019, default service tier).

## Decision (Claude)
L_FIX4 set L5 checkpoint and restore to about 180 and 170 ms from the ReSync Deepface bars (archive about 190 MB, `ARMS.md` line 35). The ladder states are 0.46 to 5.4 MB and every other arm pays the per-application calibrated Cold model (fixed overhead plus per-MB, `CALIBRATION.md`). A cost measured on a 190 MB workload is not comparable and handicaps the newest baseline. Brief L_FIX4 item 3 allowed a source value only implicitly. It must be on a comparable workload.

1. **Main L5 and L5-fixed-3x:** each checkpoint phase and each restore phase pays the same per-application calibrated Cold fixed overhead per round that L2, L3, REF and the oracle's generic rounds pay (split as they are), and the archive transfer pays the same per-MB path. This is the v4 basis.
2. **Sensitivity row `L5-deepface-phase`:** the current 180/170 ms values, reported beside L5, outside the ranking and outside both oracles.
3. Update `ARMS.md` (L5 parameters paragraph) to say which basis is main and why, and keep the Deepface locator for the sensitivity row.
4. Tests on the VM, pilot v5b (pilot seeds, 7 cells), the train-selected best published row, both oracles and bounds, diff v5 → v5b per arm, `tools/split_v5.py` on v5b, recount and rescore. Update the 30-worker projection only if per-cell CPU-s changes by more than 10%.

## Outputs
`pilot_v5b/`, updated `code/`, `tests/`, `ARMS.md`, `RUN_PLAN.md` if needed, `REPORT_FIX4B.md` (first line exactly `**Người thực hiện** Codex (job L_FIX4B, theo brief do Claude soạn). Tác giả chưa đọc.`, usual Vietnamese rules). Final message in Vietnamese with the v5b table (W200 and W100, CarMap main and sensitivity, weighted and both branches), the diff, the split, recount and rescore, and the final `gcp/code.sha256` hash for the decision run.
