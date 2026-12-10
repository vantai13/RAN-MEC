# Independent Gate-0 Critique: Coordinated Multi-User Edge Handover Migration

**Reviewer stance:** Skeptical IEEE networking journal reviewer  
**Bottom line:** As framed, the problem mostly disappears in deployed 5G networks under simple operator escapes; it survives only in a narrow, structurally contradictory corner of the parameter space.

---

## Notation

- $D$: end-to-end frame deadline [ms]
- $T_{\text{ran}}$: base UE $\leftrightarrow$ local edge RTT [ms]; $T_{\text{ho,ran}}$: radio handover interruption [ms]
- $T_{\text{comp}}$: base frame processing/inference latency [ms]; $T_{\text{q},B}$: added GPU queuing delay at site $B$ [ms]
- $\sigma = D - T_{\text{ran}} - T_{\text{comp}}$: baseline latency slack [ms]
- $\Delta_{\text{detour}}$: extra round-trip network delay when UE is at $B$'s RAN but served by site $A$ [ms] ($\Delta_{BC}$ similarly for third site $C$)
- $N$: users of the application handing over within a $100\text{ ms}$ burst [users]
- $S$: per-user state size [MB] ($8S$ in Mb); $W$: handover prediction lead time [ms]
- $R_{AB}$: usable inter-site bandwidth for state migration [Gbps = Mb/ms]
- $M_B$, $N_{\text{bg},B}$, $M_B^{\text{free}} = M_B - N_{\text{bg},B}$: site $B$ GPU user capacity, background users, and free slots [users]
- $T_{\text{dwell}}$: user dwell time in site $B$'s coverage area [s]

---

## 1. Escape Options (No Multi-User Coordinator Needed)

| # | Escape option | Sufficient condition (formula) | What it eliminates |
|---|---|---|---|
| **E1** | **Do nothing (stay on site $A$, accept detour)** — default 3GPP PDU session anchor at $A$ (N9/N3 forwarding) | $\Delta_{\text{detour}} \le \sigma - T_{\text{q},A}$ and $N \cdot b_{\text{data}} \le R_{AB}^{\text{data}}$ | Both link contention and site-$B$ GPU contention |
| **E2** | **Stay on $A$, then stagger migrations one-by-one** — simple FIFO queue (concurrency $= 1$) after handover | $\Delta_{\text{detour}} \le \sigma - T_{\text{q},A}$, $\frac{8 N S}{R_{AB}} \ll 1000\,T_{\text{dwell}}$, and $N \le M_B^{\text{free}}$ | Inter-site link burst contention |
| **E3** | **Early / continuous pre-copy to next site** — replicate deltas or start pre-copy $T_{\text{pre}} \gg W$ ahead along 1D road/rail corridor ($K_{\text{nbr}} = 1$ in travel direction) | $N \cdot \frac{8 S}{R_{AB}} \le T_{\text{pre}}$ (or $N_{\text{act},A} K_{\text{nbr}} r_{\text{dirty}} \le R_{AB}^{\text{repl}}$), $N \cdot \frac{8 S_{\text{delta}}}{R_{AB}} \le W$, and $N \le M_B^{\text{free}}$ | Link burst during the $100\text{ ms}$ window $W$ |
| **E4** | **Slim-state or stateless redesign** — keep geography/HD maps static at $B$; migrate only compact tracker state $S_{\text{min}}$ (KB) or cold-start on $B$ | $N \cdot \frac{8 S_{\text{min}}}{R_{AB}} \le W$ (or cold-start re-association $T_{\text{rebuild}} \le D_{\text{stall,max}}$) and $N \le M_B^{\text{free}}$ | Link contention |
| **E5** | **Over-provision link/GPU or consolidate MEC sites** — 10–100 Gbps metro fiber, lower target GPU load $\rho_B$, or regional PoP covering many gNBs (no inter-site handover) | Link: $R_{AB} \ge \frac{8 N S}{W}$; GPU: $(1 - \rho_B) M_B \ge N$; Consolidation: extra access RTT $\Delta_{\text{agg}} \le \sigma$ | Link and/or GPU contention |
| **E6** | **Local quality/model scaling at $B$** — downscale resolution or switch to lighter model during burst (GPU cost scaled by $\gamma < 1$, compute drops to $T'_{\text{comp}}$) | $(N_{\text{bg},B} + N)\,\gamma \le M_B$ and $T_{\text{ran}} + T'_{\text{comp}} + T'_{\text{q},B} \le D$ | GPU contention (and increases slack $\sigma$, unlocking E1) |
| **E7** | **Local admission cap + FIFO serialization (tuned simple rule)** — accept up to $k = \min\!\big(M_B^{\text{free}}, \lfloor R_{AB} W / (8S) \rfloor\big)$ users serialized at full line rate; overflow stays on $A$ | If $\Delta_{\text{detour}} \le \sigma$: meets all deadlines whenever $A$ stays uncongested. If $\Delta_{\text{detour}} > \sigma$ and users are homogeneous: already maximizes users meeting $D$ on $\{A,B\}$ | Need for a global coordinator (under homogeneous users) |
| **E8** | **On-device fallback during transient** — run lightweight inference on vehicle SoC or phone NPU for 100–500 ms | $T_{\text{comp}}^{\text{local}} \le D$ (within transient accuracy tolerance) | Handover deadline misses for AR / single-vehicle perception |

---

## 2. Decisive Parameters in Deployed 5G Networks Today

| Parameter | Realistic 5G range today | Basis / source | Certainty |
|---|---|---|---|
| Base RAN + local edge RTT ($T_{\text{ran}}$) | **12–25 ms** (commercial 5G SA, TDD 3.5 GHz); **5–10 ms** (private/co-located 5G) | Commercial 5G measurements (Narayanan et al., *"A First Look at Commercial 5G Performance on Smartphones"*, 2020; Xu et al., *"Understanding Operational 5G: A First Measurement Study on Its Coverage, Performance and Energy Consumption"*, 2020 — both well-known 2020 studies on NSA ~20–35 ms, improved in 5G SA) and *3GPP TR 38.913* (2016/2017+) | **Sure** |
| Radio handover interruption ($T_{\text{ho,ran}}$) | **20–50 ms** (standard NR L3 HO); **0–5 ms** (Rel-16 DAPS, rare commercially) | *3GPP TS 38.300* (Rel-16, 2020) and standard NR mobility behavior | **Sure** |
| Inter-site detour RTT ($\Delta_{\text{detour}}$) | **0.5–3 ms** (adjacent far-edge, 1–10 km metro fiber); **2–10 ms** (metro PoPs, 20–100 km); **8–25 ms** (core-tromboned, no east-west link) | Fiber physics ($\approx 0.01\text{ ms/km}$ RTT at $204\text{ km/ms}$) plus 1–5 ms L3/GTP-U N9 hop overhead | **Sure** on physics/hops; **Unsure** how often commercial MEC lacks east-west peering |
| Usable inter-site migration link ($R_{AB}$) | **0.2–1 Gbps** (microwave / tight slice); **1–5 Gbps** (shared 10G fiber); **10–100 Gbps** (dedicated 10G / metro PoP) | Standard 5G transport (10G fiber macro backhaul; 10G–100G metro Ethernet) | **Sure** on link rates; **Unsure** on operator QoS slice for migration |
| Simultaneous handovers in 100 ms ($N$) | Vehicles: **1–4** typical (4 lanes $\times$ 2–3 m slice at 25 m/s), **5–15** synchronized burst. Train/bus (one MNO, one app): **1–5** today, **15–40** aggressive future | Road/rail kinematics (100 m train at 30 m/s takes 3.3 s to cross a line unless using an onboard relay) and single-carrier app penetration | **Moderate** on kinematics; **Unsure** on future app adoption |
| State size ($S$) & lead time ($W$) | Brief assumes **$S = 3\text{ MB}$**, **$W = 100\text{ ms}$** (EdgeWarp, arXiv:2412.10927). Realistic $S$: **0.05–5 MB** (AR/V2X tracker/features), **<0.05 MB** (game server session) or **500–4000 MB** (cloud-gaming VRAM). Realistic $W$: **80–160 ms** (A3 TTT, *3GPP TS 38.331*, 2018+) or **1–5 s** (1D road/rail trajectory) | *3GPP TS 38.331* for A3 TTT; standard CV/gaming architectures. *(Note: EdgeWarp numbers taken from brief; I have not inspected arXiv:2412.10927 directly.)* | **Sure** on TTT & VRAM vs tracker gap; **Unsure** what EdgeWarp's 3 MB represents |
| Compute time ($T_{\text{comp}}$) & GPU demand ($u$) | V2X perception: **80 ms** (brief; realistic heavy 3D fusion **20–80 ms**, $u \approx 0.4\text{–}0.8\text{ GPU}$ at 10 Hz). AR detection: **10–25 ms** typical (TensorRT YOLOv8 on L4/A10, $u \approx 0.1\text{–}0.2\text{ GPU}$ at 15 FPS), **40–60 ms** heavy. Gaming: **1–4 ms** tick or **10–15 ms** render+encode | Standard GPU inference benchmarks (NVIDIA T4/L4/A10 TensorRT) and brief | **Sure** on 2D AR & gaming; **Moderate** on 3D V2X fusion |
| Site GPU pool ($M_B$) & load ($\rho_B$) | Far-edge: **1–4 GPUs**; regional MEC: **8–64+ GPUs**. Typical load $\rho_B = \mathbf{30\%\text{–}70\%}$ | Commercial MEC deployments (AWS Wavelength / telco PoPs) and M/G/1 queuing limits | **Moderate** on load; **Unsure** on far-edge GPU counts (few deployed) |
| Site dwell time ($T_{\text{dwell}}$) | **25–150 s** (1–3 km far-edge at 20–40 m/s); **250–2500 s** (metro PoP) | Geometry ($d / v$) | **Sure** |

---

## 3. Paper Calculation

### Shared Link Arithmetic ($S = 3\text{ MB} = 24\text{ Mb}$, $W = 100\text{ ms}$, $1\text{ Gbps} = 1\text{ Mb/ms}$)

- Burst migration time for $N$ users: $T_{\text{mig}}(N) = \frac{24N}{R_{AB}}\text{ ms}$.
- Max users migrating within $W = 100\text{ ms}$: $N_{\max}^{\text{link}} = \lfloor 100\,R_{AB} / 24 \rfloor$:
  - $R_{AB} = 0.5\text{ Gbps} \Rightarrow N_{\max}^{\text{link}} = 2$ users ($T_{\text{mig}}(10) = 480\text{ ms}$).
  - $R_{AB} = 1\text{ Gbps} \Rightarrow N_{\max}^{\text{link}} = 4$ users ($T_{\text{mig}}(10) = 240\text{ ms}$, $T_{\text{mig}}(20) = 480\text{ ms}$).
  - $R_{AB} = 5\text{ Gbps} \Rightarrow N_{\max}^{\text{link}} = 20$ users ($T_{\text{mig}}(20) = 96\text{ ms}$).
  - $R_{AB} = 10\text{ Gbps} \Rightarrow N_{\max}^{\text{link}} = 41$ users ($T_{\text{mig}}(20) = 48\text{ ms}$).

### Application 1: Vehicle Perception Sharing ($D = 100\text{ ms}$, $T_{\text{comp}} = 80\text{ ms}$)

- **Slack:** Commercial 5G SA ($T_{\text{ran}} = 15\text{ ms}$): $\sigma = 100 - 80 - 15 = \mathbf{5\text{ ms}}$. Co-located 5G ($T_{\text{ran}} = 8\text{ ms}$): $\sigma = \mathbf{12\text{ ms}}$.
- **Where escapes are enough:**
  - **E1/E2 (detour / stagger):** Between adjacent far-edge sites ($\Delta_{\text{detour}} = 2\text{ ms} \le 5\text{ ms}$), total delay $= 80 + 15 + 2 = 97\text{ ms} \le 100\text{ ms}$. Staggering $N = 10$ vehicles at $R_{AB} = 1\text{ Gbps}$ drains in $240\text{ ms} \ll T_{\text{dwell}} = 30\text{ s}$.
  - **E3 (road pre-copy, $T_{\text{pre}} = 2000\text{ ms}$):** $N = 15$ vehicles $= 360\text{ Mb}$; at $R_{AB} = 1\text{ Gbps}$, finishes in $360\text{ ms} \ll 2000\text{ ms}$ (needs only $0.18\text{ Gbps}$).
  - **E4 (slim tracker state, $S_{\text{min}} = 0.05\text{ MB} = 0.4\text{ Mb}$):** $N = 15$ takes $6\text{ Mb} / 1\text{ Gbps} = 6\text{ ms} \ll 100\text{ ms}$.
  - **E5 (10G fiber):** Handles $N \le 41$ vehicles inside $100\text{ ms}$ with zero link contention.
  - **E6 (model scaling):** Halving $T_{\text{comp}}$ from $80\text{ ms}$ to $40\text{ ms}$ raises $\sigma$ to $45\text{ ms}$ (making even a $15\text{ ms}$ core-tromboned detour pass at $70\text{ ms}$) and doubles GPU capacity.
- **Where escapes fail:**
  - **E1/E2 fail** if $\Delta_{\text{detour}} > \sigma$ (e.g., core-tromboned $\Delta_{\text{detour}} = 12\text{ ms} \Rightarrow 80 + 15 + 12 = 107\text{ ms} > 100\text{ ms}$).
  - **GPU contention bites** if $T_{\text{comp}} = 80\text{ ms}$ is rigid (E6 disallowed): at $10\text{ Hz}$, $u = 0.4\text{–}0.8\text{ GPU/vehicle}$, so a 4-GPU far-edge site has $M_B = 5\text{–}10\text{ vehicles}$; at $\rho_B = 60\%$, $M_B^{\text{free}} = 2\text{–}4\text{ vehicles}$. A burst of $N = 8\text{ vehicles}$ exceeds $M_B^{\text{free}}$. *However*, if $\Delta_{\text{detour}} > \sigma$ AND $N > M_B^{\text{free}}$, keeping overflow vehicles on $A$ also misses deadlines—a coordinator only helps if a third site $C$ has $\Delta_{BC} \le \sigma$ and spare GPU.

### Application 2: Multiplayer Gaming ($D = 17\text{ ms}$)

- **Baseline feasibility check (problem breaks before migration):**
  - Commercial 5G SA ($T_{\text{ran}} = 15\text{ ms}$) + $T_{\text{comp}} = 3\text{ ms}$ (minimal game tick) $= \mathbf{18\text{ ms} > 17\text{ ms}}$ ($\sigma = -1\text{ ms}$).
  - Non-DAPS radio handover interruption alone is $20\text{–}50\text{ ms} > 17\text{ ms}$.
  - Real cloud-gaming GPU rendering + encode + decode takes $\ge 15\text{ ms}$ (with 0.5–4 GB VRAM state, not 3 MB), while authoritative multiplayer servers cannot migrate per player without splitting the match.
- **Taking the brief's assumptions at face value** (idealized DAPS + co-located 5G: $T_{\text{ran}} = 8\text{ ms}$, $T_{\text{comp}} = 4\text{ ms} \Rightarrow \sigma = \mathbf{5\text{ ms}}$; train burst $N = 20$):
  - **Where escapes are enough:** Far-edge detour ($\Delta_{\text{detour}} = 2\text{ ms} \le 5\text{ ms}$) passes E1/E2 ($14\text{ ms} \le 17\text{ ms}$; drains in $240\text{ ms}$ at $2\text{ Gbps}$). Train-corridor pre-copy (**E3**, $T_{\text{pre}} = 3000\text{ ms}$) for $N = 30$ requires only $30 \times 24 / 3000 = 0.24\text{ Gbps}$. A 10G link (**E5**) migrates $N = 20$ in $48\text{ ms} < 100\text{ ms}$.
  - **Where escapes fail:** Metro/tromboned detour ($\Delta_{\text{detour}} = 10\text{ ms} > 5\text{ ms}$) breaks E1/E2; a $1\text{ Gbps}$ link breaks burst migration ($T_{\text{mig}}(20) = 480\text{ ms} > 100\text{ ms}$); GPU rendering at $u = 0.5\text{ GPU/player}$ caps a 4-GPU site at $M_B = 8\text{ players} < 20\text{ players}$.

### Application 3: Mobile AR Object Detection ($D = 100\text{ ms}$)

- **Slack:**
  - Typical edge detector ($T_{\text{ran}} = 20\text{ ms}$, $T_{\text{comp}} = 15\text{ ms}$): $\sigma = 100 - 35 = \mathbf{65\text{ ms}}$.
  - Heavy AR pipeline ($T_{\text{ran}} = 20\text{ ms}$, $T_{\text{comp}} = 60\text{ ms}$): $\sigma = 100 - 80 = \mathbf{20\text{ ms}}$.
- **Where escapes are enough:**
  - **E1/E2 (detour / stagger):** Even a $20\text{ ms}$ core-tromboned detour gives $55\text{ ms} \le 100\text{ ms}$ (typical) and $100\text{ ms}$ (heavy); metro detour ($10\text{ ms}$) gives $45\text{ ms}$ and $90\text{ ms}$. Draining $N = 30$ users at $1\text{ Gbps}$ takes $720\text{ ms} \ll T_{\text{dwell}} = 30\text{–}300\text{ s}$.
  - **E4 (slim state / cold-start):** Detection is per-frame; $0.05\text{ MB}$ tracker state for $N = 40$ users $= 16\text{ Mb}$, taking $16\text{ ms}$ at $1\text{ Gbps}$ (or $0\text{ ms}$ on cold-start).
  - **E7 (local GPU cap + stay on $A$):** At $15\text{ FPS}$ and $t_{\text{gpu}} = 10\text{ ms}$ ($u = 0.15\text{ GPU/user}$), a 4-GPU site holds $M_B = 24\text{ users}$; at $\rho_B = 50\%$, $M_B^{\text{free}} = 12\text{ users}$. If $N = 20\text{ users}$ arrive, $12\text{ users}$ move to $B$ and $8\text{ users}$ stay on $A$ at $55\text{ ms} \le 100\text{ ms}$ — zero missed deadlines, no coordinator needed.
  - **E8 (on-device NPU):** Local YOLO-nano/MobileNet runs in $15\text{–}30\text{ ms} \ll 100\text{ ms}$ during handover.
- **Where escapes fail:** Only under an artificial pile-up: $T_{\text{comp}} \ge 70\text{ ms}$ (no model scaling, no NPU fallback), $\Delta_{\text{detour}} > 15\text{ ms}$, non-reconstructible $3\text{ MB}$ state, and $N > M_B^{\text{free}}$ simultaneously.

---

## 4. Verdict and the Corner

**Verdict:** **The problem does not exist in today's deployed 5G networks** for the three named applications, and even in principle it only exists in a very narrow corner.

**The structural contradiction:** The problem requires *simultaneously* having far-edge scarcity (small 1–4 GPU sites, $<2\text{ Gbps}$ links, frequent boundary crossings) and regional-edge detours ($\Delta_{\text{detour}} > \sigma$). In real topologies, these pull in opposite directions: adjacent far-edge sites are 1–10 km apart ($\Delta_{\text{detour}} = 1\text{–}3\text{ ms}$, so staying on $A$ / staggering works), whereas distant regional PoPs have 10–100 Gbps interconnects and large GPU clusters (so bursts of 10–40 users do not saturate them).

**The narrow corner where a coordinator genuinely beats a tuned simple rule** requires **all six** conditions at once:
1. Rigid tight slack $\sigma \in [2, 10]\text{ ms}$ (no quality/model scaling E6, no on-device fallback E8) plus DAPS handover ($T_{\text{ho,ran}} < 5\text{ ms}$).
2. Detour exceeds slack ($\Delta_{\text{detour}} > \sigma$, e.g., far-edge sites with no east-west peering that trombone 10–20 ms via a central core).
3. Tight link ($8NS/R_{AB} > W$, i.e., $R_{AB} \lesssim 1\text{–}2\text{ Gbps}$ for $N \ge 10$) and/or saturated small GPU pool ($N > M_B^{\text{free}}$ on a 1–4 GPU site at $\rho_B \ge 60\%$).
4. Non-reconstructible, fast-mutating multi-MB per-user state ($S \ge 2\text{–}5\text{ MB}$) that blocks stateless rebuild (E4) and early 1D trajectory pre-copy (E3).
5. Synchronized burst of $N \ge 10\text{–}20$ active users on one carrier within $100\text{ ms}$ (e.g., train onboard relay).
6. **Strong user heterogeneity** across $(D_i, \sigma_i, S_i, u_i)$ (mixed apps where choosing *which* user migrates vs stays matters) **or** a viable third site $C$ with $\Delta_{BC} \le \sigma < \Delta_{BA}$ and free GPU—otherwise a trivial local admission cap + FIFO serialization (E7) already hits near-optimal deadline satisfaction.

**Deployment likelihood:** **<1% today (2026); low (<5%) even in 5 years.** Even if a carrier somehow built far-edge GPU boxes that tromboned traffic through a distant core, adding direct metro L2/L3 east-west peering (reducing $\Delta_{\text{detour}}$ to 1–3 ms) or using trajectory pre-copy is far cheaper and more operationally robust than a real-time multi-user migration coordinator.

---

## 5. Strongest Objection

The problem relies on a contradictory edge topology—tiny, GPU- and link-starved far-edge sites that somehow also suffer large inter-site detour delays—whereas in real 5G networks, adjacent far-edge sites have 1–3 ms detours (making "stay on site A and migrate one-by-one" trivial) and distant regional PoPs have 10–100 Gbps links and large GPU pools. Moreover, the cited workloads undermine the premise: sub-17 ms multiplayer gaming is already broken by commercial 5G RAN latency (12–25 ms) and handover interruption (20–50 ms), mobile AR has 20–65 ms of slack and near-stateless trackers, and vehicle/train handovers follow 1D corridors where state can be pre-copied seconds in advance rather than crammed into a 100 ms window. Even in the narrow corner where link or GPU contention actually bites, a simple local admission cap plus FIFO serialization (or static priority by deadline slack) already captures nearly all achievable gains unless users are strongly heterogeneous across multiple coexisting applications or a closer third site exists.
