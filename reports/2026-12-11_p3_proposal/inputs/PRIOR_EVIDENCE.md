# Evidence already obtained in earlier experiments of this problem family (11/12/2026)

These are measured facts from replay and simulation runs done before this round, each re-checked by an independent reviewer. Use them to avoid proposing a problem that is already known to be easy.

## E1. Deadline-miss alone is easy for simple rules
- Setup: video uplink 30 FPS, deadline 100 ms end to end, real cellular uplink capacity traces (CellReplay-style replay: T-Mobile weak-signal basement, T-Mobile driving, stationary good signal, Verizon crowded), GPU service from the SMEC request log, GPU load 0.7–0.9, serial GPU without batching.
- Only traces where demand at the deadline timescale (50–200 ms windows) touches capacity show real impact. Weak-signal trace: mean load 0.86, but 14.7% of 100 ms windows lack capacity for 8 Mbps; fixed 8 Mbps with drop-stale misses 8.99% of frames. Good-signal and crowded-stationary traces: ≤ 0.16% misses, nothing to do.
- On every checked trace, a **static lower bitrate (2 Mbps) + drop stale frames** matched or beat every adaptive rate controller tried (throughput-based, GCC-like, now-cast) on missed frames: weak signal 2.01% vs. best adaptive 2.68%; driving 2.00% vs. 2.05%. The price is quality (8 → 2 Mbps), which was **not measured** in task terms.
- Driving is mostly outages: even an oracle that sends 2 Mbps misses 1.31%; the controllable part is about 0.7 pp.
- At the same 8 Mbps cap, the gap between drop-stale and a clairvoyant oracle is 1.82 pp (driving) and 8.42 pp (weak signal) with higher quality, inside the replay; how much is reachable without hindsight is unknown.

## E2. Cross-user harm on a shared GPU exists, but one simple rule removes most of it
- Two UEs share one GPU (one mobile, one good-signal). With send-all + FIFO, the good UE's misses rise by +2.66 pp beyond a same-load control.
- Mechanism: FIFO keeps serving frames of the mobile UE that are already late. Smoothing arrivals (while keeping late frames late) removes only 5.8%.
- **Any one simple rule removes 89–93% of the harm**: UE drops stale frames (+0.30 pp left), server drops expired jobs (+0.20), EDF (+0.20), static priority (+0.18), round robin per UE (+0.18).

## E3. Field measurement already solved by prior work
- SMEC (NSDI 2026) measured 7%, 20%, 47% SLO misses at 100 ms at 2 am in three cities with a dedicated VM; it attributes them to few uplink slots and deadline-unaware PF grants, and solves them with deadline-aware RAN + GPU scheduling (AR 91.2% within SLO vs. 60.4% for Tutti).

## E4. Mobility and state migration: the escape option dissolved the problem
- Many users handing over with an LLM KV cache: staying at the source edge and forwarding tokens met the SLO in 21,600/21,600 user instances (detour 5–15 ms per token).
- For stateful edge migration in a calibrated model, a certified bound gave at most +4.9% over the strongest published scheme (EdgeWarp). Several adaptive selectors built on decision-time radio features matched the tuned static choice on 60/60 handovers.

## E5. Lessons that apply to any new RQ
- A tuned static rule is often near the oracle when users are identical, there is one shared resource, the hint is accurate and the transfer fits the lead time. Headroom needs heterogeneity across users or requests, contention on shared state, hidden information, or a timescale mismatch.
- Making parameters harsher (lower bandwidth, larger state, overloaded GPU) without a source produces headroom that reviewers reject.
- Effects appear when demand at the deadline timescale meets capacity, not when mean load is high. Quality (task accuracy) is the dimension that simple deadline rules sacrifice, and it was never measured in these runs.
