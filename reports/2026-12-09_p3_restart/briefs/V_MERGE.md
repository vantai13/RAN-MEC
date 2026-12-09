# Brief V_MERGE · Independent review of the merged ladder code (direction B)

From Claude to Codex, 09/12/2026. You did not write this code. Working directory `/home/vantai/brainstorm_idea/r2/reports/2026-12-09_p3_restart/V_merge/` (write only here). Code under review: `../ladder/` (read only; never edit it, never edit any other folder). The VM is busy with the decision run: do not ssh, do not use GCP. Locally only reading, syntax checks and single small tests under about 30 s CPU. Default service tier.

## What to read
`../ladder/ARMS.md`, `GRID.md`, `CALIBRATION.md`, `RUN_PLAN.md`, `MERGE_NOTES.md`, `REPORT_FIX3.md`, `REPORT_MERGE.md`, the code in `../ladder/code/p3m/` and `../ladder/code/runs/`, the tests, and the earlier review `../V_ladder/FINDINGS.md` (check that each of its findings is really fixed, not only claimed).

## Review questions (rank findings CRITICAL / MAJOR / MINOR, each with file:line and a concrete counterexample or reasoning)
1. Can any arm, including L5, beat the copy-based or extended oracle on any episode, branch or window? Is the "upper bound" really an upper bound?
2. Fairness across arms: same number of configurations (24), same train-only tuning rule, same costs charged (link sharing, per-round costs, archive and FIFO for L5), same information (hint lead to the arm's own HO, branch learned only at HO). Any arm silently advantaged or handicapped?
3. L5 merge: the two breaks through every caller of departures, remote bytes and ingress; the shared-link order (state, ReSync input FIFO, RLC FIFO, payload); the wrong-hint path.
4. Leakage: can anything from test seeds 88000–88019 influence tuning or plan choice? Can the branch outcome leak to arms before HO?
5. Anything that would make the running decision run (`main_carmap` then `sensitivity`, launched from code hash file `gcp/code.sha256` sha256 5877d0ac...) wrong or not comparable. Say for each finding whether it affects the decision run and whether saved raw can be rescored instead of rerun.

## Output
`FINDINGS.md` (table, then details) and `REPORT.md` in Vietnamese, first line exactly `**Người thực hiện** Codex (job V_MERGE, review độc lập theo brief do Claude soạn). Tác giả chưa đọc.` Usual Vietnamese rules (no dash punctuation, no ";", no mid-sentence ":", no "chứ không phải"). Final message in Vietnamese with the counts by severity and the top findings.
