# Brief RS-M10 · Independent rescore of the full M10 screening (Codex)

You did not write the M10 scoring code. Output folder: `RS_M10/` (create it). Do not modify anything else. Read `briefs/COMMON.md`, `PROBLEM_v2.md`, `briefs/M9_ownpoint.md`, `briefs/M10_ctrl.md`, `RV_M9/codex_last.md`, `RV_M10/codex_last.md`, `M10_v23/REPORT.md`. Production output (read-only, checksummed): `M10_v23/screen/production_m10/s6/` (raw JSON per cell, manifest, summaries).

## Tasks
1. Write `RS_M10/rescore.py` that reads only the raw JSON and the manifest (it must not import `own_summary.py`, `aggregate.py`, `ownpoint.py` or `screen.py`; reading the JSON schema from them is fine). For every cell, window (200, 100) and level (I0, I0+C, I1, I2, E, all) recompute: c_ctrl and c_cut selection on train as specified in the M9 brief (including the tie-breaks M9 implemented, and say where the brief and code differ), H_fixed and H_switch in frames per cutover and pp, with the RBG bounds.
2. Compare field by field with `own_summary.csv`; report the number of fields compared and every mismatch.
3. Screening flag from H_fixed (RV-M9 item 1): a cell is flagged if, at W=200 and at W=100, the smallest H_fixed over the levels I0, I0+C, I1, I2, E is at least 10 pp and its RBG lower bound is above 0. Report the count and list flagged cells; also the cells with H_fixed ≥ 5 pp at either window. Do the same with H_switch for comparison.
4. Sanity: for each generator × clock, the cells where the cutover branch meets more protected frames than the control under the selected I1 configuration, compared with `deadline_sanity` output.
5. Distribution tables: per generator × clock × configuration, the max and median of the smallest H_fixed over levels at each window, and which level attains it.
6. `RS_M10/REPORT.md` in Vietnamese, first line "**Người thực hiện** Codex (job RS-M10, theo brief do Claude soạn). Tác giả chưa đọc.": what was recomputed, match counts, flag counts with the cell list, distribution tables, mismatches and their cause.
