# Codex brief K1: are the candidates already known? Plus two calibration facts, 11/12/2026

From Claude for Doan Van Tai. Read first:
- `briefs/COMMON.md`;
- the discovery `REPORT.md` (sections 3 and 5);
- `~/research-skills/skills/tai-paper/02_literature.md` (search rules; follow them).

Lane folders:
- notes and logs: `~/papers/r2/p3e2/K1/`, with PDFs in `~/papers/r2/p3e2/K1/pdfs/`, outside Git;
- report: `~/brainstorm_idea/r2/reports/2026-12-11_p3_e2/K1/`.

**Existing library, check first:**
- `~/papers/r2/p3disc/G1_ws/in/` (46-source survey L3, SMEC and QCON profiles, syntheses);
- `~/papers/r2/p3disc/G1_ws/out/KNOWN.md`. This is Gemini's map of known phenomena. Review R1 found 6 of 10 sampled rows correct (`../2026-12-11_p3_discovery/R1/REVIEW.md`), so use it only as leads and verify every row against the primary source.

## Part A: known-check
For each candidate below:
- the closest 3–5 primary sources, recent first (2021–2026), from networking, mobile and edge venues (SIGCOMM, NSDI, MobiCom, MobiSys, CoNEXT, IMC, INFOCOM, ToN, TMC, JSAC, TWC, TNSM). Older work only if it is the direct origin;
- what each reports, with section, page or figure;
- a verdict: **reported**, **partly reported** (say which part) or **not found in the sources checked**.

Never write "novel" or "first".

| ID | Candidate, stated neutrally |
|---|---|
| M1 | Mean-value latency models (bytes over average rate plus mean queueing) used for MEC offloading or bitrate and configuration decisions choose infeasible high-quality settings when the uplink is near capacity; decision quality, not only prediction error |
| M2 | Higher uplink bitrate causes uplink losses that reduce the frame rate reaching an overloaded edge GPU, so over long sessions the higher bitrate yields more frames on time than the lower one; an interaction between radio and compute queues that depends on session length |
| M3 | Mean-based deadline checks are pessimistic where most frames meet the deadline |
| R1 | Long runs of consecutive deadline misses in edge AR under a busy cell or GPU (SMEC Dallas data) |
| R2 | GPU contention strongly raises AR deadline misses at the edge |
| R3 | Rank reversal between two edge sites depending on the latency budget |
| R4 | Real-time video over two 5G cells (FDD 15 MHz against TDD 100 MHz): one-way delay and its tail differ several-fold while the frame rate is similar |
| G | Joint choice of video bitrate or configuration and edge compute under load, for analytics, AR or cloud gaming (for example JCAB-type and Chameleon-type work): which of them model uplink and GPU queues together, and over what time scale |

## Part B: calibration facts for the reference (independent of lane X1)
1. **Uplink loss after HARQ in practice.** Measured residual uplink packet loss on commercial 5G, the HARQ and RLC settings operators use for real-time media (RLC UM or AM for video or AR bearers, `maxRetxThreshold`), and typical uplink delay at low load. Primary measurement papers or specifications, with locators.
2. **Inference servers under overload.** How production serving systems treat queued requests that will miss their deadline (NVIDIA Triton queue policy, Clockwork, Nexus, Clipper, INFaaS, the SMEC scheduler). Quote the rule and its locator.

## Rules
- Download open-access PDFs only (publisher OA, arXiv, author pages).
- List paywalled sources for the author to fetch through the university.
- Check DOI or arXiv IDs at the official source, and the version read.
- Log every query: tool, filters, counts screened, kept, and why.
- Reading level per source: abstract only, targeted sections, or full.

## Output
- `K1/KNOWN_E2.md` (Vietnamese): one table per part, verdicts with locators;
- `K1/SEARCH_LOG.md`;
- `K1/sources.csv`: id, title, venue, year, DOI or arXiv ID, version, PDF path or "paywalled", reading level, candidates it bears on;
- `K1/SHA256SUMS` for the PDFs.
