# SYS2 Literature Boundaries — Independent Source Check (Research Note)

**Scope:** Independent check of [sys1_abstractions.md](file:///home/vantai/brainstorm_idea/r2/reports/2026-12-07_huong3_sys2/reviews/gemini/sys1_abstractions.md) and [sys1_report.md](file:///home/vantai/brainstorm_idea/r2/reports/2026-12-07_huong3_sys2/reviews/gemini/sys1_report.md) against prioritized local/cited prior and official web search (`search_web`). No PDFs downloaded; no novelty or deterministic radio claims asserted.

---

## 1. Independent Check of Prioritized Cited Sources

1. **Becker & Fidler (TMC 2019 / arXiv:1608.04024)** — *A Non-Stationary Service Curve Model for Estimation of Cellular Sleep Scheduling*
   - **Method / Screened:** Lookup (`"Becker" "Fidler" "Non-Stationary Service Curve" cellular HARQ`); 7 results returned, 1 primary target screened.
   - **Evidence:** `AI-A` (metadata/abstract + local citation §II–§IV).
   - **What it narrows:** Models regenerative/transient cellular service (DRX/DTX sleep scheduling, signaling, TCP slow-start) via non-stationary service curves and min-plus convolution, and proves active-probing limits (non-convexity, super-additivity). It does **not** establish scheduler-backed downlink SDU-level commitments or post-HARQ reassembly tail bounds.

2. **RFC 9320** — *Deterministic Networking (DetNet) Bounded Latency*
   - **Method / Screened:** Lookup (`"RFC 9320" DetNet bounded latency service curve`); 8 results returned, 1 primary target screened.
   - **Evidence:** `AI-A` (RFC summary/sections §3.1–§3.2, §4.2, §7).
   - **What it narrows:** Standardizes deterministic network calculus ($\alpha(t)$ arrival envelopes, $\beta(t)$ rate-latency service curves, backlog/delay bounds) for DetNet/TSN queuing (CQF, TAS, ATS) under explicit resource reservation. It does **not** model LTE MAC/HARQ/RLC-UM packet-level service or stochastic radio tails.

3. **Official ns-3 Documentation (`ns3::RrFfMacScheduler`, `ns3::LteRlcUm`, HARQ)**
   - **Method / Screened:** Lookup (`ns-3 LTE "rr-ff-mac-scheduler" HARQ RLC UM documentation`); 12 results returned, official class/model behavior screened.
   - **Evidence:** `AI-A` (ns-3 API/model documentation).
   - **What it narrows:** `RrFfMacScheduler` prioritizes HARQ retransmissions (`HarqEnabled`) ahead of new round-robin RBG allocations; `LteRlcUm` performs segmentation/concatenation without RLC-level ARQ, so failed HARQ packets are dropped at MAC/PHY. Thus, PRB/grant size alone does not guarantee SDU completion or UE reassembly under PHY errors/HARQ.

---

## 2. New Metadata/Abstract Candidates (Max 3, Official URLs Only)

1. **Su et al., "Post-Hoc Conformal Prediction for Reliable Wireless Communications"** — `https://arxiv.org/abs/2609.26625`
   - **Method / Screened:** Keyword (`"conformal prediction" "service curve" OR "completion" wireless latency episode arxiv OR ieee`); 5 results screened.
   - **Evidence:** `AI-A` (arXiv abstract/metadata).
   - **What it narrows:** Post-hoc conformal prediction for selecting prediction sets under wireless operational constraints and quantifying miscoverage/outage probabilities—directly relevant to SYS1 Option B's episode-level probabilistic calibration and joint risk bounds.

2. **Cohen et al., "Calibrating AI Models for Wireless Communications via Conformal Prediction"** — `https://arxiv.org/abs/2212.07775`
   - **Method / Screened:** Keyword (`"conformal prediction" "service curve" OR "completion" wireless latency episode arxiv OR ieee`); 5 results screened.
   - **Evidence:** `AI-A` (arXiv abstract/metadata).
   - **What it narrows:** Distribution-free finite-sample reliability guarantees for wireless predictors under exchangeability, clarifying the boundary between calibrated prediction sets and deterministic service guarantees.

---

## 3. Synthesis on the Three Narrow Questions

- **Work-conserving service after HARQ:** Addressed in ns-3 `RrFfMacScheduler` (HARQ retransmissions preempt new transmissions) and general SNC-for-HARQ literature, but not as a deterministic SDU-level work-conserving contract in SYS1's cited prior.
- **Scheduling resources (PRB/TBS) vs. packet-level service (SDU):** Confirmed gap between PRB/TBS grants and SDU completion/reassembly in `LteRlcUm` + `RrFfMacScheduler` docs and SYS1's P6/ns-3.47 findings.
- **Joint episode-level probabilistic service and completion bounds:** Addressed at the calibration/outage level by wireless conformal prediction (`arXiv:2609.26625`, `arXiv:2212.07775`), rather than joint min-plus service-curve + tail-bound certification.
