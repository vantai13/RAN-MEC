# Codex brief P1: how much of the oracle gap do existing policies leave in the non-stable traces, and where? (11/12/2026)

From Claude for Doan Van Tai. Read `briefs/COMMON.md` first; its hard rules apply (no new method, no tuning on outcomes, sources with locators, keep null results). Then read `T0/CHOICES.md`, `T0/REPORT.md`, `R9/REVIEW.md`, `K2/TABLE.md` and `R10/REVIEW.md`.

Lane folders:
- code and raw outputs: `~/papers/r2/p3tr/P1/`;
- report: `~/brainstorm_idea/r2/reports/2026-12-11_p3_transient/P1/`.

Reuse T0's replay (`~/papers/r2/p3tr/T0/replay.cpp`, its parsed inputs and its oracle) by copying it into your folder. Keep T0's link semantics, frame source, deadlines and ladder unchanged.

**Gate before any outcome.** Review R9 checks T0's replay and oracle in parallel. Before computing any P1 outcome, read `R9/REVIEW.md`. If it does not exist yet, poll every 2 minutes for up to 60 minutes. If R9 reports a MISMATCH in its part 2 (cross-implementation) or part 3 (oracle), stop and report; do not build on the replay.

This brief was revised after an independent critique (`G4/CRITIQUE.md`); the previous version is `briefs/P1_policies_gap.v0_before_G4.md`.

## Why
T0 found real impact only in a few traces. In T-Mobile weak-signal at 30 FPS, 8 Mbps, D = 100 ms, the late-frame share is:
- 21.6% with a fixed rate;
- 9.0% when stale frames are dropped;
- 0.57% for the hindsight oracle.

T-Mobile driving is milder (3.5%, 3.1%, 1.3%). Verizon and the stationary traces are stable.

The question is whether the gap between dropping stale frames and the oracle is already closed by policies that exist, and if not, which capacity events cause the frames that stay late. This is exploration: report what you find, including "existing policies close the gap".

## Part A: one UE, uplink only
**Traces:**
- tests: T-Mobile weak-signal and T-Mobile driving;
- controls (a policy must not hurt there): the two stationary-good traces.

Each regime is one recording. Report the late-frame share with a block-bootstrap CI over 30-s blocks of the trace, and say that it describes one recording.

Block bootstrap: 30-s blocks primary, 120-s blocks as sensitivity (multi-second fades cross 30-s blocks). No second data source in this probe: the 100-ms 5G-MeMU bins cannot resolve D = 100 ms dynamics.

**Policies.** Implement each existing policy from its primary source, with locators. Take its parameters from the source, not from these traces. Write the information model of each policy into `CHOICES.md` before computing: what the sender knows, and when.
- **A, B:** fixed rate, and dropping stale frames (T0's definitions).
- **L, latest-frame-only:** when a new frame arrives, any queued frame whose first byte has not been sent is discarded (Teleop5G, IEEE ToN 2026 §7–8 or its arXiv v1; quote the locator). Parameter-free.
- **R1, rate-based:** the highest rung ≤ β·Ĉ. Ĉ is the delivered rate measured by the sender over the last W ms in which it had backlog, learned after the feedback delay (the trace's downlink base delay), with W ∈ {100, 500, 1000} ms. β and the averaging come from a primary rate-based ABR or RTC source.
- **R2, delay-based (GCC):** following the IETF draft-ietf-rmcat-gcc-02 and Carlucci et al. (MMSys 2016):
  - the arrival-time filter or trendline, and the overuse detector with its adaptive threshold;
  - the AIMD rate controller;
  - the target rate mapped to the highest rung ≤ target, and also reported as a continuous rate.
- **R3, per-frame transport–encoder coupling (Salsify, NSDI 2018):** per frame, the transport's estimate of the bytes deliverable without exceeding the target queueing delay; the encoder sends the largest rung that fits, or skips the frame.
- **R4, grant-aware (GBR-CC, SIGCOMM 2026):**
  - an inner loop every ~5 ms from served bytes and backlog, available only while the sender has data queued;
  - the outer GCC loop;
  - its pause during transmission gaps (§4.1.2).

  CellReplay has no BSR or grant log. Served bytes while backlogged stand in for grants with no scheduling delay, so this proxy gets **more** timely information than GBR-CC has. Name it **R4-proxy (optimistic)**, never "GBR-CC", and list every simplification.
- **R5, SCReAM (RFC 8298, delay-based mode without ECN/L4S):** self-clocked congestion window, queue-delay target, media rate control and discarding of old frames in the sender queue as the RFC specifies (quote §). The public `EricssonResearch/scream` code may be used as a reference for the equations, with its licence recorded.
- **Each of R1–R5 also with latest-frame-only (L) or stale-frame dropping (B)** where the source does not already define its own queue discard.
- **N_w, now-cast references:** know the exact capacity over the last w ms up to the current ms (w ∈ {10, 50, 100, 500}), with no feedback delay, the current queue, and nothing about the future. Each picks the highest rung that this capacity would deliver by the deadline, and skips the frame if even the lowest rung would be late. Report every w and the best one. They are references, not policies; the split below depends on w, so report it for each w. It splits the remaining gap into:
  - feedback and estimation lag (best existing policy to N);
  - unpredictability of the future (N to oracle C).
- **C:** T0's hindsight oracle.

**Information model.** Every policy is causal: the sender learns that a packet was delivered only at its delivery time plus the trace's downlink base delay; during a stall it learns nothing except that no feedback came. Never use the trace's future PDOs, and never stitch non-contiguous past windows into a rate estimate.

**Grid.** Primary point: 30 FPS, ladder cap 8 Mbps, D = 100 ms, on all four traces and for every policy. Sensitivity (60 FPS; cap 4 Mbps; D = 50 and 150 ms) only for A, B, L, the two best existing policies, the best N_w and C.

**Emulator dependence.** CellReplay restarts an epoch (base delay re-sampled, light PDOs) whenever the queue has been empty for F ms, so policies that send less or drop frames can see worse service. T0 found B worse than A in 21/144 cells (at most 0.25 pp). For every policy and for C, report the number of epoch restarts and the share of on-time frames served while in light vs heavy PDOs. If a policy's gain or loss depends mainly on restart behaviour, say so.

**Measures:**
- the late-frame share;
- on-time frames per second;
- the mean rate of on-time frames;
- the **share of the B→C gap closed**, (miss_B − miss_P)/(miss_B − miss_C), with CI. Report it also for quality.

**Residual analysis,** for the best existing policy and for N:
- Classify every late frame by the capacity event it falls in: the dip duration and depth at W = 10 ms and W = 100 ms; the time since the dip started; whether the policy had already lowered its rate; base-delay spikes; outage (no PDO).
- Report the distributions, and the share of residual late frames in dips shorter than the policy's reaction time (estimation window + feedback delay) but longer than the deadline slack.
- Check whether the oracle's advantage comes from frame skipping, rung choice, or epoch restarts (count each kind of decision on frames the best existing policy lost).

## Part B: several UEs share one edge GPU (the RAN–MEC coupling)
**Question.** When a UE in a weak-signal stretch recovers from a dip, its queued frames reach the edge in a burst. Does that burst make frames of other UEs at the same GPU miss? How much do existing rules at the UE and at the server remove?

**Setup.**
- N UEs, each with its own uplink: one UE replays a mobile segment; the others replay stationary-good segments; start offsets drawn by a recorded seed. Use **T-Mobile driving** segments as the main mobile case: at 8 Mbps a weak-signal UE delivers a 33.3 KB frame in ≥ 17.8 ms (capacity < 15 Mbps 99% of the time), which is slower than the ~15 ms GPU service, so it cannot burst into the GPU; driving recovers at ~43 Mbps on average. Keep weak-signal as a secondary case and report the arrival-burst counts for both.
- One edge GPU queue with SMEC AR service-time samples (T1's profile, `~/papers/r2/p3tr/T1/raw/smec/profile.json`). Exclude cold-start samples by a rule written in `CHOICES.md` before outcomes (for example the first inference of each log; the 226.36 ms sample is one), and record how many were excluded. No batching; say so as a limitation.
- The downlink is the trace's downlink base delay.
- The end-to-end deadline D = 100 ms covers the uplink, GPU queueing and service, and the downlink.

Choose N and FPS so that the GPU load ρ_GPU = (total frame rate × mean service) is 0.7, 0.8 and 0.9. Explore only this loaded range; at low load there is no coupling to study. Look for the GPU load in SMEC's and ARMA's own evaluation setups and quote it; otherwise write "not sourced". With ~15 ms service and 30 FPS, only about two UEs fit one GPU: say what that implies.

**Policies:**
- **at the UE:** send all (only at ρ_GPU = 0.8, as an anchor); latest-frame-only; drop stale frames; the best existing policy from Part A;
- **at the server:**
  - FIFO;
  - drop a job at dequeue if it is already past D (Triton/Clockwork style);
  - a SMEC-style deadline-aware scheduler, implemented from SMEC §4–5 with locators: earliest-deadline ordering, and dropping a job that cannot finish in time.

**Measures:**
- the late-frame share of the good-signal UEs with and without the weak-signal UE present (same seeds, same offsets): the externality;
- the late-frame share of the weak-signal UE;
- arrival bursts at the GPU (k frames from one UE within one mean service time), and the share of the good UEs' late frames that start within 200 ms after such a burst.

Report which policy combinations remove the externality, and whether any combination leaves it at ρ_GPU 0.8–0.9. If an externality remains under the SMEC-style scheduler, check for priority inversion: burst frames with little remaining slack admitted and run ahead of fresh frames from good UEs. Count such cases.

## Rules
- Write `CHOICES.md` (all thresholds, parameters with sources, information models, seeds, the definition of N and of the externality) and its sha256 before any outcome.
- Run unit tests first:
  - each policy on a constant-capacity trace gives the textbook behaviour;
  - C is never worse than A, B or L (N_w is not guaranteed to beat B; report where it does not);
  - removing the weak-signal UE gives the Part B baseline exactly.
- Any step projected above 20 minutes needs GCP: follow COMMON's hand-off with `READY_GCP`.
- If an existing policy cannot be implemented faithfully from its source, say so and mark it NOT RUN. Do not substitute an invented one.

## Output
- `P1/REPORT.md` (Vietnamese), with:
  - for Part A: one table per trace (policy × measures, with CIs), the gap decomposition (best existing → N → C), and the residual analysis;
  - for Part B: tables per ρ_GPU (policy combinations × externality);
  - sanity checks;
  - what could not be done;
  - the single next measurement;
- `P1/CHOICES.md` and its sha256;
- raw CSVs;
- `SHA256SUMS`;
- the final message in Vietnamese, with CPU-s and wall time.
