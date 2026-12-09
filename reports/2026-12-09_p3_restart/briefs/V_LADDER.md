# Brief V_LADDER · Independent review of the baseline ladder pipeline (direction B)

From Claude to Codex, 09/12/2026. Working directory: `/home/vantai/brainstorm_idea/r2/reports/2026-12-09_p3_restart/V_ladder/`. Code under review, read-only: `../ladder_v1_pilot/` (snapshot of the pilot, with `code/`, `tests/`, `pilot/`, `REPORT_PILOT.md`, `ARMS.md`, `GRID.md`, `CALIBRATION.md`). Shell: `python3`, `grep`. Local venv `/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_math/M10_v23/.venv/bin/python3` with `R1A_M10_INPUTS=/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_math` and `PYTHONPATH=../ladder_v1_pilot/code` only for small checks under 30 s CPU (the author's laptop is in use). No ssh, no network needed.

## Context
You did not write this code. Another Codex job built it and is now changing the EdgeWarp model in a different folder. Your job is to find what is wrong in the parts that persist: scorer, cohort and metrics, tuning rule, oracle, cost accounting, seeds, and the arm implementations L0 to L3 and REF. The author requires fair baselines (same tuning effort, every cost charged to every arm) and an oracle that is really at least every arm. Past rounds of this project had these bugs, so look for them specifically: a ranking rule that removed one family's configuration at a cap while others stayed eligible; main results from cells outside the sourced region; a deterministic model where a per-cell tuned static configuration knows every decision quantity; a baseline given a free resource; a truncated oracle; no independent rescore.

## Hard rules
- Do not commit. Write only inside `V_ladder/`. Never edit `../ladder_v1_pilot/`, `../ladder/`, `../ladder_l5/`. Do not open `../CLAUDE_VIEW.md` or `../D_gemini/`.
- Report in Vietnamese: no dash used as punctuation, no ";", no ":" in the middle of a sentence, no "chứ không phải". Every finding with file:line and, where possible, a concrete episode or cell from the pilot raw that shows it.

## Check
1. Tuning symmetry: grid sizes per arm, the selection and tie-break code, any eligibility rule that treats arms differently, whether train and evaluation seeds are separated.
2. Cost accounting: wrong-target bytes, partial copies, inter-edge payload, freeze, rival airtime, old-path penalty. Is any arm spared a cost another arm pays?
3. Oracle: what it knows, its menu, whether "oracle ≥ every arm" is asserted on every episode and window, whether the solo-bound pruning is admissible, whether any arm plan is missing from the candidate set.
4. Cohort and metrics: W200 and W100 windows identical across arms, frames counted once, met per handover and miss share denominators, rival loss sign.
5. Variability: what changes between seeds (radio trajectory, handover time, hint correctness, hint lead), whether common random numbers hold across arms, and whether a per-cell static configuration can still know every decision quantity.
6. Arms L0 to L3 and REF against their sources as quoted in `ARMS.md` (MOSE rule in `mose_rounds`, pre-copy stop rule in `after_round`, cold path). Flag any mismatch with the quoted source location.
7. Recompute the pilot W200 totals per arm (346, 458, 472, 469, 508, 475, best published 510, oracle 528 of 709) from `../ladder_v1_pilot/pilot/` raw with your own script that does not import the runner's scoring module.

## Outputs in `V_ladder/`
`FINDINGS.md` (each finding: severity CRITICAL, MAJOR or MINOR, file:line, evidence, effect on the numbers, suggested fix), `recount.py` and its output, and `REPORT.md` in Vietnamese whose first line is exactly `**Người thực hiện** Codex (job V_LADDER, review độc lập theo brief do Claude soạn). Tác giả chưa đọc.`

## Final message
In Vietnamese: counts per severity, every CRITICAL and MAJOR finding with file:line, whether the recount matches, and what must be fixed before the decision run.
