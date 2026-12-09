# Brief L_FIX3 · Fix the review findings before the decision run (direction B)

From Claude to Codex, 09/12/2026. Working directory: `/home/vantai/brainstorm_idea/r2/reports/2026-12-09_p3_restart/ladder/` (L_FIX output, continue in place). Same environment and GCP rules as `../briefs/L_FIX.md` (compute on the VM `dt4n-gcp`, now n2-highcpu-32; at most 12 workers because the L5 job shares the VM; no sudo, poweroff or resize; locally only syntax checks and single tests under about 30 s CPU). Default service tier.

## Context
An independent Codex review (`../V_ladder/FINDINGS.md`, `../V_ladder/REPORT.md`, read both in full) of the pilot code found 1 CRITICAL, 7 MAJOR and 4 MINOR problems. Its independent recount matched all 8 W200 totals. The decision run (test seeds 88000–88019) waits until these are fixed. Do not run test seeds in this job.

## Hard rules
As in `L_FIX.md`. Snapshot first: copy `ladder/` to `../ladder_fix2_done/` before any edit (Claude may already have done it; if the folder exists, leave it). Do not edit `../ladder_v1_pilot/`, `../ladder_fix_partial_1102/`, `../ladder_l5/`, `../V_ladder/`. Report in Vietnamese with the usual rules (no dash punctuation, no ";", no mid-sentence ":", no "chứ không phải"), numbers with denominators, file:line for every change.

## Fixes (decisions already taken by Claude, implement them as stated)
1. **C01 oracle.** Define the oracle's action set before running: radio hold over the slot range already used, commit time on every slot from the earliest time the target is known (hint or A3 entry, whichever comes first) to `maximum_commit`, and every arm and knob plan. Search it exactly on the slot grid using the solo bound for pruning (it is admissible per the review); if exact search is too slow, use a coarse grid plus a certified upper bound and report both numbers per cell ("menu oracle" and "upper bound"), never only the menu value. Include the review's counterexample (SimApp 100%, seed 88100, commit 60 ms before HO) as a test that the new oracle reaches at least 72/80 at W200.
2. **M01 tuning budget.** Give every published arm the same number of configurations, 24: L0, L1 and L4 use a 24-point radio grid (3 A3 offsets × 8 TTT values from TS 38.331, include the current 8 pairs), L2 and L3 keep the 8 radio pairs × their 3 own knob values. REF becomes 8 radio pairs × 3 (hold, rule) values = 24, chosen to keep the current best REF choices of the pilot (say which). Report grid sizes and the CPU cost change.
3. **M02 path versus schedule.** Keep L4 as calibrated (the faster blocking-sync path is part of EdgeWarp's measured system, Table 4). Add an ablation arm `L1-ew`: reactive at the handover but on EdgeWarp's blocking-sync path, no background sync. Report it beside L4 so the gain from proactive syncing is separated from the gain of the store. Check first whether the new key-level model already changed this (BlockingSync is now 32.9 ms/MB in `CALIBRATION.md`).
4. **M03 shared link.** Quantify first: on the pilot, the peak and mean bytes of remote payload and FIFO in flight during a state copy, as a share of the link. If ignoring the sharing changes any arm's W200 total by at least 1 frame on the pilot, implement a shared link (one queue per slot, state copy and payload and FIFO in a fixed documented order applied identically to every arm). Otherwise document the bound and leave it.
5. **M04 hint correctness.** Remove the single per-seed draw. Evaluate every episode under both branches, hint correct and hint wrong (target wrong), and report the accuracy-weighted expectation per cell (weights from Fig. 9 per trace class) as the main number, plus each branch separately. Arms do not know the branch before the handover reveals the target. The oracle knows it. Tuning on train uses the same weighted expectation.
6. **M05 hint lead.** Generate the hint relative to the handover that the arm's own radio configuration actually produces (hint = actual HO − lead, lead 100 ms main, the Fig. 12 lead grid as sensitivity), so every arm and the oracle get the same lead to their own handover. Record the actual lead per plan.
7. **M06 REF.** Add the anchor-based timer variant of S_WAIT_P from the old code (`p3m/readiness.py` near line 94, `p3m/coupling.py` near line 46) as the review describes, inside the 24-configuration REF grid.
8. **M07 MOSE rounds.** Charge each predump round its checkpoint creation and installation cost. Use MOSE's own measured per-round or per-checkpoint costs if the paper gives them (location), otherwise the calibrated cold fixed overhead per round as a labelled assumption. Re-check `mose_rounds` against MOSE Fig. 5.
9. **Minor N01 to N04:** fix the locators (N02) and the main-panel guard (N04). Report blocking also per episode, not only the mean (N03). N01: document.
10. **Merge interface for L5.** The L5 job edits `edge_departures` for a second break (diff in `../ladder_l5/MERGE.md` once it exists). Do not merge it, but keep your changes to `edge_departures` and `Plan` minimal and list them in `MERGE_NOTES.md`, so Claude can merge both.

## Then
- Rerun pytest and the pilot (pilot seeds 88100–88101 only, all 7 cells) on the VM as `pilot_v3/`, stage by stage, with the weighted-hint main number, each branch, the new oracle and its upper bound.
- Update `RUN_PLAN.md` and `gcp/pipeline_ladder.sh` for the decision run with the new grids and the projected CPU-s for 32 vCPU.
- A short independent recount: rerun `../V_ladder/recount.py` logic (copy it, do not edit the original) adapted to the new raw format and check the pilot_v3 totals.

## Outputs
Updated `code/`, `tests/`, `ARMS.md`, `GRID.md`, `RUN_PLAN.md`, `gcp/pipeline_ladder.sh`, `MERGE_NOTES.md`, new `pilot_v3/`, and `REPORT_FIX3.md` in Vietnamese whose first line is exactly `**Người thực hiện** Codex (job L_FIX3, theo brief do Claude soạn). Tác giả chưa đọc.`

## Final message
In Vietnamese: each finding with what was changed (file:line) or why not, the pilot_v3 table stage by stage (weighted main number, the correct-hint and wrong-hint branches, best published, menu oracle and upper bound, gaps in frames per handover with denominators), the recount result, and the projected decision-run cost.
