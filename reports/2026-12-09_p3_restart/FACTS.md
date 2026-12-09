# Fact sheet for choosing one direction in the RAN–MEC zone (09/12/2026)

Prepared by Claude from earlier reports. Every number has its source file. These are measurements, not recommendations. Several numbers come from a slot-level Python model with stated limits; treat them as model results, not field data.

## Zone
RAN–MEC: latency-critical edge services (XR, AR, cloud gaming, edge inference) served over a 5G RAN, where radio events and edge events interact (edge cutovers, user mobility, contention on radio and compute).

## Candidate directions (starting list; agents may add up to two inside the zone)
| ID | Direction |
|---|---|
| A | RAN scheduling aware of an edge cutover (lend radio resources around a replica switch) |
| B | Handover-coupled stateful edge migration for XR/AR (when to start the state copy, when to execute the handover, when to switch the edge) |
| C | Codec and stream continuity across an edge cutover (first decodable frame, intra refresh, encoder shaping) |
| D | Joint RAN and edge-compute scheduling for SLOs under contention (per-request admission or degradation, GPU sharing) |
| E | Scheduling of concurrent migrations of many UEs over a shared inter-edge link or shared edge capacity |
| F | Planned (maintenance) cutover of edge replicas coordinated with the RAN (rolling update, check before change) |

## Measured facts
| Topic | Fact | Source |
|---|---|---|
| A | In an ns-3 LTE study (162 paired cases per channel), a receiver-notified lending rule met the SLA in 86/162 EPA cases against 87 for the radio incumbent; a fixed 332 ms expiry met 92. The original gains came from two ns-3 round-robin behaviours (2 PRB wasted by integer division, equal RBG split regardless of buffer) | `2026-12-08_huong3_deep_read/REPORT.md` §1, `2026-12-08_ranmec_lever/REPORT.md` §3.1 |
| A | Slot-level model over 592 cells: a cutover-aware scheduler flagged headroom in 2/592 cells (both artifacts of an infeasible control), 0/592 for a switch-aware variant; the largest cutover-specific gain was 0.67 frame per cutover | `2026-12-08_p3_math/REPORT_part2.md` lines 29–33 |
| A, B, C | A three-lane survey (74 sources, 7 standards) located the frames lost at an edge cutover upstream of the gNB: service break, state copy, hold of packets | `2026-12-08_p3_loop/ROUND_0.md`, `TREND_MAP.md` |
| B | Slot model (two cells, UMa/UMi channel, A3 and TTT handover, pre-copy migration, 316 cells). Its default migration parameters come from EdgeWarp (state 2.3 MB, dirty fraction 0.041, 1 Gb/s inter-edge link, 100 ms hint lead, 97% hint accuracy), and its own "source-anchored" region is state ≤ 10 MB, 1 Gb/s, old-path penalty ≤ 10 ms and dirty rate ≤ 30 MB/s | `2026-12-08_p3_loop/R3A_rivalhold/code_b/p3m/mobility.py` lines 26–58, `p3m/migration.py` line 180 |
| B | **Inside the source-anchored region** (W200 window, loss of the train-tuned standard control relative to a matched no-cutover run): 7/40 UMa cells lose at least 0.5 frame per cutover, the largest loss is 4.5 frames; UMi has 3/8 such cells but fewer than 5 seeds each. **Outside it** (state 50 MB, or dirty rate 100–500 MB/s): 53/176 UMa cells lose at least 0.5 frame, up to 42 frames | Claude recount 09/12 from `2026-12-08_p3_loop/R3A_rivalhold/results/r3a_b_methods_scored/claude_r3a_cells.csv` with `Cell.region` |
| B | The 25 UMa long-copy cells used in the last study (24 of them outside the source-anchored region): a train-tuned standard control met 59.70 frames on average in the fixed scoring cohort, the hindsight oracle 72.00 (lower bound, truncated search). A static "hold the handover up to 320 ms, switch the edge after the first copy round" configuration tuned on train seeds met 69.17–71.00. The model is deterministic per cell: every decision-relevant quantity is a cell constant | `2026-12-08_p3_loop/ROUND_3.md` §3, §5, §6 |
| B | Longer state transfers are reported for some edge services: Falcon (SEC 2024) masks 600–1,500 ms of keyed-state transfer with dual routing. Whether XR/AR services carry tens of MB of runtime state is not established in the files above | `2026-12-08_p3_loop/S1_migration/TREND.md` line 72 |
| B | EdgeWarp (arXiv 2412.10927) reports CarMap deadline misses falling from 23–42% to 0% (Table 6) with an early target hint and pre-sync; TARMM (arXiv 2604.24501) reports up to 44% lower p95 | `2026-12-08_ranmec_lever/REPORT.md` §3.3 |
| C | In the slot model, the codec-decodability loss of a plain cutover was 12.13 (UMi cloud gaming) and 13.38 (UMa VR) frames on top of the delivery loss; an always-on intra-refresh baseline recovered almost all of it, but its bitrate cost was not modelled. In 3GPP VR2-5 traces the first intra frame is 1.19× the mean inter frame | `2026-12-08_p3_loop/R2C_codec/REPORT.md` lines 28–34, `TREND_MAP.md` §3 |
| D | SMEC commercial measurements (three cities): in a busy cell, AR misses its 100 ms deadline on 98.3% of frames; GPU contention raises AR misses from 3.0–5.1% to 39.7–54.9%. SMEC (NSDI 2026) reports a geometric-mean SLO-met of 94.5% against 11.91% for default (read from Fig. 9) | `2026-12-08_ranmec_lever/REPORT.md` §3.2 |
| D | On SMEC data: windowed edge-replica choice gained at most +5.59 points over the best simple policy (1 s window); a fixed SMEC scheduler already equalled the per-workload oracle in 6/6 cells; per-request admission for weak-channel UEs could not be evaluated (0/40 scenarios had enough measured weak-channel uplink data; pilot +0.00 points, one sensitivity setting +6.25 points on two seeds) | `2026-12-08_ranmec_lever/REPORT.md` §3.3, `R2_weakchannel/REPORT.md` |
| D | No public dataset found that allows evaluating an alternative decision on the same requests; available sets measure one configuration or one side | `2026-12-08_ranmec_lever/B_datasets/REPORT.md` |
| F | Mandatory cutover-time choice on the old benchmark: oracle and baseline both met 30/72 cases, 0 SLA-changing pairs | `2026-12-08_huong3_sys5/SYS5_REPORT.md` |
| E | No measurement yet | none |

## Earlier surveys on disk
- `2026-12-08_p3_loop/S1_migration/TABLE.md`, `S2_ran_app/TABLE.md`, `S3_checkchange/TABLE.md`, `TREND_MAP.md`, with `PAYWALLED.md` lists.
- `2026-12-08_ranmec_lever/G1_lit/agy_out.md` (30 RAN–edge systems), `C_levers/LEVERS.md` (lever sizes on paper).
- Local PDFs: `~/papers/r2/` (subfolders `p3loop`, `prior`, `L2_edge`, `ranmec`, `final_check`), Windows `/mnt/c/Papers`.
