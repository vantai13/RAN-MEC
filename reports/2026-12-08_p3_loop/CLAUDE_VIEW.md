# Claude's own view before round 0 outputs (08/12/2026 20:50)

Written and hashed before reading any S1/S2/S3/G0 output, so the merge can show where the agents agree without my priming.

## Where the deadline losses are (from P3-math, 592 cells, and the SMEC lever round)
- RAN decisions that know about the cutover add at most about 0.67 frame per cutover over the best tuned scheduler. The RAN lending of v07 has no lever.
- The large losses sit at the edge side of the cutover. A 159 ms migration break makes frames expire at the source. A hold-and-drain switch makes held frames late before they reach the gNB.
- Normal-operation inefficiency (bursty frames against a cut-happy scheduler) is fixed by pacing or deadline-aware drop and is not cutover-specific.

## What I expect the survey to show
- Edge migration for XR, AR and cloud gaming is active (2023–2026), mostly about downtime reduction (pre-copy, state sync, make-before-break), mostly evaluated on containers or emulation, rarely with per-frame deadlines through a real RAN.
- 3GPP Rel-18/19 XR features (PDU sets, PSDB, PDU-set discard, L4S marking) are the hot RAN-side topic. Gains are mostly from discard and app-aware scheduling in normal operation.
- Digital twin what-if and check-before-change frameworks are growing (TNSM, JSAC, ComMag), evaluated by prediction accuracy plus decision latency, often with a Mininet or testbed proof of concept.

## Candidate methods I would try (kept small, inside the RAN-MEC zone)
1. Frame-aware cutover planning at the edge. Choose the switch instant and the overlap (dual-run) length from the frame and GOP schedule and the state-sync progress, so the break does not hit a frame burst. Baselines: immediate switch, fixed overlap, pre-sync with fixed timing.
2. Cutover what-if check. Turn the certificate and the slot model into a fast predictor of per-frame misses for a candidate cutover plan, used to pick the plan. Must beat a simple rule such as "frames released during the break" in both prediction and decision quality.
3. Drain and flush policy for held frames. Combine stale-frame drop, pacing of the drained burst and an early keyframe request on the new replica. Baselines: pacing always on, deadline-aware drop.

## Risks I see
- Method 1 may reduce to choosing the cutover time, which SYS5 already found without signal (0/72) on the old benchmark. The difference must come from frame/GOP alignment and overlap, not from time choice alone.
- Method 2 is only useful if simple rules predict badly. The premise test must come first.
- Method 3 may be a normal-operation fix, not a cutover method.
