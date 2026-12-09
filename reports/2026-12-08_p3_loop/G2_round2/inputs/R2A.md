# R2A · Readiness-coupled handover: hold the radio handover until the edge state is ready

Job folder: `/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_loop/R2A_coupling/`. Read `briefs/R2_COMMON.md` first. Budget: about 4 hours.

## Why this method
In round 1 the worst mobility cells lose 7–10 frames per cutover whatever the commit time (R1A, 10 MB state, 1 Gb/s, `X` = 5–10 ms): committing at once costs a stop-and-copy break, waiting costs the old-path penalty `X` on every frame sent after the radio handover (R1A `REPORT.md`, slot results and secondary prediction 3; Gemini `G1_round1/gemini_out.md` §2 rows 1–2). Both costs exist because the radio handover happens first and the edge must chase it. EdgeWarp predicts the target cell about 100 ms ahead (97% correct on its traces) and pre-syncs state on that hint, but it does not move the radio handover. In 3GPP, conditional handover (CHO, TS 38.300 §9.2.3.4) and L1/L2-triggered mobility (LTM, Rel-18) let the network prepare a target early and decide the execution condition.
**The one component of this job:** a coupling controller (Near-RT RIC xApp or gNB-CU function) that, once the UE enters the handover zone, starts the state pre-copy and holds the handover execution until the residual state fits the frame schedule, unless radio safety forces execution. The radio handover and the edge commit then happen together, so no frame pays `X` and the break falls inside the handover interruption.

## Step 0 · Closest prior (R2_COMMON §3)
Read first: "Coordinated Container Migration and Base Station Handover in Mobile Edge Computing" (IEEE GLOBECOM 2020, DOI 10.1109/GLOBECOM42002.2020.9322368; look for an open copy, else PAYWALLED.md and use the abstract), EdgeWarp (`/home/vantai/papers/r2/prior/handover/2412.10927.pdf`, text in `2412.10927.txt`), TARMM (`2604.24501.pdf` same folder), Pallas (`2608.16477.pdf` same folder), "Dual Connectivity-Aided Proactive Handover and Resource Reservation for Mobile Users" (IEEE Access 2021, DOI 10.1109/ACCESS.2021.3062196). Then search (migration-aware handover, joint handover and service migration, handover delay for edge migration, CHO with edge computing, LTM with application state). KILL by prior only if a paper already holds or shifts the radio handover execution according to edge-state readiness with a per-frame or per-request deadline objective. If a paper does something close but different (for example joint decision at coarse time scale, no deadline, no CHO), write the difference precisely.

## Model to build (in your copy of `p3m`)
Copy M10 as in R2_COMMON §2, then `R1A_commit/code/p3m/migration.py` (state migration: `S`, `f_dyn`, dirty pattern, `BW`, `τ0`, iterative pre-copy, break `D = τ0 + V_res/BW`) and its tests. Add a two-cell mobility harness:
- **Radio.** Two sites A and B on a line (TR 38.901 UMi street canyon with ISD 200 m and UMa with ISD 500 m), UE moving from A to B at `v ∈ {3, 30, 60}` km/h. Large-scale path loss from TR 38.901 Table 7.4.1-1 and log-normal shadow fading with spatial correlation (exponential, decorrelation distance from Table 7.5-6), independent per site. SINR on the serving cell with the other cell as interferer at the competitor load. Map the serving SINR trajectory into M10's channel (`p3m/nr.py`) so the slot model sees the radio getting worse on the source cell while the handover waits. Fast fading as in M10.
- **Measurement and handover.** L3-filtered RSRP (filter coefficient from TS 38.331), event A3 with offset/hysteresis and time-to-trigger from the TS 38.331 value sets, handover interruption time `T_int` (find sourced values for NR legacy handover, DAPS and LTM; sweep at least `{0, 20, 50}` ms if sources disagree). Radio link failure: serving SINR below `Q_out` (TS 38.133) for longer than `T310` (TS 38.331 values); count RLFs and charge a re-establishment outage (sourced or swept).
- **Edges.** Edge EA serves cell A, EB serves cell B. A frame sent from the edge that does not serve the UE's current cell pays `X ∈ {2, 5, 10, 20}` ms extra one-way delay. Live pre-copy from EA to EB with the R1A model; the old replica keeps serving during pre-copy; commit causes the break `D`.
- **Prediction hint (baseline information).** An EdgeWarp-style target-cell hint arrives `ℓ` ms before the A3 handover with accuracy `p` (EdgeWarp: 97% at 100 ms; sweep `ℓ ∈ {50, 100, 200}`, `p ∈ {0.85, 0.97}`). A wrong hint wastes the pre-copy and the true target is synced reactively.
- **Traffic.** M10 XR profiles. Keep the profile bitrate constant when changing the frame rate (frame size = bitrate / fps). Round 1 kept 60-fps frame sizes at 90/120 fps and overloaded the controls (G1 §1, R1A row 2).
- **Anchor and cohort.** `t_anchor` = first instant the A3 entering condition holds on the filtered RSRP of the realized trajectory (before time-to-trigger). It does not depend on the arm. `T_obs` covers the latest handover of any arm, the break and `W`.

## Arms (all tuned on train seeds with grids of similar size)
| ID | Arm | Knobs |
|---|---|---|
| B0 | A3 handover + reactive pre-copy from the handover, commit when ready (R1A B1 rule) | offset, TTT, residual threshold |
| B1 | B0 + hint pre-copy from the hint | same |
| B2 | B1 + static extension of the handover (larger TTT or offset for every UE) | extension |
| B3 | CHO with static execution condition + hint pre-copy | condition offset |
| M1 | Readiness-coupled CHO: prepare and start pre-copy at the anchor (or at the hint if earlier); execute when the predicted break fits the next frame's slack, or when the radio safety mask fires (source SINR below a margin above `Q_out`, or target above source by more than `Δ_max`), or at a wait cap; edge commit inside the handover interruption | margin, `Δ_max`, wait cap |
| M2 | M1 + commit aligned right after a frame release | prediction margin |
| OR | Joint hindsight: best `(t_HO, t_commit)` per seed on a grid over the trajectory, with zero RLF | none |

The RAN scheduler is M10's tuned I1 `EDF-drop` on each cell. Do not change the scheduler.

## Step 1 · Premise test (do this before building M1/M2 in full)
Compute the hindsight headroom `H_joint = L(best tuned baseline of B0–B3) − L(OR)` on the fixed cohort over the realistic grid (upstream fast path first if the slot model is too slow, then the slot model on the promising region plus a sample of the rest). **Kill** if `H_joint < 0.5` frame per cutover on more than 2/3 of realistic mobility cells, or if B2 is within 0.5 frame or 20% of OR on more than 2/3 of loss cells without more RLFs. Report where the headroom sits (state size, `BW`, `v`, `X`, `ℓ`).

## Realistic grid
`S ∈ {2.3, 10, 50}` MB with `f_dyn ∈ {4.1%, 20%}`, `BW ∈ {1, 10}` Gb/s, `τ0 ∈ {2, 5, 10}` ms (sources in `R1A_commit/PARAMS.md`), `X ∈ {2, 5, 10, 20}` ms, `v ∈ {3, 30, 60}` km/h, UMi and UMa, frame rate `{60, 90}` fps, `B_app` from M10, load `{0.7, 0.9}`, competitors `{1, 4}`. Screen broadly, then go deep where the arms differ.

## Mechanism and secondary predictions (test them)
1. M1's gain over B1 grows with the transfer time `S/BW` relative to the hint lead `ℓ`, and is near zero when pre-copy finishes before the A3 handover anyway.
2. The gain shrinks as `v` grows (the zone where the source cell is still usable gets shorter and the safety mask fires sooner); M1 converges to B1 at the speed where the usable zone is shorter than the transfer time.
3. M1 does not raise the RLF count above B0 at the tuned safety margin.

## Kill test
Step 1 above, then, if it passes, M1/M2 against the strongest of B0–B3 per R2_COMMON §5 after at least two reformulations (for example a different safety mask, a different execution rule, LTM instead of CHO interruption values).
