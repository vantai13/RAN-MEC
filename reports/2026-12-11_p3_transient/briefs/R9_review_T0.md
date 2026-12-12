# Codex brief R9: independent review of T0 (uplink shortfall premise on real traces), 11/12/2026

From Claude for Doan Van Tai. You did not produce T0. Read first:
- `briefs/COMMON.md` and `briefs/T0_premise.md`;
- `T0/CHOICES.md`, `T0/REPORT.md`, `~/papers/r2/p3tr/T0/README.md` and `REPRODUCE.md`;
- `T1/REPORT.md` (the T1 replay library and its V1/V2/V3 results).

Lane folders:
- scratch: `~/papers/r2/p3tr/R9/`;
- report: `~/brainstorm_idea/r2/reports/2026-12-11_p3_transient/R9/`.

Everything else is read-only. Laptop only, at most 4 workers; keep every step under 20 minutes of wall time, and pick trace segments small enough for that.

## 1. Integrity and lock order
- Run `sha256sum -c` on T0's manifests, including the files returned from GCP.
- Check that `T0/CHOICES.md` and its sha256 predate the first outcome. T0 wrote partial summaries before the GCP step (`summarize.partial*.log`): check that no choice, threshold, exclusion or regime label changed after those outcomes existed.
- Check that all 144 oracle cells are present, and how the GCP shards were split and merged (none dropped, none duplicated).

## 2. Cross-implementation check of the replay
T0 wrote its own replay (`replay.cpp`). T1 wrote another implementation of the same CellReplay semantics in Python (`~/papers/r2/p3tr/T1/replay/`, read-only; import it from a copy in your scratch folder).
1. Note that T0 uses F = 5 ms and T1 uses F = 7 ms. Run the comparison with F = 5 ms in both. Review R8 found that CellReplay Table 2 (PDF p. 18) configures **F = 5 ms for T-Mobile and 7 ms for Verizon**. Rerun the three Verizon regimes with F = 7 ms in T0's own replay (policy (a), 30 FPS, D = 100 ms, r = 4 and 8 Mbps) and report how much the late-frame shares change. This is a sensitivity check; it does not replace T0's locked numbers.
2. For policy (a) fixed rate, 30 FPS, D = 100 ms, at 2 and 8 Mbps, on at least one uplink trace per operator × regime (six traces; use a segment of at least 120 s each), compare the per-frame delivery times of the two implementations.
3. Report:
   - the share of frames that differ by more than 1 ms;
   - the maximum difference;
   - whether the late-frame share differs.

   Explain any difference from the code, with file:line on both sides.
4. Repeat for policy (b) on two traces.

## 3. The oracle
1. Check T0's definition of policy (c) against `T0/CHOICES.md`. Is it a true upper bound on the stated decision space (per-frame rung ≤ r or skip, full hindsight)? Is anything excluded that could make it lose to (a) or (b)?
2. On three short real segments (≤ 10 s each, choose them where (a) has late frames) and on random synthetic traces, compute the optimum by brute force or an independent DP, and compare with T0's oracle.
3. Check that the oracle is never worse than (a) or (b) in all 144 cells.

## 4. Recompute the headline numbers
From the raw outputs, with your own code, for **T-Mobile driving, T-Mobile weak-signal and Verizon walking**, recompute:
- the share of time with C_100 < r for r = 4 and 8 Mbps;
- the episode statistics (count per minute, p50 and p90 duration);
- the late-frame shares of (a), (b) and (c) at 30 FPS, D = 100 ms, for r = 4 and 8 Mbps;
- the floor.

Label each MATCH or MISMATCH (both numbers). Then check that the stable / not-stable labels in the report follow the locked rule exactly.

## 5. Does the trace mean what the report says?
1. CellReplay heavy PDOs are recorded under a saturating uplink load. Quote what the CellReplay paper says about workloads between the light and heavy regimes, and about when replay error is largest.
2. Say whether replaying a 2–15 Mbps frame source over heavy PDOs could overstate or understate the late-frame share, and in which direction. Use the paper's own evidence where it exists; otherwise write "not known".
3. Check the sources and locators of the rate ladder and of each deadline D.
4. Check the floor attribution (outage vs base delay vs too few bytes) on two traces.

## 6. Real-Time Uplink and Remote Piloting
Recompute two of T0's reported numbers from each dataset (for example the collapse share and the handover duration p50), and label each MATCH or MISMATCH.

## Output
- `R9/REVIEW.md` (Vietnamese), with:
  - one table per part (claim, T0 value, R9 value, label);
  - a short list of what most needs correction;
  - your one-paragraph judgement on whether the premise ("some non-stable regimes have a real late-frame problem that simple behaviours leave open") is supported, refuted or unresolved by T0's data;
- scripts, logs and `SHA256SUMS`;
- the final message in Vietnamese, with CPU-s and wall time.
