# Codex brief R1: independent review of lane D1 and spot-check of G1, 11/12/2026

From Claude for Doan Van Tai. You did not produce these results. Review them independently. **Read-only** on everything except your own folder `R1/` (this round folder), where you write `R1/REVIEW.md`, `R1/recompute.py` (or several scripts) and `R1/recompute.log`. Do not edit D1, G1 or any raw file. Do not touch the running lanes D2, D3, or the GCP VM. Laptop only; this review is small. Do not call the `claude` CLI.

## Part A: D1 (application-side data sweep)
Inputs: `D1/REPORT.md`, `D1/PHENOMENA.csv`, `D1/CHOICES.md`, `D1/CHOICES_REMOTE_JOIN.md`, `D1/codex_last.md`; code and raw in `~/papers/r2/p3disc/D1/` (`analyze.py`, `config.json`, `raw/`, `SHA256SUMS`); source datasets listed in `D1/CHOICES.md`.
1. Verify `SHA256SUMS` (count and mismatches).
2. **Recompute from the raw or source data with your own script** (do not import D1's code; read it only to find the inputs):
   - SMEC AR Dallas-Busy: 8,861/9,012 frames above 100 ms, the longest run of 737 frames, and the 200 ms case (8,534 and 563);
   - Seoul 46.21% against the 47% published;
   - Wheels: the harm/HO ratio of 120.31× at a +100 ms radio shift, and 0/5 eligible HO at the native clock;
   - Remote Piloting: 30 matched HO, the median signalling gap of 0.252 ms, and the RTT sampling of 200 ms;
   - WebRTC Vilnius: the pooled VMAF gap of −30.65, and whether the sign flips within the bins with rate > 0;
   - Nanjing GPU stress: +0.67 pp, CI −2.87 to +3.49;
   - Steam: 0/189 bitrate cuts of at least 30%, and 16/192 seconds with dropped frames.

   For each: MATCH, MISMATCH (with your value), or NOT RECOMPUTABLE (why).
3. **Selection and timing checks:**
   - Were exclusions and thresholds fixed in `CHOICES.md` before outcomes? Compare file times, and the text of `CHOICES_REMOTE_JOIN.md` (written 08:46) with when the outcomes appear in the logs.
   - Was the Wheels +100 ms shift chosen by looking at outcomes, for example as the shift that maximizes the ratio? If so, label that claim post hoc.
   - Does any phenomenon rest on one session or one cell only? Give n per row.
4. Does every `PHENOMENA.csv` row match the REPORT text (value, unit, denominator)? List the differences.
5. For each of the 17 rows, give your own label: likely real, likely artifact (say which: clock, tie, selection, tiny n, simulator or app default), or unresolved.

## Part B: G1 known-phenomena map (Gemini)
Input: `~/papers/r2/p3disc/G1_ws/out/KNOWN.md`.
- Pick 10 table rows at random with Python `random.seed(20261211)` from all phenomenon rows of section 1, and list the picks.
- For each pick, open the cited source (arXiv, USENIX, ACM or IEEE landing pages, open PDFs; no pirate libraries) and check the locator (section, figure or page) and the number.
- Label each: VERIFIED, WRONG LOCATOR, WRONG NUMBER, NOT FOUND, or COULD NOT OPEN.
- Also flag any DOI or venue that does not resolve.

## Output `R1/REVIEW.md` (Vietnamese, short)
- Table A (claim, D1 value, your value, label).
- Table B (G1 row, source, label).
- The list of artifact risks.
- One paragraph: what in D1 can be carried into the merged phenomena list, and what cannot.

Final message in Vietnamese: at most 10 lines.
