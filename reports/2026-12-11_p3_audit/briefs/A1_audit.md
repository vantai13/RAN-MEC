# Codex brief A1: does Paper 3's real impact appear only under congestion or faults? (11/12/2026)

Read `briefs/COMMON.md` first.

## Scope
Every stage of Paper 3 from 07/12/2026 to now:
- reports in `~/brainstorm_idea/r2/reports/2026-12-07_*` through `2026-12-11_*`, including the running round `2026-12-11_p3_transient` (use only finished lanes: T0, T1, K2 and reviews);
- raw outputs in `~/papers/r2/*`;
- the drafts in `~/RAN-MEC/paper_v07/`.

`INDEX.md` gives the list. Skip pure literature or writing stages, but list them as skipped.

## 1. Inventory: one row per stage and per scenario family
For each row:
- the question;
- the instrument (ns-3, slot model, math model, replay of real traces, real logs);
- the scenario parameters that set the operating point;
- the policies compared;
- the effect (gap between the best method and the baseline, and to the oracle if any) in the stage's own unit, plus late frames or misses in percentage points where possible;
- the stage's verdict.

**Operating point:**
- offered load / capacity for each resource that matters: radio UL, radio DL, backhaul/inter-site link, edge GPU;
- the transient or fault present: none, cutover, handover, outage, weak signal, load surge.

Recompute load ratios from configs or raw outputs when the report does not state them; otherwise "not recoverable".

**Source of the parameters:** sourced from a measurement or deployment; extended beyond sourced values; synthetic.

## 2. Classify each scenario before looking at its effect
Write the class rules in `CHOICES.md` first:
- **N, normal:** every resource < 0.7 and no fault;
- **H, high load:** 0.7–1.0;
- **O, overload:** > 1.0 sustained;
- **F, fault/transient:** with a fault or transient (combinations allowed, for example F+H);
- **A, artifact:** the stage's own later review showed that the effect came from a simulator bug or a benchmark artifact (for example the ns-3 wasted-PRB scheduler, the HARQ retry on the TDD S slot). Quote the review.

## 3. Test the claim
1. **Effect by class:** count the scenarios with a meaningful effect, defined as > 0.5 frame per event or > 1 pp late frames, or the stage's own threshold if it had one (say which). Report denominators.
2. **Normal scenarios:** is there any N scenario with a meaningful effect? List each one, or say none.
3. **Simple escapes in H, O and F scenarios with an effect:** did a simple escape remove most (≥ 70%) of the effect? Examples: lower tier, drop stale frames, fixed bitrate below capacity, waiting, static hold, over-provisioning. Quote the numbers.
4. **Artifacts:** which effects disappeared once an artifact was fixed?
5. **Frequency in real data:** how often do the H, O and F operating points occur in the real data Paper 3 used (SMEC logs, Domino, CellReplay T0, Real-Time Uplink, Remote Piloting, Lithuania)? Give the share of time or of sessions, with sources.
6. **Counterexamples** to the claim, if any.

## 4. Figure
One plot: effect size against the largest load/capacity ratio, coloured by class (F marked). Data CSV alongside.

## 5. Verdict
- SUPPORTED, PARTLY SUPPORTED (say which part) or NOT SUPPORTED, with the evidence.
- Refine the claim if the data show where exactly the effect lives (for example near load/capacity ≈ 1 with fluctuation, versus sustained overload where a simple escape works).
- Say what the claim implies for choosing scenarios, without designing a method.

## Output
- `A1/REPORT.md`, `A1/CHOICES.md` (+ sha256), `A1/inventory.csv`, `A1/effect_vs_load.png` and its CSV, `SHA256SUMS`.
