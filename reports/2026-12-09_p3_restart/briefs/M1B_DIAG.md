# Brief M1B_DIAG · What information would unlock the per-handover headroom (direction B, method 1 follow-up)

From Claude to Codex, 09/12/2026 16:45. Working directory `/home/vantai/brainstorm_idea/r2/reports/2026-12-09_p3_restart/methods/M1B_diag/` (write only here). Read `../../briefs/M_COMMON.md` first and follow it exactly (seeds, fairness, compute, outputs). Read `../M1_select/REPORT.md`, `../M1_select/FREEZE.md`, `../M1_select/LOG.md` and its CSVs in `../M1_select/artifacts/results/`. Do not edit `../M1_select/`.

## Why
M1 found causal headroom with the radio pair fixed per cell (`E_r − T` = +0.689 frame/HO on 60 explore HO of CarMap main, 95% CI [0.305; 1.074], 13/60 HO won), but every selector on hint-time observations chose the static configuration (224/224 HO). Before dropping per-handover selection, find out which information decides the winner in those 13 HO and whether anything observable before or at the hint predicts it.

## Data
`../M1_select/artifacts/explore_v2_raw/` (explore seeds 58000–58019, 7 cells, all candidates) and `../../ladder/pilot_v5b/replay/raw/` (train seeds). You may recompute radio and arrival traces for train and explore seeds with the ladder code (copy it), for example the serving and target RSRP and SINR history before the hint. Never touch test or confirmation seeds.

## Tasks
1. **Anatomy of the wins.** For every HO where `E_r` beats `T`, list the winning and the T configuration, both branch scores, and the hindsight quantities that differ from the tied HO: realized time from hint to HO, RLF, number and timing of frames in the window, old-path penalty exposure, post-HO SINR and outage, link queue, blocking of each plan. Say in one sentence per HO why the winner wins.
2. **Information-value ladder.** For nested information sets I0 cell only, I1 plus hint snapshot, I2 plus RSRP and SINR history up to the hint (slopes, variance over 100–500 ms, causal), I3 plus the realized hint-to-HO time, I4 plus post-HO radio, I5 full hindsight (= `E_r`), compute the best selection learnable on train (small decision trees or grouping, depth at most 2, chosen by leave-one-seed-out on train, pooled across cells and per cell) and read it on explore. Report how much of `E_r − T` each set recovers, with denominators and CIs by seed block.
3. **Predictability.** For the hindsight variables that matter in task 2, test how well causal features (I2) predict them on train and explore (rank correlation, error).
4. **Recommendation.** Which predictor target, if any, a method should build (for example a predictor of the hint-to-HO time or of post-HO outage), what part of the headroom it can reach, and whether this is better handled by the hedge at the handover (job M3, which switches after the branch is known).

Local CPU only, within the limits of `M_COMMON.md` (`dt4n-gcp2` with at most 4 workers if a step needs more). Outputs as in `M_COMMON.md` (`REPORT.md` first line `**Người thực hiện** Codex (job M1B_DIAG, khám phá theo brief do Claude soạn). Tác giả chưa đọc.`). Final message in Vietnamese with the anatomy table, the information-value ladder and the recommendation.
