# Kill list · Paper 3 method loop

Directions dropped with the number and the reason. A killed direction is documented here, not hidden. Updated after each round.

| Round | Direction | Test | Number | Reason | Source |
|---|---|---|---|---|---|
| before loop | Cutover-aware RAN scheduling and RBG lending (v07 core) | M10 screening, 592 cells, H_fixed and H_switch | 2/592 H_fixed flags, both artifacts of an infeasible control; 0/592 H_switch; max 0.67 frame per cutover (G4) | Losses sit upstream of the gNB or are ordinary-operation scheduler inefficiency | `../2026-12-08_p3_math/REPORT_part2.md` |
| before loop | Receiver notification as the gain mechanism | v07, 324 paired episodes | Median eligible loan 3 ms earlier than expiry, identical compliance decisions | Ties fixed expiry | v07 §VI, `S2_ran_app/TREND.md` line 69 |
| before loop | Release plan sent to the scheduler (I2) | E2 and M10 | +0 over I1 | No extra information value | `../2026-12-08_p3_math/REPORT.md` |
| before loop | Replica selection at the edge | Lever search on SMEC logs | +5.59 pp at 1 s | Below the 10 pp threshold | `../2026-12-08_ranmec_lever/REPORT.md` |
| before loop | Cutover-time choice alone on the old benchmark | SYS5, 72 heterogeneous cases | Oracle and baseline both 30/72, 0 SLA-changing pairs | No signal on the old benchmark (no upstream break or hold modeled) | `../2026-12-08_huong3_sys5/SYS5_REPORT.md` |
| 0 | Completion-aware lending (S2 #4) | Not run, bounded by M10 | ≤ 0.67 frame per cutover | Same RAN bound as above | `TREND_MAP.md` §3 |
| 0 | Encoder shaping for the first frame (G5), parked not killed | Not run | G5 max 1.28 pp in M10; VR2-5 first intra 1.19× mean inter frame | Weak premise; revisit only if R1A or R1B leaves an encoder-shaped residue | `TREND_MAP.md` §3 |
| 1 | Pure commit timing of a stop-and-copy migration (R1A M1–M3) | Upstream screen 1,080 cells, slot sample 15 cells, fixed trigger cohort | 3/13 and 4/14 sourced loss cells pass on commit windows; slot gain 0 on fixed cohort; M1 sign flips +1.35 → −0.79 on 58 cells | Gain came from the commit-anchored window; keep-source M4 (0.5–0.9 frame) moved to R2B | `R1A_commit/REPORT.md`, `R1A_commit/REVIEW_codex.md`, `G1_round1/gemini_out.md` §1 |
| 1 | Remaining-budget tag from edge to gNB under mixed clocks (R1B S2, S1, S3) | Compact 192 cells, CN tuned on 48 | S2 −0.031 frame mean after CN tuning; S1 ties S0 on 192/192 | No information value once the CN offset is tuned; early G6 release S4 moved to R2B | `R1B_bridge/REPORT.md`, `R1B_bridge/REVIEW_codex.md` |
| 1 | What-if check before commit, timing and procedure (R1C) | GCP core 9 designs, stress 16, deadline 8, reduced 2 | H < 0.5 in 115/144 timing and 18/18 procedure cells; trigger-anchored H 0.201 → 0.047 | No headroom for a verifier in the tested action space | `R1C_verifier/REPORT.md`, Claude recompute in `ROUND_1.md` §3 |
| 1 | Predictive pre-sync on a handover hint (Claude's view, not run) | Closest-prior check | EdgeWarp predicts the target BS 100 ms ahead (97%) and pre-syncs; Pallas, MAPSM, Uniyal et al. similar | Covered by prior work | `CLAUDE_VIEW_R2.md`, `/home/vantai/papers/r2/prior/handover/2412.10927.txt` |
| 1 | AF accept or reject of a DNAI change (Claude's view, not run) | Closest-prior check | 5G-Edge Relocator (ICC 2023, 10.1109/ICC45041.2023.10279418) and RL-Edge Relocator (GLOBECOM 2023) | Covered by prior work at the decision level; frame-level cost not checked | `CLAUDE_VIEW_R2.md` |
