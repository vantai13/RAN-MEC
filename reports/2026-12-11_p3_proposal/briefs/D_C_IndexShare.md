# Brief D_C: evidence dossier for RQ-C "IndexShare" (12/12/2026)

Read `D_COMMON.md` first (in your folder); it defines the deliverables and rules. Read-only inputs: `inputs/` and `ideation/` (relevant sections: I_claude RQ2 "IndexShare" and the backward-tracing part of I_codex RQ1). Estimates in the ideation files (e.g. "an L4 saturates near 16 streams at 1 frame/s with a 7B VLM") are unverified: check or mark ASSUMED.

## The RQ (working statement, Claude's merge)
Many always-on cameras (site monitoring, smart glasses, robot fleets) feed one edge GPU over a shared uplink. The edge builds a continuous index of each stream (captions, events, KV entries) and answers questions, including questions about **past events** ("what happened at gate 2 ten minutes ago?"). Index work is spent now, but its value appears only if a question about that moment arrives later. Event density differs across cameras and over time, and indexing competes with interactive answering on the same GPU and KV memory. Devices can keep a local ring buffer and upload high-fidelity frames on demand, at the cost of uplink time inside the answer deadline. **How should the system split uplink and GPU budget across streams and over time, between eager low-fidelity indexing and lazy high-fidelity pulls, so that past-event questions are answered correctly within the deadline without starving real-time questions?** The strongest simple rule for real-time questions (SimpleStream, recent N frames) cannot answer past-event questions by construction; the question is whether simple indexing rules (uniform rate, change-triggered, lazy-only) leave headroom.

## Closest prior to read in full
AVA (NSDI 2026), ReKV (arXiv 2503.00540), SimpleStream (arXiv 2604.02317), VideoLLM-online (arXiv 2406.11816), OVO-Bench (arXiv 2501.05510), StreamingBench (arXiv 2411.03628). Classic retrospective video analytics with ingest-time indexing, used directly as the closest systems lineage: Focus (OSDI 2018), Boggart (NSDI 2023), and others you find (e.g. on-camera storage with on-demand upload). Search 2025–2026: streaming video LLM memory and KV compression (e.g. Flash-VStream, Dispider, StreamMem, LiveVLM), multi-stream video LLM serving, long-video agentic retrieval, edge video query systems with camera-side buffers.

## Parameter anchors (section 4)
1. Cost to index one frame with a VLM (captioning tokens, prefill + decode) for Qwen2.5-VL-3B/7B on an L4 or the closest GPU; and with a cheap CNN/CLIP index as the classic alternative.
2. KV or embedding memory per stream-second for streaming VLM memory schemes (ReKV, Flash-VStream), quoted.
3. Question timing statistics in streaming benchmarks: how far back past-event questions reach, how they are distributed across time (skew), number per video (OVO-Bench, StreamingBench, AVA-100).
4. Event density heterogeneity across cameras and over time (e.g. Reducto's frame-filtering rates, surveillance dataset statistics).
5. Device-side ring buffer capacity (storage, bitrate) for phones, smart glasses and IP cameras; uplink rates (from D_A anchors or measurement papers).
6. Answer deadlines (TTFT) for interactive questions and plausible streams per edge GPU.

## Escape options to compute (section 5)
Recent-N only (SimpleStream), uniform indexing at a tuned rate, change-triggered indexing (Reducto-style) without cross-stream allocation, lazy pull only (no index), index everything on more GPUs (over-provision), cheap CNN/CLIP index + VLM at query time (Focus/Boggart lineage). For each: where it meets or misses "correct within deadline" for past-event and real-time questions. State the scale (streams, rates, model) where indexing contends with answering on one GPU, and where it does not.

## Feasibility to verify (section 6)
Licenses and downloads of AVA-100, OVO-Bench, StreamingBench and any multi-camera long-video dataset with questions; streaming VLM code (ReKV, Flash-VStream, VideoLLM-online) runnable on one L4; vLLM/SGLang for captioning throughput; GCP L4 price.

## Baselines (section 7)
SimpleStream, AVA (MIT code), ReKV-style retrieval, Reducto-style filter, Focus/Boggart-style cheap index, uniform indexing + EDF for questions; oracle with future questions.

## Premise test (section 8)
Start from I_claude RQ2 §10. One test with numbers: N concurrent long videos replayed as streams on one L4, measure (i) how skewed past-event questions are across streams and time, (ii) recall gap between uniform indexing and a question-oracle at equal GPU budget, (iii) whether lazy pull alone meets the deadline at realistic uplink rates, (iv) whether one L4 is saturated at the chosen scale. Kill conditions with numbers and reasons; GPU-hours and USD.
