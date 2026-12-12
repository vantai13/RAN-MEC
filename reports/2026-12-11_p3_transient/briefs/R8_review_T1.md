# Codex brief R8: independent review of T1 (trace-driven uplink instrument), 11/12/2026

From Claude for Doan Van Tai. You did not produce T1. Read first:
- `briefs/COMMON.md` and `briefs/T1_instrument.md`;
- `T1/CHOICES.md`, `T1/REPORT.md`, `~/papers/r2/p3tr/T1/RUN.md`.

Lane folders:
- scratch: `~/papers/r2/p3tr/R8/`;
- report: `~/brainstorm_idea/r2/reports/2026-12-11_p3_transient/R8/`.

Everything else is read-only, including `~/papers/r2/p3tr/T1/` and `~/papers/r2/p3tr/T0/`. Laptop only, at most 4 workers; keep every step under 20 minutes of wall time. Write your own code; do not import T1's `replay` package except where a step says so.

## 1. Integrity and lock order
- Run `sha256sum -c` on `T1/SHA256SUMS` and `~/papers/r2/p3tr/T1/raw/SHA256SUMS`.
- Check that `T1/CHOICES.md` and its sha256 predate the first V1 score output (file times, logs). Check that the calibration/held-out split and the offset rule were not changed after scores existed.

## 2. V1: recompute, do not trust
1. With your own FIFO code (bytes served at the logged grant times, a constant offset per cell), recompute the held-out errors (p50, p95, p99, Spearman ρ) for **Amarisoft 0501, T-Mobile 100 MHz 0508 and T-Mobile 15 MHz 0509** from the parsed inputs. Label each MATCH or MISMATCH (both numbers).
2. Recompute the calibration offsets (0, 0, 5.0625 ms) from the calibration sessions under the locked rule.
3. Recompute the gate (0/3 cells; 1/9 sessions).

## 3. The diagnosis: is the TBS deficit real, and what causes it?
T1 says that in 7,083/15,549 one-second held-out windows the IP bytes sent and received inside the window exceed all TBS logged for the UE. Check the deficit itself, then each candidate cause, with evidence (file:line, paper §/page, or counts):
1. **Recompute** the deficit count for two T-Mobile held-out sessions and Amarisoft 0501 from the raw DCI or PUSCH logs and the taps.
2. **Parsing:** TBS units (bits vs bytes), DCI formats kept (0_0, 0_1), RNTI selection (a second C-RNTI, RNTI changes during the session), the field used for TBS, duplicate rows.
3. **Carriers:** does the Domino paper or its data README say whether the T-Mobile UE could send uplink over another carrier the sniffer did not decode (NSA/EN-DC with an LTE uplink leg, uplink carrier aggregation, SUL, a second cell)? Quote the locator. If yes, estimate how much of the deficit it could explain.
4. **Sniffer misses:** does the Domino or NR-Scope paper report a DCI miss rate? Quote it, and say whether it can explain a deficit of this size.
5. **Clock and tap position:** could a clock offset between the taps and the radio log explain a deficit summed over a whole 1-s window? Show the arithmetic.

Conclude which cause the evidence supports, or "not resolved". Do not tune the FIFO model to close the gap.

## 4. Amarisoft (descriptive only; the locked gate stays FAIL)
- For 0421, confirm the 91 s with zero PUSCH rows and the log-rotation timing.
- As a descriptive check only, compute the 0421 errors on the span where PUSCH rows exist. Label the result "post hoc, not a gate result".
- Is the Amarisoft cell a single-UE lab cell? Quote the source. Say what that implies for using it as evidence that the FIFO-over-grants model works under contention.

## 5. V2 and the CellReplay semantics
1. Say plainly whether V2 is circular (replaying the probes that built the trace), and what it does and does not establish.
2. Check T1's implementation of CellReplay §4.3 / Fig. 7, §4.4 and Appendix A against the paper PDF: the light-to-heavy splice, the +1 ms rule, F, the base-delay interpolation, the size compensation, behaviour on an idle gap longer than F. Give file:line for each.
3. **F:** T1 uses F = 7 ms (Appendix A.2 example); lane T0 states F = 5 ms (§4.3 footnote 3). Quote both locators and say which value the paper and the artifact support as default.
4. Check the Figure 10 digitization on two values by your own reading of the figure.

## Output
- `R8/REVIEW.md` (Vietnamese): one table per part (claim, T1 value, R8 value, label MATCH / MISMATCH / NOT RECOMPUTABLE / VERIFIED / WRONG), then the cause analysis for the deficit, then a short list of what most needs correction;
- the scripts and logs used, with `SHA256SUMS`;
- the final message in Vietnamese with CPU-s and wall time.
