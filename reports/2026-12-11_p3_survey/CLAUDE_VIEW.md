# Claude's view before the survey (locked before any lane output), 11/12/2026

Written by Claude before launching S1–S3 and G6, so the synthesis can show where the survey changed my view. Hash in `CLAUDE_VIEW.sha256`. Nothing here is evidence; it is what I expect to find.

## Expectations about the field (core problem: many devices stream video or frames over a shared wireless uplink to shared edge compute, with deadlines and a quality target)
- E1. The field is crowded at the "configuration adaptation" layer (resolution, frame rate, model variant, frame filtering) and at "joint bandwidth + compute allocation" solved by optimization or DRL in simulation. I expect more than half of the kept 2021–2026 core papers to be evaluated only in simulation or trace-driven emulation with a Shannon or average-rate radio model. (60%)
- E2. Few systems papers model per-slot uplink radio scheduling and edge GPU scheduling together with several users on a real RAN testbed; I expect at most 5 such systems in 2021–2026 (SMEC, ARMA and a few more). (65%)
- E3. Most core papers do not compare against simple rules (static low configuration, drop stale frames, EDF/expired-drop at the GPU) and do not report headroom against an oracle. (60%)
- E4. The shift of 2024–2026 is from CNN detectors to VLM/LLM workloads at the edge (video question answering, streaming VLMs), where per-request compute is 10–1000× larger and batching/KV memory dominate. Multi-user wireless uplink coupled with VLM serving is thin (≤ 3 papers). (55%)
- E5. AI-RAN (GPU shared between the vRAN and AI inference at the cell site) is a rising 2025–2026 strand with few systems (ScaleRAN, Beaver, a handful of others); joint scheduling of RAN processing and video inference on one GPU is thin. (55%)
- E6. Digital Twin, LLM agents and world models appear mostly in vision/magazine papers or simulation studies for this problem; few have a measured system result. (65%)

## Where I expect hardness (sources that simple rules cannot remove)
- H1. Quality at matched latency when capacity varies faster than encoder or configuration control (our replay showed static low rate closes deadline misses but loses quality).
- H2. Coupling between users through two shared resources at once (uplink and GPU) with heterogeneous deadlines and models, when the bottleneck moves between radio and compute.
- H3. Large-model workloads (VLM) where compute per query is large, batching and memory create nonlinear coupling, and quality depends on what frames or tokens are sent.
- H4. Shared GPU between RAN processing and inference (AI-RAN), where RAN deadlines are hard.

I have no confident view on which of these has a measurable gap over simple rules. The survey should show which ones the literature already handles.
