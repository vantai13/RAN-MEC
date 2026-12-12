# Brief D_B: evidence dossier for RQ-B "SameCell" (12/12/2026)

Read `D_COMMON.md` first (in your folder); it defines the deliverables and rules. Read-only inputs: `inputs/` and `ideation/` (relevant sections: I_claude RQ3 "SameCell", I_gemini RQ2 "LoopGuard-RAN", I_codex RQ4 "AI-RAN accelerator budgets", and I_codex RQ2 "Quality under GPU interference" for the fallback scope). The ideation answers contain **unverified estimates** (e.g. "3 Mbps/UE takes ~0.38 ms L1 on 16 SMs", "cell-edge cameras impose 3–6× more LDPC cycles/Mbps"): verify each against a source or mark it ASSUMED; do not copy it as fact.

## The RQ (working statement, Claude's merge)
In AI-RAN, one cell-site GPU runs both the virtualized RAN uplink physical layer (L1: channel estimation, LDPC decoding) under a slot-level hard deadline and AI inference for applications. When the AI demand comes from cameras on the **same cell's uplink**, the same traffic that raises L1 decoding load also brings the frames to infer, so the two loads are correlated (endogenous), not independent as assumed by AI-RAN sharing systems evaluated with text LLM or synthetic co-tenants. **How should a co-scheduler set camera upload rates or configurations and GPU sharing across L1 and inference so that L1 keeps its tail deadline and on-time inference quality is maximized, compared with static partitioning plus strict L1 priority?** Fallback scope if L1 cannot be emulated credibly on our GPUs: the same question with a generic co-tenant (another inference tenant or a background job) whose load is correlated with the camera traffic.

## Closest prior to read in full
Beaver (arXiv 2610.02522), Eunoia (arXiv 2610.15404), ScaleRAN (arXiv 2610.23072), YinYangRAN (DOI 10.1109/INFOCOM52122.2024.10621380), R15-019 (arXiv 2602.23722), AoRA (DOI 10.1145/3718958.3750517; abstract only if paywalled), CloudRIC (paper and Zenodo 10.5281/zenodo.10691661 LDPC data), DecodeX (arXiv 2511.02952), Concordia (vRAN + ML co-location, SIGCOMM 2021, used directly as a classic baseline), Nuberu or other vRAN compute papers you find. Search 2025–2026: AI-RAN GPU sharing, vRAN + inference co-location, NVIDIA Aerial AI-RAN, O-RAN AI workloads on DU GPU, LDPC GPU decode latency.

## Parameter anchors (section 4)
1. L1 uplink GPU processing time per slot versus PRBs, MCS, TBS, number of layers and LDPC iterations (Aerial or cuPHY benchmarks, CloudRIC data, DecodeX, Sionna); and the L1 deadline (Beaver 1.5 ms p99.9 and its source).
2. Fraction of the GPU (SMs, memory bandwidth) that L1 needs at peak for 1–4 cells on GH200/H100/A100, and how it would scale to an L4 (state the scaling and mark ASSUMED where needed).
3. Uplink bitrate per camera stream for detection or VLM use (e.g. 2–8 Mbps), and how bitrate maps to PRBs and TBS at different SNR/MCS (3GPP TS 38.214 tables).
4. Inference cost per frame (YOLO-class detector and a small VLM) on L4.
5. Interference effects of co-located kernels (Beaver §3, YinYangRAN) and reconfiguration times (MIG 6.9 s vs MPS 0.266 s; CUDA green contexts).
6. Share of cell uplink traffic that cameras could plausibly represent (sources), which bounds the correlation.

## Escape options to compute (section 5)
Static SM/MPS partition sized for peak L1 + strict L1 priority; separate GPUs (over-provision) with transport cost; static low camera rate; admission control of cameras; EDF on the AI side only. Compute when each meets "L1 p99.9 within deadline and inference quality on time". State the load region where the correlation matters, and where it does not (e.g. L1 share too small to matter on the GPU).

## Feasibility to verify (section 6)
NVIDIA Aerial CUDA-Accelerated RAN supported GPUs and platforms (quote the official list; does it run on L4?); Sionna CUDA LDPC tutorial; OAI LDPC CUDA/T2 offload status; CUDA green contexts and MPS on L4 (MIG is not supported on L4: quote NVIDIA); srsRAN/OAI ZMQ to produce per-slot TBS/MCS logs; GCP L4 and A100/H100 spot availability and prices. Conclude whether a credible L1 proxy can be built on one L4 and what claim it supports; otherwise define the fallback scope precisely.

## Baselines (section 7)
Static partition + strict priority, Beaver (reimplementation scope), ScaleRAN-style slot cap, Eunoia-style protection, Concordia, SMEC on the AI side, a Pendulum-style L1-blind adapter as the naive combination, oracle over slot service and quality.

## Premise test (section 8)
Start from I_claude RQ3 §10, I_gemini RQ2 §10 and I_codex RQ4 §10. One test that measures, on one L4: how much camera bitrate changes L1 GPU demand (in SM-time and tail latency) at realistic MCS mixes, and whether a decision-time joint controller beats tuned static protection by a stated margin in on-time quality at ≤ 0.1% L1 deadline misses. Kill conditions with numbers and reasons; GPU-hours and USD.
