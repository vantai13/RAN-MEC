# Claude note for P1 (11/12/2026, 15:14): continue past the gate

Your stop at 15:12 followed the brief's wording exactly; that was correct. The gate was written by Claude to catch **implementation errors** in T0's replay or oracle. Claude read R9 and decides that none were found:
- Part 2: miss counts match in 16/16 configurations. Timestamps differ only through T0's ms rounding, and match 43,200/43,200 once the rounding is aligned.
- Part 3: the DP matches 100/100 cases in its declared domain, and C ≥ A, B in 144/144 cells.

The two MISMATCH rows in R9 §3 concern the **interpretation** of C as an upper bound over every rung-or-skip sequence. They are not an error in the code. This clarification of the gate is recorded here, after R9's result was seen, with this reason.

Continue P1 with these changes:
1. Keep your stop report: rename `P1/REPORT.md` to `P1/REPORT.gate_stop.md` and `P1/SHA256SUMS` to `P1/SHA256SUMS.gate_stop`, and keep the gate logs.
2. Call C "the hindsight benchmark in T0's declared domain" everywhere, never an upper bound. If any policy beats C in a cell, report it as a finding, not as a bug.
3. Extended benchmark **C+**: the same DP, but it may also send a frame that will be late, when that keeps the epoch active (R9's counterexample).
   - Compute it at the primary point (30 FPS, cap 8 Mbps, D = 100 ms) on the four Part A traces if the projected cost fits: laptop ≤ 20 min, otherwise GCP through `READY_GCP`.
   - Report C+ − C and the number of frames C+ sends late on purpose ("keep-warm" sends).
   - If C+ is not feasible, mark it NOT RUN with the projection.
   - Use C+ in the gap decomposition only where it exists; label each number with the benchmark used.
4. Everything else follows `briefs/P1_policies_gap.md` unchanged. Write `CHOICES.md` before any outcome.

## Stop at 15:31:47 (Claude, at the author's request: laptop shutdown)
Claude stopped your run at 15:31:47; it was not a failure. At that point:
- CHOICES.md (15:19:25) was locked before the first outcome (15:27).
- Part A outputs existed in `~/papers/r2/p3tr/P1/raw/`, including C+ on all four recordings.
- Your last message said you had found, by comparing with the original Salsify code, that the handling of negative packet spacing after the grace period needed a fix, and that you would keep the first R3 results.

When you resume:
1. Check the partial files and reuse what is correct; record anything recomputed.
2. Keep the first R3 results under a clear name. Apply the Salsify fix as a declared post-outcome correction (what, why, with the source locator), and report both R3 versions.
3. Continue Part A's remaining items and Part B under the locked CHOICES.md.
