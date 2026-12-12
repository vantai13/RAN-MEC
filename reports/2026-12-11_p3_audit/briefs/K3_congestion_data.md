# Codex brief K3: real data on congested and faulty RAN–MEC conditions (11/12/2026)

Read `briefs/COMMON.md` and `~/research-skills/skills/tai-paper/02_literature.md` first. Check first what is already listed, so you do not repeat it:
- `~/brainstorm_idea/r2/reports/2026-12-11_p3_transient/K2/TABLE.md` (12 uplink datasets);
- `R10/REVIEW.md` in the same round;
- `T0/REPORT.md`.

## Question
If real impact lives in congestion and faults, which public data show such conditions? We need to know three things:
- how often they occur in real deployments;
- how long they last;
- what they do to uplink capacity, latency and edge compute load.

Prefer 2021–2026; older only as the direct origin.

## Look for
1. **Congested cells:** busy hours, crowded events (stadiums, concerts, stations), high PRB utilization. Measurements or operator data with uplink capacity or latency at ≤ 1 s granularity, or distributions of PRB utilization and how often cells exceed 70%, 80% or 90%.
2. **Faults and transients:** handover storms, radio link failures, outages, weak coverage. Frequency and duration statistics from measurement studies.
3. **Edge and inference-serving load:**
   - production or public traces of GPU inference request arrivals with bursts (for example Azure Functions, Alibaba GPU cluster, MLPerf-style arrival traces);
   - utilization distributions of edge or inference servers.
4. **Joint data:** any dataset that records radio and edge compute together under load.

## For each source
- what it measures, at what granularity, under which regimes;
- the frequency and duration of congestion or faults it reports;
- licence, size, and whether it downloads without registration;
- the reading level (abstract, targeted sections, full).

Check DOI or arXiv IDs at the official source. Download open-access PDFs only; list paywalled ones for the author.

## Output
- `K3/REPORT.md`: a table of sources;
- a short list of the 2–3 data sources best suited to build congestion- and fault-focused scenarios, with reasons and limits;
- a statement of how often congestion or faults occur according to the sources (with denominators), or "not known";
- `K3/SEARCH_LOG.md`, `K3/sources.csv`, `K3/CHOICES.md` (+ sha256), `SHA256SUMS`.
