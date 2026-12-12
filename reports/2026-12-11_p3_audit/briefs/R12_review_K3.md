# Codex brief R12: independent review of K3 (public data on congestion and faults in RAN–MEC), 11/12/2026

From Claude for Doan Van Tai. You did not produce K3. Read first:
- `briefs/COMMON.md` and `briefs/K3_congestion_data.md`;
- `K3/CHOICES.md` (check its sha256), `K3/REPORT.md`, `K3/sources.csv`, `K3/SEARCH_LOG.md`;
- `~/research-skills/skills/tai-paper/02_literature.md` (search rules).

Lane folders:
- scratch and PDFs: `~/papers/r2/p3audit/R12/` (you may read K3's files in `~/papers/r2/p3audit/K3/`; download open-access material only);
- report: `~/brainstorm_idea/r2/reports/2026-12-11_p3_audit/R12/`.

Everything else is read-only. Laptop only. No pirate libraries, no e-mails, no logins.

## 1. Identity
For all 13 sources in `K3/sources.csv`, check the DOI or arXiv ID, venue, year and version at the official source (Crossref, publisher, arXiv, USENIX, Zenodo, GitHub, FCC). Label each VERIFIED, WRONG (with the right value) or NOT FOUND.

## 2. Numbers against the PDF or data
Open the cited locator and check, with both values:
- Notre Dame QoE (WiNTECH 2026): median 1 MB image send 1.44 → 16.91 s (AT&T) and 1.40 → 14.90 s (Verizon); game-day failure 46.2% / 44.4% / 0.0%; the 30-s cap;
- Notre Dame PHY (VTC-Fall 2026): game-day median UL 0.5 / 4.4 / 10.7 / 5.7 Mbps per band;
- SCGFailure (IEEE TMC): 4,275/~129,800, 284/~7,500, 464/~9,500; the 40% > 30 s statement; the exposure minutes;
- CoNEXT HO (Proc. ACM Netw. 2026): ~48,000 HO; the ping-pong shares and their denominators;
- Alibaba PAI (NSDI 2022): ≥ 95% utilisation in 7% of GPU observations, §5.2 / Fig. 9(a);
- FCC Helene and AT&T reports: 793/10,886; 784/1,452; 321/1,448; ≥ 12 h, > 125 M devices;
- EdgeBOL: recompute 329.895 → 1,664.316 ms E2E and 121.273 → 134.257 ms GPU with your own script from the CSVs (not K3's script).

Label each VERIFIED, WRONG LOCATOR, WRONG CLAIM or NOT FOUND.

## 3. Is "frequency of UL congestion not known" right?
K3 says no checked source gives the share of commercial cell-bins with UL PRB utilisation above 70/80/90%.
- Run a targeted counter-search (2021–2026, recent first; at least four queries across Google Scholar/Semantic Scholar, arXiv, IEEE Xplore, ACM DL, Zenodo, IEEE DataPort, Kaggle datasets): operator KPI or PM-counter datasets with **uplink** PRB utilisation per cell and time; busy-hour UL load studies; O-RAN KPM datasets from live or testbed cells.
- For the Slovakia PM-counter dataset, try once more to learn the direction of `RB utilization` (paper text, Zenodo description, README, field list). Do not log in.
- Log every query in `R12/SEARCH_LOG.md` (tool, filters, counts screened, kept, why). For each close source, say what it misses.

## 4. Fit for the redesign
For K3's three recommended sources (Madrid LTE, SCGFailure, EdgeBOL) and for the Notre Dame pair, say:
- whether the data can be downloaded without registration from here (try once, record the HTTP result; do not download more than 2 GB in total);
- the time resolution and whether it can drive a per-frame replay at D = 100 ms;
- what it cannot show (multi-UE GPU queue, uplink backlog, handover timing, ...).

## Output
- `R12/REVIEW.md` (Vietnamese), with one table per part (item, K3 value, R12 value, label, locator), the corrections K3 most needs, and the sources you judge most usable for a congestion- and fault-focused scenario design;
- `R12/SEARCH_LOG.md`, `R12/sources.csv`, scripts, logs and `SHA256SUMS`;
- the final message in Vietnamese, with CPU-s and wall time.
