# R2C · Codec-aware cutover: does frame dependency make the cutover expensive, and can the encoder at the target avoid it?

Job folder: `/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_loop/R2C_codec/`. Read `briefs/R2_COMMON.md` first. Budget: about 4 hours.

## Why this method
M10 and round 1 score every XR frame independently. Real XR streams are coded with inter-frame prediction: a frame is useful only if it arrives in time **and** its reference chain is intact. A replica change can break the chain twice. The target's encoder starts without the source's reference frames, so its first frame is usually an intra frame several times larger than a predicted frame, and any frame lost around the change makes the following predicted frames undecodable until an intra refresh arrives (WebRTC PLI/FIR feedback; Gemini `G1_round1/gemini_out.md` §2 row 6 and §3 method 2, local texts `G0_arch/inputs/library_text/L141.txt`, `L168.txt`, `L143.txt`, `L173.txt`). M10's G5 (first-intra penalty 1.19×) was parked because independent scoring left at most 1.28 pp of headroom (`KILL_LIST.md`). Decodability scoring has not been tried.
**The one component of this job:** a cutover encoder preconditioner at the target replica. Instead of one large intra frame at takeover, it spreads the refresh over `K` frames sized to the short-term RAN capacity (progressive intra refresh capped at `η · Ĉ_RAN · (B_app − δ)`), and marks reference data with PDU-set importance (TS 23.501 §5.37.5, PSIHI) so the gNB's deadline-aware discard drops non-reference bytes first.

## Step 0 · Closest prior (R2_COMMON §3)
Start from the local texts above and `L195` (ARMA), `L093` (PriorityFEC), `L024` (SMEC NSDI 2026). Search: intra refresh at server switch or migration for cloud gaming or XR, encoder state migration, reference frame loss recovery at handover, PDU-set importance for XR video. KILL by prior only if a paper already sizes the post-switch refresh to RAN capacity with PDU-set importance at an edge replica change.

## Model to build (in your copy of `p3m`)
Copy M10 (R2_COMMON §2). Use a fixed, sourced cutover mechanism so the codec effect is isolated: an EdgeWarp-like presync break (`D ≈ 7` ms, R1A calibration) for the maintenance trigger, and optionally a keep-source takeover with no break. Then add:
- **GoP and frame types.** Low-latency XR coding without B frames. Frame sizes per type from sourced traces or papers (I/P ratio, GoP length, intra-refresh overhead); the profile bitrate stays fixed (frame size = bitrate / fps by type). Record sources in PARAMS.md; if sources disagree, sweep I/P ratio in at least `{2, 4, 6}` and GoP in `{30, 60, ∞ with periodic intra refresh}`.
- **Decodability.** A frame is *usable* if all its PDUs meet the release-clock deadline and its reference is usable (or it is intra). After an unusable frame the receiver sends PLI after one RTT (sourced or swept); the encoder answers with an intra frame (or starts a refresh). Score both *met* (independent, as M10) and *usable* on the fixed cohort.
- **Encoder at takeover.** Default: the target encoder starts cold and sends an intra frame. Alternative baseline: migrate the encoder reference state with the app state (add the reference frame bytes to `S`).

## Arms (all tuned on train seeds with grids of similar size)
| ID | Arm | Knobs |
|---|---|---|
| B0 | Cold target encoder, intra frame at takeover, PLI recovery | none |
| B1 | Always-on intra refresh (no intra frames, constant overhead), matched mean bitrate | refresh period |
| B2 | Static progressive intra refresh at takeover over `K` frames, no RAN input | `K` |
| B3 | Encoder reference state migrated with the app state (no intra at takeover) | none (cost in state bytes and break) |
| M1 | RAN-capacity-capped progressive refresh at takeover | `η`, `δ`, `K_max` |
| M2 | M1 + PDU-set importance marking with importance-aware discard at the gNB (TS 23.501 §5.37.5, TS 38.300 PDU-set discard) | marking rule |
| OR | Hindsight per-frame refresh size knowing the slot capacity over the cohort | none |

The RAN scheduler is M10's tuned I1 `EDF-drop`; for M2 only, add importance-aware discard as the standard allows and give the baselines the same discard.

## Step 1 · Premise test
On the realistic grid, measure the codec multiplier `ΔL = L_usable − L_met` of B0 (frames per cutover, fixed cohort). **Kill** if `ΔL < 0.5` frame per cutover on more than 2/3 of realistic cells, or if the best of B1–B3 already removes it to within 0.5 frame of OR on more than 2/3 of loss cells. Report where `ΔL` is large (I/P ratio, load, GoP, PLI RTT).

## Realistic grid
Load `{0.7, 0.9, 1.0}`, competitors `{1, 4}`, frame rate `{60, 90}` fps, M10 profiles and `B_app`, I/P ratio and GoP as above, PLI RTT sourced or `{10, 30, 60}` ms, `W ∈ {100, 200}`. Anchor `t_anchor = t_trig`.

## Mechanism and secondary predictions (test them)
1. `ΔL` grows with the I/P ratio and with load, and is near zero with always-on intra refresh.
2. M1's gain over B2 grows with the variance of RAN capacity across the takeover window (a static `K` is right when capacity is steady).
3. M2's extra gain over M1 appears only at load ≥ 0.9.

## Kill test
Step 1, then M1/M2 against the strongest of B1–B3 at matched mean bitrate per R2_COMMON §5, after at least two reformulations (for example refresh sized by a different capacity estimate, marking only the intra slices, a different GoP).
