# Brief G3 · System research questions where radio access and edge computing meet (Gemini, independent ideas)

You work alone in this folder. Read files under `./sources/`, search the web, and write `./REPORT.md`. Do not modify any other file.

## Zone
Systems that couple the cellular radio access network (4G/5G RAN, including O-RAN controllers) with multi-access edge computing (MEC) for latency-critical mobile applications: AR and video analytics offloading, XR or cloud rendering, robot perception and vision-language models, LLM or VLM serving at the edge.

## Goal
Propose system-level research questions. The contribution must be a system or framework (a controller, a scheduler, an architecture with a decision loop), evaluated by the share of requests that meet their deadline (or an equivalent tail metric). A candidate is worth pursuing only if all of the following can plausibly hold:
1. The decision raises the deadline-met share by at least 10 percentage points over the strongest simple policy.
2. This can be measured on at least two independent public real datasets or traces (trace-driven replay is acceptable when each component comes from a real measurement).
3. Every parameter comes from a standard, a measurement paper or a dataset, with a source.
4. An oracle for the decision beats every simple policy (random, static best, least-loaded, EWMA of recent latency, earliest-deadline-first, a deadline-aware single-cell scheduler such as SMEC).
5. The closest prior systems have been read and the candidate does something they do not.

## Facts already measured (sources in `./sources/`)
- SMEC (NSDI 2026, `SMEC_nsdi26.txt`): deadline-aware uplink scheduling from buffer status reports plus edge CPU/GPU prioritization and early drop, in one cell with one edge server. Static workload SLO-met geometric mean: default 11.91%, Tutti 17.63%, ARMA 11.26%, SMEC 94.5%. Its §8 lists open problems (admission under poor channels, downlink contention, inter-cell handover with radio and edge state, fairness, request aggregation in buffer reports, processing-time estimation for variable pipelines).
- SMEC commercial measurements (`smec_commercial_decomposition.csv`): AR in a busy cell misses its 100 ms SLO for 98.3% of frames. Compute contention raises AR misses from 3.0–5.1% to 39.7–54.9%. Three cities give the same trend. The public repository has no RAN-side logs and no testbed scheduler logs.
- Mobile cloud gaming (NSDI 2025 sample, `cloud_gaming_nsdi25_sample_summary.csv`): network part median about 25 ms of about 137 ms interactive latency.
- Robot VLM offloading over private 5G SA (`vlm.txt`, arXiv 2611.37337): round-trip time about 16 ms; offloading gain set mainly by model compute and server load; link degradation changes the decision only in one regime.
- EdgeWarp (`arxiv_2412.10927.txt`): proactive stateful migration plus app-aware control plane; missed deadlines during handover 23–42% → 0% (Table 6). TARMM (`arxiv_2604.24501.txt`): O-RAN handover management for edge AI offloading, p95 latency down up to 44%. Pallas (`arxiv_2608.16477.txt`): proactive KV-cache migration before handover in AI-RAN.
- VERA (`vera.txt`, dataset on GitHub corrado113/VERA): per-second configurations of a virtualized base station and a video service on shared CPU (CPU limits, maximum MCS, bitrate) with radio latency and video quality.
- Uplink latency and radio KPI dataset in commercial 5G (`ulr.txt`, ULR-MC5G, CC BY 4.0). EDAF (`edaf.txt`): per-packet delay decomposition framework for 5G.
- `survey_table_30_systems.md` is a survey table of 30 systems with empty cells; check its claims before relying on them.

## Tasks
1. Propose 6–10 candidate research questions in this zone. For each, give:
   - the decision the system makes and the bottleneck resource it moves;
   - the magnitude of the latency change it can produce, compared with the application deadline, with sources (URL plus section or table; your own arithmetic labeled "calculation");
   - the structural reason simple policies fail (why the oracle gap exists);
   - two public real datasets that could evaluate it (URL, license, fields, size); open each URL and say whether it works;
   - the closest prior systems (DOI or arXiv ID that you opened) and what the candidate does that they do not;
   - a kill test that costs at most one day of work and would show the idea is not worth pursuing;
   - the strongest argument against the candidate.
2. Attack your own list: which candidates are already done by SMEC, ARMA, Tutti, EdgeWarp, TARMM, Pallas or work you find, and which fail condition 1 or 2. Drop those and say why.
3. Rank the survivors (at most 3) and explain the ranking.
4. List any public dataset from 2023–2026 you find with per-request or per-packet timing covering at least two of radio access, transport, edge compute and end-to-end latency, with URL and license.
5. Log every web query and the number of results in a table at the end.

Rules: do not invent numbers, papers or datasets. Every paper and dataset must come from a page you opened in this session. Write "not confirmed in the sources checked" instead of claiming that nobody has done something. Write `./REPORT.md` in English.
