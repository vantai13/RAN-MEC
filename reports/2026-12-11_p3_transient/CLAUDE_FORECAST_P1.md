# Claude forecast for P1 (locked 11/12/2026 before P1 starts; AI forecast, not the author's)
Brief: briefs/P1_policies_gap.md. Primary cell unless stated: T-Mobile weak-signal, 30 FPS, D = 100 ms, ladder cap 8 Mbps. "Gap" = B→C gap, (miss_B − miss_P)/(miss_B − miss_C).

| ID | Forecast | Prob. |
|---|---|---|
| P1-F1 | The best existing policy (R1–R4, with or without dropping stale frames) closes ≥ 50% of the gap | 70% |
| P1-F2 | The best existing policy closes ≥ 80% of the gap | 35% |
| P1-F3 | The now-cast N closes ≥ 80% of the gap (most of what remains is feedback/estimation lag, not unpredictability) | 60% |
| P1-F4 | ≥ 50% of the best existing policy's late frames fall in dips shorter than its reaction time and longer than the deadline slack | 50% |
| P1-F5 | GCC (R2, ladder-mapped) has a higher late share than rate-based R1 with W = 500 ms | 45% |
| P1-F6 | On the two stationary-good controls no existing policy raises the late share by more than 0.2 pp over fixed rate A | 80% |
| P1-F7 | Part B, ρ_GPU = 0.9, FIFO server, send-all UE: the weak-signal UE raises the good UEs' late share by ≥ 1 pp | 55% |
| P1-F8 | Part B, ρ_GPU = 0.8: SMEC-style scheduling + dropping stale frames at the UE leaves an externality < 0.3 pp | 70% |
| P1-F9 | T-Mobile driving: the best existing policy is within 0.5 pp of the oracle | 65% |
