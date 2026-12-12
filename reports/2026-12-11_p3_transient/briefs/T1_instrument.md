# Codex brief T1: a trace-driven uplink instrument, validated against measured delays (11/12/2026)

From Claude for Doan Van Tai. Read `briefs/COMMON.md` first.

## Why
The previous slot-level simulator had a retransmission bug that created most of its findings. Before any sweep, we need an instrument whose delays match real measurements. A trace-driven link replaces modelled MAC rules with measured capacity, as Mahimahi and CellReplay do.

## Build
`~/papers/r2/p3tr/T1/replay/`, a small library with tests:
- **Link model.** A link driven by a capacity trace: delivery opportunities (bytes at times), a FIFO byte queue, a base one-way delay, and an optional packet-size latency offset.
- **CellReplay semantics.** Implement them exactly as specified in the CellReplay paper (NSDI 2025) and the trace README, with locators.
- **Application models.** A frame source (sizes and times), packetization into a sourced MTU, and per-frame delivery time = last packet delivered.
- **Policy hooks,** for later sweeps only, not tuned here: fixed rate; drop a stale frame at the UE when its age exceeds D; a rate decision made per frame from a callable.
- **An edge stage:** a FIFO GPU queue with SMEC service-time samples (profile in `~/brainstorm_idea/r2/reports/2026-12-10_rediscovery/L1_smec/REPORT.md`, logs in `~/papers/r2/sys5/smec/`), with an optional drop of late jobs. Downlink is a fixed sourced delay or a second trace.

## Validation (the gate; write the pass rule in `CHOICES.md` before computing)
**V1, Domino uplink.** Domino (`~/papers/r2/rediscovery/datasets/G0P_Domino_PDC`, `Domino`, `domino_full`; lane D2's parsed outputs in `~/papers/r2/p3disc/D2/` can be reused read-only) has, per session:
- the UE's uplink grants from DCI (TBS per grant time, RNTI);
- the video packets seen at the UE and core taps.

Steps:
1. Replay the measured uplink packet send times and sizes through the measured own-UE grant capacity.
2. Predict the per-packet one-way delay.
3. Compare with the measured OWD: p50, p95 and p99 relative error per session, and the rank correlation of per-packet delays.

Rules:
- A single constant timing offset per cell (grant-to-transmission and processing) may be calibrated, but only on a declared half of the sessions, and evaluated on the other half.
- Use the T-Mobile 15 MHz and 100 MHz cells and the Amarisoft cell where uplink grants and packets both exist.
- **Pass rule** (proposed; adjust only before computing, with reasons): held-out sessions with p50 error ≤ 20% and p95 error ≤ 30% in at least two cells.

**V2, CellReplay self-check.** If the trace set or the paper gives measured delays for a workload, replay that workload and compare. Otherwise:
- reproduce the paper's own reported replay-versus-live comparison where the data allows;
- say what could not be checked.

**V3, sanity:**
- a constant-capacity trace gives the textbook delay;
- conservation of bytes;
- no packet delivered before it is sent.

## Output
- `T1/REPORT.md` (Vietnamese), with validation tables and PASS or FAIL per check;
- `T1/CHOICES.md` and its sha256;
- the library with tests;
- `T1/SHA256SUMS`.

If V1 fails, find which assumption causes the gap, report it, and stop. Do not tune around it.
