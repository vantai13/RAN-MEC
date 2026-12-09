# Brief R_DECISION · Independent rescore of the decision run (direction B)

From Claude to Codex, 09/12/2026. You did not write the runner or its scorer. Working directory `/home/vantai/brainstorm_idea/r2/reports/2026-12-09_p3_restart/R_decision/` (write only here). Inputs, read only: the retrieved decision raw under `../ladder/gcp/runs/decision_v5_main_carmap/` and, if present, `../ladder/gcp/runs/decision_v5_sensitivity/` (each with `pipeline.log`, `data/`, `results.sha256`, same relative layout as on the VM). Never open `aborted_decision_v4_main_carmap/` if it appears anywhere. Also read only: the code `../ladder/code/` for definitions only, `../ladder/ARMS.md`, `../ladder/RUN_PLAN.md`. Do not edit any other folder. No ssh or GCP. Default service tier. If a step needs more than about 20 minutes of local CPU, stop and say how long it would take.

## Hard rules
- Write your own reader. Do not import `runs.ladder`, `runs.ladder_rescore` or any scoring helper from `../ladder/code/`. You may read their source to learn the raw format and definitions.
- Seeds 18000–18009 are train, 88000–88019 are test. Report if any other seed appears.
- Report in Vietnamese (no dash punctuation, no ";", no mid-sentence ":", no "chứ không phải"), numbers with denominators, file:line for definitions you rely on.

## Tasks
1. Checksums. `sha256sum -c` each `results.sha256` from inside `../ladder/` (paths in the file start with `gcp/runs/`). Count cells with complete raw (324 main, 461 sensitivity) and the `PIPELINE_EXIT` line of each panel.
2. Train selection. For every cell and arm (L0, L1, L2, L3, L4, L1-ew, L5, L5-fixed-3x, L5-deepface-phase, L5-coord, REF variants), recompute the W200 Fig. 9 weighted train selection from the train rows and the tie rule, and compare with the `tuned` record. Count matches.
3. Test totals. Per arm, per cell, per branch and weighted, W200 and W100: frames met over frames offered. The main baseline is the train-selected best published row (arm identity and configuration chosen on train, read on test, as `ARMS.md` defines it, say how). Also recompute the `hindsight_*` rows, copy-based oracle, its upper bound, extended oracle. Compare every number with the runner's summary files field by field.
4. Dominance. On every test episode, branch and window, check oracle ≥ every arm including L5, extended oracle ≥ copy oracle, bound ≥ oracle. Count violations.
5. Headroom table for `main_carmap` and `sensitivity` separately: stage by stage as in `../ladder/REPORT_MERGE.md`, with the gap of best published to the oracle in frames per handover and its distribution over cells (median, quartiles, share of cells with gap below 0,5 frame/HO), and per region and per factor (environment, speed, state profile, budget, old-path penalty).
6. Run `../ladder/tools/split_v5.py` unchanged on the decision raw (by command, from your folder, output to your folder) and report its decomposition T, S, E, B, O. If it fails, report the error and do not edit it.

## Output
`REPORT.md` with first line exactly `**Người thực hiện** Codex (job R_DECISION, chấm lại độc lập theo brief do Claude soạn). Tác giả chưa đọc.`, plus your CSVs and script. Final message in Vietnamese with the match counts, violation counts and the headroom table.
