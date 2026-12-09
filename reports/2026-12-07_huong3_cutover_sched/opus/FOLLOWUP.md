# Review: planned RAN–MEC cutover deadline certification from finite messages

## 1. Strongest defensible framing and target contribution

- **Frame it as pre-cutover certification and diagnosis, not as a scheduler.** For a finite, planned message set with a contracted service floor, the paper decides whether "12 ms app-enqueue→RLC-reassembly, ≤5% misses over all offered including discarded" is certifiable. When it is not, the count/contract/encoding decomposition says why.
- **Core contribution:**
  - the deterministic conditional bound;
  - the decomposition;
  - the intra-block service lower bound;
  - the app-clock, discard-inclusive metric.
- **Empirical support: in Dedicated25, the binding constraint on inherited backlog is service, not ordering.**
  - The RBG fix plus all 11 controls moves compliance only from 27/48 to 28/48.
  - Heavy inherited cases are 0/18 under every arm.
  - The model (model only) puts old-first need at or above 25-PRB MCS28 TBS, and FIFO need above 26-PRB MCS28 TBS.
- **The clock contrast is a methodological result in its own right.** Heavy cases go from 0/18 on the app clock to 15/18 on the later RLC release clock with burst discard. That shows how clock choice can hide failures.
- **Shared50 is secondary, empirical, and uncertified.**
  - Spare-group allocation, with configured bandwidth 26 preserved, gives stock 20 → 39/48 compliant.
  - It recovers 13/18 heavy cases vs spare FIFO.
  - Competitor and HARQ costs are disclosed.
- **Avoid these phrasings:** "guarantees 12 ms", "novel scheduler", "prefix admission outperforms", and anything about 6G or production.
- **Position against the related work on the certification axis.** Deadline-prefix admission is close kin to classical deadline-feasibility admission. Network calculus also gives bounds. So the novelty is the finite-message, encoding/TBS-aware, decomposed certificate, not the admission rule.

## 2. What would falsify it

These tests should be run on the frozen fresh n180 set, with endpoints declared before unblinding.

- **Soundness:** any episode certified using only contract-side inputs that then exceeds 5% misses. One such episode is enough. Report episodes that violate the conditions separately, and never reclassify them after the fact.
- **Diagnosis:**
  - an ordering-only arm recovers Dedicated25 heavy cases, or
  - compliance is observed where the model says the required service was not available.
  Either means the capacity explanation is wrong.
- **Usefulness:** the certifier rejects essentially all episodes that actually comply. Report the false-reject rate.
- **Shared50 replication:** the paired direction vs stock or vs spare FIFO, or the heavy-case recovery, fails to replicate.
- **Cost:** a competitor's own contract is violated, or HARQ is delayed in a configuration you claim is safe.
- **Metric:** discards are left out of the denominator anywhere. That voids the affected result.

## 3. What belongs in the main text

- **Theory:**
  - assumptions stated explicitly (finite known set, contracted floor, clock definitions, bounded clock offset);
  - the bound, decomposition and intra-block bound, with proof sketches.
- **Metric:** its definition and the 0/18 vs 15/18 clock contrast.
- **Dedicated25 negative result** (27/48, 28/48, 0/18), plus the six-case model analysis with every caveat attached. The caveats are in the realization-to-floor section below.
- **Shared50:**
  - the four frozen arms and the paired table;
  - the 13/18 heavy recovery and the tie;
  - both the nine introduced old-deadline reversals and the 11 recovered old misses, not just the net;
  - the exact paired competitor impact, as a per-episode distribution, not only the mean;
  - the HARQ bitmap requirement stated as a precondition.
- **Pre-registration:**
  - what was frozen and when;
  - n48 = development, n180 = confirmatory;
  - the primary endpoint.
- **Appendix:** the 11 controls, the RBG correction, the step-4 search and per-episode tables.

## 4. Exact prefix: where it is known or limited, and the scheduler claim

**Known when:**
- the message set and sizes are fixed at the decision instant (the planned-cutover case);
- encoding overhead is deterministic;
- the per-block floor comes from configuration or contract (dedicated PRBs, pinned or floor MCS);
- inherited SDUs carry app-visible enqueue stamps.

**Limited when:**
- **New arrivals after the decision instant.** "Exact new packet selection at app clock" is an oracle unless the arrival schedule is part of the plan.
- **Service depends on realization.** This covers the Shared50 spare group and competitor load. A prefix computed on the 26 configured PRBs is certifiable but conservative. A prefix that uses the spare group is not a certificate.
- **HARQ/BLER, MCS below the assumed value, and RBG/TBS quantization or RLC segmentation.**

**Scheduler claim: not justified.**
- The counts are identical: 39 vs 39 and 13/18 vs 13/18.
- The gain over stock comes from the shared spare allocation.
- The nine reversals are common to all spare arms, so they do not distinguish the arms either.

**What you can claim:**
- **Matching a heuristic with a derivable rule.** Prefix admission matches Burst7 while being derivable from the bound. It is also parameter-free, but only if 7 was not chosen on dev n48; state this.
- **Paired discordance.** Report the episodes where the two arms disagree; equal totals do not mean equal per-episode behaviour.

**Coverage gap:** these arms reorder deadlines, so neither the FIFO bound nor the deadline-preserving old-first model covers them as stated. Either extend the theory or scope the claim.

## Realization-to-floor check (flags)

- **MCS28 TBS is the maximum per-PRB service.**
  - Valid use: a necessary condition. Under constant service, fewer PRBs cannot work.
  - Invalid use: "26 PRB / 2385 B suffices for old-first." That needs MCS28 in every slot with no retransmissions, which is a realization, not a contract.
- **The 2292 = 2292 coincidence.**
  - State whether 2292–2312 is a range across episodes or a search bracket.
  - State whether TBS table values were on the search grid. If they were, the match is by construction.
  - Present FIFO 2412–2440 as a step-4 bracket, model only.
- **Trace-specific requirement.** The required rate comes from six realized dev failures. It is a requirement for those traces, not a floor for the class.
  - Also, the heavy class has 18 episodes but six were analyzed. Extend the analysis to all 18 or scope the claim to the six.
- **Constant service.** A constant-rate requirement is not a floor on average service when service varies over time.
- **Spare RBG.** It must never enter the certified floor.
- **Intra-block lower bound.** Instantiate it from contract inputs. Calibrating it from the same episodes' logs is circular.
- **RLC-clock result.** The 15/18 on the RLC release clock is not evidence that any floor suffices.

## 5. Single future experiment for a systems submission

Current evidence, once n180 confirms, can support an analysis-led IEEE long paper. It is insufficient for a systems venue: the recovery is opportunistic, and the certificate is never used predictively.

**Experiment: pre-registered threshold crossing, with certificates issued before execution.**
- **Setup:**
  - dedicated configuration;
  - MCS pinned, so the TBS floor is contractual;
  - HARQ either disabled or bounded inside the floor.
- **Sweep:**
  - configured PRBs, respecting Type0 RBG granularity;
  - points: 25, 26, and the first allocation whose pinned TBS clears the FIFO bracket.
- **Episodes and arms:** fresh heavy-inherited episodes, run under FIFO and old-first/prefix.
- **Gating:** the certifier issues go/no-go for a real MEC state cutover before each run.
- **Primary endpoint:** zero certified-but-failed episodes.
- **Secondary:**
  - false-reject rate;
  - whether compliance flips at the PRB counts the model predicts.

This single design tests soundness, tightness, and the capacity-vs-ordering diagnosis together. It also removes the realization-to-floor issue.
