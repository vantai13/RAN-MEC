# Brief D_codex · Choose one direction in the RAN–MEC zone and build its baseline ladder

From Claude to Codex, 09/12/2026. Working directory: `/home/vantai/brainstorm_idea/r2/reports/2026-12-09_p3_restart/D_codex/`. Shell: use `python3` (no `python`), `grep` (no `rg`). Network is on for literature lookups.

## Hard rules
- Do not commit. No ssh.
- Write only inside `D_codex/`. Downloaded open-access PDFs go to `/home/vantai/papers/r2/p3restart/` (outside Git). Every other file is read-only.
- Independence: do NOT open `../CLAUDE_VIEW.md`, anything under `../D_gemini/`, or any file named `CLAUDE_VIEW*.md` or `CLAUDE_NOTES*.md` in other folders.
- No pirate libraries (Sci-Hub, LibGen, Anna's Archive). No emails to authors. Paywalled papers: list them in `PAYWALLED.md` for the author.
- Verify every DOI or arXiv ID at the official source (publisher, dblp, arXiv, Crossref) and record the publication status (journal, conference, preprint only) and the version you read.
- Never write "novel", "first" or "no one has". Write "not confirmed in the sources checked".
- Every content claim about a paper carries a location (section, page, table or figure).
- Reports in Vietnamese: no dash used as punctuation, no ";", no ":" in the middle of a sentence, no "chứ không phải". Numbers with their denominators.
- Write results incrementally (scores first, then ladders) so that partial work survives a cut-off.

## Read first
1. `../PLAN.md`, section "Bộ tiêu chí chọn hướng" (criteria K1–K7, scale 1–5).
2. `../FACTS.md` (measured facts and the six candidate directions A–F).
3. The survey tables listed at the end of `../FACTS.md`, and local PDFs before downloading new ones.

## Tasks
1. **Score** the six directions A–F, plus at most two directions you add inside the zone, on K1–K7. Each cell needs one line of evidence (file path, or paper with location). Prefer papers from 2021–2026, the last three years first. Mark any direction with K3 = 1 or K5 = 1 as red.
2. **Literature per direction:** count the papers you can verify from 2022–2026 at good venues (IEEE/ACM journals, NSDI, SIGCOMM, MobiCom, INFOCOM, CoNEXT, and similar), list the three most recent, and quote any open problem stated in their future-work or discussion sections (with location).
3. **For the two best directions,** build a baseline ladder from the simplest to the most recent:
   - standard practice (the 3GPP or deployment default);
   - classic methods that later papers still use as baselines;
   - the most recent published methods (2023–2026), and a preprint only if no published one exists, marked as preprint;
   - for each baseline: name, origin paper (venue, year, DOI, status verified), the later papers that used it as a baseline (with the location in their evaluation section), its knobs, what information it needs at run time, and whether it can be implemented in a slot-level Python model from the paper's description (yes, partly, no, with the reason);
   - an oracle definition for that direction, and what it assumes.
4. **Gap of the newest baseline:** for each of the two best directions, report any number in the literature on how close the newest published method gets to an oracle or to zero loss, and under which conditions (state size, hint lead time, load, mobility). Say what is not reported.
5. **Recommend one direction** with reasons tied to the scores, and name the cheapest first experiment that would show whether the newest baseline still leaves room relative to the oracle.

## Outputs in `D_codex/`
- `SCORES.csv` (direction, K1…K7, total, red flag, one evidence column per criterion).
- `BASELINES.csv` (direction, rung, name, origin, venue, year, DOI or arXiv, status, used_as_baseline_by, knobs, runtime_info, implementable, note).
- `REPORT.md` in Vietnamese. First line exactly: `**Người thực hiện** Codex (job D_codex, theo brief do Claude soạn). Tác giả chưa đọc.` Sections: cách làm; bảng điểm; literature theo hướng; thang baseline cho hai hướng tốt nhất; khoảng cách của baseline mới nhất; khuyến nghị và thí nghiệm đầu tiên; giới hạn.
- `SEARCH_LOG.md`: per query, the tool, filters, number screened, number kept (unique), reasons for dropping, failures and limits, and why you stopped.
- `PAYWALLED.md`.

## Final message
In Vietnamese: the recommended direction, the score table, the two ladders in short form, the paywalled list, and what you could not verify.
