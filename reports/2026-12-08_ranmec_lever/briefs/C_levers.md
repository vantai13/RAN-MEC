# Brief C · Lever sizes on paper, with sources (Codex, network on for lookups)

Read `briefs/COMMON.md` first. Output folder: `C_levers/`.

## Why
Before simulating anything, check on paper whether each candidate decision can move the bottleneck resource by an amount comparable to the application deadline. The earlier study wasted many runs on actions that could not matter (0.5 ms path difference against a 12 ms deadline; lending radio resources about 3 ms earlier).

## Candidate decisions (add others you find relevant)
1. Edge server or replica selection under compute contention.
2. Compute sharing at the edge GPU (time slicing, MPS, MIG), batching, priority.
3. Uplink scheduling for frame uploads (scheduling-request period, BSR delay, proactive or configured grants).
4. Downlink priority or slicing (PRB reservation) for responses.
5. Application adaptation (frame rate, resolution, compression) driven by radio state.
6. Model adaptation at the edge (early exit, smaller model, partial offload).
7. Service migration or cutover timing between edge sites; state synchronization before handover.
8. Handover-aware placement across cells.

## Tasks
1. For each decision, write the bottleneck it moves and the realistic magnitude range of the latency change it can produce, with sources: 3GPP specifications (e.g. TS 38.213/38.321 for SR periodicity, BSR and configured grants; TS 22.261 / TR 26.928 for XR and AR latency targets), and measurement papers (5G uplink and downlink latency in commercial networks, edge GPU contention). Give URL and section or table for each value. Your own arithmetic is labeled "calculation".
2. Compare each magnitude with typical deadlines of the application classes where it applies (AR/VR offloading, video analytics, cloud gaming, industrial control), again with sources.
3. Classify each decision: LEVER (can change p95 latency by at least 10% of the deadline in realistic conditions), WEAK, or NO LEVER, and say which real dataset could test it.
4. Write `C_levers/LEVERS.md` (table + one paragraph per decision) and `C_levers/REPORT.md` (Vietnamese summary, ranked).

After this job, Claude may send you a second brief to review job A's results independently.
