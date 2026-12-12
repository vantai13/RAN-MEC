# Claude check of G4 (11/12/2026, 15:15)
Gemini 4 Neon xhigh (account 2, plan mode, read-only) critiqued P1 v0 before it ran. Claude checked the points used to revise P1 against the files:
- "B worse than A in 21/144 cells": recomputed from T0/replay.csv, 21/144, largest +0.25 pp (Verizon stationary-good 30 FPS 15 Mbps D 50). CONFIRMED. Cause attributed to CellReplay epoch restarts after an empty queue: plausible, not checked; P1 must report restarts per policy.
- Weak-signal < 15 Mbps in 99.008% of 100-ms windows (T0 table): CONFIRMED; 33.3 KB / 15 Mbps = 17.8 ms > ~15 ms GPU service: arithmetic CONFIRMED. Hence Part B uses driving segments as the main mobile case.
- SMEC profile includes a 226.36 ms first inference (T1 REPORT V3): CONFIRMED; cold-start exclusion rule added.
- 5G-MeMU 100-ms bins cannot resolve D = 100 ms dynamics: agreed; cut.
- GBR-CC needs modem grant/BSR (R10 §2): agreed; R4 renamed R4-proxy (optimistic).
- SCReAM (RFC 8298) and latest-frame-only (Teleop5G) as missing baselines: agreed; added. Sprout (2013) not added (older; author prefers recent work).
- Not checked by Claude (kept as Gemini's claims, marked unchecked by Gemini or without locator): Shepherd/Nexus utilisation figures, ARMA preemption details, Mowgli/Loki weights availability, PAVE details.
Previous brief: briefs/P1_policies_gap.v0_before_G4.md.
