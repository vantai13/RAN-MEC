# Brief D_A: evidence dossier for RQ-A "CoToken" (12/12/2026)

Read `briefs/D_COMMON.md` first (copied into your folder as `D_COMMON.md`); it defines the deliverables and rules. Read-only inputs: `inputs/` (survey synthesis, 211-row table, lane reports, prior evidence, system checks) and `ideation/` (three independent ideation answers; the relevant sections are I_claude RQ1 "CoToken", I_codex RQ1 "Evidence budgets for live video QA", I_gemini RQ1 "TokenSlack"). Lane folder: this folder; PDFs in `pdfs/`.

## The RQ (working statement, Claude's merge)
Many devices (phones, glasses, cameras, robots) send video questions to one edge VLM over a shared 5G uplink. Per request, the system chooses which frames, how many and at what resolution (hence how many visual tokens), when to upload them, and when to prefill them on the shared GPU. One visual token costs uplink airtime and GPU prefill time at once. The accuracy gain of extra tokens differs strongly across questions. GPU service time varies with tokens, answer length, continuous batching and KV memory. **Can a joint budget across uplink and GPU raise the fraction of requests that are both correct and within the time-to-first-token (TTFT) deadline, over a tuned decoupled design (radio-side demand-aware allocation + EDF/expired-drop prefill) at the same resources?**

## Closest prior to read in full (and quote out-of-scope sentences)
DemandToken (arXiv 2612.12334), ViTrail (arXiv 2601.21362), ARMA (DOI 10.1145/3711875.3729139, §9.1), Pendulum (DOI 10.1109/INFOCOM59046.2026.11571217, §VIII), ModServe (arXiv 2502.00937), R15-019 (arXiv 2602.23722), Artic (arXiv 2602.12641), SimpleStream (arXiv 2604.02317), LiveVLM (arXiv 2609.13986), AVA (NSDI 2026). Then search for 2025–2026 work on: multi-user wireless VLM inference with token or resolution control; visual token pruning or merging at the server (FastV, VisionZip, etc.) as a GPU-only escape; VLM serving schedulers with prefill/decode disaggregation or chunked prefill for multimodal requests; joint communication–computation for multimodal LLM at the edge.

## Parameter anchors (section 4 of the dossier)
1. Visual tokens per frame as a function of resolution and frame count for Qwen2.5-VL (3B/7B) and one other open VLM (e.g. InternVL or LLaVA-OneVision); quote the model card or config.
2. Prefill throughput (tokens/s) and TTFT for these models on an NVIDIA L4 (or the closest GPU with a stated scaling), under vLLM or SGLang, single request and under concurrency; quote benchmark sources. If none exist for L4, mark ASSUMED and give the scaling used.
3. Encoded bytes per frame at 224², 448², 672² (JPEG and H.264/HEVC intra), from papers or datasets.
4. Per-UE 5G uplink rates for mid-band cells (median and tail), from measurement papers 2022–2026 and from CellReplay traces.
5. Accuracy versus frames and resolution per question category on Video-MME, MVBench, OVO-Bench or similar, as reported in papers (quote tables); the spread across categories is the heterogeneity evidence.
6. TTFT deadlines for interactive VLM use (sources), and realistic concurrent users per cell and per edge GPU.

## Escape options and simple rules to compute on paper (section 5)
Static low configuration (one frames×resolution for all), static per-category configuration, EDF + expired-request drop at the GPU, DemandToken-style radio-only allocation + default vLLM FCFS, GPU-only token pruning with fixed upload, over-provisioning (second GPU, more bandwidth), on-device small VLM. For each: where it meets or misses "correct and within TTFT", using the anchors. State the load region (capacity ratio inside the TTFT window on uplink and on GPU) where neither resource is idle and requests differ.

## Feasibility to verify (section 6)
vLLM or SGLang support for Qwen2.5-VL on one L4 (24 GB), AWQ/FP8 options, chunked prefill support for multimodal inputs; srsRAN Project + srsUE ZMQ multi-UE limits (official docs), OAI RF simulator multi-UE; CellReplay trace availability and license; Video-MME/OVO-Bench licenses and download; current GCP on-demand L4 price (g2-standard-8) and Kaggle T4 limits.

## Baselines (section 7)
DemandToken (code?), SMEC (github.com/smec-project), ModServe, SimpleStream (code), Artic (code), vLLM default scheduler, a tuned static rule. Say which can be faithfully reimplemented.

## Premise test (section 8)
Start from the two drafts in the ideation files (I_claude RQ1 §10, I_codex RQ1 §10) and make one test: profile N questions × a configuration grid on Qwen2.5-VL-3B (correctness, prefill time, bytes), then replay K users with uplink traces in a trace-driven simulator. Kill conditions written in advance must include: (i) too few questions change correctness across configurations; (ii) the hindsight joint optimizer beats the tuned simple rule by less than a stated margin in the load region where both resources bind; (iii) the decoupled combination captures most of the joint gain. Propose concrete numbers with reasons, and the GPU-hours and USD.
