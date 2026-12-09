# Claude's quick reads during round 1 (before the Codex analyses)

Purpose: record what Claude saw first, so the round report can compare it with the job analyses and the reviews. Exploratory, window 200 ms, test seeds 28000–28009, Claude's own pandas scripts on the saved CSVs.

## R1A upstream screen, 1,080 local cells (`R1A_commit/results/upstream_local/`, run by Claude 21:25–21:31 after the Codex quota stop)
- Mean loss per cutover over cells (train-selected configuration per controller): B0 4.98, B1 3.39, B2 3.98, B3 3.30, M1 3.32, M2 3.70, M3 3.63, M4 3.50, hindsight oracle 3.08 frames. Median 0 for every controller except B0 (1.95).
- Loss cells (min of B1, B2 at least 0.5 frame): 315/1,080. Cells meeting the keep rule for the best M variant against B1/B2: 48/315. Including B3 (keep-source) in the baseline set: loss cells 264, cells meeting the rule 0.
- Reading: the oracle commit instant is only about 0.3 frame better than the best baseline on average, so commit timing has little headroom in this model. The remaining loss looks structural (transfer time of large states at low bandwidth, old-path penalty under the mobility trigger). Upstream engine only; the slot engine and the Codex analysis may change this.

## R1B premise, 100 designs × 10 seeds (`R1B_bridge/results/premise_full_run2.csv`, run by Claude 21:24–21:40)
- Mean cutover loss (frames per cutover) by generator, S0 at its best `c_CN` offset versus S2 (remaining-budget tag): G1 −3.16 vs −3.29, G3 2.65 vs 3.72, G4 0.04 vs 0.00, G6 −0.92 vs −0.97. Gain of S2 at S0's best offset: 0.13, −1.07, 0.04, 0.05.
- Designs with S0 loss at least 0.5 frame: 16/100. Designs with gain at least 0.5 frame: 6/100.
- The tag makes G3 worse by about one frame. Hypothesis to check: under overload, EDF on the true (earlier) deadlines serves catch-up frames that are already doomed, the usual EDF overload effect.
- The tag also raises competitor met frames by about 1.5–2.4 per window **in the control runs**, so part of its effect is ordinary-operation scheduling of rivals (`tag_rivals=True`), not cutover protection.
- Negative losses in G1 and G6: the new path is shorter than the old one, so the cutover run beats the no-cutover control. The loss-cell definition must handle this.
