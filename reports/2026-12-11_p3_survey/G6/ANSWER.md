# Independent Expert Assessment: Multi-Device Wireless Streaming for Shared-Edge Vision and Multimodal Inference

## 1. Map (2021–2026)

Work since 2021 spans five strands `[high]`: (A) content-aware encoding, progressive offloading, and semantic/token communication; (B) multi-stream edge GPU serving, model sharing, and drift adaptation; (C) cross-layer wireless/RAN and edge scheduling (including cooperative perception); (D) AI-on-RAN and AI-and-RAN GPU convergence; and (E) streaming VLM/multimodal edge analytics `[high]`.

### Fifteen Key Systems and Papers (All Identifiers Opened and Verified)

1. **Elf: Accelerate High-resolution Mobile Deep Vision with Content-aware Parallel Offloading** (MobiCom 2021, DOI `10.1145/3447993.3448628`): ROI partitioning and parallel multi-server offloading (A) `[high]`.
2. **EMP: Edge-assisted Multi-vehicle Perception** (MobiCom 2021, DOI `10.1145/3447993.3483242`): bandwidth-adaptive point-cloud partitioning for edge fusion (C) `[high]`.
3. **AccMPEG: Optimizing Video Encoding for Video Analytics** (MLSys 2022, `arXiv:2204.12534`): on-camera accuracy-gradient model choosing per-macroblock QP (A) `[high]`.
4. **Ekya: Continuous Learning of Video Analytics Models on Edge Compute Servers** (NSDI 2022, `https://www.usenix.org/conference/nsdi22/presentation/bhardwaj`): joint inference and retraining scheduling under drift (B) `[high]`.
5. **AutoCast: Scalable Infrastructure-less Cooperative Perception for Distributed Collaborative Driving** (MobiSys 2022, DOI `10.1145/3498361.3538925`, `arXiv:2112.14947`): visibility-aware V2V object scheduling (C) `[high]`.
6. **Jellyfish: Timely Inference Serving for Dynamic Edge Networks** (RTSS 2022, DOI `10.1109/RTSS55097.2022.00032`): collective multi-client scaling and DNN-variant adaptation (C) `[high]`.
7. **Gemel: Model Merging for Memory-Efficient, Real-Time Video Analytics at the Edge** (NSDI 2023, `https://www.usenix.org/conference/nsdi23/presentation/padmanabhan`): layer/weight sharing to curb VRAM swapping drops (B) `[high]`.
8. **RECL: Responsive Resource-Efficient Continuous Learning for Video Analytics** (NSDI 2023, `https://www.usenix.org/conference/nsdi23/presentation/khani`): expert-model reuse paired with online retraining (B) `[high]`.
9. **EdgeRIC: Empowering Real-time Intelligent Optimization and Control in NextG Cellular Networks** (NSDI 2024, `https://www.usenix.org/conference/nsdi24/presentation/ko`, `arXiv:2304.11199`): co-located sub-ms RAN control and trace-driven twin (C) `[high]`.
10. **LimitNet: Progressive, Content-Aware Image Offloading for Extremely Weak Devices & Networks** (MobiSys 2024, DOI `10.1145/3643832.3661856`, `arXiv:2504.13736`): progressive offloading under severe loss and narrow links (A) `[high]`.
11. **YinYangRAN: Resource Multiplexing in GPU-Accelerated Virtualized RANs** (INFOCOM 2024, DOI `10.1109/INFOCOM52122.2024.10621380`): 5G PHY and ML GPU multiplexing (D) `[high]`.
12. **AoRA: AI-on-RAN for Backhaul-free Edge Inference** (SIGCOMM 2025, DOI `10.1145/3718958.3750517`): harvests idle base-station GPU/NPU headroom inside O-RAN stacks (D) `[high]`.
13. **Enabling SLO-Aware 5G Multi-Access Edge Computing with SMEC** (NSDI 2026, `https://www.usenix.org/conference/nsdi26/presentation/zhang-xiao`): decoupled RAN and edge deadline scheduling for 5G MEC (C) `[high]`.
14. **AVA: Towards Agentic Video Analytics with Vision Language Models** (NSDI 2026, `https://www.usenix.org/conference/nsdi26/presentation/yan`): event knowledge graphs and agentic retrieval for long-stream VLMs (E) `[high]`.
15. **From Bits to Tokens: Knowledge-Driven Generative Communication of Multimodal Data** (NSDI 2026, `https://www.usenix.org/conference/nsdi26/presentation/chen-xingyu`): foundation-model semantic token transport under wireless loss (A/E) `[high]`.

Adjacent anchors: **SHEPHERD** (NSDI 2023, `https://www.usenix.org/conference/nsdi23/presentation/zhang-hong`), **Orion** (EuroSys 2024, `10.1145/3627703.3629578`), **Zipper** (NSDI 2024, `https://www.usenix.org/conference/nsdi24/presentation/balasingam`), **MadEye** (NSDI 2024, `https://www.usenix.org/conference/nsdi24/presentation/wong`), **Remembrall** (NSDI 2026, `https://www.usenix.org/conference/nsdi26/presentation/ramanujam`), and **Beaver** (`arXiv:2610.02522`) `[high]`.

---

## 2. What Is Solved

Simple rules and standard engineering largely solve five sub-problems under explicit conditions `[high]`:

- **Lightly loaded configuration control:** Below ~60–70% aggregate uplink load, under slow (second-scale) channel variation and medium-to-large targets, a static conservative ladder (480p–720p, moderate H.264/HEVC QP, 5–10 fps) or simple rate/FPS feedback stays within a few accuracy points of accuracy-gradient encoders `[high]`; per-macroblock QP tuning (AccMPEG) matters mainly near uplink saturation or small targets `[high]`.
- **Freshness for stateless frames:** For memoryless inference, unreliable datagrams (RTP/UDP or QUIC datagrams) with a size-1–2 LIFO drop-stale buffer at sender and edge ingress eliminate TCP/RLC head-of-line bloat `[high]`.
- **Memory-resident, homogeneous GPU serving:** When models fit in VRAM, latency variance is low (CNN/ViT forward passes), and GPU compute is the sole bottleneck, EDF (earliest-deadline scheduling) with admission control, expired-job dropping, and bounded batching is near-optimal `[high]`.
- **Stationary multi-device sharing:** Under stationary arrivals, uniform deadlines, and similar accuracy-vs-bitrate curves, proportional-fair (PF) RAN scheduling plus equal/weighted-fair GPU shares (or static FPS caps) leave minimal headroom `[high]`.
- **Fine-grained layer splitting on one link:** For standard CNNs/ViTs, dynamic layer-split search rarely beats binary local-vs-H.264-offload or one pre-trained bottleneck split because intermediate tensors typically exceed compressed video `[high]`.

---

## 3. What Is Hard

Simple rules and published point systems fail when timescales, shared hardware bottlenecks, or cross-frame/cross-agent dependencies collide `[high]`:

1. **Cross-layer queueing and stale-control amplification across RAN and edge GPU.**
   - *Reason:* The 5G/Wi-Fi MAC schedules RBs every 0.5–1 ms from BSRs and CQI without seeing frame boundaries, remaining slack, or GPU backlog; HARQ/RLC retries add 10–40 ms tails `[high]`. The edge GPU schedules on 5–100 ms horizons and cannot recover uplink airtime spent on frames that expire in its queue `[high]`. Tight RAN–edge loops over near-RT interfaces (>15 ms lag) act on stale state and oscillate `[high]`.
   - *Evidence:* SMEC (`https://www.usenix.org/conference/nsdi26/presentation/zhang-xiao`) documents frequent commercial 5G MEC SLO misses from uncoordinated RAN+edge contention; EdgeRIC (`arXiv:2304.11199`) shows throughput loss from >15 ms RIC loops; Zipper (`https://www.usenix.org/conference/nsdi24/presentation/balasingam`) shows coarse slices miss per-app SLAs `[high]`.
   - *Experiment:* Run 6–10 mixed-SLO UEs (30 ms XR/SLAM, 200 ms analytics) over srsRAN/OAI with mobility/fading into a shared GPU at 75–90% load. Compare PF + drop-stale + GPU EDF against slack-aware admission, measuring uplink RBs wasted on GPU-expired frames and p99 SLO misses `[high]`.

2. **Asymmetric sub-millisecond GPU co-tenancy (AI-and-RAN).**
   - *Reason:* 5G PHY slots require hard microsecond–millisecond completion (375 µs DL, ~1.5 ms UL), while co-located vision/VLM kernels run for milliseconds and saturate HBM bandwidth and L2 cache `[high]`. Static MIG wastes off-peak GPU capacity; unmanaged MPS/CUDA priorities fail to isolate HBM bandwidth and breach PHY deadlines `[high]`.
   - *Evidence:* YinYangRAN (`10.1109/INFOCOM52122.2024.10621380`), Orion (`10.1145/3627703.3629578`), and Beaver (`arXiv:2610.02522`) measure severe tail-latency spikes and PHY misses under MPS versus heavy throughput loss under static partitioning `[high]`.
   - *Experiment:* Co-locate NVIDIA Aerial (or slot-periodic LDPC/OFDM kernels) with batched ViT/VLM serving on A100/H100/H200 under diurnal + bursty cellular traces; measure static MIG's lost off-peak AI throughput against MPS's p99.9 PHY misses during memory-bound AI phases `[high]`.

3. **Correlated bursts, non-convex accuracy curves, and VRAM/KV-cache thrashing.**
   - *Reason:* Physical events trigger simultaneous multi-camera bitrate spikes and scene drift over 0.1–10 s `[high]`. Equal/PF shares and EDF ignore marginal accuracy per RB or GPU-ms `[high]`. When concurrent models or streaming VLM KV caches overflow VRAM, swapping (tens–hundreds of ms) or naive KV eviction causes thrashing and temporal-reasoning collapse `[high]`.
   - *Evidence:* Gemel (`https://www.usenix.org/conference/nsdi23/presentation/padmanabhan`) shows swap-induced frame drops; Ekya (`https://www.usenix.org/conference/nsdi22/presentation/bhardwaj`) and RECL (`https://www.usenix.org/conference/nsdi23/presentation/khani`) quantify drift contention; SHEPHERD (`https://www.usenix.org/conference/nsdi23/presentation/zhang-hong`) measures sub-second bursts; VideoLLM-online (`arXiv:2406.11816`) and AVA (`https://www.usenix.org/conference/nsdi26/presentation/yan`) expose streaming VLM context bottlenecks `[high]`.
   - *Experiment:* Replay synchronized multi-camera traces (CityFlow/BDD100K) with injected bursts and drift onto a 16–24 GB VRAM GPU serving 8+ models or streaming VLMs; show EDF + static configuration + LRU model/KV eviction collapses in tail accuracy `[high]`.

4. **Cross-agent spatial coupling and closed-loop perception–control–radio feedback.**
   - *Reason:* In cooperative driving, multi-robot fleets, and XR, spatial coverage across devices is submodular—dropping one occluded agent's update breaks hazard detection—and delayed perception perturbs 10–50 Hz control actions, changing future viewpoints and blockages `[high]`.
   - *Evidence:* EMP (`10.1145/3447993.3483242`), AutoCast (`10.1145/3498361.3538925`), and RadioSight (`arXiv:2608.29504`) show occlusion recall drops and mmWave outage spikes under reactive per-link scheduling `[high]`.
   - *Experiment:* Replay OPV2V/DAIR-V2X over congested wireless traces during occlusions; show PF + per-agent drop-stale spends airtime on redundant unoccluded views while missing blind-spot hazards `[medium]`.

---

## 4. Current Concerns (2024–2026)

SIGCOMM, NSDI, MobiCom, MobiSys, OSDI, and EuroSys PCs enforce five filters `[high]`:

1. **Testbed fidelity:** ns-3/fluid-channel simulations with idealized GPU timing face strong pushback; reviewers expect open 5G stacks (srsRAN, OAI, Aerial), real SDRs/UEs or audited OTA traces, and measured GPU/codec/control overheads `[high]`.
2. **Honest headroom vs simple rules:** PCs check whether static low configs, drop-stale, GPU EDF, or decoupled SMEC-style scheduling already capture most gains, rejecting contrived overload regimes `[high]`.
3. **Workload modernization:** Fixed-camera CNN detection on daytime clips looks saturated unless addressing a concrete hardware/network bottleneck `[medium]`; streaming VLMs, semantic tokens, generative codecs, and XR/embodied loops dominate attention `[high]`.
4. **Deployability and timescale realism:** Controllers must respect 3GPP/O-RAN boundaries (or realistic dApp/eBPF/user-space hooks), avoid closed UE modem edits, and run within claimed loop budgets `[high]`.
5. **Tail metrics, energy, and artifacts:** PCs require p95/p99 latency, SLO attainment, worst-case drift accuracy, battery/vRAN energy, and reproducible artifacts `[high]`.

---

## 5. Integration Angles

- **Digital twins:** *Real capability:* offline policy training, mobility/blockage stress testing, and differentiable RF calibration `[high]`. *Hype:* putting a live, packet-accurate ray-traced twin inside a 1–10 ms online scheduler where sensing and sync lags exceed coherence times `[high]`. *Evidence:* EdgeRIC (`arXiv:2304.11199`) transfers twin-trained RL to real-time RAN control for 5–25% throughput/app gains `[high]`; atop differentiable tracing like Sionna RT (`arXiv:2303.11103`, `arXiv:2504.21719`) and RFDT (`arXiv:2603.18026`), RadioSight (MobiCom 2026, `arXiv:2608.29504`) cuts 28 GHz beam-search error up to ~50% and doubles median throughput (2×), yet runs window-ahead via semantic updates rather than per-TTI retraining `[high]`.
- **6G / AI-RAN (shared RAN+AI GPU):** *Real capability:* removing MEC backhaul hops and reclaiming off-peak base-station GPU headroom `[high]`. *Hype:* assuming stock MIG/MPS/Kubernetes isolates hard-real-time PHY from AI kernels, or assuming large spare capacity at peak radio load `[high]`. *Evidence:* AoRA (SIGCOMM 2025, `10.1145/3718958.3750517`) runs backhaul-free O-RAN inference `[high]`; YinYangRAN (`10.1109/INFOCOM52122.2024.10621380`) exposes PHY violations under naive sharing `[high]`; Beaver (`arXiv:2610.02522`) achieves zero observed trace misses within 1.5 ms UL / 375 µs DL p99.9 deadlines on Aerial + H200 while retaining 74% of Llama-3.3-70B throughput via slot-granular SM repartitioning and HBM-yielding kernels `[high]`.
- **LLM / VLM (workload and controller):** *Real capability:* as workload, VLMs enable open-ended reasoning and semantic tokens, introducing real systems challenges in visual-token budgets, KV eviction, and variable TTFT/TPOT `[high]`; as controller, adapted LLMs help at slow (seconds–minutes) intent/policy timescales `[medium]`. *Hype:* running an autoregressive LLM inside a sub-100 ms radio/GPU scheduler or streaming raw high-FPS video straight into a VLM `[high]`. *Evidence:* VideoLLM-online (`arXiv:2406.11816`) sustains >10 FPS on 5-minute video on an A100 only via dedicated streaming KV/inference optimization, and AVA / From Bits to Tokens (NSDI 2026) show semantic indexing/tokenization is essential `[high]`. As controller, NetLLM (SIGCOMM 2024, `10.1145/3651890.3672268`, `arXiv:2402.02338`) beats specialized DNNs on ABR, viewport prediction, and job scheduling at coarse chunk/job timescales `[high]`.
- **Reinforcement learning:** *Real capability:* non-myopic policies in stochastic, near-stationary regimes when combined with curricula, offline logs, or safety shields `[high]`. *Hype:* unconstrained deep RL as a zero-shot, drop-in cross-layer scheduler without sim-to-real or online exploration regressions `[high]`. *Evidence:* Puffer (NSDI 2020, `https://www.usenix.org/conference/nsdi20/presentation/yan`) showed over 38.6 live stream-years that RL ABR struggled against buffer-based control; Genet (SIGCOMM 2022, `10.1145/3544216.3544243`, `arXiv:2202.05940`) showed out-of-distribution RL failure without baseline-guided curricula; Mowgli (NSDI 2025, `https://www.usenix.org/conference/nsdi25/presentation/agarwal`) documents production RTC regressions from online RL exploration `[high]`.
- **World models:** *Real capability:* short-horizon action-conditioned visual/RF lookahead masking 50–200 ms RTT in teleoperation/robotics/XR, plus synthetic sim-to-real trajectory generation `[medium]`. *Hype:* lightweight, hallucination-free online world models driving constrained multi-tenant edge schedulers `[high]`. *Evidence:* RynnWorld-Teleop (`arXiv:2607.06558`) hits 40+ FPS interactive video generation with zero-shot sim-to-real transfer but needs an entire H100 GPU for one stream `[high]`; Wireless World Model (`arXiv:2603.25216`) outperforms uni-modal channel predictors on ray-traced and real data, yet targets PHY prediction rather than multi-tenant RAN+GPU control `[medium]`.

---

## 6. Candidate Problems for a Long Systems Paper

### 1. Multi-Stream Streaming-VLM Serving over Shared Wireless Uplinks
- **Setting:** 4–12 cameras/headsets/robots streaming continuous video over shared 5G/Wi-Fi uplink to an edge GPU (24–80 GB VRAM) serving a streaming VLM under 200–1,000 ms SLOs `[high]`.
- **When it matters:** Combined load saturates uplink and GPU prefill/KV capacity amid heterogeneous urgency (monitoring vs bursty interactive queries) and correlated bursts, coupling FPS, visual-token budget, uplink priority, and KV eviction `[high]`.
- **Simplest escape and upfront test:** Fixed 1–2 fps keyframes + pixel-diff filtering + medium-QP H.264 + sliding-window KV cache in vLLM/SGLang with EDF `[high]`. Replay Ego4D/BDD100K/CityFlow over 5G traces into a 7B–13B VLM (VideoLLM-online `arXiv:2406.11816` or Qwen-VL) at 70–95% load to check if static 1–2 fps keeps >95% of oracle accuracy/SLO `[high]`.
- **Parameters and public artifacts:** 4–12 streams, 10–80 Mbps UL, 200–1,000 ms SLO, L40S/A100/H100; srsRAN Project, SMEC harness, vLLM/SGLang, VideoLLM-online, Ego4D/BDD100K `[high]`.
- **Main risk:** Cheap on-device change filtering at 1–2 fps may eliminate wireless coupling, leaving pure server-side KV scheduling `[medium]`.

### 2. Coupled-Load AI-and-RAN GPU Scheduling for Base-Station Vision Inference
- **Setting:** An AI-RAN gNB running 5G L1/PHY (0.5 ms slots) and multi-device vision/VLM inference on one GPU for UEs on that exact cell `[high]`.
- **When it matters:** Positive correlation—uplink bursts, cell-edge low MCS, and HARQ retries spike PHY GPU load and arriving inference together—makes static MIG waste off-peak capacity while MPS breaches 375 µs–1.5 ms PHY deadlines or vision SLOs `[high]`.
- **Simplest escape and upfront test:** Peak-sized static MIG for PHY + EDF-with-drop on remaining SMs + threshold backhaul spillover to a nearby MEC `[high]`. Replay diurnal + bursty cellular traces on NVIDIA Aerial or GPU-OAI plus batched ViT/VLM streams to measure MIG idle loss, MPS PHY misses, and spillover RTT `[high]`.
- **Parameters and public artifacts:** 1–4 100 MHz 5G NR TDD cells (30 kHz SCS), 375 µs DL / 1.5 ms UL PHY budgets, 20–100 ms vision SLOs, A100/H100/GH200; Aerial / Sionna Research Kit, OAI, Beaver benchmarks (`arXiv:2610.02522`), POWDER/COSMOS/Colosseum traces `[high]`.
- **Main risk:** Closed CUDA/MIG driver internals hinder portability `[low]`, and uncongested fiber backhaul makes simple load shedding beat in-GPU kernel preemption `[medium]`.

### 3. Early-Discard and Slack-Aware Admission for Mixed-SLO 5G Offloading
- **Setting:** Mixed-SLO UEs—XR (20–40 ms), robots/vehicles (50–100 ms), cameras (200–500 ms)—sharing one 5G uplink and edge GPU without tight per-TTI RAN–edge sync `[high]`.
- **When it matters:** Mixed SLOs plus mobility fades and variable GPU batching make the RAN spend scarce RBs on frames whose slack cannot survive the edge queue `[high]`.
- **Simplest escape and upfront test:** Decoupled 5QI RAN classes + sender drop-stale + GPU EDF-with-drop (SMEC), plus coarse 50–100 ms GPU queue-drain feedback for client early discard `[high]`. Test on srsRAN + SMEC (`https://www.usenix.org/conference/nsdi26/presentation/zhang-xiao`) under 5G mobility traces (Lumos5G / SIGCOMM 2022 5G mobility) to see if coarse feedback removes wasted-airtime misses `[high]`.
- **Parameters and public artifacts:** 5–20 UEs, 20–100 MHz 5G NR TDD, 30–300 ms SLOs, Jetson Orin / A100; srsRAN Project, SMEC artifact, EdgeRIC (`arXiv:2304.11199`), dApps (`arXiv:2501.16502`) `[high]`.
- **Main risk:** SMEC (NSDI 2026) already captures large decoupled gains; <10% p99 gains over SMEC plus client discard will draw sharp contribution pushback `[high]`.

### 4. Submodular View-Value Feature Scheduling for Multi-Agent Cooperative Perception
- **Setting:** 4–12 vehicles or robots sharing a private 5G or Wi-Fi 6/7 uplink (10–60 Mbps) to an edge fusion/planning server at 10–20 Hz with 50–100 ms barriers `[high]`.
- **When it matters:** Overlapping open views contrast with intermittent occlusions where one agent's features are safety-critical, requiring cross-agent spatial selection under variable uplink capacity `[medium]`.
- **Simplest escape and upfront test:** Per-link PF/equal airtime + static top-k sparse BEV quantization per agent + latest-frame fusion `[high]`. Test on OPV2V / DAIR-V2X / V2X-Sim over recorded Wi-Fi/5G traces to check if per-agent top-k sparsity already nears oracle blind-spot recall `[high]`.
- **Parameters and public artifacts:** 4–12 agents, 10–20 Hz streams, 50–100 ms barrier, 5–50 Mbps UL; OPV2V, DAIR-V2X, OpenCOOD, AutoCast (`arXiv:2112.14947`), srsRAN/Wi-Fi 6 traces `[high]`.
- **Main risk:** Static sparse compression often fits private-5G budgets at realistic fleet sizes, and safety certification typically mandates on-vehicle fallback over edge fusion `[medium]`.
