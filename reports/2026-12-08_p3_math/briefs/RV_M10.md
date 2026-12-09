# Brief RV-M10 · Independent review of the control-branch fix (Codex, read-only)

You did not build M10. Read-only: modify nothing; scratch scripts only via stdin or `/dev/shm`. Read `briefs/COMMON.md`, `briefs/M10_ctrl.md`, `RV_M9/codex_last.md`, `M10_v23/REPORT.md`, `M10_v23/FIXES.md`, the code under `M10_v23/` and `M10_v23/screen/pilot_m10/`. The full 592-cell screening with this exact code is running on a cloud VM now; your review decides whether its output can be used, must be re-aggregated, or must be rerun.

## Check
1. Per-branch deadlines: for one seed of each generator G1–G6 under both clocks, list per scored frame the control and cutover deadlines and gNB ingress with your own script; confirm each branch uses its own unpaced trace (arrival) or release + budget (release).
2. Other leaks of cutover information into the control branch: oracle arrivals, frame sizes (G5 intra frame must appear only in the cutover branch), pacing or hold state, duplicates (G2), tags, the scored cohort. Diff the two branches' inputs for one seed per generator.
3. Leaks in the other direction: does the cutover branch use anything computed from the control run (other than the shared cohort IDs)?
4. The sanity table logic (`deadline_sanity`): does it flag every cell where the cutover branch beats the control, and is the "earlier ingress" explanation test correct?
5. H_fixed per level is available for every cell and window in the summary, so that the screening flag can be computed from H_fixed (RV-M9 item 1).
6. Anything else that would make the full-grid numbers wrong.
Final message in Vietnamese, first line "**Người thực hiện** Codex (job RV-M10, theo brief do Claude soạn). Tác giả chưa đọc.": a table (check, method, MATCH / MISMATCH with numbers / NOT CHECKED with reason), then problems ranked by severity, each marked "rerun needed" or "re-aggregation enough".
