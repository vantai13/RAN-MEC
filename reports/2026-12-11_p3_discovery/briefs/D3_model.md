# Codex brief D3: common latency model against a slot-level reference (discovery sweep), 11/12/2026

From Claude for Doan Van Tai. Read `briefs/COMMON.md` first. Lane folders: code and raw `~/papers/r2/p3disc/D3/` (VM: `~/p3disc/D3/`), report `~/brainstorm_idea/r2/reports/2026-12-11_p3_discovery/D3/`. GCP: the VM `dt4n-gcp` is an n2-highcpu-32; use **at most 24 workers**. Parallel lanes: D1, D2 — do not touch their folders.

## Idea (from the author's SMR letter, as a process, not as a model to copy)
SMR found its phenomenon by sweeping a widely used decision model (a fluid twin) against an exact reference over about 1,000 sourced regimes and measuring **decision regret**, not only prediction error. The effect appeared only in a sub-region and collapsed onto a dimensionless ratio. Here we do the same for RAN–MEC latency.

## Objects of study
- **Common model ("M-common")**: the latency model typical of MEC and RAN–MEC decision papers: radio delay = frame bytes / average rate (average TBS × average PRB share, or Shannon on average SINR), plus propagation and transport RTT, plus compute as an M/M/1 or M/D/1 queue with the mean service time, summed as means. Deadline check on the mean. Write the exact equations in `CHOICES.md` and cite two or three papers that use this form (with locators).
- **Reference ("R-slot")**: the slot-level NR engine of P3-math, `~/brainstorm_idea/r2/reports/2026-12-08_p3_math/M10_v23/p3m/` (copy it into your folder; do not edit the original). It has NR numerology, TDD, PF/RR scheduling, BLER and HARQ, XR frame traffic and sourced parameters (`../M2_params`). It was checked against ns-3: competitor grant share 48.27% vs 48.18%. Remove nothing; disable cutover features. Add (i) uplink request path with SR/BSR delay if not present, and (ii) a GPU stage: FIFO or batched queue with service times drawn from SMEC inference measurements (`~/papers/r2/sys5/smec/measurements/`, profile in `~/brainstorm_idea/r2/reports/2026-12-10_rediscovery/L1_smec/REPORT.md`) at the contention levels present in those logs.

## Sweep
- Scrambled Sobol, at least 1,024 regimes, over sourced ranges only (record the source of every range): UEs per cell, background load, bandwidth and numerology, TDD pattern, frame size and FPS (AR, XR, cloud gaming classes), deadline (sourced per class), transport RTT, GPU service-time profile and contention level, scheduler (PF, RR). Add a full grid over two dimensionless axes: radio load ρ_radio and GPU load ρ_gpu.
- Per regime: R-slot with enough frames for a 95% CI of the deadline-miss share below ±1 pp; seeds by role (pilot, sweep) recorded.
- Pilot the 10 heaviest regimes first, time them, and set caps before the full sweep. Exclusions only by caps declared in `CHOICES.md`.

## Measures per regime
1. Prediction error of M-common against R-slot: mean, p95, p99 latency, deadline-miss share.
2. **Decision regret** for two standard decisions made with M-common versus with R-slot:
   - (a) site choice: near site with a contended GPU versus a far site with an idle GPU and extra RTT (sourced ranges);
   - (b) the highest FPS or resolution class that M-common says meets the deadline.
   Report regret as frames meeting the deadline lost per second and as a share.
3. Component shares of misses in R-slot (uplink radio, downlink radio, transport, GPU queue, GPU service).
4. Dimensionless features: ρ_radio, ρ_gpu, frame bytes per frame interval over per-slot TBS, deadline over frame interval, RTT over deadline, burstiness.

## Reading (do this before writing the report)
- Regime map of where M-common is right, optimistic, pessimistic or decides wrongly. Does the error or regret collapse onto one or two dimensionless features? Sign flips? Non-monotonic regions?
- Sanity: no regret below 0 beyond CI; R-slot reproduces the P3-math check case and SMEC-like inference percentiles; units.

## Final message
Also report total CPU-s on the VM, wall time and peak memory.
