# Brief V_BASE · Independent check of the baseline ladder sources (direction B)

From Claude to Codex, 09/12/2026. Working directory: `/home/vantai/brainstorm_idea/r2/reports/2026-12-09_p3_restart/V_base/`. Shell: `python3`, `grep`, `pdftotext -layout`. Network on for lookups only.

## Context
Another Codex job wrote `../D_codex/BASELINES.csv` and the ladder section of `../D_codex/REPORT.md`. The author requires every baseline to be fair and actually used by other papers. You did not write those files. Check them.

## Hard rules
- Do not commit. No ssh. Write only inside `V_base/`. Every other file is read-only. Do not edit `../D_codex/`, `../ladder/` or `../resync_spec/` (other jobs own them). Do not open `../CLAUDE_VIEW.md` or `../D_gemini/`.
- No pirate libraries. Use local PDFs first (`/home/vantai/papers/r2/`, `/home/vantai/papers/r2/p3restart/paywalled/`, `/mnt/c/Papers/`), then official pages.
- Report in Vietnamese: no dash used as punctuation, no ";", no ":" in the middle of a sentence, no "chứ không phải".

## Tasks
For every row of `../D_codex/BASELINES.csv` whose direction is B (and the B ladder table in the report):
1. Check the DOI or arXiv ID resolves to the stated title, venue, year and publication status.
2. Check each "used_as_baseline_by" claim against the citing paper's text: is the method really a compared baseline in an evaluation (figure or table), or only cited or discussed? Give page and figure or table. Classify as CONFIRMED, CITED_ONLY, NOT_FOUND or NOT_CHECKABLE (with reason).
3. Check the knobs and run-time information listed against the origin paper (location).
4. Check the EdgeWarp numbers quoted in the report (Tables 4, 5, 6, Figs. 9, 12, 13) against the PDF.
5. Add any widely used baseline for this problem that the ladder misses (for example "no migration", "always migrate at handover", DAPS or conditional handover on the radio side), with a paper that uses it as a baseline and the location.

## Outputs in `V_base/`
`CHECK.csv` (row, field, claim, verdict, evidence location, note) and `REPORT.md` in Vietnamese whose first line is exactly `**Người thực hiện** Codex (job V_BASE, kiểm độc lập theo brief do Claude soạn). Tác giả chưa đọc.`

## Final message
In Vietnamese: counts per verdict, every error found, baselines to add with their evidence.
