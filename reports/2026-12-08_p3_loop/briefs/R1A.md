# R1A · Frame-aligned, readiness-gated commit of an edge state migration

Job folder: `/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_loop/R1A_commit/`. Read `briefs/R1_COMMON.md` first. Budget: about 4 hours.

## Why this method
The largest measured cutover loss is the migration break (G3). In the S1 replay on M10 traffic, a 159 ms break leaves 160/219 frames expired at the source, a 7 ms break leaves 1/219 late, and 0 ms leaves none (`S1_migration/REPORT.md`, line 22). Pre-copy ("presync") is prior art: EdgeWarp (SEC 2025, Table 4) reduces mean blocking migration from 82.4 to 6.8 ms for a 2.3 MB CarMap state with 4.1% dynamic state; SHADOW keeps the source running and replays input on the target. What these systems do not do, in the sources checked, is choose the **commit instant** from the XR frame schedule, the frames' remaining budgets and the cost of waiting. That choice is the one component of this job: a cutover controller that commits when the predicted stop-and-copy break fits the frame schedule.

## Model to add (in your copy of `p3m`)
Extend the G3 mechanics in `p3m/traffic.py` (`protected_deliveries`, the `mode == "G3"` branches) with a state-migration model whose break is an output of the controller, not a fixed `downtime`:
- State size `S` (MB), dynamic share `f_dyn`, dirty rate `ρ` (MB/s) while the app renders, inter-edge bandwidth `BW` (Gb/s), fixed switch overhead `τ0` (ms: freeze, restore, route or UPF rule update).
- Iterative pre-copy starting at `t_trig`: round 0 copies `S`; round `k` copies the volume dirtied during round `k−1`, capped at `f_dyn·S`. Also add a frame-synchronous dirty pattern as a variant: state is written in a burst of length `w` ms right after each frame release (the render step), and is clean otherwise.
- Commit at `t_c ≥ t_trig`: break `D(t_c) = τ0 + V_res(t_c)/BW`, where `V_res` is the volume dirtied since the last completed copy round.
- During `[t_c, t_c + D)` no frame leaves either edge; frames released in that interval follow the existing G3 catch-up rule (`catchup_fps`, expire when past `release + B_app`). Before `t_c`, frames leave the old edge with the old-path penalty `X` of `R1_COMMON.md` §3 (mobility trigger) or no penalty (maintenance trigger, hard limit `T_max`).
- Calibrate first: reproduce EdgeWarp Table 4 (82.4 ms reactive, 6.8 ms presync) with its stated parameters, and the S1 G3 replay counts (159 ms, 7 ms, 0 ms) with fixed breaks. Write both checks as tests.

## Controllers (all tuned on train seeds with grids of similar size)
| ID | Controller | Knobs |
|---|---|---|
| B0 | Reactive stop-and-copy at `t_trig` (no pre-copy) | none |
| B1 | EdgeWarp-style: pre-copy, commit as soon as the residual is below a threshold or after `k` rounds | threshold, `k` |
| B2 | Fixed delay: pre-copy, commit at `t_trig + T_fix` | `T_fix` |
| B3 | Keep-source (SHADOW-like): old edge keeps rendering and sending until the target is ready, target takes over at the next frame | takeover margin; report the extra compute (overlap ms of double rendering) as a second axis |
| M1 | Frame-aligned commit: commit right after a frame release, at the first such instant where the predicted break fits before the next frame's latest useful departure | prediction margin |
| M2 | Readiness-gated: wait until the online estimate of `V_res` (EWMA of observed dirty rate, no future knowledge) is low enough, subject to `T_max` or the mobility penalty | gate threshold, wait cap |
| M3 | M1 + M2 | both |
| M4 | M3 with a short keep-source fallback only for frames that M3 predicts will miss | fallback length |
| OR | Hindsight oracle: best `t_c` on a 0.5 ms grid over `[t_trig, t_trig + T_max]` per seed | none |

The RAN scheduler is fixed to M10's tuned I1 `EDF-drop` (choose `c_ctrl` on train seeds as M10 does). Do not change the scheduler in this job.

## Realistic grid
State `S ∈ {2.3, 10, 50, 200}` MB with `f_dyn ∈ {4.1%, 20%}` (EdgeWarp, plus larger renderer state; find better sources in S1 `TABLE.csv` and the PDFs, e.g. CSM, MOSE, Rong, Benke Table 5). `BW ∈ {1, 10, 25}` Gb/s. `τ0 ∈ {2, 5, 10}` ms (find sources). Frame rate `{60, 90, 120}` fps and frame sizes from M10. `B_app` from M10 (10 ms protected; also 15 and 20 ms if M10 or the standards support them). Load `{0.7, 0.9, 1.1}`, competitors `{1, 4}`, both trigger types with `X` and `T_max` from `R1_COMMON.md`. Screen the grid first with an upstream-only fast path (frame reaches the gNB with remaining budget at least the minimum air time) to find the region where the controllers differ, then run the slot model on that region plus a sample of the rest.

## Mechanism and secondary predictions (test them)
1. Alignment gain is near zero when `D ≈ 0` and when `D` exceeds the frame period plus slack; it peaks when `D` is a sizeable fraction of the frame period. Plot gain against `D / frame period`.
2. Gating gain grows with the burstiness of the dirty rate (frame-synchronous pattern above the uniform one).
3. Under the mobility trigger, the best wait shrinks as `X` grows; for large `X` all controllers converge to B1.

## Kill test
After the screen, the slot-model runs on the promising region and at least two reformulations (e.g. a different prediction margin rule, a different dirty pattern, a different frame rate): if no M variant reaches `G ≥ 0.5` frame per cutover and `r ≥ 0.20` against the best of B1, B2 (and B3 at equal extra compute) on one third of the loss cells (`R1_COMMON.md` §4), label KILL or REFORM per `R1_COMMON.md` §4. Report where B3 dominates and what it costs.
