# Brief M4 · Sourced mechanisms and baselines added after review (Codex, network on)

Read `briefs/COMMON.md`, `PROBLEM_v1.md`, `M2_params/REPORT.md` and `ws_GC_problem/CLAUDE_CHECK.md` first. Output folder: `M4_mech/` (create it). Downloads go to `/home/vantai/papers/r2/p3math/M4/`. Do not modify other folders. Job M1 is still running; do not touch `M1_model/`.

An independent review proposed backlog mechanisms and baselines that PROBLEM_v1 lacks. Your job is to find primary sources (3GPP specifications or reports, RFCs, peer-reviewed measurement papers, code of open systems) and give numbers with locators, or report that no source was found. Prefer sources from the last five years except standards.

## Items
1. **Keyframe at a stream (re)start.** When a new rendering or encoding server takes over a cloud-gaming, XR or video stream, does the encoder start with an intra (IDR/I) frame? Typical I-frame to P-frame size ratio for game or XR content at 30–60 fps and 8–45 Mbit/s; whether XR traffic models (3GPP TR 38.838, TR 26.926, TR 26.928, IEEE 802.11 XR models, measurement papers) include I-frames or GOP structure; whether intra refresh is used instead in low-latency streaming.
2. **GTP-U End Marker and in-order delivery at a path switch.** What TS 23.501/23.502/23.548/29.281/38.300/37.340 say about End Marker packets, buffering of packets from the new path until the old path ends, and forwarding at a PSA or UPF change or an edge relocation (with or without a radio handover). Any measured or specified hold time.
3. **PDU set handling in Rel-18.** PDU set definition, PDU Set Delay Budget, PDU Set Error Rate, PSIHI (PDU set integrated handling), PDU set discard at the gNB (TS 23.501 §5.37.5, TS 38.300, TS 38.323), with the parameters a scheduler would use.
4. **Standard delay-aware schedulers.** Exact formulas and usual parameters of M-LWDF and the EXP rule (and EXP/PF), with original papers or textbook sources; whether srsRAN Project or OpenAirInterface implement a delay-aware scheduler (file:line).
5. **PDCP discardTimer.** Allowed values (TS 38.331), typical values for low-latency bearers, and how it interacts with the scheduler.
6. **Signaling delay between an edge application and the gNB scheduler.** Measured or specified latency of the paths that could carry an announced release plan: E2 interface to a near-RT RIC and its control loop (O-RAN, 10 ms–1 s), 3GPP AF influence or NEF exposure, the SMEC edge-to-RAN channel (from its code or paper). Numbers with locators.

## Outputs
- `mech.yaml`: one entry per value with unit, source (URL plus locator), reading level, `assumption: true/false`.
- `SOURCES.md`, `SEARCH_LOG.md` (queries, tools, counts screened and kept, failures, why you stopped).
- `REPORT.md` in Vietnamese: for each item, what the sources support, the numbers, what remains unconfirmed, and a recommendation on how to model it in a slot-level simulation (formula and parameter ranges).
