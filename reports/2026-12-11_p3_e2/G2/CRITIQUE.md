# Independent Critique of Paper 3 Discovery Candidates (G2)

**Overall verdict:** None of the eight candidates is ready for mechanism work at an IEEE ToN/INFOCOM standard. The main simulator findings (**M5**, **M2**, and sub-saturation **M1**) are largely manufactured by a concrete HARQ-retry bug in `slot.cc` interacting with TDD Special slots, an artificial MCS walk, and an unbounded batch-1 FIFO GPU queue. The real-data observations (**R1–R4**) are either well known, saturation/$n=1$ artifacts, or confounded across cells and sites.

---

## 1. Candidate-by-Candidate Evaluation

### M1 (M-common chooses 8 Mbps AR over 4 Mbps under UL load)
1. **Classification:** Compound of **already well-known strawman behavior** (at $\rho_{\text{UL}} \ge 1$), **simulator artifact** (magnifying regret and creating 4.27 fps regret even at $\rho_{\text{UL}}=0.30$, `R5_REVIEW.md:40,58`), and **decision-metric artifact**.
   - *Model strawman:* `M-common` models GPU as M/M/1 ($S/(1-\rho_{\text{GPU}})$) but models radio purely as $B_d/R_d$ with no queue (`D3_CHOICES.md:7`, `R3_REVIEW.md:17`), so $\hat{T}$ stays finite when $\rho_{\text{UL}} > 1$ (e.g., 84.76 ms at $\rho_{\text{UL}}=1.122$ in S0331, `R3_REVIEW.md:21`; 92.80 ms at $\rho_{\text{UL}}=1.10$ in AR110, `D3c_REPORT.md:71`).
   - *Simulator HARQ bug:* `slot.cc:123-148,188,241` schedules retries with fixed `re.prbs` at `t + 4000/dt` (8 slots at 30 kHz; 4 at 15 kHz) and drops the TB if `caps[u][re.prbs] < re.bytes`. For `7D/S/2U 6:4:4` (all of D3c's AR grid, `D3c_REPORT.md:13`) and `DDDSU 10:2:2` (`D3_CHOICES.md:17`), any failed full-UL TB (14 symbols) lands its retry on the Special slot `S` (4 or 2 UL symbols, ~3.7× or ~8.7× less capacity via `p3m/nr.py:39`, `p3m/radio.py:73`; exact `design.py` slot table unchecked), guaranteeing drop. Larger 8 Mbps frames span ~2× more TBs, inflating UL drops (111,835/307,200 frames in AR110, `D3c_REPORT.md:71`).
   - *Metric artifact:* `run.py:148,150` compares an SLO-constrained quality maximizer against a quality-blind `argmax sums_met` reference.
2. **Cheapest test:** Fix `slot.cc` to allow adaptive HARQ retries on full-UL slots (with multi-process HARQ and soft combining), add a basic M/G/1 radio queue to `M-common`, and align both policies on the same SLO/utility metric; rerun A030060, AR090, AR110, and S0331.
3. **Non-trivial to a reviewer?** **No.** A queueless $B/R$ formula failing at $\rho_{\text{UL}} > 1$ is textbook; below $\rho_{\text{UL}}=1$, ABR/rate-adaptation literature already knows exceeding UL throughput harms on-time rate (unchecked).

### M2 (4 Mbps beats 8 Mbps at 4 s, but 8 Mbps beats 4 Mbps at 64 s)
1. **Classification:** Primarily a **simulator artifact** (two compounding bugs) reproducing a **well-known** unstable-queue load-shedding effect.
   - *Artificial UL thinning:* In S0599 (`PF/DDDSU`, `D3b_REPORT.md:91`), measured UL utilization at 8 Mbps is only 81.9% ($\rho_{\text{UL}}=0.882<1$; S0959: 82.4%, $\rho_{\text{UL}}=0.835$, `R4_REVIEW.md:43`)—UL is *not* saturated. Instead, `slot.cc:141-147,188,241` drops failed full-UL TBs on the 2-symbol `S` slot, causing 8 Mbps to lose **30.8%** of frames at UL (23,689/76,800) vs **19.1%** at 4 Mbps (`D3b_REPORT.md:91`; similarly 221,600 vs 136,246 in AU110, `D3c_REPORT.md:67`). Because `slot.cc:341-342,358` prevents dropped frames from entering the GPU, artificial UL drops push effective GPU load from ~1.00 down to ~0.91 (`R4_REVIEW.md:43`).
   - *Unbounded FIFO GPU:* `slot.cc:346-355` executes 1-second-stale frames (`gpu_wait` reaches 1,017 ms for a 100 ms deadline, `R4_REVIEW.md:43`) without dropping expired work. Reducing GPU background load 30→15 job/s already reverses the effect to +33/+35 pp for 4 Mbps (`R4_REVIEW.md:43`).
2. **Cheapest test:** On S0599 and S0959 (4 s and 64 s), apply either (a) adaptive full-UL HARQ retries (or BLER=0) or (b) GPU staleness drop (`start - release > D`) / bounded GPU queue (depth ≤ 3). Either change should erase the reversal.
3. **Non-trivial to a reviewer?** **No.** Accidental upstream HARQ drops stabilizing an overloaded, admission-control-free FIFO GPU is not a useful mechanism—a reviewer will simply ask why stale frames are not dropped at the GPU.

### M3 (Pessimistic mean gate: 100% predicted miss vs 5.64% measured)
1. **Classification:** **Baseline/metric artifact** and **already well known**. `M-common` outputs a 0/1 step function $\mathbf{1}[\hat{T}>D]$ (`D3_CHOICES.md:7`, `R3_REVIEW.md:17`), so any crossing of $\hat{T}=D$ flips predicted miss from 0% to 100% (`D3c_REPORT.md:69`). Moreover, `M-common` uses M/M/1 ($C_a^2=C_s^2=1$) for periodic AR arrivals ($C_a^2=0$) and low-variance YOLO inference (mean 17.98 ms, p95 33.03 ms, `R3_REVIEW.md:60`, `D3c_REPORT.md:116`; exact $C_s^2$ unchecked), overpredicting mean delay.
2. **Cheapest test:** Score `err_mm_miss` (already computed in `run.py:206`) and a Kingman G/G/1 quantile approximation on S0583 and A060070–A060080.
3. **Non-trivial to a reviewer?** **No.** Confusing $\mathbf{1}[E[T]>D]$ with $P(T>D)$, or M/M/1 overestimating D/G/1 delay, is elementary queueing theory.

### M5 (37.8% miss at low load 0.30/0.60 in A030060)
1. **Classification:** **100% simulator artifact.** A030060 uses `7D/S/2U 6:4:4` (`D3c_REPORT.md:13`), where `slot.cc:106,141-147,188,241` forces failed full-UL TBs (phases $s+1,s+2$) onto the 4-symbol `S` slot (phase $s$), failing `caps[u][re.prbs] >= re.bytes` and dropping the frame (`slot.cc:59-72,358`). Worse, retrying from phase $s$ adds 8 slots ($s+8 \to \text{next UL } s+10 \equiv s$), trapping retries on `S` forever—explaining why R5's 3-retry test stayed at 35.91% miss and unbounded retries deadlocked 36,480/38,400 frames (`R5_REVIEW.md:58-61,71`). At 40 MHz/MCS 23 (~8.7 kB/full-UL slot, `p3m/nr.py:18,34-52`), a 33.3 kB frame spans ~4.5 TBs; $1-0.9^{4.5}=37.8\%$, matching observed 36.6% UL + 1.3% DL loss (`D3c_REPORT.md:65`). Even without `S`-slot collisions, the ±1 MCS walk (`slot.cc:322-327`) drops retries whenever MCS dips.
2. **Cheapest test:** Skip Special slots for full-UL retries and allow adaptive PRB allocation (or freeze MCS during retry) on 20 sessions of A030060 (<1 s).
3. **Non-trivial to a reviewer?** **No**—it is a clear simulator bug, not real NR behavior (real NR adaptive HARQ + soft combining yields $<10^{-4}$ residual TB loss at 30% load; unchecked against spec).

### R1 (737-frame miss streak in SMEC Dallas-Busy)
1. **Classification:** **Data/regime artifact** ($n=1$ saturated session) and **already well known**. With 8,861/9,012 frames missing (`DISCOVERY_REPORT.md:42,71`), the base miss rate is $p=98.32\%$ (151 on-time frames). Even under *zero* temporal correlation (i.i.d. Bernoulli), mean gap is $1/(1-p)\approx 60$ frames and expected max gap over 151 gaps is ~335 frames; under normal queue autocorrelation, a 737-frame streak at 98.3% miss is unsurprising (raw trace/D1 unchecked).
2. **Cheapest test:** Test observed streak length against an i.i.d. null and simple queue/AR(1) model on the SMEC trace, and check whether long streaks occur in *moderate*-miss sessions (5–20% miss) across multiple sessions.
3. **Non-trivial to a reviewer?** **No.** A 24 s streak in one 98.3%-saturated trace adds little beyond saying the session was chronically overloaded.

### R2 (GPU stress dose-response: +40.8 pp Dallas vs +0.67 pp Nanjing)
1. **Classification:** **Real property, already well known** (the premise of SMEC itself, `DISCOVERY_REPORT.md:72`, `D3_CHOICES.md:26`, `D3b_REPORT.md:19`; SMEC PDF unchecked) and **data-confounded** across cities ($n=4+4$, D1 unchecked).
2. **Cheapest test:** Verify against SMEC §2.2–2.3/App. A.2 (unchecked) and plot miss rate across all four Dallas stress levels (0/20/40/60) within one city to see if the knee is simply $\rho_{\text{GPU}}\to 1$.
3. **Non-trivial to a reviewer?** **No.** Replicating the source dataset's synthetic GPU stress knob is not a new finding.

### R3 (Two sites swap ranking across latency budgets)
1. **Classification:** **Real but trivial/well known** (crossing CDFs between lower-RTT/higher-tail vs higher-RTT/lower-tail sites) and under-evidenced ($n=5+5$; dataset, site identities, and first budget unchecked, `DISCOVERY_REPORT.md:73`).
2. **Cheapest test:** Plot full session-bootstrapped latency CDFs and radio/transport/compute decompositions across $D\in[10,200]$ ms for both sites.
3. **Non-trivial to a reviewer?** **No.** Budget-dependent near-vs-far crossover is standard edge-offloading intuition (unchecked).

### R4 (Domino WebRTC: 15 MHz FDD vs 100 MHz TDD)
1. **Classification:** **Real measurement, heavily data-confounded** (only 2 cells, 5+5 sessions; duplex, bandwidth, load, and time all vary together, `DISCOVERY_REPORT.md:74,119`; Domino/D2 unchecked) and **largely well known**. A 15 MHz cell has ~5× less DL capacity than a 100 MHz TDD cell, explaining higher OWD (39.8 vs 12.4 ms) and jitter tail (P95−P50: 62.6 vs 0.96 ms), while WebRTC/GCC preserves ~28 FPS by cutting bitrate and absorbing ~40–100 ms in the jitter buffer (bitrate/QP unchecked).
2. **Cheapest test:** Stratify all 4 cells and 19 Domino sessions (`DISCOVERY_REPORT.md:34`) by PRB utilization and compare GCC bitrate/resolution alongside OWD.
3. **Non-trivial to a reviewer?** **No**—narrowband congestion plus GCC bitrate adaptation is expected operational behavior.

---

## 2. General Questions

### Is R-slot credible as a reference for NR UL/DL and an edge GPU queue?
**No.** Its simplifications do not merely perturb constants; they create the headline artifacts (M5, M2, sub-saturation M1).

**Concrete departures from 3GPP NR:**
- **Non-adaptive fixed-PRB HARQ + S-slot/MCS drop:** `slot.cc:123-148,188,241` forces retries onto fixed `re.prbs` after `4000/dt` slots, dropping TBs whenever `caps[u][re.prbs] < re.bytes`, trapping full-UL retries on Special slots `S` (`slot.cc:106`) and dropping on ±1 MCS dips (`slot.cc:322-327`). Real NR uses adaptive PRB/slot scheduling, Chase/IR soft combining, and OLLA (primary 3GPP specs unchecked; partially noted in `R5_REVIEW.md:49-52`).
- **Single stop-and-wait HARQ process:** `slot.cc:91,109,154,184` blocks *all* new TX per UE/direction during a retry, vs up to 16 parallel NR HARQ processes (`R5_REVIEW.md:49`). Fixed 4 ms timing (`slot.cc:241`) also ignores K1/K2/N1/N2 and TDD PUCCH alignment (omitting `p3m/sim.py:407-415`).
- **No RLC AM and zombie frame bytes:** `slot.cc:59-72,342,358` kills a frame on any lost PDU (no RLC ARQ, `R5_REVIEW.md:50`, no PDCP discard timer unlike `p3m/sim.py:328-338`) while keeping the dead frame's remaining bytes in the UL buffer to consume PRBs.
- **Unphysical TDD UL control timing:** `slot.cc:206-215,291` lets SR→BSR→PUSCH occur in consecutive UL slots (0.5 ms apart) with no intervening DL slot for PDCCH DCI grants, zero K2/processing delay, and zero control overhead (`D3_CHOICES.md:19`).
- **Shared UL/DL MCS, no power control, SISO, toy channel:** `slot.cc:267,322-327,341,360` passes one `mcs[]` to both UL and DL (ignoring ~20 dB link-budget asymmetry and wideband UL power limits, `D3_CHOICES.md:18`), assumes rank-1 SISO, flat wideband RBGs, and a ±4 random walk instead of `p3m/channel.py:44-135`'s `Geometry` model.
- **PF scheduler quirks & open-loop transport:** `slot.cc:157-159,195` hardcodes PF exponent 2, updates `average[u]` with fixed `alpha=0.01` even on unusable TDD slots (changing window across 15/30 kHz), and uses fixed symmetric RTT (`slot.cc:287,345,355`) with no congestion control.

**Concrete departures from production edge GPU inference servers:**
- **Batch-1 non-preemptive single-server FIFO (`slot.cc:282,346-355`):** Ignores dynamic batching (e.g., Triton/TensorRT), CUDA streams, and MPS/MIG concurrency (unchecked).
- **Unbounded queue with zero staleness drop (`slot.cc:346-356`):** Executes frames 1–40 s past deadline (`R3_REVIEW.md:55`, `D3b_REPORT.md:97`), whereas real-time edge servers bound queue depth or discard expired frames.
- **Double-counted contention, trace wrap, and wrong app proxy (`D3_CHOICES.md:26`, `slot.cc:217-228,248-249,353`):** Adds Poisson FIFO jobs drawn from already-stressed SMEC traces, wraps 1,799-sample logs 4+ times per 64 s (`R3_REVIEW.md:55`), reuses 15–25 ms AR YOLO times for 60 FPS XR/gaming (forcing $\rho_{\text{GPU}}\ge 1.08$ and 141/288 infeasible cells, `R5_REVIEW.md:28`), and ignores bitrate dependence of decode/inference time.

### Are site-regret and quality-regret sensible decision metrics? What to change?
**No.**
1. **Objective mismatch & zero quality value (`run.py:148,150,159`):** `M-common` maximizes bitrate subject to $\hat{T}\le D$, whereas `r_quality` picks `argmax sums_met`, giving 8 Mbps *zero* utility over 4 Mbps. One extra missed frame at 8 Mbps charges "regret" even at light load (e.g., S0087 at 6% miss, `D3b_REPORT.md:98`).
2. **Decoupled decisions (`run.py:145-150`, `D3_CHOICES.md:33`):** Optimizing site at fixed quality and quality only at `near` ignores the joint 4-arm choice (e.g., `far` dominates `near` in G030110, `D3c_REPORT.md:79`).
3. **Frame-independence & in-sample bias:** Raw on-time FPS ignores stall streaks (R1) and video GOP dependencies; taking `max` on the evaluation sample inflates regret upward (`D3c_REPORT.md:80`) and produces degenerate `[0,0]` CIs (`R4_REVIEW.md:34`).

**Changes:** (i) Evaluate a **joint 4-arm decision** under **one shared objective**—either SLO-constrained max quality (highest bitrate achieving ≥95% or ≥99% on-time frames, cf. `p3m/metrics.py:114`) or QoE-weighted utility $w(q)\cdot\text{on\_time\_fps} - \lambda\cdot\text{stall\_penalty}$; (ii) compare against a queue- and quantile-aware baseline, not a 0/1 mean gate; (iii) compute regret strictly out-of-sample (split-sample/holdout).

### Which single candidate, if any, deserves mechanism work, and what would kill it?
**None** deserves mechanism work (E2) yet. If the team insists on testing one candidate before stopping or switching data sources (`DISCOVERY_REPORT.md:145`), run a **pre-E2 kill gate on M2** (the only non-obvious simulator candidate): patch `slot.cc` to (1) use adaptive full-UL HARQ retries with ≥4 parallel processes/retries and soft combining (or RLC AM), and (2) add a realistic GPU staleness discard (`now - release > D`) or bounded FIFO (depth ≤ 3). **Kill result:** if the 4 s → 64 s sign reversal in S0599/S0959 disappears (4 Mbps remains ≥ 8 Mbps at 64 s, or 95% CI includes 0) under *either* patch, kill M2 immediately and invest instead in a 3GPP/Triton-faithful testbed or synchronized multi-UE RAN+GPU measurements.
