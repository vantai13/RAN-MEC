# Brief R-C: read-only check of numbers, references and style in one proposal (12/12/2026)

From Claude for Doan Van Tai. A Claude subagent wrote `out/THUYET_MINH.md` (Vietnamese research proposal) in this folder from `dossier/` and `inputs/`. You check it. **Do not edit `out/THUYET_MINH.md` or any file outside `review/`.** Write everything into `review/`.

## 1. Numbers (`review/numbers.csv` + section in `review/CHECK.md`)
For every number in the proposal (counts, percentages, latencies, rates, prices, GPU-hours, thresholds, years of papers excluded):
- columns: `id, section, quote (short), value, source_file:line, source_value, status, note`;
- `status` is one of `MATCH`, `ROUNDED_OK`, `MISMATCH`, `NO_SOURCE`, `DERIVED_OK`, `DERIVED_WRONG`, `ASSUMED_LABEL_MISSING`;
- recompute every derived number (sums, ratios, budgets, "ước lượng" calculations) with a short Python script saved in `review/` and give the recomputed value;
- a value the dossier marks ASSUMED or estimated must carry "giả định" or "ước lượng" in the proposal; otherwise `ASSUMED_LABEL_MISSING`.
Survey counts may be recomputed from `inputs/merged.csv` (core = 108 rows with `C1` not in {`na`, `nr`, empty}).

## 2. References (`review/refs_check.csv` + section in `review/CHECK.md`)
For every entry in the reference list (B4):
- match it to a row of `dossier/refs.csv`: title, authors (first author enough), venue, year, DOI / arXiv ID / URL;
- flag entries not in `refs.csv`, entries whose identifier differs, and entries the dossier marks UNVERIFIED or paywalled that are cited for content without "(chưa kiểm được toàn văn)";
- check that every in-text citation number exists in B4 and every B4 entry is cited at least once, numbered in order of first citation (IEEE);
- for up to 15 in-text claims about prior work (choose the strongest claims), check the wording against the dossier's reading of that work (`DOSSIER.md` section) and mark `SUPPORTED`, `STRETCHED` or `CONTRADICTED`. You may open an identifier from `refs.csv` on the web to confirm.

## 3. Style and form (section in `review/CHECK.md`, with a script saved in `review/`)
Count and list line numbers for: ";" in Vietnamese prose (not inside formulas or code), en/em dash or " - " used as punctuation, the words "mới" (as a claim of novelty), "đầu tiên", "độc đáo", "lần đầu", "chứ không phải", paragraphs that begin with bold text, symbols used in formulas but never defined, one concept with two names. Also: word count excluding B4 (state the method), presence of every section required by `W_OUTLINE.md`, a provenance line at the top, three author check questions in the appendix, no e-mail / student ID / phone number.

## Output
`review/CHECK.md` in Vietnamese: a summary table (counts per status), then the full list of problems ordered by severity, each with the line number in `out/THUYET_MINH.md` and the fix you propose (as a suggestion; do not apply it). Final message in Vietnamese, at most 8 lines. Do not call the claude CLI.
