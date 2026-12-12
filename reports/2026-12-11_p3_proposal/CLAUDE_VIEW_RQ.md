# Claude's own view of the 3 RQs, locked before any agent proposes (11/12/2026 22:17)

Written by Claude from the survey report (2026-12-11_p3_survey/REPORT.md) and the Paper 3 evidence (transient REPORT §8–8b, audit REPORT §1–3). Hashed in CLAUDE_VIEW_RQ.sha256 before the three ideation agents start. Agents never see this file.

## Candidate RQs, ranked
1. **C1 — Query-aware visual budget across a shared uplink and a shared edge GPU for multi-user VLM.**
   - Several cameras or phones send frames to an edge VLM; each query needs a different visual detail (OCR, small objects vs. scene-level questions).
   - One knob (resolution, frames, visual tokens) sets the uplink bytes, the GPU prefill time and the KV memory at once.
   - Hardness sources: heterogeneity of quality sensitivity across queries; variable service time (prefill ∝ tokens, decode ∝ answer length, continuous batching); contention on two resources.
   - Escapes to beat first: fixed low resolution + EDF/drop; per-user tuned static resolution; radio-only demand-aware token allocation (DemandToken-style) + default vLLM; GPU-only token pruning.
   - Closest: DemandToken (radio-only), ARMA §9.1 and Pendulum §VIII (VLM left as future work), AVA, ModServe, R15-019.
   - Premise gate: on a real VLM, the per-query oracle of resolution beats the best tuned static by ≥ 10% relative in accuracy at the same SLO, under a sourced load. P(survives) 55%.
2. **C2 — AI-RAN cell-site GPU shared by vRAN uplink processing and video/VLM inference whose loads are correlated.**
   - The same uplink traffic that raises L1 decoding load also brings the frames to infer.
   - Hardness: correlated peaks, slot-level hard deadline vs. ~100 ms inference SLO, two owners.
   - Escape: static MIG/SM partition sized for peak L1 + strict L1 priority.
   - Closest: Beaver (text LLM, independent load), YinYangRAN, R15-019 (fixed MIG).
   - Risk: emulating L1 on available GPUs (Aerial support), anchoring of L1 load. P(survives) 40%.
3. **C3 — Value-aware cross-layer drop and scheduling with 3GPP PDU-set importance and delay status across RAN and GPU, scored on quality at deadline.**
   - Hardness: value heterogeneity across frames and users + information split across owners.
   - Escape: independent EDF + drop on each side (already removes 89–93% of the deadline harm in our replay).
   - Gate: quality-at-deadline headroom over independent EDF + drop. P(survives) 35%.
4. Backup C4: twin or world-model "what-if" admission for multi-camera VLM streams (predict others' SLO and quality before admitting a stream). P 30%.

## Expectations about the agents
- At least two of three agents put a VLM + uplink + GPU coupling RQ in their top 3 (70%).
- At least two put an AI-RAN shared-GPU RQ in their top 3 (55%).
- At least one proposes mobility/handover with state, and its escape (stay at source) is a risk they may not check (50%).
- At least one proposes RL or a world model as the core method rather than as a component (60%).
