# Round 0 merge · Trend map, position of Paper 3, and round-1 choice

Claude, 08/12/2026 21:15. Sources: `CLAUDE_VIEW.md` (hashed 20:49 before any output, sha256 3778317f…), S1 (`S1_migration/TREND.md`, 23 papers), S2 (`S2_ran_app/TREND.md`, 23 papers + 7 standards), S3 (`S3_checkchange/TREND.md`, 28 papers), G0 (`G0_arch/gemini_out.md`, Gemini Neon xhigh, run 3). Reading levels and evidence are in each lane's `TABLE.csv`. Counts below are from those tables; they describe the retained samples, not field-wide publication rates.

## 1. Where the field is moving (retained samples)
| Lane | Rising strand | Strongest recent systems | How they evaluate |
|---|---|---|---|
| S1 edge migration and continuity | Session steering and handover coordination (0 in 2023 → 2 per year in 2025–26); multi-layer interruption accounting; warm-up, replay and dual execution | EdgeWarp (SEC), CSM (TMC), Rong (TMC), MOSE (TNSM), SHADOW (arXiv 2026), Falcon (SEC) | Container/K8s testbeds, OAI emulators; downtime, first-frame excess latency, deadline-miss share |
| S2 RAN–application cooperation | Radio plus compute SLO coordination and in-session link changes on testbeds (2025–26); Rel-18/19 PDU-set, PSDB, discard, DSR, L4S | SMEC, QCON, Zipper, EdgeRIC (NSDI), ARMA (MobiSys), TARMM | srsRAN/OAI testbeds, operator traces; SLO share, p01 FPS, tail latency |
| S3 check-before-change | RAN action gating and xApp arbitration (2 in 2024 → 9 in 2026); calibrated admission with fallback | VeraRAN, OpenTwin, SafeSliceTwin, Stress2Twin, Polverini TNSM | Prediction precision/recall, false approvals vs fallback, decision latency, live E2 or K8s proof of concept |

## 2. Where Paper 3 v07 sits
All five sources agree:
- v07 acts on the RAN queue: RBG lending gated by receiver notification. P3-math shows this has no lever. RAN cutover headroom over a tuned scheduler is at most 0.67 frame per cutover, and the receiver rule ties fixed expiry.
- The cutover losses sit upstream of the gNB: the migration break (G3, 159 ms makes 160/219 frames expire at the source in S1's replay), the hold-and-drain (G4), the End Marker hold (G6) and the path step (G1). The RAN handles steady-state overload with deadline-aware drop already.
- Closest systems: EdgeWarp, CSM, SHADOW and Falcon (migration continuity); QCON and SMEC (frame or SLO aware RAN); VeraRAN and SafeSliceTwin (check before change). None of the retained papers was confirmed to track one XR frame's original deadline across a planned replica change, an upstream hold and the downlink, with old, new and competing outcomes matched (S1, S2, S3, each "not confirmed in the sources checked").

## 3. Candidate methods across sources
| Candidate (one component) | Proposed by | Physical lever | Main risk |
|---|---|---|---|
| A. Readiness-gated, frame-aligned commit with pre-sync (cutover controller) | Claude 1, S1 #1, S3 #1, G0 P4 | Break and hold time (largest measured loss) | Overlap with EdgeWarp/MOSE/SHADOW; commit timing was inert in v07 (0/54) |
| B. Deadline bridge between edge and RAN under mixed clocks: remaining-budget tag to the gNB, edge egress gate, deadline-bounded hold release | S1 #2/#4, S2 #3 + PSDB clause analysis, S3 #2/#3, G0 P2 + P5, Claude 3 | Airtime wasted on frames already dead at the application, and blind holds | Small footprint if EDF-drop already absorbs it; narrow band of salvageable frames |
| C. What-if cutover verifier (certificate replaced by stage-decomposed predictor) | Claude 2, S2 #1, S3 #4, G0 P1 | Decision quality before commit | Bimodal regimes, so a simple outage-count rule may match it |
| D. Encoder shaping for the first frame (G5) | S1 #3, S2 #2, G0 P3 | Offered bytes | G5 max 1.28 pp in M10; VR2-5 first-intra only 1.19× mean inter |
| E. Completion-aware lending | S2 #4 | RAN slots | Already bounded by M10 (≤0.67 frame) |

Checked fact behind B: in M10 the scheduler and the scorer use the **same** deadline (`p3m/traffic.py` `generate`, lines 196–216: one `deadline` per packet from the chosen clock). The mixed case, a gNB that schedules by an arrival-clock PDB while the application scores the release clock, was never run.

## 4. Round 1 choice
A, B and C go to three Codex jobs in parallel. Each changes one component, and together they cover the three layers where the sources place the lever: edge controller, edge–RAN deadline interface, and pre-commit check.
D waits until A or B leaves an encoder-shaped residue. E is dropped by the existing M10 bound.

Each job uses absolute cutover loss on the release clock: frames met in the matched no-cutover control minus frames met with the cutover, per cutover. This replaces the RAN-decision headroom used in M10, because A and B change what reaches the RAN, which the RAN oracle cannot bound. Keep, reform and kill rules are fixed in `briefs/R1_COMMON.md` before launch.

## 5. Kill list so far
| Direction | Test | Number | Reason |
|---|---|---|---|
| Cutover-aware RAN scheduling and RBG lending (v07 core) | M10, 592 cells, H_fixed | 2/592 flags, both artifacts; max 0.67 frame/cutover | Losses are upstream or normal-operation inefficiency |
| Receiver notification as a gain mechanism | v07 324 episodes | 3 ms earlier median loan, identical compliance | Ties fixed expiry |
| Release plan to the scheduler (I2) | E2, M10 | +0 over I1 | No extra information value |
| Replica selection at the edge | Round-1 lever search on SMEC logs | +5.59 pp at 1 s | Below the 10 pp threshold |
| Cutover-time choice alone | SYS5 | 0/72 | No signal on the old benchmark |
