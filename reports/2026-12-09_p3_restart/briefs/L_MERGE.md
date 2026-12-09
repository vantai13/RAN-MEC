# Brief L_MERGE · Merge the L5 ReSync-slot arm into the fixed ladder, then prepare the decision run

From Claude to Codex, 09/12/2026. Working directory: `/home/vantai/brainstorm_idea/r2/reports/2026-12-09_p3_restart/ladder/` (L_FIX3 output; continue in place). Same environment and GCP rules as `../briefs/L_FIX.md` and `../briefs/L_FIX3.md`: compute on the VM `dt4n-gcp` (n2-highcpu-32, you are the only job now, up to 30 workers), no sudo, poweroff or resize, locally only syntax checks and single tests under about 30 s CPU. Default service tier.

## Inputs (read first)
- `MERGE_NOTES.md` (this folder, from L_FIX3) and `../ladder_l5/MERGE.md`, `../ladder_l5/merge_l5.patch`, `../ladder_l5/ARM_L5.md`, `../ladder_l5/REPORT_L5.md`, `../ladder_l5/code/p3m/resync_slot.py`, `../ladder_l5/tests/test_resync_slot.py`.
- `REPORT_FIX3.md` and `../V_ladder/FINDINGS.md` (the fixes must stay intact).

## Hard rules
As in `L_FIX3.md`. Claude has already snapshotted this folder to `../ladder_fix3_done/`. Never edit `../ladder_l5/`, `../ladder_fix3_done/` or other jobs' folders. Do not run test seeds 88000–88019. Report in Vietnamese with the usual rules (no dash punctuation, no ";", no mid-sentence ":", no "chứ không phải"), numbers with denominators, file:line for every change.

## Tasks
1. **Merge L5 into the L_FIX3 code** by hand, hunk by hunk (the patch is against v1, so do not apply it blindly). L5 must use everything L_FIX3 fixed, identically to the other arms:
   - both hint branches with Fig. 9 weights, the arm learning the branch only at the handover;
   - hint relative to the handover its own radio configuration produces (lead 100 ms main);
   - the shared link: the archive and the FIFO input stream go through the same per-slot queue as state copy, FIFO of frames and remote payload. Put L5's input forwarding in the documented order and say where and why;
   - 24 configurations: 8 radio pairs × μ/λ ∈ {1.5, 3, 10}, tuned with the shared rule;
   - the two breaks (early freeze at checkpoint, final break) through the scorer and every caller that computes departures, remote bytes or ingress.
   `L5-coord` stays a sensitivity arm outside the ranking.
2. **Two oracles, both reported.** (a) The certified copy-based oracle of L_FIX3, unchanged. (b) An extended oracle over (a) plus every L5 plan, with the assertion that it is at least every arm including L5. If the extended oracle cannot be certified with a bound, report it as "menu" and say so.
3. **Bit-identity check:** every arm other than L5 gives the same outcomes as `../ladder_fix3_done/pilot_v3/` raw on the pilot seeds (the shared link now carries L5's stream only in L5's own plans, so other arms must not change). Any difference is a bug to find before going on.
4. **Tests on the VM:** all existing tests, the L5 tests adapted, oracle ≥ every arm including L5 on every episode, branch and window.
5. **Pilot v4 on the VM** (pilot seeds 88100–88101, all 7 cells): stage table W200 and W100 with the weighted number and both branches: stage 1 L0, L1, L2, stage 2 L3, stage 3 L4 (with L1-ew), stage 4 L5, REF variants, best published (L0 to L5), copy-based oracle and bound, extended oracle. Plus blocking, early freeze, inter-edge MB, wasted MB per arm.
6. **Decision run preparation.** Update `gcp/pipeline_ladder.sh` and `RUN_PLAN.md` so that the decision run can be launched as two panels, in this order: `main_carmap` (the 3 CarMap profiles over the full main factorial, 324 cells if that is the count, say the real count) and `sensitivity` (EMP, SimApp and the extra sensitivity cells). Each panel with its own run id, log, checksums, `LADDER_NO_POWEROFF=1` honoured, sharding by `LADDER_SHARD_COUNT/INDEX`, and a measured CPU-s per episode from pilot v4 (heaviest cell included) to project each panel on 32 vCPU. Claude launches the decision run.
7. **Recount** with your adapted copy of `../V_ladder/recount.py` on pilot v4.

## Outputs
Updated `code/`, `tests/`, `ARMS.md` (L5 section), `RUN_PLAN.md`, `gcp/pipeline_ladder.sh`, new `pilot_v4/`, and `REPORT_MERGE.md` in Vietnamese whose first line is exactly `**Người thực hiện** Codex (job L_MERGE, theo brief do Claude soạn). Tác giả chưa đọc.`

## Final message
In Vietnamese: what was merged and how L5 uses the shared link and hint branches, the bit-identity result, the pilot v4 stage table, both oracles, the recount, and the projected CPU-s and wall time for each decision panel on 32 vCPU.
