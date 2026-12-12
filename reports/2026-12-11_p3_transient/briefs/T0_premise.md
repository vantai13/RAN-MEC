# Codex brief T0: how often and how badly does uplink capacity fall short in real traces? (11/12/2026)

From Claude for Doan Van Tai. Read `briefs/COMMON.md` first.

## Question
On real 4G/5G traces, by regime (stationary with good signal, walking, driving, crowded, weak signal, aerial):
1. How much of the time does delivered uplink capacity fall below the rate of an interactive edge application?
2. How long is each shortfall?
3. How many frames miss their deadline under simple existing behaviours, compared with a hindsight oracle?

Which regimes are stable enough that no complex system is needed, and which are not?

## Data
**Local, read-only:**
- `~/papers/r2/rediscovery/datasets/CellReplay/cellular-traces.zip`: T-Mobile (driving, stationary-good, weak-signal) and Verizon (crowded, stationary-good, walking), uplink and downlink. Read the CellReplay paper (NSDI 2025, Sentosa et al.) and the trace README, and use the trace semantics exactly as defined there: heavy packet-delivery opportunities, light probes, base delay, packet-size latency offsets. Quote the locators.
- `RealTime_Uplink_4G5G/webrtc_aggregated.csv` (per-second WebRTC uplink with PHY KPIs, Vilnius driving).
- `Wheels_IMC23` (XCAL, driving).
- `IMC22_Remote_Piloting` (handover durations, SCReAM RTT and queue).
- `G0P_Lithuania`.

Reuse the parsers in `~/papers/r2/p3disc/D1/` where they fit (read-only; copy what you need).

**Optional:** a public 4G/5G **uplink** trace set with millisecond or 100 ms granularity and an open licence, from 2019 or later, if you find one. Record why it was chosen. Older sets only if no newer uplink set exists.

## Measures (declare all thresholds in `CHOICES.md` before computing)
**Rates and deadlines:**
- application rates r: a sourced ladder covering AR and teleoperation uplink (for example 2, 4, 8 and 15 Mbps; cite SMEC, IMC22 Remote Piloting, Teleop5G or another primary source);
- FPS 30, plus 60 for gaming;
- deadlines D ∈ {50, 100, 150} ms, each with a source.

**For each trace:**
- delivered uplink capacity over sliding windows W ∈ {50, 100, 200, 500, 1000} ms;
- the share of time with C_W < r;
- shortfall episodes at W = 100 ms: count per minute, duration p50, p90 and max, and depth.

**Frame replay** through the trace (FIFO, the trace's own base delay, frames of size r/FPS released at FPS):
- (a) fixed rate, nothing dropped;
- (b) fixed rate, dropping a frame at the UE before transmission once its age exceeds D;
- (c) a hindsight oracle that picks each frame's rate from the ladder, knowing future capacity, to maximize frames on time and then quality. Define it exactly.
- Also report the **floor**: frames that cannot be on time even at the lowest rung. Say which trace property creates it (outage, base delay).

For each policy report:
- the share of frames later than D;
- the on-time frames per second;
- the mean rate sent.

**Real-Time Uplink and Remote Piloting:** the share of seconds with an application uplink-rate collapse, handover frequency per minute and duration distribution, by regime where labelled.

## Reading (before the report)
- A table by regime and operator, with CIs by trace: shortfall share, episode statistics, late-frame share for (a), (b) and (c), and the floor.
- Which regimes are **stable**: late-frame share under (a) below 2% at D = 100 ms for every r ≤ 8 Mbps. Which are not.
- Where (a) is bad, how much (b) recovers and how much headroom remains to (c).
- **Sanity checks:**
  - stationary traces carry more capacity than driving ones;
  - replaying at a rate far below capacity gives near-zero late frames;
  - the oracle is never worse than (a) or (b).

## Output
- `T0/REPORT.md` (Vietnamese);
- `T0/CHOICES.md` and its sha256;
- `T0/episodes.csv`, `T0/replay.csv` (trace × r × D × policy);
- `T0/SHA256SUMS`.
