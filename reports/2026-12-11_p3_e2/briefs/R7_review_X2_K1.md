# Codex brief R7: independent review of X2 (v1 part) and K1, 11/12/2026

From Claude for Doan Van Tai. You did not produce X2 or K1. Read first:
- `briefs/COMMON.md`;
- `briefs/X2_metric_escape.md`, `X2/REPORT.md` and `X2/CHOICES.md`;
- `briefs/K1_known.md`, `K1/KNOWN_E2.md`, `K1/REPORT.md`, `K1/SEARCH_LOG.md` and `K1/sources.csv`.

Lane folders:
- scratch: `~/papers/r2/p3e2/R7/`;
- report: `~/brainstorm_idea/r2/reports/2026-12-11_p3_e2/R7/`.

Everything else is read-only. Laptop only, at most 4 workers.

## X2: recompute, do not trust
1. **Lock order.** Check that `X2/CHOICES.md` and its sha256 predate the first scored output (file times, logs).
2. **Recompute with your own code**, reading the saved D3, D3b and D3c CSVs and checkpoints directly:
   - "low tier optimal or tied within the paired CI": 1,004/1,105 (D3 4 s), 1,015 and 1,016 (D3b), 120/147 (D3c);
   - Q0 reproducing `quality_m` and `site_m`;
   - the SLO counts at q = 1%, 5% and 10%;
   - the D3c FPS regret of Q0, Q1 and Q2 with CIs (2.398, 0.682, 0.331 frames/s).

   Label each MATCH, MISMATCH (with both numbers) or NOT RECOMPUTABLE (why).
3. **Check that Q1 and Q2 are textbook forms.** Formulas against the cited sources, with locators. Check that no parameter was fitted on outcomes, and that the tail approximation is applied correctly.
4. **Check that the SLO targets per app class are sourced,** and say whether applying a 3GPP packet target to end-to-end frames is defensible.

## K1: verify against the PDFs in `~/papers/r2/p3e2/K1/pdfs/`
1. **Every row for M1, M2 and M3, and three other rows chosen at random** (record the seed):
   - open the cited PDF at the cited section or page;
   - check that the claim and the locator are right;
   - label each VERIFIED, WRONG LOCATOR, WRONG CLAIM or NOT FOUND.
2. **Verdict labels.** For each of the 8 candidates, say whether "reported", "partly reported" or "not found" follows from the cited text.
3. **Search log.** Check that the query and count fields are real entries, not placeholders.
4. **sources.csv.** For five random rows, check the DOI or arXiv ID against the official page.

## Output
- `R7/REVIEW.md` (Vietnamese): one table per part (claim, source value, recomputed or verified value, label), plus a short list of what most needs correction;
- the scripts and logs used;
- the final message in Vietnamese.
