# Codex brief R15: independent review of S1–S3, merge and cross-tabs (11/12/2026)

From Claude for Doan Van Tai. You did not produce S1, S2 or S3. Read `briefs/COMMON.md`, `briefs/CODEBOOK.md`, the three lane briefs, then each lane's `REPORT.md`, `TABLE.md`, `table.csv`, `SEARCH_LOG.md`. Do not edit their files.

Lane folders: scratch `~/papers/r2/p3survey/R15/` (lane PDFs are read-only, reuse them); report `R15/`. Laptop only. Wall-time budget about 2.5 hours.

Tool note: this run approves the read-only `paper_pilot` and `scholar_search` tools (search, references, citations, PDF reading). Use them; also `paper_search`, web search and curl to official APIs.

## 1. Identity check
Draw a random sample (record the seed) of at least 30 rows across the three tables, stratified by lane and by peer-reviewed vs preprint. For each, check at the official source: title, first author, year, venue, DOI or arXiv ID, and whether a preprint has a published version that the lane missed. Label MATCH, FIXABLE (say the fix) or WRONG.

## 2. Coding check
Draw another random sample of at least 20 AI-T rows from S1 and 8 from S2. Open the PDF at the given locators and check C3, C4, C6, C7, C14, C15, `gain_regime` and, for S2, I6. Label each cell AGREE or DISAGREE (with your value and locator). Report the agreement rate per column.

## 3. Coverage check
- Run at least 8 queries of your own (dblp venue sweeps 2023–2026 and keyword searches) for the core problem, especially strands G (VLM/LLM video at the edge), C (RAN-aware edge inference) and D (edge GPU serving for many streams), and the AI-RAN angle. List kept-worthy works that none of the lanes has, and code them in all codebook columns.
- Code the rows in `S2/HANDOFF_TO_S1.csv` in the core columns.

## 4. Merge and cross-tabs
- One merged table, deduplicated across lanes by DOI, arXiv ID and normalized title; keep `lane` and `reused_from`; apply the FIXABLE fixes and mark them.
- Value counts per column, overall and per year.
- Cross-tabs (count tables, cells with 0–1 works highlighted) at least for: C3 × C4; C6 × C7; C1 × C6; C11 × C14; C1 × C4; C3 × C13; C6 × C15; C1 × I2; C1 × I3; I-columns × I6.
- A list of sparse cells (0–1 works) among combinations where both margins have at least 3 works, each with the rows in the neighbouring cells.

Write `R15/merged.csv`, `R15/SURVEY.xlsx` (sheets: `So_sanh` one row per work; `Thong_ke` counts; `Bang_cheo` cross-tabs; `O_trong` sparse cells; `Kiem_tra` the identity and coding checks), and `R15/sparse_cells.md`. Put the script in your scratch folder and copy it to `R15/`.

## 5. Judgement
In `R15/REVIEW.md` (Vietnamese): one table per part; the main errors per lane; whether each lane's REPORT claims follow from its table; which conclusions are safe and which need more reading. Never write "novel" or "first".

Final message in Vietnamese with counts, agreement rates and wall time.
