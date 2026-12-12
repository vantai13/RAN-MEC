# Gemini brief: write the missing sections of one Vietnamese thuyết minh (12/12/2026)

From Claude for Doan Van Tai. The author's rule: Gemini writes the prose, Codex does code and checks, Claude checks last.

A Claude subagent wrote `out/THUYET_MINH.md` in this folder (RQ-B "SameCell") and stopped at a usage limit. You write the sections that are missing. **Do not edit `out/THUYET_MINH.md`.** Write only the new sections, in order, into `out/GEMINI_REST.md`. Claude will append it to the main file.

## Read first, in this order
1. `BRIEF.md` (the original writer brief) and the files it lists: `W_OUTLINE.md`, `RULE_3C.md`, `SELECTION.md`, `CLAUDE_NOTE.md`, `dossier/DOSSIER.md`, `dossier/refs.csv`, `dossier/SEARCH_LOG.md`, `dossier/PAYWALLED.md`, `dossier/calc/` (outputs `escape.csv`, `radio.csv`, `correlation.csv`, `run.log`), `inputs/PRIOR_EVIDENCE.md`, `inputs/SYSTEM_CHECKS.md`, `EXAMPLE_InSecLab_v3.2.md`.
2. `out/THUYET_MINH.md` in full. It ends inside B2.3, Nội dung V, with the five-step protocol paragraph.

## What to write into `out/GEMINI_REST.md`
1. If Nội dung V lacks something `W_OUTLINE.md` requires (metrics, baseline table with tuning labels, ablations), add only the missing part under the heading `##### Nội dung V (bổ sung)`. If nothing is missing, skip this.
2. `#### B2.4.` 9-month plan by month (01/2027–09/2027), with go/stop gates. Month 1–2 is Nội dung I (premise test, dossier §8). A failed gate means: report the result and return to problem selection. Never make parameters harsher to rescue a result.
3. `#### B2.5.` Compute and cost: use only dossier §8 (8 GPU-hours × $0.706832276 = $5.65, hard cap $16.96) and §6 prices. Label anything else "ước lượng" with the calculation.
4. `#### B2.6.` Knowledge to prepare and roles. The author is a third-year student. Roles of Claude, Codex and Gemini are AI assistance and must be labeled as such.
5. `#### B2.7.` Risks and responses: include the five points of `CLAUDE_NOTE.md`, the fallback scope (dossier §9), and the AoRA / Qian et al. full-text gap (`dossier/PAYWALLED.md`).
6. `### B3.` with B3.1–B3.3 as in `W_OUTLINE.md`. Expected results are conditional on the premise test. No promise of a gain before it.
7. `### B4. Tài liệu tham khảo` followed by one line `{{REFERENCES}}` only. Codex builds the list later from the citation keys.
8. `## Phụ lục` with A (comparison table of the closest works, from dossier §2–§3), B (paper calculation, from dossier §5 and `dossier/calc/`, every ASSUMED value labeled "giả định"), C (three check questions for the author, answerable after reading), D (provenance: who wrote which part, from which files, on which date).

## Rules
- Same voice, notation and system name ("SameCell") as the existing text. Reuse its symbols. Define every new symbol right after its formula.
- Citations: write `[@key]` with a key from column `key` of `dossier/refs.csv`. Never cite anything that is not in `refs.csv`.
- Every number, section locator and quote comes from `dossier/` or `inputs/`. Never invent. Values marked ASSUMED stay "giả định". Estimates say "ước lượng" and show the calculation.
- Vietnamese style (3C): short direct sentences saying who does what. No ";". No en/em dash or " - " as punctuation. No "chứ không phải", "không phải là". No paragraph opening with bold text. Never "mới", "đầu tiên", "độc đáo", "lần đầu": write "chưa thấy trong các nguồn đã kiểm (tính đến 12/12/2026)".
- Never write that the author read, understood or approved anything. No e-mail, student ID or phone number (use `[điền]`).
- Read only files in this folder. You may open public pages only for identifiers already in `dossier/refs.csv`. Run no code. Write no files except `out/GEMINI_REST.md` and `out/NOTES_gemini.md`.
- Save `out/GEMINI_REST.md` after each section so work survives an interruption.
- Then write `out/NOTES_gemini.md` (Vietnamese): uncertain points, numbers without a source, questions for Claude.

Final printed message: Vietnamese, at most 8 lines: sections written, approximate word count, open questions.
