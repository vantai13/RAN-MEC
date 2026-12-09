# Brief R_DECISION · Independent rescore of the decision run (direction B)

From Claude to Codex, 09/12/2026. You did not write the runner or its scorer. Working directory `/home/vantai/brainstorm_idea/r2/reports/2026-12-09_p3_restart/R_decision/` (write only here). Inputs, read only: the retrieved decision raw under `../ladder/decision_v4/` (`main_carmap/` and, if present, `sensitivity/`, each with `pipeline.log`, `data/`, `results.sha256`), the code `../ladder/code/` for definitions only, `../ladder/ARMS.md`, `../ladder/RUN_PLAN.md`. Do not edit any other folder. No ssh or GCP. Default service tier. If a step needs more than about 20 minutes of local CPU, stop and say how long it would take.

## Hard rules
- Write your own reader. Do not import `runs.ladder`, `runs.ladder_rescore` or any scoring helper from `../ladder/code/`. You may read their source to learn the raw format and definitions.
- Seeds 18000–18009 are train, 88000–88019 are test. Report if any other seed appears.
- Report in Vietnamese (no dash punctuation, no ";", no mid-sentence ":", no "chứ không phải"), numbers with denominators, file:line for definitions you rely on.

## Tasks
1. Checksums. `sha256sum -c` each `results.sha256` from inside the retrieved tree. Count cells with complete raw (324 main, 461 sensitivity) and the `PIPELINE_EXIT` line of each panel.
2. Train selection. For every cell and arm (L0, L1, L2, L3, L4, L1-ew, L5, REF variants), recompute the W200 Fig. 9 weighted train selection from the train rows and the tie rule, and compare with the `tuned` record. Count matches.
3. Test totals. Per arm, per cell, per branch and weighted, W200 and W100: frames met over frames offered. Best published per cell (L0 to L5, selected the way `ARMS.md` defines it, say how), copy-based oracle, its upper bound, extended oracle. Compare every number with the runner's summary files field by field.
4. Dominance. On every test episode, branch and window, check oracle ≥ every arm including L5, extended oracle ≥ copy oracle, bound ≥ oracle. Count violations.
5. Headroom table for `main_carmap` and `sensitivity` separately: stage by stage as in `../ladder/REPORT_MERGE.md`, with the gap of best published to the oracle in frames per handover and its distribution over cells (median, quartiles, share of cells with gap below 0,5 frame/HO), and per region and per factor (environment, speed, state profile, budget, old-path penalty).
6. Run `../H_split/split.py` unchanged on the decision raw if it exists, and report its decomposition. If it fails, report the error and do not edit it.

## Output
`REPORT.md` with first line exactly `**Người thực hiện** Codex (job R_DECISION, chấm lại độc lập theo brief do Claude soạn). Tác giả chưa đọc.`, plus your CSVs and script. Final message in Vietnamese with the match counts, violation counts and the headroom table.
