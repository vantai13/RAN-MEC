# Codex brief P2: is the shared-GPU burst externality real, or a replay artifact? (11/12/2026)

From Claude for Doan Van Tai. Read `briefs/COMMON.md` first; its hard rules apply (no new method, no tuning on outcomes, sources with locators, keep null results). Then read `briefs/P1_policies_gap.md`, `P1/CHOICES.md`, `P1/REPORT.md` (Part B), `R11/REVIEW.md` (§3 and §5) and `../2026-12-11_p3_audit/DATA_REDESIGN.md` §5.

Lane folders:
- code and raw outputs: `~/papers/r2/p3tr/P2/` (copy what you need from `~/papers/r2/p3tr/P1/` and `~/papers/r2/p3tr/R11/`; both are read-only);
- report: `~/brainstorm_idea/r2/reports/2026-12-11_p3_transient/P2/`.

Laptop only, at most 4 workers, every step under 20 minutes of wall time. If a step is projected above 20 minutes, follow COMMON's GCP hand-off with `READY_GCP`.

## Why
In P1 Part B (two UEs, one serial GPU, D = 100 ms end to end, 16 driving tiles), adding a driving UE raised the good UE's late share by +4.165 pp (send-all + FIFO), +1.100 pp (send-all + SMEC-style EDF) and +0.788 pp (R1 + EDF) at ρ_GPU = 0.8. A load control (a second good UE shifted by half a frame period) explains only +0.605 / +0.153 / +0.116 pp. The rest may come from bursts when the mobile uplink recovers. But R11 found that CellReplay draws a base delay when an epoch starts and holds it until the queue is empty for F = 5 ms, so some epochs keep a 263–392 ms base for thousands of frames. The bursts may partly be made by that rule.

## Questions
1. Does the remainder beyond the load control survive when the replay does not hold the base delay per epoch?
2. Where do the mobile arrival bursts come from: a no-PDO gap (outage in the trace), an epoch with a large held base, or something else?
3. Is it the burst shape that hurts? (Same frames and same load, bursts removed.)
4. Do simple server-side escapes remove it?

## Design (write everything into `CHOICES.md` with its sha256 before any outcome)
**Fixed from P1:** the 16 driving tiles and 8 weak-signal tiles, offsets and seeds; the SMEC service profile with the same cold-start exclusion; D = 100 ms end to end; ρ_GPU ∈ {0.7, 0.8, 0.9} with P1's FPS per UE; serial GPU, no batching. Driving is the main case, weak-signal secondary.

**Uplink service models** (apply to both UEs):
- **U0:** CellReplay as in P1 (epoch, light then heavy PDOs, base held per epoch).
- **U1, time-varying base:** same PDO schedule as U0, but each packet's base delay is the trace's base delay at that packet's service time, not the epoch's. Define "the trace's base delay at time t" from the recording's own light-probe series (say which file and how it is interpolated), keep FIFO order (a packet never overtakes the one before it), and say in `CHOICES.md` how light vs heavy PDOs are chosen.
- **U2:** R11's ablation, one epoch, heavy PDOs from the start, base of the first epoch.

Unit tests: U1 equals U0 when the base series is constant and no restart happens; frame counts are equal across models.

**UE policies:** send-all (A), drop-stale (B), R1-1000+B, and a static 2 Mbps rung with drop-stale (B2) as the UE-side escape.

**Server policies:**
- FIFO;
- expired-drop;
- SMEC-style EDF (as in P1);
- static non-preemptive priority, good UE over mobile UE;
- per-UE round robin (non-preemptive).

The last two are simple escapes, not methods. Write them before outcomes.

**Controls at the same GPU load:**
- **C-load:** R11's second good UE shifted by half a period.
- **C-smooth:** the mobile UE's frames keep their release times, deadlines, losses and service draws. Each delivered frame's GPU arrival is moved to release + the median uplink delay of its tile (computed on that tile, that UE policy and that uplink model). Frames that arrive late stay late by the deadline rule; say so.
- **C-respace:** keep the arrival order, but re-space any arrivals closer than one mean service time so that they are exactly one mean service apart. Report how many frames moved and by how much.

**Burst origin.** A burst is ≥ 2 mobile arrivals within one mean service time (P1's definition). Label each burst by what preceded its first frame's uplink:
- a no-PDO gap ≥ 50 ms in the heavy trace;
- an epoch whose base exceeds 100 ms;
- both;
- neither.

Report counts per uplink model and tile.

## Measures
- the good UE's late share alone, paired, under each control;
- the externality (paired − alone) and the **remainder** (paired − C-load), with tile-paired bootstrap CIs (5,000 draws, P1's seed);
- the share of the remainder removed by C-smooth and C-respace;
- the mobile UE's late share and quality Q, so that a server escape that protects the good UE by sacrificing the mobile one is visible;
- total on-time frames of both UEs.

## Output
- `P2/REPORT.md` (Vietnamese), with:
  - one table per uplink model at ρ_GPU 0.8 (UE policy × server policy: alone, paired, C-load, C-smooth, C-respace, remainder with CI, mobile miss and Q);
  - the same compressed for ρ 0.7 and 0.9 and for weak-signal;
  - the burst-origin table;
  - sanity checks; what could not be done;
  - a one-paragraph answer to each question above;
- `P2/CHOICES.md` and its sha256; raw CSVs; `SHA256SUMS`;
- the final message in Vietnamese, with CPU-s and wall time.
