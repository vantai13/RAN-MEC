# Independent Review of `PROBLEM_v1.md`

*Reviewer perspective: IEEE/ACM ToN / IEEE INFOCOM / IEEE TNSM.*
*Scope: Critique of the slot-level mathematical modeling plan in `PROBLEM_v1.md` prior to Python implementation.*

---

## 1. Soundness of the model (§1–§3)

The decision to strip out ns-3 artifacts and build a clean slot-level model first is sound. However, the current formulation in §1–§3 contains several physical/protocol errors, an internal contradiction on queueing discipline, and structural choices that can either **manufacture an artificial gain** or **suppress a real one by construction**.

### 1.1 Physically wrong or under-specified RAN/MAC mechanics (§1)
1. **HARQ model is physically incomplete and breaks under NR TDD.**
   - §1 states: *"First transmission fails with probability BLER (default 10%), retransmission after $k_{\text{HARQ}}$ slots, prioritized, same PRB count."*
   - **TDD collision:** In NR TDD (`D/S/U` pattern), slot $t + k_{\text{HARQ}}$ can be an uplink slot (`N_symb = 0`), where no PDSCH retransmission can occur. Real NR HARQ timing depends on the first UL slot carrying HARQ-ACK ($K_1$) plus gNB processing and the next DL slot.
   - **Undefined multi-failure and contention semantics:** The spec does not define whether the retransmission can fail again (or how Chase combining / Incremental Redundancy changes BLER), nor what happens if prioritized retransmissions across multiple UEs in slot $t$ require more than $N_{\text{PRB}}$ PRBs.
   - **TB-to-packet and expiration semantics:** With segmentation across slots (§2), a single transport block (TB) may hold fragments of multiple packets. If a TB fails, §1 does not specify whether subsequent packets of that UE can be delivered out of order (bypassing RLC AM/UM reordering) or are head-of-line (HoL) blocked until retransmission succeeds, nor whether a PHY HARQ process cancels an in-flight retransmission when its payload's application deadline has already expired (standard L1 HARQ does not).
   - **Fixed 10% BLER punishes multi-packet frames unevenly:** A 10% BLER target is standard outer-loop link adaptation for eMBB, not tight-PDB XR/URLLC (no source; estimate: delay-critical traffic typically uses conservative MCS backoff to lower BLER). More importantly, if an XR video frame is segmented into $m$ packets across multiple TBs, the probability that at least one TB suffers a $k_{\text{HARQ}}$-slot delay is $1 - 0.9^m$, which dominates frame-level tail latency unless modeled consistently.
2. **Wideband CQI eliminates frequency-selective multi-user diversity.**
   - Assuming a frequency-flat channel per UE and slot collapses RBG allocation into a scalar PRB count per UE (ignoring *which* RBGs go to which UE). In wideband 5G NR carriers, frequency-selective scheduling is a primary mechanism through which PF and channel-aware schedulers extract capacity; removing it narrows the gap between naive and channel-aware schedulers and alters multi-UE contention.
3. **Zero control-channel (PDCCH/CCE) and per-segment header overhead.**
   - Allowing any subset of UEs to be multiplexed in every 0.5 ms slot with zero MAC/RLC segmentation overhead and no cap on scheduled UEs per TTI makes fine-grained PRB splitting unrealistically cheap (favoring fluid-like policies such as RR, PF, and MPC over coarser TDM-like schedules).

### 1.2 Internal contradiction: FIFO per UE (§2) vs. EDF and dropping (§3–§4)
- §2 specifies: *"Queues are per UE and FIFO, with segmentation across slots."*
- §4 specifies under I1: *"EDF: earliest deadline first across all queued packets, rate-aware tie break."*
- Under generator **G1** ($\delta_B < \delta_A$), a newer packet released by replica B at $t_c$ arrives at the gNB **before** an older inherited packet released by replica A at $t_c - 1$. In a strictly FIFO per-UE queue, B's later-deadline packet sits *in front of* A's earlier-deadline packet (HoL inversion).
  - If EDF obeys §2 (strictly FIFO per UE), it can only inspect the HoL packet of each UE and **cannot** serve A's earlier-deadline packet ahead of B's—contradicting "across all queued packets" and failing **V4** (1-UE EDF optimality).
  - If EDF reorders packets within UE $p$'s queue, it violates §2's FIFO constraint.
- Similarly, §3 allows dropping queued packets (A2 / `EDF-drop`). Whether dropping can excise a middle-of-queue packet or only the HoL packet is unspecified.

### 1.3 Packet-level scoring for XR frames (§2, §6) is application-broken
- §2 segments each XR video frame into packets of at most 1500 B, yet scores each packet independently (*"Packet $k$ is met if all its bytes are delivered by the end of slot $d_k$"*).
- In real XR / video streaming, a video frame is an **Application Data Unit (ADU) / 3GPP Rel-18 PDU Set**: if 19 of 20 packets of a frame arrive on time and 1 packet misses or is dropped, the frame is typically undecodable or severely corrupted.
- **How this biases the answer by construction:** Under independent per-packet scoring, `EDF-drop`, A2, and the Oracle can drop the last 1–2 packets of every frame (or drop large packets and keep small tail fragments) to report 90–95% "met share" while failing nearly 100% of video frames. Conversely, dropping packet 1 of a frame and delivering packets 2–20 still earns 95% credit. This invalidates E3's XR claims.

### 1.4 Choices that risk making Question Q1 trivial or predetermined by construction
1. **Why I2 − I1 can be trivially zero in much of the design space:**
   - In a work-conserving single-cell scheduler, an online deadline-aware I1 policy *never* idles PRBs when packets are queued. Against best-effort (no-deadline) competitors, EDF already strictly prioritizes the protected UE and pre-drains its queue as fast as physically possible; knowing a future cutover burst (I2) adds nothing because there is no unused capacity to harvest beforehand.
   - Even against deadline-bearing competitors, I2 can strictly Pareto-dominate a strong I1 policy (more protected packets at equal or better competitor met share, as required by §9) **only** via narrow mechanisms: (i) *clairvoyant overload shedding* (avoiding partial PRB investment on a currently queued packet that a *future* burst will render infeasible, or choosing lower PRB-cost packets knowing future arrivals), (ii) *pre-draining against channel/TBS non-linearity*, or (iii) *fixing an artificial FIFO inversion* via edge pacing A3. Without heterogeneity in packet sizes or UE MCS (so PRB cost per packet differs) and multi-UE deadline competition, I2's theoretical leverage over a well-designed I1 is small.
2. **Why I2 − I1 can be artificially inflated by construction:**
   - **G1 FIFO inversion:** If I1 is restricted to strict per-UE FIFO while I2 uses A3 (delaying replica B) or Oracle reorders within UE $p$, I2/Oracle wins purely by preventing B from overtaking A—an artifact of forcing two paths into one unordered FIFO queue.
   - **G2 duplicate accounting:** If both replicas send identical copies during $W_o$ and duplicates are treated as required load (or scored separately), knowing the cutover lets I2 trivially suppress/drop duplicates.
   - **Open-loop overload collapse:** With purely open-loop traffic (no TCP/QUIC/WebRTC congestion control or ABR) swept up to load 1.2 (E2) or $R=\infty$ bursts (G3), any scheduler that does not drop expired/doomed packets suffers FIFO queue collapse (every packet arrives late), handing a massive artificial win to any policy that includes A2 dropping.

---

## 2. Baselines and information levels (§0, §4)

### 2.1 Is the I0 / I1 / I2 / O split meaningful?
The conceptual separation by information level is the best design choice in `PROBLEM_v1.md`, because it directly tests what *cutover knowledge* adds beyond standard radio scheduling. However, **its current execution has three major leaks** that undermine the decomposition:

1. **Oracle (`O`) conflates five separate advantages, making `O − best I1` and `O − best I2` unreadable.**
   - Moving from `I2` (`PLAN-MPC`, no future CSI) to `O` simultaneously grants: (1) exact future arrivals over the entire episode, (2) **exact future channel (CSI) realizations** (opportunistic fading clairvoyance), (3) **intra-UE non-FIFO reordering**, (4) **continuous PRBs with peak linearized spectral efficiency $\rho_u(t)$** (no RBG quantization or padding), and (5) **zero HARQ loss/delay**.
   - In E3 with time-varying fading, future-CSI clairvoyance alone can create >10 percentage points of gap between `O` and `I1` *even with zero cutover*. Using `O − best I1` in §9's 10-point stop rule therefore risks chasing phantom "cutover headroom" that is actually future-CSI, HARQ, or RBG-relaxation slack. An intermediate **arrival-only / causal-CSI reference** (or subtracting the no-cutover `O − I1` gap) is missing.
2. **Cutover-aware policies are misclassified inside I0.**
   - §4 places `LEND-fixed(s)`, `LEND-receiver`, and `LEND-expiry` under **I0** ("what a standard gNB scheduler has", with no cutover info). Yet `LEND-receiver` requires knowing which packets are inherited and receiving receiver completion feedback, `LEND-expiry` requires knowing the last inherited packet's deadline, and `LEND-fixed(s)` uses a cutover-triggered start time $s$. None of these are I0. Placing them in I0 blurs the boundary between non-cutover and cutover-aware control.
3. **Standard 3GPP gNB QoS information is unfairly stripped out of I0.**
   - A real 4G/5G gNB without any application or cutover signaling already knows each bearer's **5QI/QCI priority**, static **Packet Delay Budget (PDB)**, and **local HoL queueing delay** ($t - a_{\text{HoL}}$) at PDCP/RLC, and runs a standard **PDCP `discardTimer`**. Limiting I0 to delay-blind, flat-priority `RR`, `PF`, and `MW` makes the "standard gNB" baseline much weaker than an actual deployed gNB.

### 2.2 Are the listed baselines the strongest reasonable ones?
No. Both I0 and I1 are missing the standard, strongest wireless baselines, and two listed I1 policies are flawed:

- **`SMEC` (§4, I1) is mathematically broken under hard-deadline scoring.**
  - §4 defines SMEC priority as $1/(b/1000)^2 + 10^{-8}$ for remaining budget $b \ge 0$, and $10^8 - b$ for violated packets ($b < 0$).
  - First, at $b = 0$, the formula **divides by zero**.
  - Second, because larger values mean higher priority ($b=10\text{ ms} \Rightarrow 10^4$; $b=1\text{ ms} \Rightarrow 10^6$), an already-violated packet ($b = -1\text{ ms}$) receives priority $10^8 + 1$—**strictly higher than any feasible packet with $b > 0.1\text{ ms}$** (and increasingly higher the later it gets!). Under a hard-deadline binary met-share metric where late packets have zero value, SMEC will actively starve feasible packets to finish dead ones. It is also channel-blind for deadline packets.
- **`EDF` and `EDF-drop` (§4, I1) are channel-blind and too weak under overload.**
  - `EDF` uses rate only as a tie-breaker; in a fading multi-UE cell (E3), serving a cell-edge or deeply faded UE over a high-MCS UE with a slightly later deadline wastes huge PRB capacity.
  - Plain `EDF` does not even state whether expired packets ($t > d_k$) are discarded; if not, they clog FIFO queues.
  - `EDF-drop` only drops a packet if it cannot finish *even if it alone receives 100% of remaining cell capacity*. Under a burst of $N$ packets each needing 15% of remaining cell capacity, *zero* packets fail this individual test, so `EDF-drop` sheds nothing up front, invests partial PRBs into doomed packets, and loses throughput.
- **No I0 or I1 baseline has a class-weight knob for Pareto frontier comparison (§6).**
  - §6 wisely requires comparing protected-vs-competitor frontiers rather than single tuned points. Yet `EDF`, `SMEC`, and `EDF-drop` have **no priority-weight or deadline-offset knob**, so they collapse to single points in the (protected, competitor) plane while cutover controllers sweep a frontier. Any policy that shifts weight toward the protected UE will beat unweighted `EDF` on protected met share simply by moving along the tradeoff curve.
- **`PLAN-MPC` (§4, I2) is weakened by holding instantaneous fading MCS constant over horizon $H$.**
  - In NR 0.5 ms slots with fast fading, freezing a momentary deep fade or fading peak across $H$ slots severely mispredicts future capacity; certainty-equivalent MPC (instantaneous CSI at slot $t$, expected/AR(1) rate for future slots $t' > t$) is a stronger, more honest I2 baseline.

### 2.3 Missing baselines
1. **Standard 3GPP gNB QoS baseline (I0+):** Strict-priority / weighted PF (GBR delay-sensitive bearer over best-effort) plus **HoL-delay-aware scheduling (M-LWDF / EXP-rule)** using gNB-local sojourn time $t - a_{\text{HoL}}$ and **PDCP `discardTimer`**. No edge or cutover signaling required.
2. **Channel-aware deadline + joint overload-shedding scheduler (strong I1):** e.g., **weighted M-LWDF / EXP-rule with true remaining budget $d_k - t$**, paired with **joint feasible-set shedding** (online Moore–Hodgson / knapsack-by-PRB-cost $L_k / \rho_u(t)$ over currently queued packets, plus immediate drop of expired packets and—in XR mode—whole-frame / PDU-Set discard). Give it a protected-vs-competitor weight knob $w_p/w_c$ (or deadline offset) to trace the full I1 Pareto frontier.
3. **Edge-only cutover baseline (I0/I1 + A3 without RAN I2):** Pure application/edge mitigation (pacing B, delaying B by $\max(0, \delta_A - \delta_B)$ to prevent G1 inversion, suppressing G2 duplicates, dropping stale frames in G3) paired with an unmodified gNB scheduler. Without this, any gain from A3 could be misattributed to cross-layer RAN control.

---

## 3. Oracle (§5): Validity as an upper bound and loopholes

**Short verdict:** As written in §5, the Oracle is **NOT** a valid upper bound for every listed policy and metric (it has concrete loopholes where a policy can **beat** it, violating V3), it breaks **V4**, and it is **too loose** in key regimes to support the §9 stop rule.

### 3.1 Loopholes where a listed policy CAN BEAT the Oracle (violating V3)
1. **Objective mismatch vs. protected met share and Pareto frontier (§5, §6, §9):**
   - The default Oracle maximizes unweighted cell-wide met packets ($\sum_k z_k$, $w_k = 1$). Any policy that favors the protected UE (`LEND`, `EDF` when protected has tighter deadlines, etc.) can **strictly beat the default Oracle on protected met share**, because the $w_k = 1$ Oracle will gladly sacrifice protected packets to serve higher-MCS or smaller competitor packets.
   - Even sweeping linear weights $w_k$ ("class-weighted variants") does **not** guarantee bounding every feasible point on the (protected, competitor) Pareto frontier, because an integer program's Pareto frontier is generally **non-convex** (weighted-sum scalarization misses unsupported points). To validly upper-bound protected met share at equal-or-better competitor met share (as §9 requires), the Oracle must use an **$\varepsilon$-constraint formulation**: maximize protected met share subject to competitor met share $\ge C_{\text{target}}$.
2. **Partially transmitted packets at the warm-up boundary $t_0$:**
   - Because §2 allows packet segmentation across slots, a packet queued at $t_0$ may already have had some bytes delivered during warm-up, leaving remaining size $L_k^{\text{rem}} < L_k$.
   - §5 writes $\sum_t y_{k,t} \ge L_k \cdot z_k$ using the full size $L_k$. A real policy only needs $L_k^{\text{rem}}$ bytes to complete that packet and can therefore **beat** the Oracle.
3. **Right-boundary truncation at $t_1$:**
   - §5 restricts slot variables to $[t_0, t_1)$ and maximizes over *"packets with arrival in the scored range"*. If a scored packet arrives at $a_k < t_1$ with $d_k \ge t_1$, the Oracle cannot serve it after $t_1 - 1$. If simulated policies run a drain-out tail past $t_1$ to finish scored packets, they can **beat** the Oracle. Conversely, if policies are also halted at $t_1$, packets near $t_1$ have artificially truncated deadlines, biasing the episode metric. The scored arrival range must strictly end at or before $t_1 - D_{\max}$ (with $t_1$ covering the full drain-out window).
4. **Action A3 (edge pacing) vs. fixed $a_k$:**
   - The Oracle is an upper bound on A3 only if: (i) the Oracle uses the **earliest possible unpaced arrivals** ($R = \infty$), never a generator-paced trace that A3 could speed up, and (ii) deadlines $d_k$ are strictly anchored to packet *generation* time rather than paced release time (otherwise delaying release shifts $d_k$ forward and beats the Oracle).
5. **G2 duplicate packets:**
   - §5 assigns an independent binary variable $z_k$ to every packet. Under G2 bicasting ("receiver keeps the first copy"), if both copies enter the MILP separately, the Oracle either gets double credit for delivering redundant copies or is forced to deliver duplicates that a deduplicating policy drops—breaking upper-bound comparability unless logical packet $m$ is constrained by $z_m \le z_{m,A} + z_{m,B}$ (or deduplicated consistently).

### 3.2 Loopholes where the Oracle is technically an upper bound, but invalidates V4 or §9
1. **V4 ("1 UE, constant capacity: EDF meets every packet whenever Oracle does") is false as written.**
   - Using the plan's own V1 numbers (LTE `I_TBS = 26`: 2196 B for 24 PRB = 91.50 B/PRB; 2385 B for 26 PRB = 91.73 B/PRB), $\rho_u(t) = \max_n \text{TBS}(m, n)/(8n)$ strictly exceeds $\text{TBS}(m, N_{\text{PRB}})/(8 N_{\text{PRB}})$ whenever $N_{\text{PRB}}$ is not the argmax of bytes/PRB. Thus the Oracle receives strictly more byte capacity per slot than 1-UE EDF and can meet all packets when EDF cannot. V4 also fails if HARQ is on or if G1 creates out-of-order arrivals under FIFO.
2. **Free queue wipe of warm-up packets at $t_0$:**
   - Pre-existing packets queued at $t_0$ have $a_k < t_0$ (outside the scored range), so they carry $w_k = 0$ in §5. The Oracle will immediately drop all warm-up packets ($y_{k,t} = 0$) at $t_0$ to start with an empty queue, whereas FIFO policies must drain them before serving scored packets—artificially inflating the Oracle's advantage at the start of the episode.
3. **HARQ omission:**
   - Because §5 omits HARQ entirely, enabling the default 10% BLER in §1 imposes a 10% PRB retransmission overhead (~9.1% effective capacity loss before counting $k_{\text{HARQ}}$ delay) on every real policy while leaving the Oracle lossless. This alone can exceed the 10-point headroom threshold in §9.
4. **LP relaxation fallback destroys hard-deadline semantics:**
   - In the LP relaxation ($z_k \in [0, 1]$), delivering 90% of a packet's bytes yields $z_k = 0.9$ instead of 0. Under burst overload (load $> 1$), the LP relaxation gets fractional credit on partially served packets with zero waste, making it far too loose to be informative for §9 (and destructive if used inside `PLAN-MPC`).
5. **Continuous PRBs + peak $\rho_u(t)$ vs. discrete RBGs:**
   - At low MCS (where TBS/PRB is much smaller at $n=1$ than at large $n$) or high MCS with large NR RBG size $P$ (where a single RBG carries more bytes than a small packet, forcing padding), continuous PRBs with $\rho_u(t)$ overstate usable capacity substantially.

---

## 4. Mechanisms of backlog at a replica change (§2)

*Note on sources: I did not open external papers or 3GPP documents during this independent review; accordingly, every quantitative figure below not drawn directly from `PROBLEM_v1.md` is explicitly marked as an **estimate (no source)**.*

### 4.1 Misrepresented mechanisms in G1–G4
- **G1 (Path change, $\delta_B < \delta_A$):**
  - *Misrepresentation:* Interleaving packets from replica A and replica B directly into a single per-UE FIFO RLC queue creates artificial HoL deadline inversion (B ahead of A). In real 5G MEC relocations (e.g., 3GPP SSC Mode 3 make-before-break or UL-CL/Branching Point switching), the two paths typically traverse separate PDU sessions or GTP-U tunnels, or use GTP-U End-Marker buffering to preserve order. Moreover, if both paths serve a single cell, the backhaul delay difference $\delta_A - \delta_B$ between a farther edge/cloud node and a closer MEC node (no source; estimate: on the order of 5–20 ms) may overlap only 0–2 video frames at typical XR frame rates (no source; estimate: 30–120 fps, i.e., 8.3–33.3 ms per frame), which is small unless the path change is cloud-to-local.
- **G2 (Overlap / bicasting):**
  - *Misrepresentation:* Standard 5G make-before-break (SSC Mode 3) keeps the old PDU session alive while establishing the new session and shifting flows; it does *not* typically bicast duplicate full-rate downlink video streams over the same congested radio cell. (3GPP PDCP packet duplication is a dual-connectivity/multi-leg radio reliability feature, not two MEC replicas duplicating on one carrier.) Modeling duplicate streams as unavoidable radio load without testing trivial deduplication misrepresents the problem.
- **G3 (Break and catch-up):**
  - *Misrepresentation for XR mode:* Interactive XR / cloud gaming / teleoperation does **not** buffer and burst stale historical frames generated during a replica freeze $W_b$—if the user's head pose moved during $W_b$, old frames are obsolete, and if $W_b$ exceeds the XR PDB (no source; estimate: ~10–15 ms for tight XR/cloud gaming), every frame from the break has already expired anyway. Catch-up bursting of queued items generated during $W_b$ applies to non-idempotent transactional/telemetry/analytics streams, not live XR video.
- **G4 (Old compute queue):**
  - *Misrepresentation:* Saying replica A "holds $Q_A$ finished results at $t_c$ and releases them at rate $\mu_A > \lambda$" lacks a physical trigger—why was A holding finished results before $t_c$, and why does its egress rate suddenly jump above $\lambda$ at $t_c$? The physically real version is **in-flight compute pipeline draining**: requests submitted to A before $t_c$ continue finishing at A's compute/drain rate while B simultaneously starts returning results for requests submitted after $t_c$.

### 4.2 Real backlog and deadline-crunch mechanisms missing from §2
1. **Video encoder resync / IDR keyframe (I-frame) spike (critical for XR mode):**
   - When switching to a new replica B (especially when GPU encoder state cannot be live-migrated transparently), B's encoder must emit an intra-coded **IDR/I-frame** (plus decoder init headers) to start the new stream cleanly. An I-frame is much larger than steady-state P-frames (no source; estimate: 3×–10× larger), creating a genuine, unavoidable downlink burst at $t_c$ even when downtime $W_b = 0$, and dropping it stalls decoding for an entire Group of Pictures.
2. **UPF / gNB GTP-U End-Marker hold-and-flush burst (in-order path switch):**
   - During N3 path switching / UPF relocation, to avoid out-of-order delivery (the exact artifact G1 creates), the gNB or intermediate UPF buffers arriving packets from the new path until the GTP-U End Marker arrives on the old path, then **flushes the buffered new-path packets in an ordered burst**. This is a real network-layer mechanism that produces a burst without FIFO inversion and without replica downtime.
3. **Transport-layer transients (TCP/QUIC connection setup, slow start, reordering, and retransmissions):**
   - Switching IP anchors (SSC Mode 3) or migrating a QUIC/TCP connection introduces handshake/path-validation stalls (no source; estimate: 1–2 RTTs), congestion-window reset (slow start) or bursty pacing release, and—if packets are reordered or lost across the switch—fast retransmissions and transport-level HoL blocking that inflate both effective load and delay.
4. **Cold-start / post-copy compute latency inflation at replica B (slack collapse without byte burst):**
   - Under post-copy container migration (demand paging / remote page faults) or cold CPU/GPU/model caches on replica B, post-cutover compute time rises temporarily (no source; estimate: tens to hundreds of ms for container/VM live-migration handover tails or cold inference spikes). Even if arrival rate stays at $\lambda$, the packets arrive at the gNB with *shrunk remaining deadline slack* ($D_k - \text{compute\_time} - \delta_B$), creating acute deadline pressure at the RAN.
5. **Coupling with radio handover / cell-edge channel drop:**
   - In 5G MEC, replica cutovers are most frequently triggered by **UE mobility** across gNBs or edge zones. A handover introduces a radio interruption window (no source; estimate: ~10–50 ms for legacy HO, near-zero for DAPS/CHO) during which the UE receives 0 DL PRBs while forwarded packets accumulate over Xn, often coinciding with poor cell-edge MCS. If the paper scopes this out (e.g., server load-balancing / maintenance cutover in a static cell), it should state that explicitly.
6. **Interactive UL–DL request batching:**
   - For request-response edge services (pose/sensor uplink $\to$ rendered/inferred downlink), uplink requests queued during a replica stall arrive at B together and generate a synchronized downlink response burst (coupled to NR TDD UL/DL slots).

---

## 5. What a reviewer would attack first if the final paper claimed a gain from a cutover-aware controller

If a submitted paper claims a substantial gain from a cutover-aware RAN controller (`PLAN-MPC`, `CERT`, `LEND`, or A3) based on this plan, a demanding ToN/INFOCOM/TNSM reviewer will attack in this order:

1. **"You beat crippled baselines—and didn't compare Pareto frontiers fairly."**
   - I0 lacks 5QI priority, HoL-delay scheduling (M-LWDF/EXP-rule), and PDCP `discardTimer`; I1 is channel-blind (`EDF`), suicidal under overload (`SMEC` prioritizes dead packets), and lacks joint overload shedding (`EDF-drop` only tests individual feasibility); and none of the I0/I1 baselines have a protected-vs-competitor weight knob. The reviewer will argue that any claimed gain vanishes against a weighted, channel-aware I1 scheduler with joint shedding and frame discard.
2. **"Why is this a cross-layer RAN problem instead of a trivial edge/transport fix?"**
   - If gains come from G1 FIFO inversion, G2 duplicate traffic, or G3 unpaced stale bursts, the reviewer will ask why the edge server / UPF doesn't simply delay replica B by $\delta_A - \delta_B$, deduplicate, or drop/pace stale frames—requiring zero MEC-to-gNB real-time control plane. Without an ablation showing **I2 (RAN + edge) beating I1 + edge-only (A3)**, the architectural motivation collapses.
3. **"Your I2 assumption (exact future arrivals with zero delay/error) is unrealistic."**
   - §0/§4 gives I2 exact future arrival times and packet sizes over horizon $H$ with zero MEC-to-gNB signaling latency. For stochastic XR frames (TR 38.838), the edge doesn't even know exact encoded frame sizes before rendering/encoding, and real NEF/E2/application-to-gNB signaling carries jitter and delay. A reviewer will reject a controller that relies on noiseless, instantaneous future byte schedules.
4. **"Your XR metric (per-packet met share) and open-loop PHY/MAC model are too simplified to trust."**
   - Scoring 1500 B packets independently instead of XR video frames (PDU Sets) lets drop policies cheat; open-loop traffic ignores TCP/QUIC/ABR feedback; wideband CQI removes frequency selectivity; and the HARQ model is broken under NR TDD. Reviewers will ask whether the gain is an artifact of the toy simulator.
5. **"Your Oracle headroom conflates cutover value with future-CSI clairvoyance, HARQ loss, and MILP/LP relaxation."**
   - Claiming "X points of headroom" from `O − I1` when `O` knows future fading, ignores HARQ, uses continuous PRBs with peak $\rho_u$, reorders FIFO queues, and wipes warm-up queues for free will be flagged immediately as an invalid attribution.

---

## 6. Five concrete changes to the plan, ranked by importance

### 1. Fix the Oracle (§5) and decouple cutover headroom from CSI/HARQ/relaxation slack
- **Change:**
  1. Replace the default $w_k=1$ objective with an **$\varepsilon$-constraint MILP** (maximize protected met share subject to competitor met share $\ge C$) to validly upper-bound the (protected, competitor) Pareto frontier.
  2. Fix the four validity bugs: use remaining bytes $L_k^{\text{rem}}$ for packets partially served before $t_0$; enforce a drain-out tail ($t_1 > \max d_k$ for all scored packets); account for pre-existing warm-up packets fairly (either include them in the state/objective or force warm-up queue draining); anchor $a_k$ to unpaced ($R=\infty$) arrivals and $d_k$ to generation time; and model G2 logical packets once ($z_m \le z_{m,A} + z_{m,B}$). Do not use LP relaxation for hard-deadline met counts.
  3. Add a **no-cutover control run** (identical channel, load, and competitors, without cutover) and/or an **arrival-only, frozen/mean-CSI reference** so the §9 10-point stop rule measures *actual cutover arrival headroom*, not future-CSI clairvoyance, HARQ loss, or continuous-PRB slack.
- **Reason:** The entire scientific go/no-go decision (§9) and validation (V3, V4) rely on the Oracle; as written, policies can beat the Oracle on protected met share and warm-up boundaries, while future CSI and omitted HARQ can falsely trigger the 10-point stop rule.

### 2. Upgrade and repair the I0 and I1 baselines—and give every information level a Pareto weight knob (§4, §6)
- **Change:**
  1. Move `LEND-fixed`, `LEND-receiver`, and `LEND-expiry` out of I0 (they use cutover state/deadlines).
  2. Add standard 3GPP gNB mechanisms to I0 (no app/cutover info): **weighted/priority PF + PDCP `discardTimer`** and **HoL-delay M-LWDF / EXP-rule** (using gNB-local sojourn time $t - a_{\text{HoL}}$).
  3. Repair I1: fix or remove `SMEC`'s broken violated-packet rule ($10^8 - b$ and $b=0$ division by zero); resolve the **FIFO vs. intra-UE reordering** ambiguity for `EDF` explicitly (test both, or separate FIFO inversion from scheduling); and add a **channel-aware, joint-overload-shedding I1 scheduler** (e.g., weighted M-LWDF/EXP-rule using true $d_k - t$, combined with online feasible-set / PRB-cost shedding and immediate drop of expired packets).
  4. Give I0 and I1 baselines a **protected-vs-competitor weight (or deadline-offset) knob** so every information level traces a comparable Pareto frontier in §6.
- **Reason:** Without strong, channel-aware, frontier-capable I0/I1 baselines, any measured `I2 − I1` or `I1 − I0` gain will be dismissed by reviewers as a strawman or mere weight shifting along the same frontier.

### 3. Switch XR mode to frame-level (PDU-Set) delivery and add physically realistic cutover backlog generators (§2, §6)
- **Change:**
  1. In XR mode (E3), make **frame (PDU-Set) deadline-met share** (all packets of a frame delivered by $d_{\text{frame}}$) the primary metric, update the MILP to use frame-level binaries $z_f$, and allow **whole-frame discard** (3GPP Rel-18 PSIHI style) in I1.
  2. Replace or augment G3's stale-frame burst for XR with two realistic mechanisms: **(a) Encoder IDR/keyframe spike** at replica B upon cutover (large single frame even with $W_b = 0$) and **(b) UPF/gNB GTP-U End-Marker hold-and-flush burst** (ordered release, without G1's artificial FIFO inversion). Clarify G4 as an in-flight compute pipeline drain, and include a cold-start compute-delay inflation variant (shrunk remaining PDB).
- **Reason:** Per-packet scoring on segmented XR frames allows drop policies and the Oracle to "cheat" by breaking every frame while reporting >90% met share, and G1–G4 currently miss the dominant real-world XR cutover bursts (IDR keyframe spikes and ordered End-Marker flushes).

### 4. Isolate edge-only mitigations (A3) from cross-layer RAN I2, and model I2 imperfections (§3, §4, §8)
- **Change:**
  1. Evaluate **edge-only actions (I0/I1 + A3 pacing/delay/dedup)** as an explicit intermediate ablation before crediting cross-layer RAN scheduling (`PLAN-MPC`, `CERT`).
  2. In `PLAN-MPC`, replace "hold instantaneous fading MCS constant over horizon $H$" with **instantaneous CSI at slot $t$ + expected/AR(1) rate for $t' > t$**, and test sensitivity to **MEC-to-gNB signaling delay** and **imperfect future frame-size forecasts** (mean/envelope rather than exact $L_k$).
- **Reason:** Reviewers will immediately ask whether simple edge-side pacing/deduplication captures the entire gain without touching the gNB, and whether I2 survives realistic signaling lag and stochastic XR frame sizes. Holding a momentary fade constant over $H$ also artificially handicaps `PLAN-MPC`.

### 5. Fix HARQ specification and validation test V4, and keep HARQ decoupled from the core headroom bound (§1, §7)
- **Change:**
  1. Fully specify HARQ for NR TDD (retransmission on the next DL slot after $K_1 + N_2$, multi-retx / combining rule, PRB overflow tie-breaking across UEs, TB-to-packet HoL blocking, and expired-TB handling). Run the primary E3 Oracle headroom decomposition with **HARQ OFF** (so the Oracle bound is tight), then re-run **HARQ ON** as a separate robustness check without comparing HARQ-on policies directly against a HARQ-off Oracle.
  2. Restrict **V4** to its actual mathematical validity domain (single UE, exact matched per-slot byte capacity without $\max_n$ TBS slack, HARQ off, and monotonic deadlines or non-FIFO EDF), and add a validation check that **V3** holds under the $\varepsilon$-constraint Oracle across all policies and actions (including A3 and warm-up boundaries).
- **Reason:** As written, HARQ is unimplementable without ad-hoc assumptions under NR TDD, loosens the Oracle bound by ~9.1% effective capacity plus $k_{\text{HARQ}}$ delay at the default 10% BLER, and V4 can fail purely due to the $\rho_u(t)$ linearization slack already visible in V1's own LTE TBS numbers.
