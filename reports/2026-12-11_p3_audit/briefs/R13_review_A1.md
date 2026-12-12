# Codex brief R13: independent review of A1 (does Paper 3 show effects only under congestion or faults?), 11/12/2026

From Claude for Doan Van Tai. You did not produce A1. Read first:
- `briefs/COMMON.md` and `briefs/A1_audit.md` (the author's claim is quoted in COMMON);
- `A1/CHOICES.md` (check its sha256 and that it predates the outcomes), `A1/REPORT.md`, `A1/inventory.csv`, `A1/ar_tier_checks.csv`, `A1/trace_frequency.csv`;
- the code `~/papers/r2/p3audit/A1/build_audit.py` and `panels.psv`.

Lane folders:
- scratch: `~/papers/r2/p3audit/R13/`;
- report: `~/brainstorm_idea/r2/reports/2026-12-11_p3_audit/R13/`.

Everything else is read-only (all earlier round folders under `~/brainstorm_idea/r2/reports/`, `~/papers/r2/`, `~/RAN-MEC/`). Laptop only, every step under 20 minutes. Do not rerun simulators unless part 2 needs one short check (≤ 10 CPU-min, recorded).

## 1. The inventory
- Pick 15 inventory rows at random (record the seed), plus every row marked meaningful. For each, open the cited source report and raw file and check: the class (N/H/O/F/A/U) against A1's own rule, the load ratios, the effect value, the threshold decision and the escape share. Label each MATCH or MISMATCH with both values.
- Check that no stage of Paper 3 in `~/brainstorm_idea/r2/reports/INDEX.md` (07–11/12/2026) is missing from the inventory or the skip list.

## 2. The four class-N counterexamples (AR model after the HARQ fix)
A1 says the claim is NOT SUPPORTED mainly because four AR points with UL load 0.3–0.6 and GPU load 0.6 show 8 Mbps missing 2.1–7.0% of frames vs about 0.9% at 4 Mbps. Check whether these points are "normal operation":
- Decompose the E2E latency of the late frames at A030060 and A060060 (8 Mbps) from the raw: UL time, GPU queueing and service, DL, site RTT. Which part makes them late?
- Compute the per-frame UL transmission time of an 8 Mbps / 30 FPS frame (about 33 KB) in that model (TDD pattern, UL symbols, PRBs, MCS) against the deadline slack. Is the miss due to load (queueing) or to a single frame not fitting the budget at the model's UL rate even on an idle link?
- Say whether any parameter at these points is unsourced or extreme (deadline split, TDD pattern, SMEC profile SM-20, RTT), and whether a residual simulator artifact is possible after the HARQ fix (E2 closed M2/M5 as artifacts of the same model).
- Conclude for each point: real effect at normal load, budget floor of the setup, artifact, or not known.

## 3. The real-data side
- SMEC (NSDI 2026, `~/papers/r2/prior/nsdi26-zhang-xiao-SMEC.pdf`, §2.2) reports that 7%, 20% and 47% of requests exceed their SLO in Dallas, Nanjing and Seoul at 2 am "even without compute resource contention". Quote the passage and SMEC's own explanation of these misses (which section, which component: RAN scheduling, uplink grant, TDD, server?). Does SMEC's design address them, and by how much?
- Is this a counterexample to "effects only under congestion or faults"? Say what is and is not known about network load at those times.

## 4. The verdict
The author's claim has two parts. Judge each separately, with the evidence:
- (a) "Real impact appears only under congestion (load near or above capacity, with fluctuation) or faults";
- (b) "In normal operation no system is needed", i.e. where an effect exists at normal load, a simple escape (static lower rate, drop stale, a fixed configuration) removes it.

Use SUPPORTED / PARTLY / NOT SUPPORTED / NOT KNOWN for each, and say which stages decide it. List the effects where the simple escape recovered < 70% (A1 finds 5/14) and check each: is the escape the strongest simple one (for example, did T0 cases consider a static lower rung as well as drop-stale)?

## Output
- `R13/REVIEW.md` (Vietnamese), with one table per part (item, A1 value, R13 value, label, locator), the verdicts for (a) and (b), and what most needs correction in A1;
- scripts, logs and `SHA256SUMS`;
- the final message in Vietnamese, with CPU-s and wall time.
