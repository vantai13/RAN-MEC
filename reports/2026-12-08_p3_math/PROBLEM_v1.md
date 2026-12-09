# Paper 3 rebuilt as a mathematical slot-level model (v1)

Claude (orchestrator), 08/12/2026 14:58. Author's instruction (08/12 ~14:55): build the problem first as a mathematical simulation, as in the controlled FIFO panel of the old paper, find and fix what is wrong there, and only then extend to ns-3, Mininet or a real stack. Codex builds the model. The structure must be easy to rebuild.

Old paper: `~/brainstorm_idea-h3-paper/long_system_v07` ("Deadline Protection During RAN–MEC Cutovers"). Audit of its results: `~/brainstorm_idea/r2/reports/2026-12-08_ranmec_lever/AUDIT_paper3/AUDIT_REPORT.md`.

## 0. What we want to learn first
The old paper lends radio resource block groups (RBGs) from a competing bearer to the protected bearer after an edge replica change. Its gains came from two ns-3 artifacts (stock round robin never grants the final 2-PRB RBG, and it splits RBGs equally regardless of buffer, so the competitor wastes about half its grant), at a load at the capacity cliff. In a first-in first-out (FIFO) fluid model, extra service to the protected bearer can never hurt its own inherited packets, so the real trade-off is protected traffic versus competing traffic.

Question Q1. In a model without those artifacts, how much deadline-met share can any cutover-aware decision gain over the strongest scheduler that a gNB could run without cutover information?

We split the answer by information level, because this is where a cutover controller could add something a scheduler cannot:
- I0: per-UE RLC queue bytes and channel (what a standard gNB scheduler has);
- I1: I0 plus the deadline of every queued packet (what a deadline-aware scheduler such as SMEC needs);
- I2: I1 plus the release plan the edge announces at the cutover (future arrival times and sizes over a horizon H, or an arrival envelope C(u,v) as in the old paper);
- O: full knowledge of all future arrivals and channel (oracle, upper bound only).

Headroom decomposition per scenario: (best I1 policy − best I0 policy), (best I2 policy − best I1 policy), (oracle − best I2 policy).

## 1. Time and radio resources
- Slots t = 0, 1, ..., T−1 of length τ. LTE mode τ = 1 ms (FDD, every slot downlink). NR mode τ = 0.5 ms (30 kHz SCS) with a TDD pattern; a slot has N_symb(t) downlink symbols (0 for U, a fraction for S, 14 for D, minus control symbols as configured).
- Cell bandwidth N_PRB PRBs, RBG size P from the standard tables (TS 36.213 Table 7.1.6.1-1 for LTE, TS 38.214 Table 5.1.2.2.1-1 for NR), K = ceil(N_PRB / P) RBGs, the last one possibly smaller.
- Channel: frequency-flat per UE and slot (wideband CQI assumption, stated as such). UE u in slot t has MCS index m_u(t). Bytes deliverable with n PRBs: TBS(m_u(t), n, N_symb(t)) / 8 (LTE: TS 36.213 Table 7.1.7.2.1-1, taken from ns-3 `lte-amc.cc`; NR: TS 38.214 §5.1.3.2, reuse the tested `nr.py` of the R2 job).
- HARQ: optional (flag). First transmission fails with probability BLER (default 10%), retransmission after k_HARQ slots, prioritized, same PRB count.

## 2. Traffic
Packet k: UE u_k, size L_k bytes, release time e_k at its source, arrival slot a_k at the gNB RLC queue (a_k = e_k + path delay), deadline slot d_k = e_k + D_k − 1 (deadline counted from release, as in the old paper), class c_k ∈ {inherited, new, competitor, background}. Packet k is met if all its bytes are delivered by the end of slot d_k. Queues are per UE and FIFO, with segmentation across slots. Dropped packets count as missed.

Protected UE p. Two source modes:
- Old-paper mode: constant packets of fixed size at r packets per ms, exactly as in the old ns-3 code (Codex reads the exact values from the old code).
- XR mode: downlink video frames at f frames per second, frame size from the 3GPP XR traffic model (TR 38.838), segmented into packets of at most 1500 B, packet delay budget from the same source. Parameters come from job M2.

Competitor UEs: old-paper mode (constant rate as in the old code) or a sourced model from M2 (another XR UE, FTP model 3, constant bit rate, or full buffer for best effort).

### Cutover generators (the protected backlog must arise from a mechanism, never be injected, except in the reproduction mode G0)
- G0 injected backlog, old-paper mode only (q packets added at the old slot, for reproduction).
- G1 path change: replica A releases until t_c with path delay δ_A, replica B from t_c with δ_B. If δ_B < δ_A, packets from both arrive together for δ_A − δ_B.
- G2 overlap: both replicas release for a window W_o after t_c (make-before-break with bicasting, duplicates counted as load, the receiver keeps the first copy). Use only if M2 finds a source for bicasting or duplicate delivery; otherwise label it an assumption.
- G3 break and catch-up: no releases during a downtime W_b. After it, B releases the frames generated during the break whose deadlines have not expired, at pacing rate R (R = ∞ means one burst), then resumes normally.
- G4 old compute queue: A holds Q_A finished results at t_c and releases them at rate μ_A > λ.

Magnitudes (W_o, W_b, δ_A, δ_B, Q_A, μ_A) must come from M2 sources, each with a sensitivity range.

## 3. Decisions
Per downlink slot the scheduler assigns RBGs to UEs (each RBG to at most one UE). Bytes served to UE u are min(queue bytes, TBS of its PRBs). Unused granted bytes are padding. A policy may also drop a queued packet (counted missed).
Cutover-specific actions available on top of a scheduler:
- A1 lending start s: from slot s the protected UE gets priority or extra RBGs taken from competitors (the old paper's lever, with its rule that the competitor keeps enough RBGs for its reported buffer).
- A2 drop of packets that cannot meet their deadline.
- A3 edge pacing of the new replica's burst (rate cap R or a delayed start), which changes the arrival process seen by the RAN.

## 4. Policies (same information within a level; every tunable knob gets the same tuning effort)
I0:
- RR-ns3: stock ns-3 round robin (floor(N_PRB/P) RBGs used, equal split among UEs with data, no buffer awareness). Reproduction only, never a baseline in claims.
- RR: equal split, all RBGs used, a UE never gets more than its buffer needs, leftover RBGs go to other UEs with data.
- PF: proportional fair with EWMA throughput (srsRAN default parameters if M2 finds them, otherwise α = 1, window 1000 ms, labeled), buffer-aware.
- MW: max-weight (queue bytes × instantaneous rate), buffer-aware.
- LEND-fixed(s), LEND-receiver (start when every inherited packet is delivered or expired, plus feedback delay), LEND-expiry (start after the last inherited deadline): the old paper's controllers on top of RR or PF as incumbent.
I1:
- EDF: earliest deadline first across all queued packets, rate-aware tie break.
- SMEC: the SMEC ordering from `../2026-12-08_ranmec_lever/R2_weakchannel/SMEC_RULES.md` (remaining budget b ≥ 0 gets priority 1/(b/1000)^2 + 1e-8, violated requests 1e8 − b, best effort by PF), adapted to downlink. State every adaptation.
- EDF-drop: EDF plus dropping any packet that cannot finish by its deadline even if it alone received the whole remaining cell capacity.
I2:
- PLAN-MPC: every R slots solve the oracle program of §5 over the next H slots using the announced release plan and the current channel held constant (no future channel knowledge), apply the first R slots.
- CERT: the old paper's certificate (eqs. backlog, cohort, aggregate in `sections/method.tex`) used to choose the earliest lending start (or pacing rate) for which the inherited cohort is certified, with the incumbent's served bytes as the service floor. Optional in v1; implement only after the rest works.
O:
- ORACLE, defined in §5. Label it an upper bound everywhere.

## 5. Oracle program (upper bound)
Episode window [t0, t1). All policies and the oracle start from the same state at t0: warm-up slots before t0 run under the incumbent policy, identical for everyone, and packets still queued at t0 enter the program with their deadlines. Variables: p_{u,t} ≥ 0 PRBs for UE u in slot t (continuous), y_{k,t} ≥ 0 bytes of packet k served in slot t, z_k ∈ {0,1}.
- Σ_u p_{u,t} ≤ N_PRB for every slot (0 in uplink slots);
- Σ_{k of u} y_{k,t} ≤ ρ_u(t) · p_{u,t}, where ρ_u(t) = max over n of TBS(m_u(t), n, N_symb(t)) / (8n), so that the linearization can only overstate capacity;
- y_{k,t} = 0 for t < a_k or t > d_k;
- Σ_t y_{k,t} ≥ L_k · z_k;
- maximize Σ_k w_k z_k over packets with arrival in the scored range (w_k = 1 by default; class-weighted variants are reported separately).
Solve with HiGHS (scipy.optimize.milp or highspy). If a window is too large, report the LP relaxation as a looser upper bound and say so. The oracle may reorder packets within a UE (an upper bound on any FIFO policy).

## 6. Metrics
Per episode and aggregated over episodes: deadline-met share of protected packets (inherited and new separately), competitor met share, cell met share over all deadline packets, episode compliance as in the old paper (missed fraction ≤ 5% of offered protected packets), padding bytes, dropped packets, Jain index. Report frontiers (protected versus competitor met share) for policies with a knob, never one tuned point against another.

## 7. Validation before any exploration (must pass, results in the report)
- V1 TBS: LTE TBS at I_TBS 26 gives 2196 B for 24 PRB and 2385 B for 26 PRB (values from the audit, check against `lte-amc.cc`); NR TBS tests of the R2 job still pass.
- V2 the FIFO recursion q_{t+1} = [q_t + a_t − s_t]^+ and late counts reproduce the old controlled panel (P1) on at least ten of its configurations (`../2026-12-07_huong3_p1/`).
- V3 no policy beats the oracle in any episode; served bytes never exceed capacity; nothing is served before arrival.
- V4 with one UE and constant capacity, EDF meets every packet whenever the oracle does.
- V5 old-paper reproduction (G0, LTE 50 PRB, fixed MCS, RR-ns3): the competitor uses about 48% of its granted TBS; the receiver gate opens at the last inherited deadline when the last inherited packet is late; fixed starts 332/340 ms are at least as good as the receiver gate. Compare with the reference numbers that job M3 extracts.

## 8. Exploration (fine-tuning is expected; log one line per variant tried)
- E1 reproduction (V5) with artifacts on, then each artifact removed separately and together.
- E2 old-paper traffic with RR, PF, MW, EDF, SMEC, lending variants, load swept from 0.5 to 1.2 of capacity (not only at the cliff).
- E3 NR XR mode with sourced channel (3GPP UMa/UMi path loss, shadowing, fading process from M2), generators G1–G4 at sourced magnitudes, 1–4 competitors, load sweep, all policies and the oracle, headroom decomposition by information level.
- E4 tuning: knobs (lending start s, PF window, drop margin, MPC horizon H and period R, pacing rate) tuned on training seeds and evaluated on separate test seeds with the same grid size for every policy.

## 9. Reading rule and stop rule
- If in every realistic E3 regime the oracle beats the best I1 policy by less than 10 points of protected met share at equal or better competitor met share, a cutover-aware RAN decision has no large lever in this model. We then report it plainly and consider the fallback framing (certificate as a what-if model, judged by prediction accuracy and computation time).
- If a regime shows at least 10 points of oracle headroom, find the mechanism (which packets, which slots, what information), then design the controller (PLAN-MPC, CERT, pacing) and confirm once on unused seeds and regimes.
- Never call a regime realistic unless its parameters come from M2 sources.
