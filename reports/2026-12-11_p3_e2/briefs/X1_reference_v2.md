# Codex brief X1: R-slot v2 (standard HARQ, GPU overload policy) and reruns, 11/12/2026

From Claude for Doan Van Tai. Read first:
- `briefs/COMMON.md`;
- the discovery `REPORT.md`;
- `../2026-12-11_p3_discovery/R4/REVIEW.md` (M2 probe);
- `../2026-12-11_p3_discovery/R5/REVIEW.md` (HARQ sensitivity, NR sources);
- `../2026-12-11_p3_discovery/briefs/D3c_coverage_grid.md`.

Lane folders:
- code and raw: `~/papers/r2/p3e2/X1/`. Copy the D3c code from `~/papers/r2/p3disc/D3c/` there. Do not edit any original. R5's modified engine (`R5/sim/slot.cc`, `R5/sim/harq_audit.py`) may be read as a reference.
- report: `~/brainstorm_idea/r2/reports/2026-12-11_p3_e2/X1/`.

## Question
Do the candidates M1, M2, M3 and M5 survive a reference that uses standard NR retransmission behaviour and a standard inference-server overload policy? Which simulator rule accounts for each? This tests explanations of the existing system. It is not a method.

## Engine v2 (in your copy; toggles default to the v1 behaviour)
**H: standard HARQ, per UE and direction.**
- Several parallel HARQ processes. Take the number from TS 38.331 (`nrofHARQ-ProcessesForPUSCH`, `nrofHARQ-ProcessesForPDSCH`), with a locator.
- Up to `max_retx` retransmissions after the first transmission. Main value 4: srsRAN default `max_nof_harq_retxs = 4`, sourced in R5. Sensitivity 3, from the XR simulations cited in R5.
- Every transmission, first or retransmission, fails independently with probability 0.1. Keep the shared-noise design, so arms of a regime see the same draws where possible.
- **Adaptive retransmission:**
  - a retransmission keeps the TB bytes and gets the PRBs it needs at the UE's current MCS, before new data is scheduled;
  - if this slot has too few PRBs, it waits for the next usable slot;
  - no TB is dropped because the MCS changed.
- While retransmissions are pending, a UE may send new data on free processes.
- After the last failed retransmission, drop the affected PDUs as v1 does (RLC UM). State that RLC AM is not modelled.
- Keep the v1 HARQ round-trip rule (4 ms minimum, next usable TDD slot). A frame completes when all its bytes are delivered.

**S: GPU overload policy.**
- Find how production inference servers treat queued requests that cannot meet their deadline, with locators. Candidates: NVIDIA Triton queue policy (`timeout_action: REJECT`), Clockwork (OSDI 2020), and the SMEC paper's own scheduler. Do not use others' summaries.
- Main rule: at dequeue, drop a frame whose age already exceeds its end-to-end deadline. Such a frame cannot be on time, so it is counted as a miss without using GPU time.
- If a sourced predictive rule exists (drop when age plus expected service exceeds the deadline), run it as a sensitivity only.

**Variants:**
- V0: both toggles off;
- H;
- S;
- H+S.

## Sanity checks (all before reading any phenomenon)
1. V0 reproduces the D3c checkpoints bit-exactly on A030060, AR110 and one gaming cell (same seeds), and the R4 flip replay on S0599 (160/160 vectors).
2. Under H, a low-load unit test gives:
   - residual TB loss close to 0.1^(1+max_retx);
   - zero TB losses from MCS changes;
   - process accounting that never exceeds the configured count.
3. Under H at A030060, report uplink loss, uplink late frames, GPU misses and downlink misses separately.
4. Units, and realized ρ within ±0.01 of target, as in D3c.
5. If one of these fails, stop and report it. Do not tune around it.

## Runs (64 s release window, 1 s warm-up, D3c drain and censoring rules)
Use the **same session seeds** as the v1 run you compare with (D3c role `grid_cov`; D3b `sweep_long16` and `sweep_long64`; the R4 probe seeds), so every comparison is paired. Record them.
1. **Grid:** every feasible D3c cell (AR, gaming, AR fine lines, gaming fine points, XR cells) under H and under H+S. V0 is the existing D3c output; do not rerun it.
2. **Flip cases:** S0599 and S0959 at 4, 16 and 64 s under V0, H, S and H+S.
   - Also run a slice of the near-GPU background job rate, set so that the nominal near-GPU load of the 4 Mbps arm is 0.85, 0.90, 0.95, 1.00 and 1.05 (other parameters as the regime).
   - Use at least the D3b session counts.
3. **Sobol at 16 s under H** (FIFO GPU): all 1,024 D3 Sobol regimes, if the pilot projects the total within budget. Otherwise run a stratified subset of 256 declared in `CHOICES.md` before running.

**Budget:** pilot the 5 heaviest grid cells under H, then declare the estimate. Hard cap 40,000 CPU-s over all servers. Use GCP (hand-off in COMMON) for anything above 20 minutes.

## Measures and files
- `results/arms_v2.csv` uses the D3c `arms_cov.csv` schema, plus these columns:
  - `variant` and `length_s`;
  - residual TB loss rate per direction, and mean transmissions per TB;
  - GPU drops, and miss counts per component: uplink loss, uplink late, GPU wait or drop, downlink.
- `results/regret_v2.csv`: site and quality decisions and regrets per regime and variant, computed exactly as in D3c.
- When the merged files and SHA256SUMS are complete, create the empty file `~/papers/r2/p3e2/X1/results/READY_FOR_X2`. Lane X2 rescores them under other metrics.

## Reading (before the report)
- **For each of M1, M2, M3, M5, and for the D3c site-regret maximum:**
  - the value under V0, H, S and H+S, with paired CIs;
  - its class: survives, shrinks, vanishes or flips;
  - which toggle accounts for the change.
- **For M1:** the quality-regret map over (ρ_radio, ρ_gpu) under H, and where it is non-zero in terms of ρ_UL of the 8 Mbps arm.
- **For M2:** the sign of the 4−8 Mbps difference across the ρ_gpu slice under each variant.
- **Sanity:**
  - low load gives a small miss under H;
  - miss rises toward 100% above load 1;
  - no regret below 0 beyond the CI.

## Output
- `X1/REPORT.md` (Vietnamese);
- `X1/CHOICES.md` and its sha256;
- `X1/SHA256SUMS`;
- a manifest of server, CPU-s and wall time.
