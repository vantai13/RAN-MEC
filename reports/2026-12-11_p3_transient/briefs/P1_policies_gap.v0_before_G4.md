# Codex brief P1: how much of the oracle gap do existing policies leave in the non-stable traces, and where? (11/12/2026)

From Claude for Doan Van Tai. Read `briefs/COMMON.md` first; its hard rules apply (no new method, no tuning on outcomes, sources with locators, keep null results). Then read `T0/CHOICES.md`, `T0/REPORT.md`, `R9/REVIEW.md`, `K2/TABLE.md` and `R10/REVIEW.md`.

Lane folders:
- code and raw outputs: `~/papers/r2/p3tr/P1/`;
- report: `~/brainstorm_idea/r2/reports/2026-12-11_p3_transient/P1/`.

Reuse T0's replay (`~/papers/r2/p3tr/T0/replay.cpp`, its parsed inputs and its oracle) by copying it into your folder. Keep T0's link semantics, frame source, deadlines and ladder unchanged.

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

**Optional second source.** 5G-MeMU uplink throughput (SIGCOMM '22 workshop, 100-ms bins, backlogged TCP, walking and driving; R10 has the details). It may be used as a coarse capacity trace (bytes spread evenly inside each 100-ms bin, a constant base delay from its ping data). Label it coarse; it has no structure below 100 ms. Record its licence status.

**Policies.** Implement each existing policy from its primary source, with locators. Take its parameters from the source, not from these traces. Write the information model of each policy into `CHOICES.md` before computing: what the sender knows, and when.
- **A, B:** fixed rate, and dropping stale frames (T0's definitions).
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

  List every simplification.
- **Each of R1–R4 also with dropping stale frames.**
- **N, now-cast reference:** knows the exact capacity up to the current ms, with no feedback delay, but nothing about the future. It picks the highest rung that the current capacity (over a stated window) would deliver by the deadline. It is a reference, not a policy. It splits the remaining gap into:
  - feedback and estimation lag (best existing policy to N);
  - unpredictability of the future (N to oracle C).
- **C:** T0's hindsight oracle.

**Measures** (D = 100 ms primary; 50 and 150 ms as sensitivity; 30 FPS primary, 60 FPS as sensitivity; ladder caps 4 and 8 Mbps):
- the late-frame share;
- on-time frames per second;
- the mean rate of on-time frames;
- the **share of the B→C gap closed**, (miss_B − miss_P)/(miss_B − miss_C), with CI. Report it also for quality.

**Residual analysis,** for the best existing policy and for N:
- Classify every late frame by the capacity event it falls in: the dip duration and depth at W = 10 ms and W = 100 ms; the time since the dip started; whether the policy had already lowered its rate; base-delay spikes; outage (no PDO).
- Report the distributions, and the share of residual late frames in dips shorter than the policy's reaction time (estimation window + feedback delay) but longer than the deadline slack.

## Part B: several UEs share one edge GPU (the RAN–MEC coupling)
**Question.** When a UE in a weak-signal stretch recovers from a dip, its queued frames reach the edge in a burst. Does that burst make frames of other UEs at the same GPU miss? How much do existing rules at the UE and at the server remove?

**Setup.**
- N UEs, each with its own uplink: one or two UEs replay weak-signal segments; the others replay stationary-good segments; start offsets drawn by a recorded seed.
- One edge GPU queue with SMEC AR service-time samples (T1's profile, `~/papers/r2/p3tr/T1/raw/smec/profile.json`).
- The downlink is the trace's downlink base delay.
- The end-to-end deadline D = 100 ms covers the uplink, GPU queueing and service, and the downlink.

Choose N and FPS so that the GPU load ρ_GPU = (total frame rate × mean service) is 0.7, 0.8 and 0.9. Explore only this loaded range; at low load there is no coupling to study. Cite a source for edge GPUs running in this range, or write "not sourced".

**Policies:**
- **at the UE:** send all; drop stale frames; the best existing policy from Part A;
- **at the server:**
  - FIFO;
  - drop a job at dequeue if it is already past D (Triton/Clockwork style);
  - a SMEC-style deadline-aware scheduler, implemented from SMEC §4–5 with locators: earliest-deadline ordering, and dropping a job that cannot finish in time.

**Measures:**
- the late-frame share of the good-signal UEs with and without the weak-signal UE present (same seeds, same offsets): the externality;
- the late-frame share of the weak-signal UE;
- arrival bursts at the GPU (k frames from one UE within one mean service time), and the share of the good UEs' late frames that start within 200 ms after such a burst.

Report which policy combinations remove the externality, and whether any combination leaves it at ρ_GPU 0.8–0.9.

## Rules
- Write `CHOICES.md` (all thresholds, parameters with sources, information models, seeds, the definition of N and of the externality) and its sha256 before any outcome.
- Run unit tests first:
  - each policy on a constant-capacity trace gives the textbook behaviour;
  - N and C are never worse than B;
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
