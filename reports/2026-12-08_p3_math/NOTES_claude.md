# Claude's notes, round P3-math (08/12/2026)

## Forecast written before any model output (14:59 giờ máy, trước khi giao M1–M3)
- V5: the math model in old-paper mode with RR-ns3 reproduces the qualitative findings (padding about 48%, receiver gate = expiry when the last inherited packet is late, fixed 332/340 at least as good).
- E1: removing the final-RBG artifact and the equal-split padding removes most of the lending gain at rate 3 and 4; at rate 5 (load 1.21) everything fails with every policy.
- E2/E3: with EDF or SMEC ordering (I1), the oracle headroom is below 5 points at load ≤ 0.9 for every generator. Above capacity the oracle "gains" by dropping, and EDF-drop closes most of it.
- I2 (announced release plan) adds at most a few points, mainly for G3 catch-up bursts at load 0.8–1.0.
- Overall expectation: no cutover-specific lever of 10 points in realistic regimes; the fallback framing (certificate as a what-if model) is then the likely paper. I would be glad to be wrong.

## 17:17 · Claude's reading of M6, RV-M6, M7 (before M8 outputs)
- M6 pilot: no cutover-specific lever in G1/G2/G5. G3 159 ms loses 4.3 frames/cutover but all at source expiry (Claude checked seed 49000 by hand: protected 11/12 → 3/12, 8 source-expiry). RAN cannot recover these; the lever there is the edge break itself (EdgeWarp pre-sync, prior work).
- RV-M6: pilot numbers MATCH; G3 −2.8 not caused by floor shift; lowest-loss policy selection biased (G1 PF chosen at 119/129 vs EXP 128/129); G4 long hold missing.
- M7: first positive signal, G4 hold 66.5 ms cap 4 drain 120 fps, +1.7 frames/cutover (+10.7 pp window) vs I1 shed, RBG interval includes 0.
- Claude's recount from raw (G4, 10 test seeds, W200, protected ctrl→cut, competitor ctrl→cut): shed@2 97→70 / 475→480; EDF-drop@2 135→123 / 459→431; PLAN-MPC 134→120 / 461→432; E pace-2x on shed 97→105 / 475→466. So M7's headroom is against the weakest I1, and edge pacing alone already removes the shed loss at a competitor cost of 9 frames. Fixed knobs made I0/I2/E "unavailable" at the floor.
- Forecast for M8 (before outputs): with weight sweeps and E on the best I1, the G4 cutover-specific headroom over the best realizable level drops below 1 frame/cutover (< 10 pp of window) at the arrival clock, and to about 0 at the release clock (held frames expire). If true, the remaining lever is an edge action (pacing or stale drop), not a RAN decision.

## 18:46 · Claude's check of the M9 cloud run (448 cells, 6+6 seeds, n2-highcpu-32, 40.5 min run, rc=0, raw checksum 6d157a1f… MATCH both sides, raw made read-only)
- M8/M9 forecast held on the pilot (G4 headroom fell from +12.5 pp to +2.5/+3.75 pp). Full run: screening flag by H_switch 0/448; by H_fixed (min over levels ≥10 pp at both windows, RBG lower bound > 0) 2/448, both G1 max-gap UMa VR with 4 competitors (0.7 and 1.0).
- Sanity check (I1 c_ctrl, W200, cells where the cutover branch meets more protected frames than the control): G1 arrival 34/48 (+947 frames), G6 arrival 26/48, G6 release 25/48, all others 0. G1 max-gap control meets 3–4/78 at every load. Cause: under the arrival clock the control branch uses the cutover trace's frame deadlines (M7.1 extended "identical for every arm" to the control; my M7 brief was ambiguous). The G1 signal is therefore an artifact. G6 release "cutover better" is physical (new path 3 ms vs old 6 ms under a release deadline).
- Valid now: all release-clock cells (G3/G4/G6, 152 cells): max min-level H_fixed 3.85 pp (G6 release), no lever. G5 arrival also unaffected (max 1.28 pp).
- 18:47 M10 launched: each branch uses its own trace's deadlines, release clock for every generator, sanity table, rerun whole grid on GCP.
