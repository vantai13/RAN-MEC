# Brief M2_FRUGAL · Same frames for less transfer cost (direction B, method 2)

From Claude to Codex, 09/12/2026 16:30. Working directory `/home/vantai/brainstorm_idea/r2/reports/2026-12-09_p3_restart/methods/M2_frugal/` (write only here). Read `../../briefs/M_COMMON.md` first and follow it exactly.

## Idea
The author accepts parity with the strongest baseline when the method has another measured advantage. The candidate advantage here is cost. Per plan the raw records give inter-edge MB (`inter_edge_mb`, which includes forwarded payload), wasted MB on a wrong hint (`wrong_mb`), blocking and service freeze (`blocking_ms`, `service_freeze_ms`, `early_freeze_ms`), and rival frames met. EdgeWarp's background sync, ReSync's archive plus input stream and speculative copies on a wrong hint all spend bytes on the shared inter-site link.

## Tasks
1. **Premise on saved data** (pilot v5b, train seeds with leave-one-seed-out, pilot seeds as an extra set). Per cell and window:
   - the frontier of Fig. 9 weighted expected frames against expected inter-edge MB over all ranked configurations, and the same against wrong MB and against blocking;
   - where `T` sits, and the cheapest configuration whose frames are at least `T` − ε for ε = 0 and 0.5 frame/HO, with its MB saving in MB and in percent;
   - symmetric tuning: for λ on a grid, tune every arm and `T` on train by frames − λ·MB (same for the method) and read the frontiers on held-out seeds.
   State whether there is real cost slack at parity. If the slack is below 10% of `T`'s inter-edge MB on CarMap main, say so, keep the analysis, and move the weight to task 2 (a mechanism that creates slack).
2. **A cost-cutting mechanism, at most 24 configurations.** Implement in your own copy of the code at least one of the following and test it on explore seeds:
   - *confidence-gated speculative sync*: start EdgeWarp-style background sync (or the ReSync archive) at the hint only when an observed confidence signal passes a threshold (A3 margin, time since A3 entry, target SINR), otherwise wait for the handover and use the reactive path. This cuts wrong MB and early bytes.
   - *one-round dirty-aware copy*: a single background round sized from the dirty rate, then the residual at the handover.
   The signals and thresholds must be observable at the decision time. All per-round and per-MB costs follow the shared calibrated basis in `ARMS.md` and `CALIBRATION.md`. Payload forwarding and the shared link order stay as in the ladder.
3. **Exploration runs on `dt4n-gcp2`.** Choose, from train information only, a stratified subset of at most 24 CarMap main cells and at most 16 sensitivity cells that covers every factor level. Run the ladder arms needed for `T` and the frontiers, plus your mechanism, on train seeds (for tuning) and explore seeds 58000–58009 (for evaluation), at most 14 workers. Skip the oracle except on at most 4 cells. Time a few cells first and keep the total under about 4 h of wall time.
4. **Report** frames and costs per arm and for the method: inter-edge MB, wrong MB, blocking ms, rival frames, on train cross-validation and explore seeds, with denominators. The claim shape is a frontier or a point "same frames as `T` within ε, with X% fewer MB", tuned symmetrically.

## Outputs and final message
As in `M_COMMON.md`.
