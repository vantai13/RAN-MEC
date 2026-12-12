# Gemini brief: apply the fix list to one Vietnamese thuyết minh (12/12/2026)

From Claude for Doan Van Tai. The author's rule: Gemini writes the prose, Codex does code and checks, Claude decides and checks last.

## Files in this folder
- `FIX_LIST.md`: what to fix, decided by Claude. **Follow it exactly.** Items marked "Bác" are not applied.
- `FIX_COMMON.md`: the common principles behind the list.
- `out/THUYET_MINH.v2.keyed.md`: the file you edit. It is a copy of `out/THUYET_MINH.keyed.md` (citations as keys of `dossier/refs.csv`).
- `review/CHECK.md`, `review/numbers.csv`, `review/refs_check.csv`: Codex's check (K in the fix list). `review/CRITIQUE_gemini.md`: the content critique (G in the fix list).
- `dossier/`, `inputs/`, `W_OUTLINE.md`, `RULE_3C.md`, `CLAUDE_NOTE.md` (if present): the evidence and the rules.

## How to edit
1. Edit `out/THUYET_MINH.v2.keyed.md` **in place with small targeted edits**. Never regenerate or retype the whole file. Never delete a section. The file must keep every section it has now.
2. Line numbers in K and G refer to `out/THUYET_MINH.md`. The keyed file has the same lines up to B4.
3. Every number, citation and locator comes from `dossier/` or `inputs/`. Citations use the key format already in the file. Never cite anything that is not in `dossier/refs.csv`. Values marked ASSUMED stay "giả định". Estimates say "ước lượng" with the calculation.
4. Keep the system name, the RQ, the stop thresholds of dossier §8 and the existing results of the paper calculation.
5. Vietnamese style (3C): short direct sentences saying who does what. No ";". No en/em dash or " - " as punctuation. No "chứ không phải", "không phải là". No paragraph opening with bold text. Never "mới", "đầu tiên", "độc đáo", "lần đầu". One name per concept. Define each new symbol right after its formula.
6. Never write that the author read, understood or approved anything. Keep the provenance line and add: "Bản v2 sửa theo review Gemini và Codex, do Gemini viết theo danh sách sửa của Claude ngày 12/12/2026."
7. Log every edit in `out/FIXLOG_v2.md`: fix-list item, line, old text (short), new text (short), source. Save the log as you go.

## Limits
Read only files in this folder. Run no downloaded code. Write no files except `out/THUYET_MINH.v2.keyed.md` and `out/FIXLOG_v2.md`. If an item cannot be fixed with the evidence in this folder, do not invent: write it in FIXLOG_v2 as "chưa sửa được" with the reason.

Final printed message: Vietnamese, at most 8 lines: items applied, items not applied and why.
