---
title: "Budgeted RAN–Edge Contracts for Pre-Cutover Deadline Admission"
subtitle: "Long-paper research draft with packet-level radio evaluation"
author: "Doan Van Tai"
---

## Abstract

An edge site can redirect new sessions to a ready replica while existing sessions drain at the source. The receiving radio access network and edge site see different parts of the transition. We study a pre-cutover verifier for a downlink first-in, first-out queue under a control-message budget. It combines time-local arrival limits with a cumulative traffic contract, carries backlog across cutover boundaries, and evaluates every service shift within declared clock uncertainty. A partition of the evaluation window tightens the certified count of deadline misses. In a synthetic evaluation, the hybrid description certifies 322 of 550 compliant episodes at 64 bytes, compared with 309 for a multi-bucket descriptor. That improvement is smaller than the gain from reallocating records toward the service message. An application replay over Transmission Control Protocol (TCP) checks sequence handling. In packet-level radio simulation, the phase-aware forecast ties the flat baseline on compliant episodes, and service reservations expose a trade-off between time resolution and retained capacity.

*Index terms.* Multi-access edge computing, network digital twin, admission control, network calculus, traffic envelopes.

## 1. Introduction

An operator can schedule a redistribution of new sessions before taking an edge site out of service. The controller first verifies that a candidate schedule will preserve the deadline objective for the protected application class during that redistribution. A replica can already be warm and ready when a short service interruption at the radio access network (RAN) coincides with a group of newly started sessions. Average rates over the change window provide little information about whether the resulting queue clears before the deadlines expire.

The edge site holds the application launch schedule and a locally enforced limit on outgoing traffic. The RAN holds the service budget and its backlog. A network digital twin (NDT) can expose bounded what-if descriptions from these domains. Exchanging the complete inputs can be undesirable when telemetry and scheduler detail stay local. A schedule evaluator that consumes these descriptions must also account for the common uncertainty of the service timeline. Allowing every service block to shift independently can weaken a bound even when the same clock offset applies throughout an episode.

We investigate a specific admission problem. The controller receives a candidate sequence for redirecting **new sessions** between two ready multi-access edge computing (MEC) replicas. The controller evaluates that sequence before actuation, with a fixed objective and a finite byte budget. Existing sessions remain at their original sites. The evaluation models the downlink queue at a declared boundary and the deadline crossing of individual packet cohorts. The target quantity is the fraction of actually compliant episodes that can be certified at a stated byte cost and observed false-approval rate.

The main contributions are as follows.

1. We formulate pre-cutover certification using a split arrival/service interface and a finite-window objective on the number of late packets. The formulation identifies the assumptions under which the resulting decision is safe for every trace consistent with the interface.
2. We derive a deterministic bound by intersecting peak and cumulative arrival descriptions, carrying backlog, and grouping cohort caps with interval constraints. We compare several ways to encode the same planning information using actual serialized payloads.
3. We quantify the effect of the cumulative contract, local timing information, and the aggregation rule on certification coverage, including their limitations against an informed multi-bucket comparator. We also replay a fixed subset of schedules through an application harness that uses two live TCP replicas.

The application is motivated by 5G and future low-latency edge services. The evaluation represents a declared queue and service contract. The results describe the verifier and the modeled transition, with deployment evidence reported at the level actually exercised by the replay.

## 2. Related Work and Research Scope

Digital twins have been used to assist MEC offloading and server selection [1]. Service continuity systems have coordinated state and connection migration across access environments [2]. A digital twin framework includes a 6G MEC service migration validation use case [3]. These studies motivate the transition setting. The decision studied here concerns dispatching new sessions once both replicas are present. The input is a candidate schedule and the output is a conditional certificate for a finite-window deadline objective. Placement, pacing, and state replication are upstream planning decisions.

Radio and edge scheduling have been separated to manage application service objectives on a 5G testbed [4]. Stress2Twin composes worker profiles to choose edge resource configurations and evaluates false-safe phases during transitions [5]. Composable NDTs also support route-level what-if prediction from subgraph models [6]. These works establish that pre-deployment evaluation and guard-based resource management have useful operational settings. The question here is how much information about arrivals and service each domain must make available to certify a given change.

Deterministic network calculus represents traffic and service using cumulative curves [7]. Time-varying service curves capture intermittent service on scheduled elements [8]. Recent absolute-time formulations transform upstream output bounds into downstream input bounds under varying propagation times [9]. The DetNet framework describes traffic specifications based on leaky-bucket parameters [10]. Token buckets, time-aware service curves, and min-plus constructions therefore enter the design as established tools. The analysis studies the exchange of these descriptions for a deadline-miss objective and tests the marginal value of combining a local peak profile with a cumulative arrival restriction.

### Connection to the pilot

An initial simulation compared a fixed phase split with equal-width and adaptive splits. At the same message size, adaptive splits certified more episodes. In addition, an event-aware comparator transmitting the same section endpoints and values as the phase-based interface produced identical messages. The extended design therefore keeps an adaptive comparator and changes the information that is encoded. The prior observation provides the motivation for the cumulative-contract ablation. The expanded evaluation uses fresh episodes to assess the extended design.

## 3. System Model and Objective

### 3.1 Cutover and protected queue

The arrival process is measured at the entry to one protected downlink scheduling class. Edge replicas can send the protected stream to an existing RAN data path while a controller changes the replica choice of newly created sessions. Transport and processing delays occurring before the declared boundary are outside the measured deadline. Packets already at the scheduler at the start of the change contribute to its initial backlog. In-flight traffic that later crosses the boundary must be covered by the announced arrival limits. The pilot treats packetized loads as equal service quanta. A deployment with different packet sizes requires a service and arrival accounting rule in bytes plus a treatment of packet serialization.

Consider discrete slots indexed by $t=0,1,\ldots$. Let $T$ be the number of eligible arrival slots, and let $a_t$ be the number of eligible packets inserted at the beginning of slot $t$. The capacity $s_t$ is the number of packets that can complete service at the end of that slot when the queue is backlogged. The first-in, first-out (FIFO) queue starts with $q_0$ packets ahead of the measured traffic. Old packets consume service and are excluded from the denominator of the deadline metric. Each packet arriving in slot $t$ has a deadline at the end of slot $t+D-1$, where $D$ is the deadline in slots. We observe service through every eligible cohort's deadline.

Let $N=\sum_{t=0}^{T-1}a_t$ be the number of eligible packets and $M$ the number completing after their prescribed deadlines. An episode meets its service-level objective (SLO) when $N>0$ and $M/N\leq\epsilon$, where $\epsilon$ is a prescribed fraction. The verifier returns an approval when there is sufficient information to prove this condition. A missing or wide certificate is recorded as undecided. A stricter classification of definite violations would require lower as well as upper bounds on the missed fraction.

### 3.2 What the two domains know

The edge domain publishes an interval upper bound $C(u,v)$ for $\sum_{i=u}^{v-1}a_i$, where $0\leq u<v\leq T$. The same domain supplies a positive lower bound $N_{\min}$ on the eligible packet count, for example from a specified admitted workload. The traffic restriction alone does not imply such a positive lower bound. If the denominator is unavailable, the verifier can still report a bound on counts or use a separately specified zero-miss objective.

The RAN publishes a sequence lower bound $\ell_i$ on service, and an exact or upper value $q_{\max}$ for initial backlog. The service floor applies to the same class that is named in the arrival description. The two clocks have a common offset $j$ in a declared finite set $\mathcal{J}$. We let $\ell_i^{(j)}$ denote the service floor interpreted on the arrival clock at that shift. A valid certificate requires one shift that satisfies the comparison with the actual service for the whole episode. In the experiments, a finite profile is extended at each end by its endpoint value. A deployment needs explicit lead-in and tail guarantees or a compatible use of those endpoint values.

The edge contract applies after transport effects that precede the queue. An edge-side shaper can supply this contract if its output is the observed arrival boundary, or if the effect of the intervening path on bursts is bounded. Radio throughput computed over idle intervals provides little evidence for a service floor. A minimum scheduler allocation, a conservative envelope over backlogged measurements, or a verified model is required. These are input conditions for the certificate.

### 3.3 Evaluation objective

All representations receive the same pre-cutover evidence. Each sends its chosen encoding within a budget $B$ bytes. The schedule, protected class, episode clock convention, and deadline policy are shared before message exchange. We compare the number of verified episodes among actual SLO-compliant episodes. Violation counts among admitted episodes and false approvals among actual violations are recorded separately. Actual labels are obtained from a packet-level simulation using the realized arrivals and capacities. The uncompressed planning envelopes form a second reference for the loss caused by encoding. Both references have different information sets from the finite-budget verifier.

## 4. A Deadline Certificate From Boundary Descriptions

### 4.1 Cohort bounds

For a given shift, define $L_j(t)=\sum_{i=0}^{t-1}\ell_i^{(j)}$. Let $X_t$ denote the actual backlog after insertion of slot $t$ arrivals and before service in that slot. Expansion of the FIFO workload recursion gives the maximum of an initial-backlog term and all busy-start candidates. Replacing arrivals, initial backlog, and service by their valid bounds gives

$$
X_t \le Q_j(t) = \max\left\{q_{\max}+C(0,t+1)-L_j(t),\ \max_{0\le u\le t}[C(u,t+1)-L_j(t)+L_j(u)]\right\}.
$$

The starting point $u=t$ accounts for packets that arrive after an idle interval. Since arrivals in later slots join the queue behind the cohort at $t$, the number $m_t$ of its late packets satisfies

$$
m_t\le z_j(t)=\min\left\{ C(t,t+1),\ [Q_j(t)-L_j(t+D)+L_j(t)]_+\right\}.
$$

Here $[x]_+=\max(x,0)$. The first term caps the loss by the number of arrived packets. The second counts work that can still be ahead of or within the current cohort at the deadline. It can remain positive because old packets consume service even when the old packets are excluded from the score. The recursion uses the same state across every cutover boundary.

### 4.2 Interval aggregation and the effect of the clock

For every interval $[u,v)$ the deadline misses associated with arrivals in the interval obey both the sum of cohort caps and the upper bound on the arrivals in the interval. Define

$$
G_j(u,v)=\min\left\{ C(u,v),\ \sum_{t=u}^{v-1}z_j(t)\right\}.
$$

Let $U_j(0)=0$, and let $U_j(v)=\min_{u<v}\{U_j(u)+G_j(u,v)\}$. For any partition into consecutive intervals the sum of $G_j$ is valid. Minimizing over such partitions preserves validity. For the actual shift $j^*$, $M\le U_{j^*}(T)$. The robust decision is then

$$
\text{approve if}\qquad\max_{j\in\mathcal{J}}U_j(T)\le \epsilon N_{\min}.
$$

The decision implies $M/N\le\epsilon$ whenever the traffic, service, backlog, and clock assumptions hold. The max is outside the per-shift calculation. This preserves the fact that the same service clock applies to every cohort. An arrival or service contract violation is an operational input failure and changes the scope of the guarantee.

### 4.3 Where the extra precision can come from

Suppose two consecutive slots each have a peak of six packets, and the source is constrained to at most six packets in any two-slot window. With service capacity two packets in each slot and a one-slot deadline, the peak-only analysis can count eight late packets from two separate upper cohorts. A cumulative bound caps the aggregation at six. Six remains conservative because the sum of the cohort maxima need not be feasible under the joint arrival restriction. This example separates the effect of a cumulative restriction from choosing the locations of bin edges.

If an interval loss bound is assembled from smaller intervals, any forward partition gives another valid arrival bound. We take the minimum over these partitions for each decoded $C$ before the cohort calculation. This avoids a comparison where only one codec benefits from composing its interval restrictions. Computing the closure over $T$ slots directly costs $O(T^3)$ operations and $O(T^2)$ memory. With the closed matrix, the cohort and loss-partition passes cost $O(|\mathcal{J}|T^2)$ operations for one deadline. No optimality among all possible constraints or encodings is claimed by these recursions.

### 4.4 An information separation for duration-only messages

Consider two slots with service of six packets in the first slot and zero in the second slot. The deadline is one slot. Take one trace with six arrivals in the first slot and another trace with six arrivals in the second. The maximum arrival volumes for interval lengths one and two both equal six in both traces. Therefore, a decoder that receives only these duration-indexed maxima, together with a common six-packet total and the same service message, sees an identical input for the two episodes. The second episode violates the zero-miss objective. A deterministic verifier with zero false approvals on this pair must decline to certify the first episode as well. One bit that identifies the occupied slot suffices to recover the decision on this pair. This separation applies to translation-invariant summaries. With adaptive temporal metadata available to both domains, the empirical comparison must account for what the encoded locations already reveal.

## 5. Message Design and Comparators

We use two binary messages, one per domain. A message begins with a fixed header carrying version, mode, episode, horizon, clock range, and either the count floor or initial backlog. All methods share side information about the episode schedule. The RAN message uses adaptive intervals and transmits a lower service value for each interval. The interval partition minimizes integrated loss relative to its pre-cutover service floor using dynamic programming. When service changes are concentrated into events, the optimal local partition may choose event boundaries. The same tie policy is available to the competing representations.

We study the following edge descriptors.

| Descriptor | Four-byte record | Interval information |
|:--|:--|:--|
| Adaptive peaks | End slot and upper count per slot | Sum of piecewise peak values over the queried interval |
| Segment totals | End slot, local peak, and upper segment total | Sum of intersections bounded by their overlaps and the segment totals |
| Multiple buckets | Rate and burst intercept | Minimum of several affine upper envelopes of interval volume |
| Hybrid | One global rate/burst record and remaining adaptive peaks | Intersection between the global bucket and a time-local peak sum |
| Hybrid with totals | One global rate/burst record and remaining segment totals | Intersection between the global bucket and local segment restrictions |

The multi-bucket comparator uses the enforceable refill rate as one slope and a spread of rates from zero up to the largest planned peak as others. Each intercept is the smallest one supported by the known contract and peak schedule over the finite window for that slope. This comparator receives cumulative information, which is necessary for attributing the effect of the hybrid specifically to retaining time locality. The edge may reserve some records for the RAN when a tighter service description helps more than extra arrival detail. Discovery chooses this split using only development episodes. The symmetric split remains a sensitivity benchmark across budgets.

In common mode, the service codec, clock range, loss decision and initial backlog are shared. The full reference retains the original pre-cutover pointwise caps and the global bucket, applies interval closure, and uses every value of the declared service floor. It serves as a ceiling on coverage under the decoder for the specific interfaces examined here. A separate packet-level FIFO simulation assigns actual compliance labels.

## 6. Evaluation Protocol

The evaluation covers changes where arrivals and service move together, a short concentrated burst inside a phase, a service change delayed relative to the cutover signal, and repeated rate fluctuations. Each simulated episode draws a shared shift from the declared clock range. The arrival process is generated by a locally enforced integer token bucket with a schedule-dependent pointwise cap. The generator first constructs the contract and service floor, then creates one realization. The load floor follows from mandatory arrivals in that construction. Radio service realizations satisfy the floor at the selected shift. This design tests the certificate under controlled conditions that include both compliant and noncompliant episodes. The zero-false-approval expectation follows from those conditions and the proof.

| Setting | Values |
|:--|:--|
| Slot duration | 1 ms |
| Slots with eligible arrivals | 48 |
| Service slots including tail | 60 |
| Signed service shift radius | 0, 1, and 3 slots |
| Deadlines | 4, 8, and 12 ms |
| Allowable late fraction | 5% |
| Total control-message bytes | 64, 80, and 96 |
| Discovery and independent synthetic evaluation | 324 and 648 episodes |

We use a disjoint random seed for evaluation. The evaluation episodes also draw varied phase marks, use a different range of bucket depths, and add variations in the service floor. Counts aggregate over a factorial panel. They do not estimate the frequency of cutovers in an operator deployment. The principal comparison uses 64 bytes and an 8 ms deadline. We compare all transmitted representations, the uncompressed reference, and two decoder ablations. One ablation keeps the same hybrid message and sums cohort caps without interval aggregation. The other uses only the pointwise bounds inferred from the message. We report the symmetric budget sweep and the effect of selecting a direction-specific split using discovery data.

After the synthetic results are available, a separate application harness sends numbered requests over loopback TCP to two replicas and forwards responses to a receiver with a predeclared logical service schedule. New requests move to the destination according to the two cutover marks. The receiver confirms delivery order and packet identity. This replay checks whether the boundary conditions and queueing logic can be exercised with real TCP sockets. The FIFO service quanta and deadline clock remain those of the declared synthetic schedule.

<!-- RESULTS_START -->

## 7. Results and Discussion

### 7.1 Equal-byte admission

The held-out panel contains 550 episodes that meet the 8 ms deadline objective and 98 that violate it. Table 1 reports the fixed allocations selected using the discovery panel. Hybrid certifies 322 safe episodes, versus 309 for multiple buckets. The paired difference is 13 episodes, or 2.36 percentage points of the safe set. All episodes certified by the multi-bucket descriptor at this budget were also certified by the hybrid. The improvement is modest compared with the gap to the full planning input, which certifies 488 of the 550 episodes. The hybrid with segment totals matches the hybrid with peaks at this budget.

| Arrival descriptor | Edge records | RAN records | Certified safe episodes | False approvals | Undecided |
|:--|--:|--:|--:|--:|--:|
| Adaptive peaks | 3 | 3 | 38/550 | 0/98 | 610 |
| Segment totals | 3 | 3 | 64/550 | 0/98 | 584 |
| Multiple buckets | 2 | 4 | 309/550 | 0/98 | 339 |
| Hybrid | 2 | 4 | 322/550 | 0/98 | 326 |
| Hybrid with segments | 2 | 4 | 322/550 | 0/98 | 326 |

Table 1. Admission at 64 bytes and an 8 ms deadline. Each message allocation was selected on the development panel. The undecided column includes safe and unsafe episodes.

The false-approval rate is zero across the synthetic comparisons. The generator constructs episodes that conform to the parameterized contracts. The count verifies the implementation in that setting. An estimate for deployment would require evidence on excursions outside the announced envelope and on how often the verifier receives invalid or stale contracts.

### 7.2 Effects of the allocation and regime

![Certification coverage under symmetric budgets and the frozen 64-byte allocation. The full predictive reference is shown separately from the finite-budget codes.](coverage.pdf){width=95%}

Figure 1 shows the coverage under symmetric allocations and under the discovery-selected allocation at 64 bytes. Moving one record from edge to RAN at 64 bytes increases hybrid coverage from 281 to 322 compliant episodes. The same adjustment raises multi-bucket coverage from 272 to 309. Both changes exceed the gap between the two arrival descriptors at their selected split. A code that reduces arrival slack may have little decision value if the service representation erases available capacity near the deadline.

Among the four families, the hybrid certifies seven additional compliant episodes when the service change is delayed, three with oscillation, two with aligned variation, and one with short bursts. These are paired differences on the generated panel. They indicate where the retained local shape changed the decision under these scenario generators. Changing the service schedule or its granularity may change the ordering.

### 7.3 Deadline and budget sensitivity

| Deadline | 64 bytes, bucket / hybrid | 80 bytes, bucket / hybrid | 96 bytes, bucket / hybrid | Full predictive |
|:--|--:|--:|--:|--:|
| 4 ms, 391 safe | 117 / 118 | 152 / 146 | 164 / 163 | 279 |
| 8 ms, 550 safe | 272 / 281 | 352 / 358 | 372 / 377 | 488 |
| 12 ms, 624 safe | 436 / 443 | 485 / 497 | 507 / 512 | 591 |

Table 2. Certified compliant episodes under symmetric allocations for every tested budget and deadline. Full predictive retains the complete input envelopes.

The hybrid gains at the two longer deadlines remain small relative to the difference between the finite-budget codes and full input. At 4 ms and budgets of 80 and 96 bytes, multiple buckets certify more compliant episodes. A larger budget also changes which constraints the decoder receives, since each code may repartition or select different affine supports. The table gives the entire joint sensitivity sweep for the strongest comparator and the hybrid.

### 7.4 Where the cumulative contract helps

With the same 64-byte hybrid message at 8 ms, interpreting the encoded traffic as pointwise limits certifies 11 episodes, whereas retaining interval restrictions certifies 281. The pointwise version allows the burst allowance to be used again at every slot. Limiting its cumulative use removes combinations of successive peaks that one regulator cannot emit. Multiple buckets also impose such joint restrictions, explaining why the gain from changing a peak-only code is far larger than the gain over the strongest comparator.

The partition rule reduces the sum of excess missed-packet bounds over the 648 synthetic episodes from 107,872 to 68,657 in the same symmetric setting. It leaves the number of approvals at 281 for the 5% target. This represents a reduction in the size of the certificate without a crossing of the decision threshold in this panel. Reporting tightness and admission coverage separately prevents equating a smaller analytic bound with an increase in actionable decisions.

### 7.5 TCP application replay

The two replica servers and the receiver use loopback TCP connections. A driver issues requests to a replica before, during, and after the logical cutover. It records their sequence identifiers at the software queue and at the receiver. The replay covers 12 preselected episodes, with 4,485 eligible request responses and 43 initial backlog frames. The receiver obtains all 4,528 frames in order. It reproduces the modeled 421 deadline misses on the logical clock. This establishes repeatable session dispatch and queue instrumentation with a real transport implementation. The queue capacity is imposed by the software harness. TCP transport and host timing are recorded separately from the logical radio slots.

## 8. Packet-Level LTE Evaluation

### 8.1 Measuring a service proxy at the boundary

The queue-level study assumes that the two domains can publish valid predictive envelopes. We examine that premise with a packet-level simulation in ns-3 3.47. One 25-resource-block Long-Term Evolution (LTE) cell serves a target user equipment (UE) and a competing UE. We exercise round-robin and proportional-fair scheduling with competing demand that is either stable or rises during the transition. Two User Datagram Protocol (UDP) sources connect to the packet gateway on separate links with propagation delays of 0.4 and 0.9 ms. The target sequence is redirected to the second source at time 336 ms. Eligible packets are sent during the 48 ms evaluation window beginning at time 320 ms. The UE remains on the same bearer. The packet metric spans the source socket to the receiving UE. It includes the radio, transport, queueing, and retransmission effects present in that configuration.

We record application sequence identifiers and timestamps separately from medium access control (MAC) grant transport-block sizes. The grant counter exceeds delivered application bytes in all 96 in-domain saturated probes. The counter reflects scheduler allocation and can include bytes associated with overhead, retransmission, or data that have yet to complete. We therefore use packets successfully received in a separate overload probe as an empirical service proxy. The source probe attempts 30 packets of 500 bytes per millisecond. In 12 matched discovery placements, doubling the attempt rate from 30 to 60 leaves the delivered count unchanged in each replay, with 1,471 packets over the measured windows in both settings. This supplies a saturation check under the simulated scheduler. A backlogged UE offered this probe is an observable reference for the empirical analysis. Its future trace and the strict service curve of an arbitrary target traffic stream are distinct quantities.

### 8.2 What can be reserved at short timescales

For a block width $w$, let $\widehat{s}_j$ be the mean number delivered in block $j$ among independent discovery overload probes from the same scheduler, distance, and background class. Short final blocks use their actual duration. For a calibration episode, take the maximum of $\widehat{s}_j-s_j$ across all blocks. We choose the one-sided order statistic at rank $\lceil(n+1)(1-\alpha)\rceil$ on $n$ separate calibration episodes. Subtract this margin from each block, truncate at zero, and round down to an integer count. Under episode exchangeability, conformal calibration [11] controls the marginal probability that at least one block falls below its reserve. One episode contributes one maximum to the calibration, so the calculation allows dependence among blocks.

The in-domain model uses the Extended Pedestrian A (EPA) fading trace. The transfer setting uses the Extended Vehicular A (EVA) fading trace and changes the set of target distances.

| Nominal block width (ms) | EPA retained delivery | EPA violated episodes | EVA retained delivery | EVA violated episodes |
|--:|--:|--:|--:|--:|
| 1 | 0.0% | 0/96 | 0.0% | 0/60 |
| 4 | 1.0% | 0/96 | 0.6% | 0/60 |
| 8 | 33.0% | 7/96 | 33.5% | 11/60 |
| 12 | 76.9% | 13/96 | 76.6% | 12/60 |

Table 3. Sum of reserved payload divided by total packets delivered under overload. A violation means at least one block count is below its reserve. EPA is the in-domain fading model. EVA and new distances form the transfer stress case.

At one slot, the calibrated reserve is zero in every in-domain episode. At eight slots, the in-domain reserve preserves approximately one third of delivered payload with seven violations. Longer blocks can retain more capacity because they pool short service gaps. They also have coarser time resolution and can cross a packet's deadline, so the usable service for a deadline cannot be inferred from a longer block total alone. Under transfer, at eight slots the violation count increases to 11 of 60. The nominal risk level applies to the calibrated domain and does not carry over to the new channel and distances.

### 8.3 Episode-level deadline admission

The initial discovery panel yielded zero episodes meeting the five-percent miss target at an 8 ms end-to-end deadline. We set the principal packet-level evaluation to 20 ms before collecting calibration and test traces, and retain the short deadline as a sensitivity result. At 20 ms the independent EPA panel contains 103 compliant and 137 noncompliant episodes. The corresponding counts at 8, 12, and 25 ms are 0, 31, and 109 compliant episodes out of 240. The paper's queue-boundary study uses a different measurement boundary and keeps its original deadline.

To score an episode we combine known launch and congestion phases, preceding telemetry, and one of several service forecasts. We calibrate each fixed scoring rule on independent episodes that violate the deadline objective. For a score where smaller values indicate a safer episode, the unsafe conformal rank is one plus the number of unsafe calibration scores no larger than the candidate score, divided by the number of unsafe calibration episodes plus one. Approval requires a rank at most 0.10. Unsafe calibration and unsafe test episodes from the calibrated distribution are exchangeable conditional on the independently fitted scoring rule. The inclusive rank treats ties conservatively. The probability statement concerns false approval conditional on a truly unsafe episode and is marginal over the calibration set. The observed finite-panel rates are shown separately.

| Risk score | Approved compliant episodes | False approvals on unsafe episodes |
|:--|--:|--:|
| Recent payload goodput | 101/103 (98.1%) | 7/137 (5.1%) |
| Recent MAC grants | 103/103 (100.0%) | 16/137 (11.7%) |
| Nearest neighbor with scenario features | 103/103 (100.0%) | 10/137 (7.3%) |
| Nearest neighbor with telemetry | 103/103 (100.0%) | 11/137 (8.0%) |
| Group-matched flat probe | 103/103 (100.0%) | 11/137 (8.0%) |
| Four-slot probe profile | 103/103 (100.0%) | 10/137 (7.3%) |
| Twelve-slot probe profile | 103/103 (100.0%) | 11/137 (8.0%) |
| Four-slot probe profile with MAC adjustment | 103/103 (100.0%) | 12/137 (8.8%) |

Table 4. Calibrated admission at the 20 ms socket-to-UE deadline on independent synthetic LTE episodes.

The two discovery-selected probe forecasts both classify all 103 compliant episodes as admissible. The four-slot version approves ten unsafe episodes, and the flat version approves eleven. Thus the fine-grained phase forecast has no increase in coverage in this panel. The high coverage of the flat forecast also leaves no room for further improvements on these compliant episodes. On the unfiltered EVA stress split, the frozen four-slot rule approves 7 of 60 unsafe episodes. The applicable-domain gate abstains on these changed settings. This illustrates the distinction between calibration on a defined deployment population and transfer across channel models.

### 8.4 Refinement on a new probe split

The refinement uses an empirical lower center per block, a scale based on the variation among discovery probes, and a mask to reserve zero for blocks with instability near zero. As with the additive method, a single calibrated worst-block residual defines the coverage statement. For a positive center, the calibrated margin is multiplied by the block's scale before subtracting it. We compare alternative centers and scales using 120 new calibration and 180 independent evaluation probes, with the eight-slot comparison chosen before capture.

| Reserve construction | Retained delivered packets | Episodes with a floor violation |
|:--|--:|--:|
| Mean with additive margin | 14,268/21,898 (65.2%) | 30/180 (16.7%) |
| Historical minimum with additive margin | 15,724/21,898 (71.8%) | 33/180 (18.3%) |
| Mean with local scale | 15,703/21,898 (71.7%) | 31/180 (17.2%) |
| Minimum with local scale | 15,438/21,898 (70.5%) | 33/180 (18.3%) |
| Masked minimum with local scale | 15,158/21,898 (69.2%) | 30/180 (16.7%) |

Table 5. Eight-slot service reserve after refinement, using fresh EPA probes.

The selected rule retains 69.2% against 65.2% for the additive mean. Its change is +4.06 percentage points, with 30 violated probes out of 180. Both exceed the ten-percent target on this panel. A marginal statement over calibration draws does not impose a population risk bound for each realized calibration set.

We then use a one-sided binomial tolerance rule. Choose the smallest order-statistic index $k$ satisfying $\Pr\{\operatorname{Bin}(n,0.9)\geq k\}\leq0.025$. For continuous scores this bounds the probability that the selected cutoff falls below the population 90th percentile. With ties, the bound remains conservative for the strict exceedance event. Applying the rule to two fixed methods gives a joint confidence of at least 95% for their respective risk constraints under independent calibration episodes from the calibrated population. The experiment uses 240 new calibration and 240 test probes. The eight-slot tolerance rank is 226 of 240.

| Reserve construction | Calibration rule | Retained delivered packets | Episodes with a floor violation |
|:--|:--|--:|--:|
| Additive mean | Marginal | 12,762/29,188 (43.7%) | 21/240 (8.8%) |
| Additive mean | Tolerance | 9,595/29,188 (32.9%) | 11/240 (4.6%) |
| Scaled minimum | Marginal | 14,588/29,188 (50.0%) | 19/240 (7.9%) |
| Scaled minimum | Tolerance | 9,574/29,188 (32.8%) | 14/240 (5.8%) |

Table 6. Eight-slot service reserves with both marginal and tolerance calibration on the final independent probe split.

At the tolerance setting, the scaled method retains 32.8% against 32.9% for the additive method, a change of -0.07 percentage points. The observed violation count is 14/240 for scaled and 11/240 for additive. These reserve curves describe the completed UDP payload under the common saturating workload. Applying them to a sparse or priority-scheduled production class requires matching service evidence.

![Block-length trade-off, transfer stress, and calibration sensitivity on independent probe panels.](ran_validation_figure.pdf){width=95%}

### 8.5 Opportunity for per-episode byte reallocation

We also evaluate an offline chooser on the original 64-byte FIFO panel. The chooser sees every resulting approval from the three legal splits before choosing a split. This upper bound on possible approvals is 322 for the hybrid, equal to its fixed two-edge/four-RAN allocation, and 313 for multiple buckets compared with 309 for the fixed split. This diagnostic identifies little opportunity for a dynamic policy within these choices and on these particular schedules. This comparison guides the emphasis toward a transferable service representation and away from tuning a split selector on the same data.

## 9. Deployment Conditions and Open Measurements

Several fields need to be observable or enforceable for a deployment. An arrival curve should cover the exact ingress boundary used by the admission calculation. When a remote shaper supplies the contract, the intervening connection may compress bursts, so its effect has to be bounded at the receiver. A minimum admitted count is needed to certify a fraction. Conservative acquisition can leave otherwise safe episodes undecided. A deployment should quantify that coverage cost with the same denominator and state what the application does when the verifier abstains.

The RAN floor must refer to the protected scheduling class while it has queued work. A floor fitted from total delivered bytes can confound idle periods with service shortages. Queue length, class identity, scheduled capacity, and packet timestamps need matching provenance across the sites. More than one flow class also requires a model of scheduler priority and preemption. A single FIFO abstraction is best suited to a class with an isolated queue or a known conservative equivalent. Stochastic floors can be used only with explicitly allocated failure probabilities and a validity statement for their joint use.

Clock errors were modeled as a common integer shift over the decision window. Drift that changes within the episode, uncertainty in the cutover activation instant, and packet reorder in the transport require additional time constraints. The implementation truncates traffic phases and extends service profiles according to a known convention. Measurements should cover the lead-in for old backlog and the tail until all evaluated deadlines have expired.

The synthetic panels use intentional variation in headroom and burst patterns. They provide controlled evidence under declared contracts. The TCP harness checks an application data path using logical scheduling. Establishing effect size for radio and edge deployments still requires two independent sources with aligned packet identifiers, cutover timestamps, queue state, and service measurements. Episodes where a service floor cannot be certified need a separate validity analysis.

## 10. Conclusion

We have studied an admission decision for a planned MEC cutover under a budget on the information shared by edge and RAN domains. A finite-window certificate combines traffic restrictions with a service schedule, tracks carryover, and respects a common uncertainty in clock alignment. Cumulative restrictions account for much of the advantage over pointwise summaries. The marginal gain over an informed multi-bucket representation is smaller and changes with byte allocation and deadline. The evidence motivates measuring the validity and informativeness of the service floor in an instrumented deployment before making operational performance claims. The LTE measurements quantify the problem. A one-slot reserve can be vacuous, a coarser reserve retains more capacity, and transfer to different radio conditions changes coverage.

<!-- RESULTS_END -->

## References

1. T. Do-Duy, D. V. Huynh, O. A. Dobre, B. Canberk, and T. Q. Duong, "Digital Twin-Aided Intelligent Offloading With Edge Selection in Mobile Edge Computing," IEEE Wireless Communications Letters, 2022. [DOI](https://doi.org/10.1109/LWC.2022.3146207)
2. T.-T. Chu and colleagues, "Empirical Evaluation of QUIC-Based Software-Defined Service Migration in Multi-access Edge Computing Over 5G Networks," Journal of Network and Systems Management, 2025. [DOI](https://doi.org/10.1007/s10922-025-09909-0)
3. R. Khaldi, A. Lehmann, B. Ghita, and U. Trick, "Agentic-AI Framework for Integrated Design, Implementation, Testing, and Operation of Digital Twin Networks," IEEE Open Journal of the Communications Society, 2026. [DOI](https://doi.org/10.1109/OJCOMS.2026.3686199)
4. X. Zhang and D. Kim, "Enabling SLO-Aware 5G Multi-Access Edge Computing with SMEC," USENIX NSDI, 2026. [Proceedings](https://www.usenix.org/conference/nsdi26/presentation/zhang-xiao)
5. J. Jimenez Agudelo et al., "Stress2Twin: Profile-Driven Network Digital Twins for Guarded Edge Computing Resource Management," arXiv:2611.30699, 2026. [Preprint](https://arxiv.org/abs/2611.30699)
6. S. Ding and colleagues, "Toward Composable Network Digital Twins: A Subgraph-Based Latency Prediction Study," arXiv:2609.18704, 2026. [Preprint](https://arxiv.org/abs/2609.18704)
7. J.-Y. Le Boudec and P. Thiran, *Network Calculus*, Springer, 2001. [DOI](https://doi.org/10.1007/3-540-45318-0)
8. J. Falk, F. Dürr, and K. Rothermel, "Modeling Time-Triggered Service Intermittence In Network Calculus," ACM RTNS, 2019. [DOI](https://doi.org/10.1145/3356401.3356411)
9. Y. Sun and colleagues, "Absolute-Time Network Calculus for Deterministic Performance Analysis of LEO Satellite Networks with Time-Aware Shaping," arXiv:2611.36953, 2026. [Preprint](https://arxiv.org/abs/2611.36953)
10. IETF, "Deterministic Networking (DetNet) Bounded Latency," RFC 9320, 2022. [RFC](https://www.rfc-editor.org/rfc/rfc9320)

11. A. N. Angelopoulos and S. Bates, "Conformal Prediction: A Gentle Introduction," Foundations and Trends in Machine Learning, 2023. [DOI](https://doi.org/10.1561/2200000101)
