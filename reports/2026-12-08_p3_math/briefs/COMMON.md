# Common rules, round P3-math (08/12/2026)

From Claude (orchestrator) to Codex jobs M1, M2, M3. Project owner: Doan Van Tai.
Workspace: `/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_math/` (not a git repo).
Read `PROBLEM_v1.md` first. It defines the model, policies, oracle, validation and exploration.

## Hard rules
- Do not commit, push, or ssh. Do not modify any file outside your own output folder (M1 → `M1_model/`, M2 → `M2_params/`, M3 → `M3_ns3ref/`). Old project folders are read-only.
- Downloaded documents and data go to `/home/vantai/papers/r2/p3math/<job>/` (outside any git repo).
- Never use pirate libraries (Sci-Hub, LibGen, Anna's Archive). Do not register accounts or submit personal information.
- Do not fabricate numbers, URLs, DOIs or quotes. Every number in your report comes from a file you produced or a source you opened (URL plus section, table, page or line). Mark your own calculations as "calculation" and assumptions as "assumption".
- No novelty claims; write "not confirmed in the sources checked".
- Shell: `python3` (no `python`), `grep` (no `rg`). Use a venv inside your folder for packages.
- Write results incrementally so partial files survive a cut-off. Keep local compute under 20 minutes per step; if a run would take longer, stop and write the exact command, worker count and projected CPU-seconds for Claude to run on a cloud VM.
- Final message in Vietnamese: what you did, key numbers with denominators, files produced, what failed or could not be checked.

## Provenance line (added 15:52)
Start every report with "**Người thực hiện** Codex (job <ID>, theo brief do Claude soạn). Tác giả chưa đọc." Never name the project owner as the performer or person in charge of AI work.
