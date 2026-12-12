# Five candidate RQs for one long systems paper: shared uplink + shared edge GPU for video, frames and visual tokens

Independent answer to Brief I (Claude, written 11–12/12/2026). Inputs: only `inputs/` of this workspace and public web pages. Row IDs (S1-xxx, S2-xxx, S3-xxx, R15-xxx) refer to `inputs/merged.csv`. "E1–E5" refer to `inputs/PRIOR_EVIDENCE.md`. "L1–L8" refer to the limitation table in `inputs/SURVEY_REPORT.md` §4. Identifiers I opened during this session are listed in the final section; anything I could not open is marked UNVERIFIED where it is used.

## How I filtered ideas before writing

`PRIOR_EVIDENCE.md` removes two families of RQs: deadline misses alone (a static low bitrate plus drop-stale matched every adaptive controller, E1; any one of drop-stale, expired-job drop, EDF, static priority or per-UE round robin removed 89–93% of cross-user GPU harm, E2) and mobility with migrated state (stay-and-forward met the SLO in 21,600/21,600 instances, E4). What survives is the dimension those rules sacrifice and that was never measured: task quality at the deadline (E5). Every RQ below makes "requests meeting both the deadline and a quality target" (or quality at a fixed miss rate) the headline, and must beat the tuned simple rule on that metric. Each RQ also needs a reason why user *i*'s best decision depends on user *j*'s state through a resource that simple rules allocate blindly; identical users on one resource stay easy (E5).

Calculation facts I opened: Qwen2.5-VL-7B has 28 language layers, 4 KV heads, hidden size 3584 (head dimension 128), bf16 weights, 14-px vision patches with a 2×2 spatial merge and a temporal patch of 2 frames (Hugging Face `config.json`). So one visual token covers a 28×28-pixel block per pair of video frames, a 448×448 input gives 256 tokens, and KV costs 2 × 28 × 4 × 128 × 2 B = 56 KiB per token. The NVIDIA L4 has 24 GB, 300 GB/s, PCIe Gen4 x16, and 242 FP16 TFLOPS with sparsity, half (121) without (product page). Prefill compute uses the estimate 2 × parameters FLOPs per token with ≈7×10⁹ parameters. These are estimates; each premise test measures the real number.

---

## RQ1 · Coupled token budgets for multi-user edge VLM queries (working name: CoToken)

### 1. RQ statement
When many devices send video-question requests to one edge VLM over a shared 5G uplink, how should the system choose, per request, how many frames and at what resolution to send, and in what order to prefill them on the shared GPU, so that the fraction of requests meeting both a time-to-first-token (TTFT) deadline and a per-request accuracy target is maximized, given that one visual token costs uplink airtime and GPU prefill time at the same time and that the accuracy gain of a token differs across queries?

### 2. Setting and requirement
- **Application and users:** interactive video QA from phones, glasses or robots; S1-050 (arXiv 2609.13986, opened) serves phones, smart glasses and PCs from one runtime. 4–20 clients per cell: R15-019 (arXiv 2602.23722, opened) runs up to 20 concurrent inference clients on one AI-RAN GPU.
- **Deadline:** TTFT ≤ 1 s. S1-050 reports about 0.9–1.0 s to first VLM text over WebRTC; R15-019 uses 0.5 s and 1.0 s budgets (both abstracts opened). Confidence medium: achieved operating points, not a standard.
- **Quality:** per-request target accuracy, as in DemandToken's target-accuracy satisfaction (S1-049, arXiv 2612.12334, opened), on Video-MME or MMBench-Video (S3-096, S3-097).

### 3. Gap evidence
- **Empty cell:** C1 = VLM-LLM-video × C6 = radio-and-compute has 0 rows (`sparse_cells.md` §C1 × C6; SURVEY_REPORT L1: 0/12, 0/13 with the still-image VLM row). Confidence high for "not found in the sources checked".
- **Stated limitations:** ARMA leaves its VLM latency model (encoder + TTFT + words × TPOT) to future work (§9.1, PDF p.12, MATCH in `CLAUDE_CHECK_S1.md`). Pendulum names VLM generality and shows a demand curve for a Qwen3 vision-language model but no VLM evaluation (§VIII, p.9, MATCH).
- **Closest row's assumptions:** DemandToken (S1-049) is coded C7 = avg-rate, C8 = const, C11 = static; the coder notes that server time is subtracted or bounded and there is no serving queue or concurrent video stream (§III, §VII, pp.3–4, 9–12). R15-019 is compute-only with fixed MIG and no quality metric. ModServe (S1-046) has C7 = none.

### 4. Hardness source and why simple rules fail
**Source:** heterogeneity across requests plus two coupled bottlenecks. The same knob (frames × resolution) sets both uplink bytes and GPU prefill tokens, and the binding resource can flip between them (Pendulum's network–compute compensation, which its §VIII says also appears in VLM pipelines).

**Paper calculation (estimate).** A 16-frame query at 448×448 is 8 temporal pairs × 256 = 2,048 visual tokens. Prefill ≈ 2 × 7×10⁹ × 2,048 ≈ 2.9×10¹³ FLOP, i.e. about 0.24 s at the L4's 121 dense TFLOPS and about 0.5 s at 50% utilization. A 4-frame query at 224×224 is 2 × 64 = 128 tokens, 16× cheaper. On the uplink, S1-052 reports TextVQA image payloads of 63 kB (full) and 28 kB (its method) at equal accuracy; 16 such frames are 3.6–8.1 Mbit, which needs 5–12 Mbit/s if the upload must finish in 0.7 s of a 1 s budget. E1 measured that the weak-signal trace lacks 8 Mbit/s in 14.7% of 100 ms windows. So with 10 simultaneous high-demand requests the GPU capacity ratio inside a 1 s window is about 5 (10 × 0.5 s of prefill), and the uplink ratio exceeds 1 on any trace whose per-UE rate is near the E1 levels. With low-demand settings both ratios fall below 1. This is the regime where per-request choices matter. Confidence medium: the per-frame byte count at 448² and the real L4 utilization are to be measured.

**Why each simple rule fails (to be confirmed by the premise test):**
- *Static low configuration* (e.g. 4 frames, 224²) meets TTFT but cannot give tokens to queries that need them; in a bandwidth-only model DemandToken reaches about 78% target satisfaction against 65% for the best baseline at 60 MHz (+13 pp, abstract opened; §VII-D, Fig. 7 via S1 coding).
- *Drop stale frames:* a query is not a frame stream; dropping its late frames removes evidence without asking which query loses least.
- *EDF or expired-job drop:* orders requests but does not size them; with a 16× spread in prefill cost, one expensive request served first can push several cheap ones past TTFT, and dropping it wastes its uplink and partial prefill.
- *Static priority, equal or proportional share:* demand varies within a class; DemandToken's equal-allocation baseline is the bandwidth-only version of this failure.
- *Static MIG:* R15-019 keeps MIG fixed; YinYangRAN measured 6.9 s to reconfigure MIG against 0.266 s for MPS (S2-015 §III-D via `S2_REPORT.md`), too slow for 1 s demand.
- *Escape options:* on-device execution is multi-second (R15-019 abstract, opened); waiting violates TTFT; over-provisioning is the cost avoided; uniform degradation is the static rule.

### 5. Closest prior and assumption removed
| Work | Identifier | What it does | Assumption this RQ removes |
|---|---|---|---|
| DemandToken (S1-049) | arXiv 2612.12334 (opened) | query-conditioned visual-token demand + bandwidth allocation, multi-user | server time constant, no GPU queue, average-rate radio |
| ViTrail (S1-043) | arXiv 2601.21362 (opened) | one regional-resolution choice cuts both upload payload and ViT tokens | single user, single pipeline |
| ARMA (S1-016) | DOI 10.1145/3711875.3729139 (Crossref record opened; ACM page 403) | RAN–edge latency-budget split via E2 | dedicated edge, fixed per-model inference latency, CNN workload |
| ModServe (S1-046) | arXiv 2502.00937 (opened) | modality- and stage-aware LMM serving, 3.3–5.5× throughput on 128 GPUs | no radio, requests arrive already uploaded |
| R15-019 | arXiv 2602.23722 (opened) | VLM inference on AI-RAN with up to 20 clients | fixed MIG, latency only, one frame per request |

### 6. Key insight to measure first
Per query, accuracy over (frames, resolution) has a knee whose position differs across queries and is predictable at decision time from the question text and a thumbnail (DemandToken's training-free estimator is evidence on the bandwidth side). The system prices uplink airtime and GPU prefill time separately and spends tokens where marginal accuracy per priced cost is highest. **It breaks when** most queries saturate at a few frames, when one resource always binds (a single-resource scheduler then suffices), or when the demand estimate cannot rank requests.

### 7. Proposed system sketch
1. **Demand estimator** (edge, per request, ~10 ms; question text + thumbnail → accuracy curve over a small grid); must beat a per-category lookup table.
2. **Two-price budgeter** (edge, every 100 ms; predicted curves, app-measured per-UE uplink rate, GPU prefill queue, free KV blocks → frames, resolution and prefill slot per request; each price rises with its resource's backlog).
3. **Degrade-not-drop prefill scheduler** (GPU, per batch iteration): chunked prefill in deadline-weighted value order; a late request is cut to the frames already received instead of being dropped.
- **Not modified:** UE firmware (control is in the app), vendor gNB scheduler (an E2 priority hint on srsRAN is optional), VLM weights.

### 8. Experimental system without SDR hardware
- **Tier A (trace-driven simulator + measured L4 profiles):** per-query accuracy and prefill time of Qwen2.5-VL-3B/7B (AWQ) on Video-MME/MMBench-Video; uplink capacity from CellReplay (S3-086, NSDI '25) or E1 traces. Supports headroom and policy comparison.
- **Tier B (emulated RAN + real GPU):** srsRAN Project gNB + srsUE over ZeroMQ (the official tutorial connects three UEs through a GNU Radio broker and warns it is not scalable, opened) or the OAI RF simulator, feeding vLLM on the L4. Supports end-to-end feasibility, overhead and estimator accuracy. ZMQ has no fading, so channel dynamics stay trace-driven; claims about real PF grants under fading are out of reach.

### 9. Baseline ladder
Production default: PF uplink, vLLM FCFS continuous batching, 8 frames per query. Tuned simple rule (same tuning budget): best static (frames, resolution) per load + EDF + expired-request drop + drop-stale. Published, adapted: DemandToken allocation (no code found; reimplement) + EDF prefill as the naive decoupled combination; SMEC (code at github.com/smec-project, opened); ModServe-style stage-aware scheduling. Bounds: a decision-time joint optimizer and a hindsight MILP on the same profiles.

### 10. Premise test (≤ 1 day, one L4)
Profile 300 Video-MME/MMBench-Video questions × 12 configurations (frames ∈ {2,4,8,16} × three resolutions) on Qwen2.5-VL-3B: correctness and prefill time (≈3,600 runs). Replay 10 users with E1-type traces in Tier A. Written in advance: **kill if** (i) fewer than 30% of questions change correctness between the cheapest and richest configuration, or (ii) the hindsight joint optimizer beats the tuned simple rule by less than 5 pp of requests meeting both TTFT ≤ 1 s and correctness at every load point with capacity ratio 0.7–1.3, or (iii) the decoupled combination captures ≥ 80% of the joint optimizer's gain (then coupling is not the contribution).

### 11. Expected contributions and risks
Contributions: (1) a measurement of how often uplink versus GPU binds for multi-user VLM queries and how far per-query demand spreads; (2) the two-price budgeter; (3) degrade-not-drop prefill; (4) a srsRAN + vLLM prototype against the tuned EDF rule. Risks: binary, noisy correctness makes the knee hard to predict; offline clips differ from live camera queries; the decoupled baseline may capture most of the gain.

### 12. Scores
| Criterion | Score | Reason |
|---|---|---|
| Gap strength | 4 | 0/12 cell, two closest systems name VLM as future work, DemandToken has no GPU queue |
| Hardness | 3 | request heterogeneity is evidenced; coupling headroom over the decoupled rule is unproven |
| Feasibility | 4 | one L4, vLLM, public QA sets, traces; srsRAN ZMQ only for small UE counts |
| Impact and trend fit | 5 | edge LLM/VLM titles 7 → 23 → 50 (2024–2026, S3 trend proxy) |
| Publishability | 4 | system + measurement + prototype fits MobiSys/INFOCOM/TMC if coupling headroom holds |

---

## RQ2 · Shared indexing budget for many always-on camera streams that feed an edge VLM (working name: IndexShare)

### 1. RQ statement
When many always-on cameras feed one edge GPU that both builds a continuous index of each stream (captions, events, KV entries) and answers interactive questions about past events, how should the system split uplink and GPU budget across streams and over time, before it knows which questions will come, so that recall questions about past events are answered correctly within a TTFT deadline without starving real-time questions?

### 2. Setting and requirement
- **Application:** "what happened?" queries over continuous camera streams (site monitoring, glasses, robot fleets). AVA (S1-044, NSDI '26, page opened) builds Event Knowledge Graphs in near real time and answers by agentic retrieval; AVA-100 has 8 videos longer than 10 h and 120 annotated questions (abstract and MIT-licensed repo github.com/I-ESC/Project-Ava, opened).
- **Users:** 8–32 streams per edge GPU, swept to find the knee (R15-019: up to 20 clients on one GPU, opened; AITRAS: 100 streaming UEs, UNVERIFIED).
- **Deadline and quality:** TTFT ≤ 1 s (S1-050, opened); accuracy on backward-tracing questions, which OVO-Bench (CVPR '25, arXiv 2501.05510, opened) separates from real-time and forward-responding questions; StreamingBench (arXiv 2411.03628, opened) asks five questions per video at different times.

### 3. Gap evidence
- **Empty cells, both margins ≥ 3** (`sparse_cells.md` §C3 × C4): config, UL-radio-sched, bandwidth-share and admission-drop × memory-KV are all 0. Memory-KV appears in only three S1 rows (S1-021, S1-044, S1-046), none with radio coupling.
- **AVA (S1-044):** C7 = none; queries run over a store of video representations, with no joint scheduling of camera uplink and GPU queue (coder note, §4–7). **S1-050:** single session, no sweep of competing sessions (Experiments pp.5–9).
- **L2:** Pendulum §VIII p.9 leaves inference-latency control under background tasks to future work (MATCH); continuous indexing is such a background task.
- Coverage caveat: the VLM branch is not saturated (`SURVEY_REPORT.md` §9); confidence in the empty cells is medium.

### 4. Hardness source and why simple rules fail
**Sources:** (a) *timescale mismatch*: index work is spent per frame (seconds) while its value is realized only if a question about that moment arrives minutes or hours later; (b) *heterogeneity across streams*: event density differs across cameras and over time (Reducto drops a median 51–97% of frames for a fixed query without losing target accuracy, S1-011, DOI 10.1145/3387514.3405874, Crossref record opened; the 51–97% figure is from the S1 coding, §5, Table 1); (c) *contention on shared GPU state*: index building (prefill of visual tokens plus caption decoding) competes with interactive questions on the same GPU and KV memory; (d) *hidden information*: the camera sees scene change cheaply, the edge sees past questions and GPU load, the RAN sees neither.

**Paper calculation (estimate, to be measured).** Indexing 16 streams at 1 frame/s at 448² is 16 × 128 = 2,048 visual tokens/s, about 2.9×10¹³ FLOP/s for a 7B language model, i.e. 24% of the L4's 121 dense TFLOPS before the vision encoder and caption decoding. Decoding is memory-bound: a batched step reads all bf16 weights (about 15–16 GB) at 300 GB/s, so at least about 50 ms per step, at most about 20 steps/s shared by every caption stream and every answer. Raw history KV costs 128 × 56 KiB ≈ 7.3 MB per stream-second; the 6–8 GB left next to the weights hold 14–18 stream-minutes in total. Host-RAM tiering over PCIe (ReKV's approach) relaxes memory, so compute and decode steps likely bind first. An L4 thus approaches saturation near 16 streams at 1 frame/s with a 7B model. Confidence medium; the premise test measures the knee.

**Why each simple rule fails (or might not):**
- *Recent-N-frames, the strongest simple rule I found:* SimpleStream feeds only the most recent N frames to an off-the-shelf VLM and, with 4 frames, reaches 67.7% on OVO-Bench and 80.59% on StreamingBench, matching or beating published streaming models (arXiv 2604.02317, opened). **It dissolves the problem for real-time questions.** By construction it cannot answer about events older than its window, so the RQ is restricted to backward-tracing recall and SimpleStream is the baseline for real-time questions.
- *Static low configuration / equal or proportional share / static priority across streams:* the same index budget goes to a static hallway and a busy gate; dense streams lose events.
- *Drop stale frames:* old frames are the content to be recalled; freshness matters only for real-time questions.
- *EDF or expired-job drop:* serves interactive TTFT but says nothing about which past moments to index; dropping late index jobs creates silent holes in recall.
- *Static MIG between indexing and answering:* 6.9 s reconfiguration (YinYangRAN) cannot follow query bursts.
- *Escape options:* (i) **lazy pull** from a device ring buffer when a question arrives: 60 frames for "the last minute" at the 28–63 kB per image of S1-052 are 13–30 Mbit, i.e. 1.7–3.8 s at 8 Mbit/s (a rate the E1 weak-signal trace misses in 14.7% of 100 ms windows), beyond a 1 s TTFT, and questions after one incident contend for the same uplink; (ii) over-provisioned GPUs; (iii) host-RAM KV (fixes memory, not indexing compute). The system mixes eager low-fidelity indexing with lazy high-fidelity pulls.

### 5. Closest prior and assumption removed
| Work | Identifier | What it does | Assumption removed |
|---|---|---|---|
| AVA (S1-044) | usenix.org/conference/nsdi26/presentation/yan (opened) | near-real-time event graph per stream + agentic retrieval | frames are already at the edge; one stream's indexing cost is not traded against other streams or the uplink |
| ReKV | arXiv 2503.00540, ICLR '25 (opened) | streaming VideoQA; KV caches stored in RAM/disk and retrieved per query | single stream; all frames ingested at full fidelity |
| SimpleStream | arXiv 2604.02317 (opened) | recent-N-frames baseline | only recent context; no recall of older events |
| VideoLLM-online | arXiv 2406.11816, CVPR '24 (opened) | streaming dialogue at >10 FPS on an A100 for 5-min clips | one stream per GPU |
| vLLM / PagedAttention | arXiv 2309.06180, SOSP '23 (opened) | shared paged KV memory across requests | requests are short-lived; no session-long visual state, no uplink |

### 6. Key insight to measure first
Recall questions concentrate on a small fraction of stream-time (events), and a cheap on-device change score plus the history of past questions predicts which stream-time will be asked about, well enough to beat uniform indexing at equal GPU budget. **It breaks when** questions are uniform over time and streams (then uniform indexing is optimal), or when the change score is uninformative for open-ended questions (Reducto's evidence is for fixed queries).

### 7. Proposed system sketch
1. **On-device change scorer and ring buffer** (UE, per frame): frame-difference score and minutes of full-resolution frames kept locally; uploads a low-fidelity keyframe stream whose rate follows the score.
2. **Index budget allocator** (edge, every 1 s; scores, question log, GPU step utilization, interactive queue): sets per-stream indexing rate and fidelity by marginal predicted recall per GPU-second, with a floor reserved for answers.
3. **Query-time puller** (edge + UE, per question): finds candidate moments in the index and pulls only those full-resolution frames, ordered across UEs by deadline-weighted expected gain.
- **Not modified:** VLM weights, gNB scheduler, UE firmware (app-level buffer and scorer).

### 8. Experimental system without SDR hardware
- **Tier A:** replay long videos (AVA-100; OVO-Bench backward-tracing items) as N concurrent streams into Qwen2.5-VL-3B/7B (AWQ) on one L4, with question times from the benchmarks. Supports recall versus index budget and the knee in N.
- **Tier B:** keyframe uplink and pulls through CellReplay trace replay or srsRAN ZMQ (≤ 3 UEs). Supports end-to-end TTFT of pulls under contention.
- **Not supported:** event statistics of deployed cameras (benchmarks are curated), the main external-validity gap.

### 9. Baseline ladder
Production default: every stream indexed at a fixed rate, FCFS on the GPU. Tuned simple rule: SimpleStream for real-time questions + uniform indexing rate tuned per N + EDF for questions. Published, adapted: AVA (code, MIT), ReKV-style RAM/disk KV retrieval, Reducto-style on-camera filtering (code at github.com/reducto-sigcomm-2020/reducto per S1 artifact table) as the change scorer without cross-stream allocation. Bound: an oracle that knows the future questions and indexes only the asked moments at full fidelity under the same GPU budget.

### 10. Premise test (≤ 1 day, one L4)
Run 8 AVA-100 videos as 8 concurrent streams (time-compressed if needed) plus OVO-Bench backward-tracing items; measure the GPU budget needed by uniform indexing to reach the oracle's recall. Written in advance: **kill if** (i) uniform indexing at equal GPU budget is within 5 pp of the question-oracle on backward-tracing accuracy, or (ii) the measured L4 indexing throughput supports ≥ 32 streams at 1 frame/s with less than 50% GPU time (then there is no contention at realistic scale and over-provision is cheap), or (iii) lazy pull alone meets TTFT ≤ 1 s for ≥ 95% of questions at the E1 weak-signal rates.

### 11. Expected contributions and risks
Contributions: (1) a cost model and measurement of where continuous VLM indexing saturates an edge GPU; (2) evidence on how skewed recall questions are across streams and time; (3) an eager-low/lazy-high indexing system with a cross-stream allocator; (4) evaluation against SimpleStream and AVA. Risks: curated benchmarks may lack realistic temporal skew; many "streaming" questions concern the present; open-ended questions weaken change-score prediction; a multi-stream indexing system may exist outside the surveyed set.

### 12. Scores
| Criterion | Score | Reason |
|---|---|---|
| Gap strength | 4 | four memory-KV × radio/admission cells empty; AVA and ReKV are single-stream, no uplink |
| Hardness | 4 | timescale mismatch + cross-stream heterogeneity + background/foreground GPU contention; the strongest simple rule (SimpleStream) by construction cannot answer old-event questions |
| Feasibility | 4 | runs on one L4 with public long-video QA sets; radio part is trace-driven |
| Impact and trend fit | 5 | streaming VLMs, agentic video analytics (NSDI '26), edge LLM/VLM title growth |
| Publishability | 4 | a measurement-backed system with a clear simple-rule boundary; risk if question skew is weak |

---

## RQ3 · AI-RAN sharing when the AI demand comes from the same cell's uplink (working name: SameCell)

### 1. RQ statement
When camera or VLM inference for the UEs of a cell runs on the GPU that also decodes that cell's uplink (AI-RAN), both GPU demands grow with the same uplink bytes. Does slot-level elastic GPU sharing still raise AI quality at the frame deadline, and if not, what controller across camera configuration, GPU split and overflow to a backhaul MEC GPU maximizes task quality at the deadline without ever missing the L1 deadline?

### 2. Setting and requirement
- **Application and users:** multi-camera analytics or VLM queries from 10–30 UEs of a private 5G cell whose base-station GPU runs vRAN L1 and AI (R15-019: up to 20 inference clients with fixed MIG, opened; AITRAS Fig. 11: 100 UEs streaming, UNVERIFIED by me).
- **Requirements:** L1 uplink deadline 1.5 ms (Beaver, arXiv 2610.02522, opened); RAN uplink P99 under 3 ms in Eunoia's 27-cell setting (arXiv 2610.15404, opened); 100 ms frame deadline (SMEC, opened; E3); quality = mAP or VQA accuracy at the deadline.

### 3. Gap evidence
- `sparse_cells.md` §C1 × I2: det-seg-track × AI-RAN-GPU-share = 1 (S2-018, YOLO co-tenant), VLM × AI-RAN-GPU-share = 1 (R15-019), AR-XR × AI-RAN-GPU-share = 0. SURVEY L5 (medium confidence).
- `S2_REPORT.md` §4: no measurement combines multi-camera uplink contention, GPU contention with vRAN L1 and a quality-linked frame deadline; closest rows S2-016/017/018/061.
- The closest systems' AI demand is independent of RAN load: Llama-3.3-70B serving (Beaver), TimelyLLM/Llama (Eunoia) (abstracts opened), fixed-cadence robot replay (R15-019).

### 4. Hardness source and why simple rules fail
**Source:** *correlated contention on shared state with a timescale mismatch.* LDPC decode work grows with transport-block size and with decoder iterations at low SNR (the CloudRIC dataset characterizes LDPC decoding latency on CPU and a V100 GPU, DOI 10.5281/zenodo.10691661, opened); AI arrivals grow with the same delivered bytes. So the GPU capacity left for AI is lowest exactly when AI demand peaks. Slots are 0.5 ms, frames 33–100 ms, VLM answers about 1 s.

**Paper calculation.** In an open CUDA LDPC decoder of an OAI-derived tree, one transport block of 9 code blocks decodes in 133–255 µs on a GB10 against 744–1476 µs on CPU (duranta-project PR #664, opened; its relation to upstream OAI is not stated there). Several such blocks per 0.5 ms slot take a visible share of one GPU at peak uplink load. Beaver keeps p99.9 L1 latency at 1.467 and 1.426 ms against 1.5 ms while retaining 74% and 73% of LLM throughput relative to unconstrained serving (`CLAUDE_CHECK_S1.md`, MATCH): protecting the RAN costs about a quarter of AI throughput on its traces. If that cost peaks when camera demand peaks, elastic sharing recovers capacity mainly off-peak, when cameras need it least. Confidence medium; the L1 share on an L4 is the premise test.

**Why each simple rule fails (or wins):**
- *Static MIG:* sized for peak L1, and 6.9 s to reconfigure against 0.266 s for MPS (YinYangRAN, DOI 10.1109/INFOCOM52122.2024.10621380, Crossref opened; numbers via `S2_REPORT.md`).
- *Static priority to the RAN:* never misses L1 but starves AI exactly at correlated peaks (Eunoia's static-MPS comparison point). *Equal or proportional share* violates L1 at peaks.
- *EDF, expired-job drop, drop-stale:* waste less work but create no capacity; they drop the most frames when the most cameras see events.
- *Static low configuration at the cameras:* the strongest escape, since it cuts both L1 decode and AI work; its cost is quality, the metric of this RQ.
- *Overflow to a MEC GPU behind backhaul:* AoRA reports more than 30% lower transport latency for AI-on-RAN than for MEC (DOI 10.1145/3718958.3750517, Crossref opened; number via S2), so overflow costs slack but is an option the controller must use.
- **Honest assessment:** if the L1 share of one GPU is small (< 10%), the correlation does not matter, existing slot-level schedulers suffice, and the RQ dies.

### 5. Closest prior and assumption removed
Beaver (arXiv 2610.02522), Eunoia (arXiv 2610.15404), ScaleRAN (arXiv 2610.23072, opened), YinYangRAN (DOI above) and R15-019 (arXiv 2602.23722). Assumption removed: **AI demand is independent of RAN load** (LLM text serving, generic ML, fixed-cadence replay); also R15-019's fixed MIG and latency-only metric.

### 6. Key insight to measure first
L1 GPU time rises with uplink bytes and with low SNR, and AI arrivals rise with the same bytes, so AI capacity shortfalls are predictable one frame interval ahead from MAC state (issued grants, MCS) before the frames arrive. **Breaks when** the L1 share is small, when AI demand is not generated in-cell (low-byte VLM queries), or when several cells' loads average out on one GPU.

### 7. Proposed system sketch
1. **Grant-aware forecaster** (gNB side, per 10 ms; issued UL grants, MCS, TBS): predicts L1 GPU time and AI arrivals for the next frame interval.
2. **Demand shaper** (edge, per frame interval): lowers configuration first on cameras whose accuracy is least sensitive (Pendulum-style per-stream curves) and sends overflow to the MEC GPU when predicted slack covers the backhaul hop.
3. **Slot-level GPU guard** (GPU, per slot): an existing elastic SM-quota scheduler (Eunoia/ScaleRAN style) as the L1-safety layer; the contribution sits above it.
- **Not modified:** UE firmware, L1 kernels; the gNB MAC only exports grant information (E2 KPM-style or a local socket).

### 8. Experimental system without SDR hardware
OAI gNB + nrUE in RF-simulator mode with the CUDA LDPC decoder on the L4 (if it builds there; fallback: a synthetic decode kernel driven by CloudRIC decode-time profiles), YOLO or a 3B VLM on the same L4, camera UEs replaying BDD100K video. The RF simulator is not hard real time, so L1 misses are emulated from measured kernel times. Supports: correlation, AI quality per policy, overflow decisions. Not supported: claims for Aerial-class L1 on H200/GH200.

### 9. Baseline ladder
Production default: static RAN-priority MPS split + FIFO AI. Tuned simple rule: static camera bitrate tuned per load + EDF + expired-drop. Published, adapted: Eunoia/ScaleRAN-style slot-level elastic sharing with independent-demand assumptions (code not confirmed), Pendulum-style per-stream bitrate/model choice (no code found), R15-019 fixed MIG. Bounds: hindsight allocation over the same traces; "infinite MEC" overflow bound.

### 10. Premise test (≤ 1 day, one L4)
Measure L1 decode GPU time per 100 ms window against uplink bytes for 1–3 emulated UEs at full uplink load, extrapolate per-cell load with the CloudRIC profile, and correlate with frame arrivals. Written in advance: **kill if** the L1 decode share of the L4 at full single-cell uplink load is < 10%, or if the Pearson correlation between per-100 ms L1 GPU time and AI arrivals is < 0.3, or if the gain of elastic over static-priority sharing for correlated camera demand is within 20% of its gain for independent demand.

### 11. Expected contributions and risks
Contributions: (1) a measurement showing whether AI-RAN gains shrink when AI demand is generated in-cell; (2) a grant-aware forecaster; (3) a demand-side controller with MEC overflow. Risks: the GPU-LDPC path may not run on an L4 or in rfsim real time; ZMQ/rfsim UE counts are small; a reviewer may say production AI-RAN uses Aerial on H100-class GPUs, so the L4 shares are not representative.

### 12. Scores
| Criterion | Score | Reason |
|---|---|---|
| Gap strength | 4 | AI-RAN papers use independent LLM workloads; no camera-generated demand measured |
| Hardness | 3 | correlated contention is a real structure, but its size depends on an L1 share not yet measured |
| Feasibility | 2 | no Aerial; GPU LDPC on L4 + rfsim is unproven; results may not transfer to H200-class systems |
| Impact and trend fit | 5 | AI-RAN title count 0 → 1 → 4 (2024–2026) and AI-RAN Alliance activity (S3) |
| Publishability | 3 | strong story if the correlation is large; weak if it is a small-share effect |

---

## RQ4 · Carrying standardized per-frame slack across the RAN–edge boundary to degrade instead of drop (working name: SlackPass)

1. **RQ statement.** When the RAN and the edge GPU belong to different owners, can the per-frame remaining-time information that 5G already standardizes (UE Delay Status Report; PDU-set delay budget) let the GPU choose a cheaper model variant or resolution for frames with little slack, instead of dropping expired frames, and so raise task accuracy at an unchanged miss rate compared with drop-based rules?
2. **Setting and requirement.** Multi-camera analytics, 4–10 UEs (ARMA's 4-UE OTA testbed, Crossref record opened), 100 ms frame deadline (SMEC SLO, opened), accuracy = mAP/IoU at the deadline. Standards: DSR in TS 38.321 §5.4.9 (the ETSI PDF I opened lists "5.4.9 Delay status reporting"; its body text was not machine-readable, so the content is taken from `S3_STANDARDS.md`); PDU set/PSDB in TS 23.501 §5.7.7 (via `S3_STANDARDS.md`, not opened by me, UNVERIFIED).
3. **Gap evidence.** L6 (no prototype feeds DSR or PDU-set slack to a GPU scheduler; SMEC and ARMA use BSR or their own estimates, `S3_REPORT.md` §3); L8 (EDF/expired-drop appears as a baseline in 3/108 rows; `sparse_cells.md` §C6 × C15: radio-and-compute × EDF-or-deadline-drop = 0); E1 and E5 (drop-based rules win on misses, their quality cost was never measured); SMEC has no task-quality metric (`CLAUDE_CHECK_S1.md`, MATCH).
4. **Hardness and simple rules.** Source: heterogeneity of per-frame slack (HARQ retransmissions and grant timing differ per UE) and hidden information between owners. *Static low configuration* and *drop-stale* already meet the deadline (E1: 2.01% vs 2.68% misses on the weak-signal trace) at an unmeasured quality cost; *EDF/expired-drop* serves or discards whole frames; *static priority/equal share/MIG* ignore per-frame slack. **Honest weakness:** the escape option is cheap. A capture timestamp in the frame plus clock synchronization already tells the GPU each frame's age, and slack-driven model-variant switching exists at the GPU (Jellyfish adapts DNN variant and batch per client, R15-002, DOI 10.1007/s11241-024-09418-4, UNVERIFIED: publisher and Crossref returned redirect/429; Pantheon uses preemptible multi-exit models, R15-014, DOI 10.1145/3643832.3661878, UNVERIFIED). What standardized signals add is look-ahead: DSR describes data still in the UE buffer, i.e. frames that have not arrived yet. Whether that look-ahead is worth more than a few accuracy points is doubtful, so I rank this RQ low.
5. **Closest prior / assumption removed.** SMEC (deadline-only, estimates start time from protocol signals; code at github.com/smec-project, opened), ARMA (fixed inference latency per model), Jellyfish (per-client bandwidth traces, no shared MAC), ARISE (proactive arrival prediction for batching; DOI 10.1145/3643832.3661894, Crossref opened). Removed: "a late frame is either served at full cost or dropped".
6. **Key insight to measure.** The distribution of per-frame slack at GPU arrival is wide and partly predictable from DSR/BSR one frame interval ahead. Breaks when slack is nearly constant per UE (then per-UE static variants suffice).
7. **System sketch.** (a) Slack exporter at the gNB (per slot; DSR/BSR → remaining time per UE, over a local socket or E2); (b) variant planner at the edge (per frame; slack + content difficulty → model/resolution); (c) batch packer that groups frames of equal variant. Not modified: UE firmware (DSR is a standard MAC CE), model weights.
8. **Experiment without SDR.** srsRAN Project + srsUE over ZMQ (≤ 3 UEs per the official tutorial, opened) with a DSR/BSR export patch, if the srsRAN version supports DSR (unverified); otherwise trace-driven slack from EDAF/OAI per-packet uplink timestamps (arXiv 2401.09856, opened). YOLO variants on one L4; BDD100K video.
9. **Baselines.** PF + FIFO; tuned static configuration + drop-stale + EDF + expired-drop (E1/E2 winners); timestamp-based slack (no DSR) with the same variant planner; SMEC; Jellyfish (code at github.com/vuhpdc/jellyfish per the merged table); hindsight variant oracle.
10. **Premise test.** Replay E1 traces with per-frame slack; compute accuracy at equal miss rate for drop-stale+EDF versus a hindsight variant oracle and versus timestamp-only planning. **Kill if** the oracle gains < 3 mAP points over the tuned drop rule, or if timestamp-only planning reaches ≥ 80% of the DSR-informed gain.
11. **Contributions and risks.** A quality-at-deadline accounting of the simple rules; a standards-based slack path; a variant planner. Risk: the gain reduces to timestamps plus known variant switching.
12. **Scores.** Gap 3 (L6 is real but narrow); hardness 2 (timestamps are a cheap escape); feasibility 4; impact 3; publishability 2 (likely judged incremental over SMEC + Jellyfish).

---

## RQ5 · Phase-aware sharing for robot fleets that offload vision-language-action inference (working name: PhaseFleet)

1. **RQ statement.** When several robots offload VLA inference to one edge GPU over a shared uplink and can keep executing buffered action chunks open-loop, how should the system allocate uplink grants and GPU inference across robots whose need for a fresh action changes with hidden task phase (contact-rich manipulation versus transit), to maximize fleet task success?
2. **Setting and requirement.** 4–16 robots per cell. VLA models: OpenVLA, 7B parameters (arXiv 2406.09246, opened) and SmolVLA, whose asynchronous inference stack decouples action prediction from execution with chunked actions (arXiv 2506.01844, opened). Requirement: R15-019 uses robot frames at a 0.5 s cadence with 0.5 s and 1.0 s budgets (opened); quality = task success on LIBERO (130 tasks in 4 suites, arXiv 2306.03310, opened).
3. **Gap evidence.** `sparse_cells.md` §C1 × C6: teleop-vehicle × compute-only = 0 and × radio-and-compute = 0; §C1 × I2: teleop-vehicle × AI-RAN-GPU-share = 0. Only R15-019 offloads robot frames to a shared GPU, with fixed MIG and no task metric. An INFOCOM 2026 split-VLA proof of concept appears in the S3 trend list (dblp key conf/infocom/MajimaN26; dblp returned an access-denied page to me, UNVERIFIED).
4. **Hardness and simple rules.** Source: heterogeneity across users that changes over time and is hidden (phase is visible only to the robot), with contention on uplink and GPU. *Round robin/equal share* refreshes robots in transit as often as robots in contact; *static priority* cannot follow phase changes every few seconds; *EDF on chunk-exhaustion time* is the natural strong rule (serve the robot whose buffered actions run out first) and ignores that open-loop execution is safe in transit but risky in contact; *drop stale frames* fixes freshness, not who is refreshed; *static low configuration* may cut success in fine manipulation (unmeasured); *MIG per robot* wastes capacity. Escape options: longer action chunks (wait), slower robots (degrade), on-board small VLA (SmolVLA targets consumer GPUs). The escape may dissolve the problem if chunked open-loop execution is robust; the premise test checks that first.
5. **Closest prior / assumption removed.** R15-019 (fixed cadence, latency-only), SmolVLA async inference (single robot, local GPU), OpenVLA (single robot). Removed: "one robot per inference server and a fixed control cadence".
6. **Key insight to measure.** Success is sensitive to action staleness only in short phases, and those phases are predictable from cheap robot-side signals (gripper state, distance to target). Breaks when sensitivity is uniform over the episode.
7. **System sketch.** (a) Robot-side phase signal (per step, on robot); (b) edge refresh scheduler (per 50–100 ms; phase signals, chunk-exhaustion times, GPU queue) choosing which robots get inference and uplink priority; (c) adaptive chunk length per robot. Not modified: VLA weights, gNB scheduler (tier 1).
8. **Experiment without SDR.** LIBERO simulation of N robots on CPU, SmolVLA (or quantized OpenVLA) on one L4, uplink delay and loss from traces. Supports success-rate claims in simulation only; no physical-robot claims.
9. **Baselines.** Equal share; EDF on chunk exhaustion; fixed long chunks (escape); phase-oracle using privileged simulator state (bound).
10. **Premise test.** N = 8 LIBERO robots sharing an L4 throttled to a fixed inference rate; compare success under equal share, chunk-exhaustion EDF and the phase oracle. **Kill if** the oracle gains < 5 pp success over the better simple rule at a load where that rule loses ≥ 10 pp against unconstrained inference, or if doubling the chunk length loses < 3 pp (escape works).
11. **Contributions and risks.** Measured staleness sensitivity of VLA policies under shared offloading; a phase-aware scheduler. Risks: simulation-only success; VLA field moves fast, so robotics venues may already cover multi-robot serving; heavy simulation cost.
12. **Scores.** Gap 3 (empty cells, but the robotics literature was not surveyed); hardness 3 (EDF on chunk exhaustion may already be strong); feasibility 3; impact 4 (embodied AI over 6G); publishability 3.

---

## Ranking

| RQ | Gap | Hardness | Feasibility | Impact/trend | Publishability | Sum | Confidence in the key claim |
|---|---|---|---|---|---|---|---|
| RQ2 IndexShare | 4 | 4 | 4 | 5 | 4 | **21** | medium: SimpleStream's blind spot is certain; question skew across streams is unmeasured |
| RQ1 CoToken | 4 | 3 | 4 | 5 | 4 | **20** | medium: request heterogeneity is evidenced (DemandToken); coupling headroom is not |
| RQ3 SameCell | 4 | 3 | 2 | 5 | 3 | **17** | low–medium: depends on the L1 share of an L4 |
| RQ5 PhaseFleet | 3 | 3 | 3 | 4 | 3 | 16 | low: robotics literature not surveyed; chunking may dissolve it |
| RQ4 SlackPass | 3 | 2 | 4 | 3 | 2 | 14 | medium that it is weak: timestamps are a cheap escape |

**Integration angles, only where they add a capability.** LLM/VLM as the *workload* is essential to RQ1, RQ2 and RQ5. AI-RAN is essential to RQ3 only. 3GPP features (DSR, PDU set) are essential only to RQ4; an E2 priority hint is optional in RQ1. A digital twin adds a capability only in RQ3, as a narrow what-if forecaster of L1 GPU load one frame interval ahead. LLM as *controller* fits no per-frame or per-second loop here (S2-035 measured 384 ms for warm orchestration and uses the LLM to generate a fast classifier instead; ORCA takes about 33 s per feature-importance run); at most it could tune RQ2's policy weights at minute scale. RL is not justified in RQ1–RQ4, where a greedy marginal-value allocator is the natural heuristic to beat first; it is a candidate only for RQ5's refresh scheduler. World models have no measured closed-loop system in this domain (S2: 0 measured) and none of the RQs needs one.

## Top 3

**1. RQ2 IndexShare.** It beats RQ1 and RQ3 on hardness without parameter tuning. The strongest simple rule I found, SimpleStream (recent 4 frames), has a structural blind spot: it cannot answer about events older than its window, so the headroom on recall questions does not come from harsher parameters (E5). Contention arises at a plausible scale (my arithmetic puts an L4 near saturation around 16 streams at 1 frame/s with a 7B VLM), and all four hardness sources are present: a timescale mismatch between indexing and questions, heterogeneity across streams, background/foreground GPU contention (Pendulum's stated open problem), and information split between camera and edge. It runs on one L4 with public long-video QA sets. Its main risk, unrealistic question skew in curated benchmarks, is measurable in one day.

**2. RQ1 CoToken.** It fills the empty VLM × radio-and-compute cell most directly and answers the future-work sentences of the two closest real-RAN systems (ARMA §9.1, Pendulum §VIII). It beats RQ3 on feasibility (no GPU L1 needed) and its operating points (1 s TTFT, 4–20 clients) come from opened sources. It ranks below RQ2 because the decoupled combination (DemandToken-style uplink allocation + EDF prefill) may capture most of the gain; the premise test has an explicit kill condition for that. RQ1 and RQ2 share one testbed (vLLM on an L4 + uplink traces), so both premise tests fit in two days and the survivor becomes the one paper. I would not merge them: they target different question types and different simple-rule boundaries.

**3. RQ3 SameCell.** It has the strongest trend fit and the sharpest testable structural claim: AI-RAN sharing was evaluated with AI demand independent of RAN load, and camera workloads break that independence. If the correlation is large, the finding changes how AI-RAN schedulers should be evaluated, which is publishable even with a modest system. It ranks third on feasibility: without Aerial-class hardware the L1 side relies on a CUDA LDPC decoder in an OAI-derived tree on an L4 with emulated deadlines, and the effect size may not transfer to H200-class GPUs.

**What I would drop and why.** RQ4 SlackPass: its hidden-information argument collapses once frames carry capture timestamps, and slack-driven variant switching already exists at the GPU (Jellyfish, Pantheon); a reviewer would read it as SMEC + Jellyfish. RQ5 PhaseFleet goes on hold: its empty cells come from a survey that did not cover robotics venues, and action chunking may remove the headroom; it deserves one LIBERO check only if RQ1 and RQ2 both die. I did not write up four directions the inputs already rule out: uplink rate adaptation for misses (E1), cross-user GPU harm under FIFO (E2), mobility with migrated state (E4), and a digital twin as the research question itself (no evidence that prediction fidelity is the bottleneck here).

## Identifiers opened in this session

Opened (abstract page, official page, Crossref record or repository): arXiv 2612.12334 (DemandToken), 2602.23722 (R15-019), 2610.02522 (Beaver), 2610.15404 (Eunoia), 2610.23072 (ScaleRAN), 2502.00937 (ModServe), 2609.13986 (S1-050), 2601.21362 (ViTrail), 2605.02218 (CoVSpec), 2503.00540 (ReKV), 2406.11816 (VideoLLM-online), 2309.06180 (vLLM), 2604.02317 (SimpleStream), 2501.05510 (OVO-Bench), 2411.03628 (StreamingBench), 2409.12191 (Qwen2-VL, abstract only), 2406.09246 (OpenVLA), 2506.01844 (SmolVLA), 2306.03310 (LIBERO), 2401.09856 (EDAF); usenix.org NSDI '26 pages of SMEC (zhang-xiao) and AVA (yan); Crossref records for DOIs 10.1145/3711875.3729139 (ARMA), 10.1109/INFOCOM59046.2026.11571217 (Pendulum), 10.1109/PERCOMWORKSHOPS65533.2025.00079 (EdgeSync), 10.1145/3643832.3661894 (ARISE), 10.1109/INFOCOM52122.2024.10621380 (YinYangRAN), 10.1145/3718958.3750517 (AoRA), 10.1145/3387514.3405874 (Reducto); Zenodo 10.5281/zenodo.10691661 (CloudRIC LDPC decoding data); Hugging Face `Qwen/Qwen2.5-VL-7B-Instruct/config.json`; NVIDIA L4 product page; srsRAN Project srsUE/ZMQ tutorial; github.com/smec-project; github.com/I-ESC/Project-Ava; github.com/duranta-project/openairinterface5g PR #664; ETSI PDF of TS 38.321 V19.2.0 (outline only).

UNVERIFIED (could not open): DOI 10.1007/s11241-024-09418-4 (Jellyfish; redirect to login, Crossref 429), DOI 10.1145/3643832.3661878 (Pantheon; not attempted after rate limits), dblp conf/infocom/MajimaN26 (access denied), the SoftBank AITRAS white paper (S3-043), TS 23.501 (S3-031), OAI GitLab MR !1257 (429). Numbers attributed to papers that I did not open in full come from the coded rows and lane reports in `inputs/`, with the locator given there; no number in this file was produced by running an experiment.
