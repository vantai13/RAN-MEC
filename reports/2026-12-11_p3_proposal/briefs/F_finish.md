# Brief F: finish one Vietnamese thuyết minh (12/12/2026)

From Claude for Doan Van Tai. A Claude subagent was writing `out/THUYET_MINH.md` in this folder and stopped at a usage limit. You finish it. A copy of its partial file is kept in `out/THUYET_MINH.claude_partial_0745.md`. Do not edit or delete that copy.

## Read first
1. `BRIEF.md` (the original writer brief) and every file it lists: `W_OUTLINE.md`, `RULE_3C.md`, `SELECTION.md`, `CLAUDE_NOTE.md` if present, `dossier/`, `ideation/`, `inputs/`, `EXAMPLE_InSecLab_v3.2.md`.
2. `FINISH_NOTE.md` in this folder: what is missing in this lane.
3. `out/THUYET_MINH.md` in full.

## What to do
1. **Keep the existing text.** Do not rewrite sections that exist. Edit an existing sentence only to fix a clear error: a number that does not match `dossier/` or `inputs/`, a missing "giả định" or "ước lượng" label, or a style rule broken (see 4). Log every such edit in `out/FIXLOG.md` with the line, old text, new text and source.
2. **Write the missing sections** listed in `FINISH_NOTE.md`, in Vietnamese, in the same voice and notation as the existing text, following `W_OUTLINE.md`. Every number and citation comes from `dossier/` or `inputs/`. Save after each section.
3. **References (B4).** Write a small script `out/build_refs.py`:
   - in-text citation markers in this file are keys of `dossier/refs.csv` (format given in `FINISH_NOTE.md`);
   - number references in order of first citation, replace each marker by `[n]` (several keys together become `[n1], [n2]`);
   - fill B4 in IEEE style from `dossier/refs.csv`: authors, title, venue, year, then DOI or arXiv ID, else URL; mark rows whose reading level is abstract-only or whose full text was not accessible with "(chưa kiểm được toàn văn)";
   - write the result to `out/THUYET_MINH.md` and keep the keyed version as `out/THUYET_MINH.keyed.md`;
   - print any key not found in `refs.csv`. Fix unknown keys by using the right key, or remove the claim; never invent a reference.
4. **Self-check with a script** (`out/style_check.py`) and fix what it finds: no ";" in prose, no en/em dash or " - " as punctuation, no "mới" as a novelty claim, "đầu tiên", "độc đáo", "lần đầu", "chứ không phải", "không phải là", no paragraph opening with bold text, no e-mail, student ID or phone number. Formulas and tables may keep their symbols.
5. Write `out/NOTES.md` (Vietnamese): uncertain points, numbers without a source, questions for Claude.

## Rules
- Never invent numbers, results, citations, page or section locators, or quotes. A value the dossier marks ASSUMED stays "giả định".
- Never write that the author read, understood or approved anything. Keep the provenance line at the top and add: "Phần còn thiếu và danh mục tài liệu do Codex hoàn thiện ngày 12/12/2026."
- Work only inside this folder and on public pages for identifiers already in `dossier/refs.csv`. Do not call the claude CLI. Do not install anything.
- Final message in Vietnamese, at most 8 lines: word count (excluding B4), number of references, sections you wrote, edits logged in FIXLOG, unknown keys.
