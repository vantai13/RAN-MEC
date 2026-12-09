# Brief M2 · Sourced parameters for the Paper 3 mathematical model (Codex, network on)

Read `briefs/COMMON.md` and `PROBLEM_v1.md` first. Output folder: `M2_params/`. Downloads go to `/home/vantai/papers/r2/p3math/M2/`. Job M1 builds the model in parallel and will read `M2_params/params.yaml` when it exists, so write that file early and refine it.

## Goal
Every parameter that makes a regime "realistic" in PROBLEM_v1 needs a primary source (3GPP specification or report, O-RAN document, peer-reviewed measurement paper, or the code of an open system), with URL and table, section, page or line. Values the sources do not pin down are labeled "assumption" with a sensitivity range. Prefer sources from the last five years, except standards and classic measurement papers that are still the reference.

## Parameters to source
1. NR cell: bandwidths and PRB counts for 30 kHz SCS (TS 38.101-1 Table 5.3.2-1), RBG size table (TS 38.214 Table 5.1.2.2.1-1), common TDD patterns used in deployments and testbeds (for example DDDSU, DDDDDDDSUU, SMEC's 6D/1S/3U from `../2026-12-08_ranmec_lever/R2_weakchannel/SMEC_RULES.md`), PDSCH symbols per slot and overhead, MCS tables (TS 38.214 Table 5.1.3.1-1/-2), target BLER.
2. Channel for a slot-level model: TR 38.901 UMa and UMi path loss (LOS/NLOS), shadow fading standard deviation and decorrelation distance, an SINR process (fast fading or TDL with Doppler) that can be simulated cheaply per slot, and an SINR → CQI/MCS mapping with a cited source (link-level curves or a published mapping table). Give the formulas, not only references.
3. Protected downlink application: 3GPP TR 38.838 XR traffic models (frame rate, mean and spread of frame size, data rates such as 30/45 Mbps, jitter, packet delay budget, packet error rate) and any cloud-gaming or split-rendering downlink models in 3GPP or recent measurement papers. Note which deadline values are standard (for example 10 or 15 ms), since the old paper used 12 ms from release.
4. Competing traffic: 3GPP models for a second XR UE, FTP model 3, VoIP or full-buffer best effort, with the parameters.
5. Cutover mechanisms (PROBLEM_v1 §2, G1–G4): measured edge-replica or service migration downtime (container or VM live migration, stateful edge migration, for example EdgeWarp SEC 2025, TARMM 2026, or other measurement papers), path delay between gNB and edge sites (MEC deployments), whether make-before-break with duplicate delivery or bicasting is used in MEC or 5G (3GPP TS 23.501/23.502 edge relocation, PDU session anchor change, "make before break" for UPF relocation), backlog or queue length in edge servers under load. Give numbers with ranges.
6. Scheduler defaults: srsRAN Project and OpenAirInterface PF parameters (fairness exponent, averaging window) with file:line from their public repositories, and whether they are buffer-aware.
7. Load levels: typical cell PRB utilization reported in measurement papers, to choose the load sweep range.

## Outputs
- `params.yaml`: one entry per parameter with value or range, unit, source (URL plus locator), reading level (abstract, targeted, full), and a flag `assumption: true/false`.
- `SOURCES.md`: table of sources with what each supports; `SEARCH_LOG.md`: queries, tools, counts screened and kept, failures (for example HTTP 403) and why you stopped.
- `REPORT.md` in Vietnamese: the recommended realistic regimes for E3 (two or three concrete parameter sets with sources) and which values remain assumptions.
