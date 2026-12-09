# Paper 3 mathematical model, v2 (changes to v1)

Claude, 08/12/2026 15:35. v1 stays as written (`PROBLEM_v1.md`); this file lists what changes for the next build and the E3 run. Inputs: M1 results (`M1_model/REPORT.md`), M2 parameters (`M2_params/`), M3 references (`M3_ns3ref/`), the independent critique and Claude's check (`ws_GC_problem/CRITIQUE.md`, `ws_GC_problem/CLAUDE_CHECK.md`), the review RV-M1 when it lands, and M4 sources (`M4_mech/`).

## What v1 established (old-paper traffic, LTE, fixed MCS)
- The old paper's lending gain is produced by the two stock round-robin artifacts. At 5 packets/ms with a stable rival, stock RR meets 2,427/5,940 protected packets and lending from 332 ms raises this to 5,940/5,940. A buffer-aware RR that also grants the final RBG meets 5,940/5,940 with no lending.
- With fixed schedulers, every policy meets every packet up to nominal load 1.0. At 1.1, the deadline-aware schedulers (I1) meet 100% against 78.5% for the best I0. At 1.2, EDF with drop meets 91.05% of cell packets and the oracle bound is 95.26%. The announced release plan (I2) adds nothing over I1 at any load.
- So in the old-paper setting the only large lever is deadline awareness under overload, which SMEC and EDF already provide. A cutover-specific lever, if any, has to come from the realistic NR/XR setting (E3), where bursts, frame structure and channel variation are present.

## Changes

### C1 Oracle and headroom
1. Frontier oracle: maximize protected met count subject to competitor met count ≥ C, for a grid of C (ε-constraint). V3 compares each policy with the oracle frontier at its own competitor count. The total-count oracle stays as a second view.
2. Packets partly served before t0 enter with their remaining bytes. Only packets with deadline < t1 are scored.
3. With pacing (A3) the oracle uses the unpaced (earliest) arrival times, which bounds every pacing policy.
4. A logical packet sent by both replicas (G2) is scored once.
5. LP relaxation only as a labeled looser bound; the headroom decision uses MILP values or is marked "bound only".
6. **Cutover-specific headroom.** For every scenario run a matched control with the same seeds, channel, load and competitors but no cutover. Report headroom = (oracle − best policy) with cutover minus the same quantity without cutover, so that clairvoyance about the channel, which exists without any cutover, is not counted as a cutover lever.

### C2 Information levels and baselines
- I0 (standard gNB): queue bytes, head-of-line sojourn time, current rate. Policies RR, PF (srsRAN defaults), MW, M-LWDF, EXP-rule (formulas from M4), each with PDCP discard by a discardTimer (values from M4).
- I0+C (cutover signals only): the old paper's LEND-fixed, LEND-receiver, LEND-expiry.
- I1 (packet deadlines): EDF, SMEC (code rule, the +1e-8 term keeps it finite), EDF-drop, and a shedding scheduler that drops queued packets by PRB cost L_k/ρ_u(t) when the earliest-deadline schedule is infeasible (Moore–Hodgson style).
- I2 (announced release plan): PLAN-MPC with (a) the current rate held, (b) a mean or AR(1) rate forecast; each with signaling delay and plan error variants (values from M4 item 6).
- E (edge only, no RAN change): pacing of the new replica's burst, a delay of max(0, δ_A − δ_B), duplicate suppression, stale-frame drop at the edge, with the best I0 or I1 scheduler unchanged.
- Every level gets a protected-versus-competitor weight knob so that each level traces a frontier. Tuning: same grid size per knob, train seeds only.

### C3 Metric and traffic in XR mode
- Primary metric in XR mode: frame (PDU set) deadline-met share, a frame being met only if all its packets are delivered by the frame deadline. Packet met share is secondary. The oracle uses frame binaries. I1 and above may discard whole frames.
- New generators, with magnitudes only from M4 sources (otherwise labeled assumption with a range): G5 intra frame at the new encoder's first frame (size ratio to a P frame); G6 hold-and-flush at a path switch (new-path packets held until the old path ends, then released in order).
- Deadline counted from release (old paper) and from gNB arrival (3GPP PDB) are both reported, as M2 flagged.

### C4 HARQ and validation
- Main E3 runs with HARQ off. A robustness run with HARQ on uses a full TDD specification (retransmission in the next DL slot after the HARQ-ACK and processing delay, at most a fixed number of retransmissions, retransmissions first and capped by the PRBs of the slot), compared only with a HARQ-on oracle.
- V4 is restated for its valid domain: one UE, exact per-slot capacity (no max-TBS slack), deadlines nondecreasing in arrival, HARQ off.

## E3 design (to run on a cloud VM after the review)
- Three NR configurations from M2 (cloud gaming UMi 40 MHz, VR UMa 100 MHz, SMEC timing 80 MHz), generators G1–G6 at their sourced nominal values plus their sensitivity ranges, 1–4 competitors, load from 0.5 to 1.2, matched no-cutover controls, 20 train and 20 test seeds per cell.
- Report per configuration the frontier of each information level, the cutover-specific headroom with MILP values or a labeled bound, and per generator which frames are lost and why (source expiry, RAN queue, channel).

## Reading and stop rule (replaces v1 §9)
- If the cutover-specific headroom over the best I1 policy is below 10 points of protected frame-met share at equal competitor share in every realistic configuration, a cutover-aware RAN decision has no large lever here, and the paper cannot rest on one. We then report this and move to the fallback framing (the certificate as a what-if model judged by prediction accuracy and computation time).
- If some configuration reaches 10 points, locate the frames and the information that make the difference, design the controller (PLAN-MPC, CERT, pacing or a combination), tune it on training seeds and confirm once on unused seeds and configurations.
