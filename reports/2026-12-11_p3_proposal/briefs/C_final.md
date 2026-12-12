# Brief C-F: final check after round 2 (12/12/2026)

From Claude for Doan Van Tai. Gemini applied `FIX_LIST_R2.md` to `out/THUYET_MINH.v2.keyed.md`. The state before round 2 is `out/THUYET_MINH.v2.keyed.r1_backup.md`. **Do not change the prose**, except mechanical style repairs (a ";" or dash used as punctuation). Report in `review/FINAL.md` (Vietnamese).

1. Diff `out/THUYET_MINH.v2.keyed.r1_backup.md` against `out/THUYET_MINH.v2.keyed.md` into `review/r2.diff`. Map each hunk to a "Vòng 2" entry of `out/FIXLOG_v2.md` and to an item of `FIX_LIST_R2.md`. Report hunks without a log entry and edits outside the list. Every section heading must remain.
2. For each item of `FIX_LIST_R2.md`, say applied / partly / no, with the line.
3. Numbers in the round-2 hunks: source in `dossier/` or `inputs/` (file:line) or derivation, recompute derived values, add rows to `review/numbers_r2.csv`. ASSUMED values say "giả định", estimates "ước lượng".
4. Build the final file: run `out/build_refs.py` on `out/THUYET_MINH.v2.keyed.md` to write `out/THUYET_MINH.final.md` (B4 numbered in order of first citation). Report unknown keys. Never invent a reference.
5. Run `out/style_check.py` on `out/THUYET_MINH.final.md`. Apply only mechanical repairs, logged in `review/FINAL.md`.
6. Confirm: the provenance line is at the top, three author check questions are in Appendix C, no e-mail / student ID / phone number, the RQ and the stop thresholds of dossier §8 are unchanged from v1.

Rules: work only in this folder. Write only `out/THUYET_MINH.final.md`, mechanical repairs in `out/THUYET_MINH.v2.keyed.md`, and files in `review/`. Do not call the claude CLI. Final message in Vietnamese, at most 6 lines.
