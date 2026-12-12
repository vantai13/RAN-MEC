# Codex brief R2: independent review of lane D2 (RAN-side data), 11/12/2026

From Claude for Doan Van Tai. You did not produce these results. Review them independently. **Read-only** on everything except your own folder `R2/` (this round folder), where you write `R2/REVIEW.md`, your scripts and `R2/recompute.log`. Do not edit D2 or any raw file. Do not touch the running lanes D3 and R1, or the GCP VM. Use the laptop; if one recompute would exceed 20 minutes, recompute it on a documented subset and say so. Do not call the `claude` CLI.

Inputs: `D2/REPORT.md`, `D2/PHENOMENA.csv`, `D2/CHOICES.md`, `D2/codex_last.md`; code and raw in `~/papers/r2/p3disc/D2/` (`RUN.md`, `ingest.py`, `analyze.py`, `raw/summary/`, `raw/SHA256SUMS`); sources listed in `D2/CHOICES.md`.

1. Run `sha256sum -c` on `raw/SHA256SUMS`. Report the count and any failures.
2. **Recompute from the parsed per-session data or the sources with your own script** (do not import D2's code):
   - same WebRTC, GCP and video group: DL OWD 39.83 ms on FDD 15 MHz against 12.39 ms on TDD 100 MHz, the gap of 27.45 ms with CI [15.20, 38.34] from 5 sessions per cell, and FPS 27.52 against 28.02;
   - GCC drops longer than 30 s: FDD DL 44/283 and UL 49/474; TDD 0/130 and 4/444;
   - unexplained share after the RAN-window screen: 11.18% (FDD) and 24.10% (TDD);
   - TDD DL OWD change across PRB-load quartiles: −0.44 ms, CI [−3.27, +1.94];
   - CellReplay ACF 1/e crossings at 10 ms, 26.5 s and 47 s;
   - the G0 reproduction: 58 episodes in 4 FDD sessions and 7 in 1 TDD session.

   For each: MATCH, MISMATCH (with your value), or NOT RECOMPUTABLE (why).
3. **Confounds:**
   - The FDD-vs-TDD comparison differs in duplex, bandwidth, operator setup and probably location and time. Say what the comparison can and cannot attribute.
   - The three DL directions with negative OWD (clock offsets): does any headline number use them?
   - Were the thresholds (30 s, the episode rules, the RAN window) fixed in `CHOICES.md` before outcomes? Check file times against the logs.
4. Does every `PHENOMENA.csv` row match the REPORT (value, unit, denominator)? Give n sessions per row.
5. Give each row your own label: likely real, likely artifact (clock, alignment, selection, tiny n, app default), or unresolved.

## Output `R2/REVIEW.md` (Vietnamese, short)
- one table (claim, D2 value, your value, label);
- the confounds;
- one paragraph: what in D2 can be carried into the merged phenomena list, and what cannot.

Final message in Vietnamese: at most 10 lines.
