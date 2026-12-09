# Common rules for round 1 (RAN–MEC lever audit), 08/12/2026

From Claude (orchestrator) to Codex jobs A, B, C. Project owner: Doan Van Tai.
Workspace: `/home/vantai/brainstorm_idea/r2/reports/2026-12-08_ranmec_lever/` (not a git repo).

## Goal of the round
Find whether any decision available to a RAN + edge-computing (MEC) system has a **large, real lever** on application deadline outcomes, measured on **real data** with realistic parameters. A lever counts only if an oracle using that decision beats **every** simple policy (including the trivial default) by a large margin. Kill threshold fixed before running: an action is kept only if its oracle improves the share of requests meeting the SLO by **at least +10 percentage points** over the best simple policy, under assumptions that are listed explicitly.

Background (do not re-litigate): an earlier simulated study of "deadline protection during RAN–MEC cutovers" found no lever: route-timing choices tied (54/54), receiver-feedback lending gained 1/36 episodes, cutover-time choice 0/72. Its only big gain came from a simulator artifact (ns-3 stock round-robin wastes the final 2-PRB RBG). Its 12 ms deadline did not match real MEC apps (SMEC AR: 100 ms SLO, GPU inference 15–44 ms). Summary: `../2026-12-08_huong3_deep_read/REPORT.md`.

## Hard rules
- Do not commit, push, or ssh. Do not modify any existing file outside your own output folder.
- Write only inside your own folder (A → `A_smec/`, B → `B_datasets/`, C → `C_levers/`). Large downloaded data goes to `/home/vantai/papers/r2/ranmec/<job>/` (outside any git repo).
- Never use pirate libraries (Sci-Hub, LibGen, Anna's Archive). Do not register accounts or submit personal information to get data; list such datasets for the owner instead.
- Do not fabricate numbers, URLs, DOIs or quotes. Every number in your report must come from a file you produced or a source you opened (give URL + section/page/line). Mark your own calculations as "calculation".
- No novelty claims ("novel", "first"); write "not confirmed in the sources checked".
- Shell: `python3` (no `python`), `grep` (no `rg`). Create a venv inside your folder if you need packages: `python3 -m venv .venv && . .venv/bin/activate && pip install -q pandas numpy`.
- Write results incrementally (partial files survive a cut-off). Keep total local compute under 20 minutes; if a step would take longer, stop and write what it needs.
- Final message in Vietnamese: what you did, key numbers with denominators, files produced, what failed or could not be checked.
