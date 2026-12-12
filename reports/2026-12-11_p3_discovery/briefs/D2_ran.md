# Codex brief D2: RAN-side data sweep (discovery), 11/12/2026

From Claude for Doan Van Tai. Read `briefs/COMMON.md` first. Lane folders: code and raw `~/papers/r2/p3disc/D2/`, report `~/brainstorm_idea/r2/reports/2026-12-11_p3_discovery/D2/`. GCP workers: at most 6 (use the VM for unpacking and parsing the 4.5 GB Domino PDC archives if projected above 20 minutes). Parallel lanes: D1, D3 — do not touch their folders.

## Sources (read-only)
| Source | Path |
|---|---|
| Domino PDC, four cells: T-Mobile 15 MHz, T-Mobile 100 MHz, Private Amarisoft, Private Mosolabs (readme, manifests, sparse zips) | `~/papers/r2/rediscovery/datasets/G0P_Domino_PDC/` |
| Domino DCI sample and experiment archive | `~/papers/r2/rediscovery/datasets/Domino/` |
| Domino GitHub repo (parsers) | `~/papers/r2/rediscovery/datasets/G0P_Domino_GitHub/repo.zip` |
| CellReplay traces | `~/papers/r2/rediscovery/datasets/CellReplay/cellular-traces.zip` |

Prior work on the same Domino data (read first, reuse parsers, do not redo): `~/brainstorm_idea/r2/reports/2026-12-10_rediscovery/G0/REPORT.md`, `G0/P_premise/` (code, CHOICES, audit), `G0_JB/REPORT.md`. Those rounds tested two fixed hypotheses (slow GCC recovery, jitter-buffer floor). This lane is broader: all sessions, all fields, no fixed hypothesis.

## Tasks
1. Inventory (COMMON section 1) for every cell and session: fields from DCI (PRB, MCS, TBS, retransmissions or HARQ, RNTI share), app and transport fields (send rate, GCC target, OWD, frame delay, jitter buffer, FPS), clocks and alignment quality. Find the source papers (Domino, CellReplay) and what they report.
2. Align RAN and app series per session at 10 ms, 100 ms and 1 s. Report alignment errors and excluded seconds by the pre-declared rules.
3. Regime maps (COMMON section 3) across cells, load (own and others' PRB share), MCS, retransmission rate, direction (UL vs DL), time of day. Always compare a busy or bad cell with an idle or good cell under the same app (control-cell rule).
4. Time scales: durations and frequencies of RAN events (capacity dips, retransmission bursts, MCS drops, scheduling gaps) and of app harm (delay spikes, rate cuts, FPS drops); the lag and ratio between them; correlation times of capacity per cell (CellReplay included).
5. Attribution: for each app harm episode, whether a RAN event explains it in time and size, or not (unexplained share by cell).
6. Odd patterns, null regions, next measurement (COMMON sections 4–6) and `PHENOMENA.csv`.

## Checks
- Reproduce two counts from the G0 reports (for example 58 episodes in 4 sessions on the 15 MHz cell) with your pipeline, or explain the difference.
- Hand-read five aligned rows per cell.
