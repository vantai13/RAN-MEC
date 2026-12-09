# Brief M_COMMON · Rules shared by the three method jobs M1_SELECT, M2_FRUGAL, M3_HEDGE (direction B)

From Claude to Codex, 09/12/2026 16:30. The author delegated the choice of method direction to Claude and asked to try three directions in parallel. This is **exploration**: look at results freely, tune, try variants, diagnose and fix before dropping anything. Confirmation happens later, once, by Claude, on seeds you never touch.

## Context (read first, read only)
- `../ladder/ARMS.md`, `../ladder/CALIBRATION.md`, `../ladder/GRID.md`, `../ladder/RUN_PLAN.md`, `../ladder/REPORT_FIX4B.md`.
- `../H_split/REPORT.md` and `../ladder/pilot_v5b/h_split/` (decomposition T → S → E → B → O, `episodes.csv`, `e_features.csv`).
- The ladder code `../ladder/code/` and tests `../ladder/tests/`. **Copy** what you need into your own job folder and change only the copy. Never edit `../ladder/`, `../ladder_*_done/`, other jobs' folders, or anything outside your job folder.
- Saved raw for development: `../ladder/pilot_v5b/replay/raw/*.jsonl.gz` (7 cells). Records of kind `candidate` hold every arm configuration on both hint branches and both windows, for train seeds 18000–18009 and pilot seeds 88100–88101. Records of kind `episode` hold the observations at the hint and at A3 entry, keyed by radio pair (for example `L0:3/0`). Records `copy_based_oracle`, `extended_oracle`, `sanity` exist for pilot seeds only.

## Seeds (hard rule)
- Train 18000–18009: tuning, learning, selection.
- Explore 58000–58019: any new simulation you need for evaluation during exploration.
- Pilot 88100–88101: may be read from saved raw as an extra evaluation set.
- **Forbidden:** test 88000–88019 and confirmation 98000–98039 (do not simulate, read or request them), and 38000–38999, 68000–68999. On any VM never open, list or read `gcp/runs/decision_v5_*` or `gcp/runs/aborted_decision_v4_main_carmap/`.

## Fairness and sanity (the author's constraints)
1. Parameters realistic and sourced (3GPP, the cited papers, `CALIBRATION.md`), never chosen because they help the method.
2. Baselines fair. Every comparison includes `T` (the train-selected best published row, arm identity and configuration chosen on train W200 with Fig. 9 weights) evaluated on the same seeds. A new mechanism gets at most 24 configurations per cell, tuned on train with the same rule as the arms. If you change the objective (for example a cost penalty) you apply the same objective to the baselines.
3. Causality. State the information set at each decision time. A method may use only what is observable then. The hint branch (correct or wrong) is unknown before the handover and known after it.
4. Sanity. A method inside the copy oracle's action set must not beat the oracle or its bound on any episode, branch and window. If your method uses plans outside that set, say so and compute an oracle over the union before comparing to "oracle".
5. Mechanism. Every gain needs an explanation that predicts something else, and you check that prediction.
6. Stop rule. Try reasonable variants and fixes. If none survives on explore seeds, report the cause, what you tried, and what would make it work. Do not tune on pilot or explore seeds and then report those seeds as held out.

## Compute
- Local laptop (shared, the author works on it): only analysis of saved raw, syntax checks and single tests under about 30 s CPU each, total local CPU under about 20 minutes per job. Run local Python with `nice -n 10`.
- GCP second VM, ssh alias `dt4n-gcp2` (n2-highcpu-32, a clone of the ladder VM, same Python at `~/p3math/M10_v23/.venv/bin/python3`, inputs `R1A_M10_INPUTS=$HOME/p3math`). Work only in `~/p3methods/<JOB>/` on that VM (rsync your job folder there). M2 and M3 may use **at most 14 workers each**. M1 uses the VM only if a step would exceed the local limit, with at most 4 workers. No sudo, poweroff or resize. If `ssh dt4n-gcp2 true` fails, do the saved-data steps first and retry every 5 minutes for up to 40 minutes, then report.
- The first VM `dt4n-gcp` is running the decision run. **Do not connect to `dt4n-gcp`.**
- Default service tier. Do not call the `claude` CLI or any other AI CLI.

## Outputs (in your job folder)
- `code/`, `tests/`, scripts, CSVs, and `REPORT.md` in Vietnamese whose first line is exactly `**Người thực hiện** Codex (job <JOB>, khám phá theo brief do Claude soạn). Tác giả chưa đọc.` Usual Vietnamese rules (no dash used as punctuation, no ";", no mid-sentence ":", no "chứ không phải"), numbers with denominators and seed sets, file:line for definitions.
- `FREEZE.md`: the exact method definition you would freeze now (decision time, information set, menu, knobs and how they are chosen on train), plus one command that, given a directory of raw files or a cell list and seed list, produces the method's choices and scores. Claude will run the confirmation later with it.
- `LOG.md`: one line per variant tried, with its result on train cross-validation and explore seeds.

## Final message
In Vietnamese: the premise numbers, each variant and its result (with denominators and seed sets), the best version vs T and vs the oracle in frames per handover, the mechanism and the check of its prediction, costs (MB, blocking), what failed and why, and what you would freeze.
