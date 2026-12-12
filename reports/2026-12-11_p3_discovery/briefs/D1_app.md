# Codex brief D1: application-side data sweep (discovery), 11/12/2026

From Claude for Doan Van Tai. Read `briefs/COMMON.md` first. Lane folders: code and raw `~/papers/r2/p3disc/D1/`, report `~/brainstorm_idea/r2/reports/2026-12-11_p3_discovery/D1/`. GCP workers: at most 4. Parallel lanes: D2 (RAN-side data), D3 (model sweep) — do not touch their folders.

## Sources (read-only)
| Source | Path | Notes |
|---|---|---|
| SMEC (NSDI 2026) measurements | `~/papers/r2/sys5/smec/` (README, `measurements/`, `visualization/figure_measurements.py`) | AR and other apps, compute contention levels, sites. A profile already exists: read `~/brainstorm_idea/r2/reports/2026-12-10_rediscovery/L1_smec/REPORT.md` and its `code/` first; reuse and extend, do not redo |
| Wheels (IMC 2023) | `~/papers/r2/rediscovery/datasets/Wheels_IMC23/` | driving, app timing, frame drops, bitrate |
| Real-time uplink 4G/5G | `~/papers/r2/rediscovery/datasets/RealTime_Uplink_4G5G/webrtc_aggregated.csv` | WebRTC aggregates |
| IMC 2022 remote piloting | `~/papers/r2/rediscovery/datasets/IMC22_Remote_Piloting/` | handovers and latency (`test.sqlite3`, csv) |
| Midband (SIGCOMM 2024) | `~/papers/r2/rediscovery/datasets/Midband_SIGCOMM24/` | app QoE, PHY parameters, throughput |

Also read `~/brainstorm_idea/r2/reports/2026-12-10_rediscovery/SYNTHESIS_PHASE2.md` and `L3_survey/REPORT.md` to know which phenomena were already proposed (H-AMP, H-JB, H-ULBUSY and others); report whether your data supports, contradicts or cannot speak to each.

## Tasks
1. Inventory every source (COMMON output section 1). Find the source paper of each dataset (title, venue, year) and the figures or sections that use this data; record what they already report.
2. Build one tidy table per source at its natural unit (frame, request or second): QoS outcome(s) and every covariate that exists (load or contention, compute contention, RAT, band, cell, operator, speed, handover time, RSRP/SINR/MCS, uplink vs downlink, app type, time).
3. QoS outcomes: latency percentiles; deadline-miss share at budgets 50, 100, 150 and 200 ms where per-frame or per-request latency exists; FPS and bitrate drop events; stall or freeze; run lengths of consecutive misses (bursts matter more than averages for interactive apps).
4. Regime maps and effect sizes (COMMON section 3). Where components exist, decompose the outcome (SMEC: network vs compute vs queueing; others: uplink vs downlink, radio vs rest). Report what share of misses each component accounts for, by regime.
5. Event-aligned analysis: around handovers and around sharp signal or capacity drops, how long the QoS harm lasts compared with the event itself (ratio of harm duration to event duration), by dataset.
6. Odd patterns, null regions, next measurement (COMMON sections 4–6) and `PHENOMENA.csv`.

## Checks
- Recompute three numbers that the source paper prints, from the raw data, and report match or mismatch.
- Read five raw rows by hand per source and confirm units and clocks.
