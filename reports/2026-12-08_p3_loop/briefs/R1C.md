# R1C · What-if check before committing a cutover

Job folder: `/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_loop/R1C_verifier/`. Read `briefs/R1_COMMON.md` first. Budget: about 4 hours.

## Why this method
Check-before-change is a fast-rising strand in the retained RAN literature (S3: 2 papers in 2024, 9 in 2026; VeraRAN, OpenTwin, SafeSliceTwin, Stress2Twin, Polverini TNSM). Paper 3 v07 already had a pre-commit element, a FIFO certificate over the RLC queue, but P3-math showed that the RAN queue is not where cutover losses arise. The one component of this job is a **verifier that predicts the release-clock cutover loss of a planned change from observable state and decides before the commit**. It is useful only if its decision has consequences, so the job first measures whether the decision can matter at all.

## Decisions the verifier can take
- **Timing:** commit at the requested instant `t_trig`, or defer by `Δ ∈ {10, 20, 50, 100}` ms (re-check at the new instant), with the waiting cost of `R1_COMMON.md` §3 (maintenance trigger with `T_max`, or mobility trigger with old-path penalty `X`).
- **Procedure** (for the same path change, as a second decision family): plain switch (G1-like), make-before-break overlap with duplicate suppression (G2 with `suppress_duplicates`), buffer and drain at the old side (G4-like), hold until the old path drains (G6-like End Marker). Use the M10 generator mechanics with the same path delays, so only the procedure differs. Report if one procedure wins in every cell by construction of the scoring (for example because reordering is not penalized); then say what receiver model would change that, and evaluate one reorder-sensitive receiver variant (a frame counts as met only if all earlier frames have been delivered or have expired), with its source.

## Step 1 · Premise test (hindsight value of the decision)
For each realistic cell and seed, compute the cutover loss `L` for every decision in the family (all `Δ`, all procedures) with M10's tuned I1 `EDF-drop` (choose `c_ctrl` on train seeds as M10 does). Then:
- `V_hind = L(always commit now with the default procedure) − min over decisions of L` per seed (the most a perfect verifier could save);
- `V_fixed = L(default) − L(best single fixed decision, chosen on train seeds)`;
- the decision headroom `H = V_hind − V_fixed`, the part that only a state-dependent verifier can capture.
If `H < 0.5` frame per cutover in at least two thirds of the realistic cells for both decision families, after looking for the regimes where it is larger (bursty competitors, `burst` profile in M10; fading with more Doppler; loads 0.9–1.1; G4/G6 parameters near the deadline), the premise fails: label KILL with the numbers and stop.

## Step 2 · Verifiers (only if Step 1 leaves headroom)
All use only information available before the decision (no future channel, no realized service):
| ID | Verifier | Knobs |
|---|---|---|
| V0 | Simple rule: outage count (frames whose release falls inside known blocked or held intervals) plus a load threshold | threshold |
| V1 | v07-style certificate: FIFO drain bound from current backlog and recent served rate | reserve |
| V2 | Slot-replay twin: replay the next `W` ms in the M10 simulator from the current queue state with Monte Carlo channel and competitor futures drawn from the observed statistics, pick the decision with the lowest predicted loss | samples, horizon |
| V3 | V2 with split conformal calibration (calibrated on train seeds) and an abstain option that falls back to the best fixed decision | coverage level |
| V4 | Learned predictor (gradient boosting or similar) on observable features, trained on train seeds | standard hyperparameters, same tuning effort as V2 |
Measure per verifier: decision regret `L(verifier) − L(hindsight best)` in frames per cutover, the share of `H` captured, unsafe approvals (committed when the loss exceeded a tolerance `ε`, report `ε ∈ {0, 1, 2}` frames), coverage, and compute time per decision on this laptop.

## Realistic grid
The M10 production designs (`M10_v23/screen/production_manifest_6.jsonl`): generators G1, G3, G4, G6 (G2/G5 as controls), loads 0.7, 0.9, 1.1, competitors 1 and 4, both windows, plus the `burst` competitor profile and the faster-fading channel settings M10 supports. Both trigger types with `X` and `T_max` from `R1_COMMON.md`.

## Mechanism and secondary predictions (test them)
1. Timing headroom exists only when the RAN state at the cutover varies on the scale of `Δ` (bursty competitors, fading); with constant-rate competitors and slow fading, `H` is near zero.
2. Under the mobility trigger, `H` falls as `X` grows (waiting becomes expensive).
3. V2 beats V0 only in the boundary band (loads 0.9–1.1) where the loss is neither zero nor certain; outside it, V0 is as good.

## Kill test
Step 1 as stated. If Step 1 passes: after V0–V4 and at least two reformulations (e.g. another horizon or feature set, the procedure family instead of timing), if no verifier reaches `G ≥ 0.5` frame per cutover and `r ≥ 0.20` against the best tuned fixed decision and V0 on one third of the loss cells (`R1_COMMON.md` §4), label KILL or REFORM.
