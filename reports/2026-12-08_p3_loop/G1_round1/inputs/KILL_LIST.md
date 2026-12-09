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
