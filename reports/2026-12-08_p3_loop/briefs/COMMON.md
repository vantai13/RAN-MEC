# Common rules, Paper 3 method loop, round 0 (08/12/2026)

From Claude (orchestrator) to the Codex survey jobs S1, S2, S3. Workspace: `/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_loop/` (not a git repo).

## The paper being improved (read these, do not edit them)
- Paper 3 draft v07, "Deadline protection during RAN–MEC cutovers": `/home/vantai/brainstorm_idea-h3-paper/long_system_v07/sections/` (start with `abstract.tex`, `introduction.tex`, `system.tex`, `method.tex`) and the PDF `/home/vantai/brainstorm_idea-h3-paper/long_system_v07/RAN_MEC_Long_Paper_System_v07.pdf`.
- What a slot-level model found afterwards: `/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_math/REPORT_part2.md` (and `REPORT.md`, `PROBLEM_v2.md` in the same folder). In short, a RAN scheduler that knows about the cutover gains at most about 0.67 frame per cutover over the best tuned scheduler. The large losses happen at the edge side (migration break, held frames) or are normal-operation scheduler inefficiency.
- The target is a system or framework paper (design, models, simulation, proof of concept). The TNSM paper `/mnt/c/Users/VAN TAI/Downloads/Digital Twin/Tài liệu tham khảo/Avoiding_SDN_Application_Conflicts_With_Digital_Twins_Design_Models_and_Proof_of_Concept.pdf` is an example of that paper type, not a problem to copy.

## Hard rules
- Do not commit, push, or ssh. Write only inside your own output folder (S1 → `S1_migration/`, S2 → `S2_ran_app/`, S3 → `S3_checkchange/`) and your PDF folder `/home/vantai/papers/r2/p3loop/<S1|S2|S3>/`. Everything else is read-only, including the Windows folders.
- Never use pirate libraries (Sci-Hub, LibGen, Anna's Archive), never email authors, never register accounts.
- Do not fabricate titles, DOIs, venues, numbers or quotes. Every paper comes from a tool result or a local file in this session. Every non-trivial table cell has evidence (§, page, table or figure). Mark your own calculations as "calculation".
- No novelty claims. Write "not confirmed in the sources checked".
- Do not describe the project owner or their past work. Name nobody as the performer of your work.
- Shell: `python3` (no `python`), `grep` (no `rg`). Write results incrementally (append rows as you go) so partial work survives a cut-off.
- Start every report file with "**Người thực hiện** Codex (job <ID>, theo brief do Claude soạn). Tác giả chưa đọc."

## Search order
1. **Local, Windows first:** `/mnt/c/Papers/` (all subfolders, index `00_DANH_MUC.csv`), `/mnt/c/Users/VAN TAI/Downloads/` (especially `Digital Twin/`, `Tài liệu nghiên cứu/`, `_da_sap_xep_vao_Papers/`). Then `/home/vantai/papers/r2/` (`L2_edge`, `L3_6g_dt`, `ranmec`, `p3math/M2`, `p3math/M4`, `final_check/A`, `final_check/B`, `prior`, `sys5`), `/home/vantai/papers/safe_te/AIRAN`, and the 218-paper table under `/home/vantai/brainstorm_idea/r2/` (look for a CSV or table file). Use `pdftotext` to read PDFs. Record which local papers are relevant to your lane in `LOCAL.md`.
2. **New papers:** MCP tools `paper_search`, `scholar_search`, `paper_pilot` (search, citations, open-access download). Prefer 2023–2026, top venues (SIGCOMM, NSDI, MobiCom, INFOCOM, CoNEXT, IMC, ToN, JSAC, TMC, TNSM, TWC, TCOM, IoT-J, ComMag, Networking Letters) and arXiv 2025–2026. Use forward citations of the best local papers. No fixed limit, but screen at least 60 records and keep the relevant ones with a reason each.
3. Download open-access PDFs into your PDF folder with `Year_FirstAuthor_ShortTitle.pdf` names. List paywalled papers the author should fetch through the university in `PAYWALLED.md` (title, venue, year, DOI, why it matters).

## Codebook (same for all lanes; one row per kept paper in `TABLE.csv`)
| Column | Allowed values or format |
|---|---|
| id | lane prefix + number (S1-01) |
| title, year, venue, doi_or_arxiv | as in the official source |
| venue_type | top_conf, journal, workshop, arxiv |
| local_path | path if on this machine, else empty |
| problem | one short sentence |
| trigger | migration, handover, maintenance_upgrade, scaling_load, failure, path_change, none |
| actor | ran_mac, ran_rrc_handover, transport_core, edge_orchestrator, application_codec, cross_layer |
| info_used | any of channel, queue, app_frame_pduset, deadline, forecast, twin_model, state_sync_progress, none (separate with +) |
| method | rule, optimization, learning_rl, control, queueing_netcalc, twin_whatif, system_design (separate with +) |
| traffic | xr_gaming, video, ar_inference, urllc_control, generic |
| evaluation | testbed_real, emulation, ns3_omnet, numerical, trace_driven (separate with +) |
| datasets | names or "none" |
| metric | main metric |
| gain | number with baseline name, or "not reported" |
| code_public | yes, no, unknown |
| paper3_component | cutover_controller, receiver_feedback, certificate, lending, migration_break, frame_drain, none |
| evidence | § / page / table for problem, method, evaluation and gain |
| read_level | metadata, abstract, targeted, full |

## Outputs per lane (in your output folder)
- `LOCAL.md`: local papers checked and the relevant ones.
- `TABLE.csv` and `TABLE.md`: the codebook rows.
- `SEARCH_LOG.md`: each query, tool, filters, records screened, kept, reasons, failures (rate limits, timeouts).
- `PAYWALLED.md`.
- `TREND.md`, in English, with:
  1. counts per year and per sub-topic, venues, and which sub-topics are rising (2023 → 2026);
  2. what the strongest recent papers actually evaluate (testbed, datasets, baselines, gain sizes);
  3. where Paper 3 v07 sits: the five closest papers and how Paper 3 differs from each;
  4. three to five candidate methods that change or add **one component** of Paper 3 and stay in the RAN–MEC zone. For each give the lever (which resource or time it moves and by how much in real systems, with sources), the strongest baseline, a cheap kill test on the existing slot-level model (`/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_math/M10_v23/`) or on public data, and the closest prior work.
- `REPORT.md` in Vietnamese: a short summary of the above with denominators, files, failures.
- Final message in Vietnamese: the same summary in ten lines or fewer.
