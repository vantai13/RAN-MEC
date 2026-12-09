# R2B · Bounded dual execution with a deadline-aware epoch fence

Job folder: `/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_loop/R2B_dualexec/`. Read `briefs/R2_COMMON.md` first. Budget: about 4 hours.

## Why this method
The two positive signals of round 1 both keep frames flowing during the change: keep-source fallback (R1A M4: 0.5–0.9 frame per cutover with 8 ms overlap; R1A B3 reached `L = 0` with 14–26 ms of overlap) and early release of a long End Marker hold (R1B S4: 1.10 → 0.50/0.60 frame on two designs, assumed 20 ms hold, with a rival cost at W100). Keep-source removes the stop-and-copy break, but it costs double rendering and duplicate traffic, and round 1 tuned its overlap as a fixed cap. The open question is whether a controller that **takes over at the first frame the target can deliver on time**, and a fence that **releases new-epoch frames as soon as old-epoch frames are delivered or dead**, reach the same loss with much less overlap, or less loss at the same overlap.
**The one component of this job:** an edge–UPF epoch-fence cutover controller. The old replica keeps rendering while the target catches up; the target takes over at the first frame it can deliver by its deadline (observed readiness, no future knowledge, overlap capped by `O_max`); during the overlap the fence deduplicates frames by ID, forwards the copy that can still meet its deadline, drops superseded old-epoch frames after takeover, and releases new-epoch frames when the old-epoch frames ahead of them are delivered or past their deadline (a drain- and deadline-bounded release, generalizing R1B S4).

## Step 0 · Closest prior (R2_COMMON §3)
Start from the dual-execution and keep-source papers in `S1_migration/TABLE.csv` and `S1_migration/TREND.md` (SHADOW, CSM, Falcon, MOSE `2025_Calagna_MOSE`), EdgeWarp (`/home/vantai/papers/r2/prior/handover/2412.10927.pdf`), VeraRAN (`S3_checkchange`), and TS 23.548 §6.3 (simultaneous connectivity to source and target PSA during EAS relocation; `S2_ran_app/TREND.md` lists the clauses). Search: make-before-break application relocation, seamless EAS relocation, dual execution live migration takeover, End Marker reordering early release. KILL by prior only if a paper already chooses the takeover frame from per-frame deadlines and observed target readiness and fences the two epochs by deadline.

## Model to build (in your copy of `p3m`)
Copy M10 (R2_COMMON §2), then the round-1 pieces you need: `R1A_commit/code/p3m/migration.py` and the B3/M4 logic in `R1A_commit/code/runs/r1a.py`, and the G6 End Marker hold with S4 release from `R1B_bridge/code/p3m/{config,traffic,sim}.py` (read their tests). Then add:
- **Target readiness.** After the state reaches the target (pre-copy), the target replays the inputs buffered since the snapshot before its first output frame (SHADOW-style replay). Replay and warm-up time is random: find sourced ranges (SHADOW, Rong 2024 video analytics, SMEC NSDI 2026 compute traces in `S2_ran_app`, GPU cold-start numbers) and use a distribution with a tunable coefficient of variation `cv ∈ {0, 0.25, 0.5, 1}`; `cv = 0` is the deterministic case.
- **Dual output and fence.** During overlap both replicas produce the same frame IDs. Each copy travels its own path (old path with `X` under the mobility trigger, new path otherwise). The fence sits at the PSA UPF (or the target edge egress, state which) and applies the rule above. Count duplicate bytes on the air interface if both copies reach the gNB.
- **Cost axes.** Overlap in GPU-ms of double rendering, and duplicate bytes. Every comparison is on the frontier (protected loss, rival loss, overlap) with baselines tuned at the same mean overlap.
- **Triggers.** Maintenance (`T_max ∈ {50, 100, 200}` ms) and mobility (`X ∈ {0, 2, 5, 10, 20}` ms) as in round 1. Anchor `t_anchor = t_trig`.
- **Traffic.** M10 XR profiles, constant profile bitrate across frame rates (frame size = bitrate / fps). G6 hold length: find sourced values for End Marker or reordering hold at the gNB or UPF; sweep `{5, 10, 20}` ms and mark 20 ms as an assumption unless a source supports it.

## Arms (all tuned on train seeds with grids of similar size)
| ID | Arm | Knobs |
|---|---|---|
| B1 | EdgeWarp-style pre-copy + stop-and-copy commit (R1A B1) | threshold, rounds |
| B3 | Keep-source with a fixed overlap cap, takeover at the cap | cap (tuned at each overlap budget) |
| B3h | B3 + standard End Marker hold | cap, hold |
| B3t | B3 + early hold release by a static timer | cap, timer |
| M1 | Readiness takeover: first frame the target can deliver by its deadline, overlap ≤ `O_max` | margin, `O_max` |
| M2 | M1 + deadline- and drain-bounded epoch fence | margin, `O_max`, fence rule |
| OR | Hindsight takeover frame and release per seed at the same overlap budget | none |

The RAN scheduler is M10's tuned I1 `EDF-drop`.

## Step 1 · Premise test
For each realistic cell, compute the oracle frontier: protected loss of OR and of the best tuned B3 at overlap budgets `{2, 5, 10, 20, 40}` GPU-ms. **Kill** if OR beats the best tuned fixed-cap B3 (B3, B3h, B3t) by less than 0.5 frame per cutover at every budget on more than 2/3 of loss cells. If the premise holds only for `cv > 0`, say so; that is the mechanism.

## Realistic grid
`S ∈ {2.3, 10, 50}` MB, `f_dyn ∈ {4.1%, 20%}`, `BW ∈ {1, 10}` Gb/s, `τ0 ∈ {2, 5, 10}` ms, replay `cv` as above, frame rate `{60, 90}` fps, `B_app` from M10, load `{0.7, 0.9}`, competitors `{1, 4}`, both triggers. Include the R1A reviewer's cluster (2.3 MB, 1 Gb/s, `τ0` = 10 ms, `T_max` = 50 ms) as a named region.

## Mechanism and secondary predictions (test them)
1. With deterministic readiness (`cv = 0`) a tuned fixed cap is already optimal, so M1's gain over B3 at equal overlap is near zero; the gain grows with `cv`.
2. The fence's extra gain over M1 grows with the hold length and with `X`, and is near zero without a hold.
3. At W100 the fence does not reduce rival service by more than 1 pp (R1B S4 lost 5–6.7 pp there; the drain bound should remove it).

## Kill test
Step 1, then M1/M2 against the strongest tuned B-arm at the same mean overlap per R2_COMMON §5, after at least two reformulations (for example a different readiness estimator, fence at the target edge instead of the UPF, a different overlap budget rule).
