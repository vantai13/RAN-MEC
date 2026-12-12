# Codex brief S1: the core problem — systems and algorithms for multi-device video and vision offloading to shared edge compute over wireless (11/12/2026)

From Claude for Doan Van Tai. Read `briefs/COMMON.md` and `briefs/CODEBOOK.md` first.

Lane folders: scratch and PDFs `~/papers/r2/p3survey/S1/`; report `S1/`. Wall-time budget: about 4.5 hours.

## One-line question
What have 2021–2026 systems and algorithms done for devices that stream video or frames over a wireless uplink to shared edge compute under latency and quality targets: what do they decide, what do they model, under which conditions do they help, and what do they leave out?

## Strands (search each; label rows with the strand code)
| Code | Strand | Example search terms (extend them) |
|---|---|---|
| A | Configuration adaptation for video analytics (resolution, frame rate, model, frame filtering) with network or compute limits | edge video analytics configuration adaptation bandwidth; frame filtering edge; accuracy latency trade-off video analytics |
| B | Joint bandwidth/radio and edge compute allocation for multi-user video analytics or AR | joint bandwidth computation allocation video analytics multi-user; MEC video analytics resource allocation; uplink scheduling video analytics accuracy |
| C | RAN-aware or RAN-integrated edge inference (scheduler, O-RAN, slicing, grant timing, 5G testbeds) | RAN edge inference co-scheduling; SLO-aware RAN scheduling edge; 5G testbed video analytics srsRAN OpenAirInterface |
| D | Edge GPU serving for many video streams (batching, spatial sharing, preemption, deadlines, SLO) | edge DNN serving multi-tenant GPU video streams; deadline-aware inference serving edge; GPU batching video analytics |
| E | Mobile AR/XR offloading with multiple users (frame offload, remote rendering with inference, shared edge) | multi-user AR offloading edge; collaborative AR edge; XR offloading 5G edge GPU |
| F | Split computing and feature or semantic transmission for vision tasks over wireless with many devices | split computing multi-user edge; feature compression task-oriented communication; semantic communication video analytics |
| G | Next workload: VLM or LLM video understanding at the edge, streaming multimodal LLMs fed by device cameras, token or frame selection for multimodal models over networks | video large language model edge serving; streaming VLM camera edge; multimodal LLM video analytics network bandwidth; visual token compression transmission |
| H | Mobility, handover and channel dynamics for edge video or AR offloading (only the part about the shared-resource problem; handover-only papers are context) | edge video analytics mobility handover; uplink variation offloading deadline |

Venues to sweep with dblp for 2021–2026 (keywords: video analytics, edge inference, offloading, AR, XR, uplink, GPU, serving, multimodal, VLM): SIGCOMM, NSDI, MobiCom, MobiSys, SenSys, CoNEXT, INFOCOM, EuroSys, OSDI, ATC, SoCC, SEC, HotMobile, HotNets, IWQoS, ICDCS, IEEE/ACM ToN, IEEE JSAC, IEEE TMC, IEEE TWC, IEEE TNSM, IEEE TPDS, IEEE TCC. Then backward and forward chaining from the strongest systems (for example SMEC, ARMA, Pendulum, and the most-cited configuration-adaptation systems) to catch what keywords miss.

## Reading depth
- Screen titles and abstracts broadly. Keep a work if it addresses the core problem or one part of it (codebook "core problem").
- Read at **AI-T** (problem, system model, design, evaluation setup, results, limitations) every kept work from the systems venues above, and every work that models radio and compute together. Aim for at least 35 AI-T rows. Others may stay AI-A, coded only from the abstract.
- Code every kept row with all codebook columns.

## Questions to answer in `REPORT.md` (each with counts from `table.csv` and row IDs)
1. **Taxonomy.** Group the kept works by what they decide (C3) and which resources they couple (C4, C6). Which groups are crowded and which are thin, per year?
2. **Techniques.** Which method classes (C13) are used for which decisions, and how are they evaluated (C7, C8, C14)? How many works with a real RAN or real GPU vs simulation only?
3. **When do they help?** From `gain_regime` and `no_gain_regime`: under which load, bandwidth, content or mobility conditions are gains large, and where do authors report gains vanishing?
4. **Baselines.** How many works compare with simple rules (C15) or report an oracle (C16)? List works whose strongest baseline is weak (for example only a fixed equal split) and say so with locators.
5. **Limitations.** Cluster `limitations_stated` and `assumptions_observed` into recurring themes (for example fixed per-user bandwidth, no RAN scheduler, constant inference time, single cell, no mobility, no quality metric), with counts.
6. **Empty or sparse cells.** Cross-tabs at least for: C3 × C4; C6 × C7; C1 × C6; C11 × C14; C1 = `VLM-LLM-video` × C4. List combinations with zero or one row, and for each say whether the sources suggest it is empty because it is hard, because it is not needed, or not known (with evidence).
7. **Public artifacts.** Which works released code, traces or GPU profiles that a new study could reuse (C17)?

## Extra output
`S1/STRONGEST.md`: the ten works most important for someone designing a new system in this family, one paragraph each: what it decides, its setting, its main result with locator, and its main limitation.
