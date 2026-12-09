# Brief R_RESYNC · Implementation specs for ReSync and CSM from their full texts

From Claude to Codex, 09/12/2026. Working directory: `/home/vantai/brainstorm_idea/r2/reports/2026-12-09_p3_restart/resync_spec/`. Shell: `python3`, `grep`, `pdftotext -layout`. Network on for lookups only.

## Context
A parallel job (L_LADDER, folder `../ladder/`) is building a slot-level baseline ladder for handover-coupled edge state migration (XR/AR): no migration, reactive stop-and-copy, iterative pre-copy, MOSE, EdgeWarp, then ReSync, compared with an oracle. ReSync (and possibly CSM) could not be implemented because the papers were paywalled. The author has now provided both full texts. Your job is to read them and write specifications precise enough to implement each as a baseline arm in that slot model without guessing.

## Hard rules
- Do not commit. No ssh. Write only inside `resync_spec/`. Do not edit anything in `../ladder/` (another job owns it). Do not open `../CLAUDE_VIEW.md` or `../D_gemini/`.
- PDFs (outside Git, read-only):
  - ReSync, IEEE TMC 25(11), 2026, pp. 21044–21060, DOI 10.1109/TMC.2026.3716750: `/home/vantai/papers/r2/p3restart/paywalled/ReSync_Coordinated_Live-Migration_for_Stateful_Containers_in_Mobile_Edge_Computing.pdf`
  - CSM, IEEE TMC 23(6), 2024, pp. 7084–7098, DOI 10.1109/TMC.2023.3331773: `/home/vantai/papers/r2/p3restart/paywalled/Seamless_Cross-Edge_Service_Migration_for_Real-Time_Rendering_Applications.pdf`
- Every statement about a paper carries its location (section, page, equation, algorithm line, table or figure). Separate what the paper states from your own interpretation, and mark interpretations.
- Never write "novel" or "first". Report in Vietnamese: no dash used as punctuation, no ";", no ":" in the middle of a sentence, no "chứ không phải".

## Read first
- The old slot model's migration and handover abstractions, read-only: `/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_loop/R3A_rivalhold/code_b/p3m/migration.py`, `p3m/mobility.py` (class `Cell`, `EpisodeInputs`, hint fields), `p3m/coupling.py` (`baseline`, `ready_commit`). The ladder job copies this model, so the spec must map onto these abstractions: state size `mb`, dynamic share, dirty rate, inter-edge rate, fixed overhead, handover time, hint time and correctness, commit time, break, wrong-target copy.
- EdgeWarp SEC 2025 §4.4 and §6.4 (`/home/vantai/papers/r2/p3loop/S1/2025_Ahmad_EdgeWarp.pdf`) for comparison.

## Tasks
1. **ReSync spec.** Full read. Write:
   - the problem setting and system model (what state, what is replayed, which events trigger what, how the coordinator learns about the handover and when);
   - the algorithm step by step, with every timing rule, threshold and parameter, and its default values;
   - which costs it pays (checkpoint size, replay log size, restore time, replay time, inter-edge bytes, CPU) and how each scales;
   - the evaluation setup: testbed, applications, state sizes, dynamic or write rates, link rates, mobility or handover triggers, number of runs;
   - every baseline ReSync compares against (with location), and whether EdgeWarp, MOSE or CSM is among them;
   - absolute results (downtime in ms and the conditions), not only percentages;
   - a mapping onto the slot model abstractions above, with formulas, and the information ReSync needs at run time;
   - what cannot be implemented faithfully at slot level, and the closest faithful approximation, labelled.
2. **CSM spec.** Same structure, focused on dual rendering and the coordinated session switch: when the second renderer starts, what it costs, how the switch is timed with the 5G/user-plane change, what interruption it reports, and its baselines.
3. **Ladder placement.** For each of the two, say where it belongs in the ladder (by year and by what it needs), and whether it should be an arm in the main comparison or a sensitivity, with the reason.
4. **Used-as-baseline.** Search (network) for later papers that use ReSync or CSM as a baseline; record queries and counts.

## Outputs in `resync_spec/`
`RESYNC_SPEC.md`, `CSM_SPEC.md`, `PLACEMENT.md`, `SEARCH_LOG.md`, and `REPORT.md` in Vietnamese whose first line is exactly `**Người thực hiện** Codex (job R_RESYNC, theo brief do Claude soạn). Tác giả chưa đọc.`

## Final message
In Vietnamese: ReSync's algorithm in short, its baselines and absolute results, the slot mapping, what is approximated, the same for CSM, and the placement recommendation.
