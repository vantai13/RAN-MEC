# Brief L_LADDER · Baseline ladder against the oracle for handover-coupled edge state migration

From Claude to Codex, 09/12/2026. Working directory: `/home/vantai/brainstorm_idea/r2/reports/2026-12-09_p3_restart/ladder/`. Shell: `python3` (no `python`), `grep` (no `rg`). Python environment: `PY=/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_math/M10_v23/.venv/bin/python3`, and export `R1A_M10_INPUTS=/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_math` and `PYTHONPATH=<ladder>/code` for every command. Network is on (lookups only).

## Purpose
The author restarted Paper 3 and wants, for one direction, the baselines from the simplest to the most recent published method, each one fair and used by other papers, compared with an oracle. The direction is handover-coupled migration of edge application state for XR/AR. This job builds that comparison. It does not design a new method.

## Hard rules
- Do not commit. No ssh.
- Write only inside `ladder/`. Old folders under `2026-12-08_p3_loop/` and `2026-12-08_p3_math/` are read-only: copy code, never edit it there.
- Do not open `../CLAUDE_VIEW.md` or `../D_gemini/`.
- No pirate libraries, no emails to authors. Paywalled papers go to `ladder/PAYWALLED.md`.
- Seeds: tune on train `18000–18009`. Test on `88000–88019`. Pilot on `88100–88101`. First grep `/home/vantai/brainstorm_idea/r2/reports` and confirm that no seed in `88000–88199` appears in any earlier file; record the check. Never use `68000–68999` or `38000–38999`.
- Any step projected above 20 minutes of local wall time is not run locally: write it into `RUN_PLAN.md` and a pipeline script for GCP. Claude runs GCP.
- Write results incrementally. Report in Vietnamese: no dash used as punctuation, no ";", no ":" in the middle of a sentence, no "chứ không phải". Numbers with their denominators.

## Read first
1. `../D_codex/REPORT.md` and `../D_codex/BASELINES.csv` (your own earlier ladder; reuse the sources).
2. EdgeWarp, SEC 2025, DOI 10.1145/3769102.3770610, local PDF `/home/vantai/papers/r2/p3loop/S1/2025_Ahmad_EdgeWarp.pdf`: §4.3 (target prediction), §4.4 (two-step state sync), §6.3 Fig. 9 (hint accuracy per trace class), §6.4 Tables 4 and 5, §6.5 Figs. 12 and 13 (hint lead, dynamic share, 50 updates/s).
3. MOSE, TNSM 2025, DOI 10.1109/TNSM.2025.3579051 (cold versus pre-copy choice). Clark et al., NSDI 2005 (pre-copy) only for the definition.
4. Old slot model: `/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_loop/R3A_rivalhold/code_b/` (`p3m/mobility.py`, `p3m/migration.py` incl. `edgewarp_calibration`, `p3m/coupling.py`, `runs/r2a.py`, `tests/`).

## Problems of the old pipeline that this job must not repeat
1. `runs/r2a.py` lines 134–139 ranked baseline configurations "natural first", which removed the extended-TTT baseline whenever it hit the 320 ms cap while method arms at the same cap stayed eligible. Here every arm is tuned with **one shared rule** and there is no cross-family "incumbent".
2. The main results of the last study came from cells outside the model's own sourced region (24/25). Here the main tables use **sourced cells only**. Extended cells are a labelled sensitivity.
3. The model was deterministic per cell, so a per-cell tuned static configuration knew every decision quantity. Here per-episode variability comes from sourced quantities (radio trajectory and handover time per seed, hint correctness, hint lead). Any assumed distribution is a labelled sensitivity.
4. A codec baseline was once given a free resource (always-on intra refresh without its bitrate cost). Here every arm pays every cost the model has (wrong-target copy bytes, extra inter-edge bytes, held radio, rival airtime).

## Tasks
1. **Copy** `code_b` to `ladder/code` and its tests to `ladder/tests`. All changes are made in the copy.
2. **Migration profiles from EdgeWarp** (main, sourced): CarMap 2.3 MB with 4.1% dynamic state, 4.3 MB with 47.1%, 5.4 MB with 57.3% (Table 4); EMP 0.46 MB with 100% (Table 5); the simulated 3 MB app with 20%, 60% and 100% dynamic state at 50 updates/s per dynamic object (§6.5.2, Fig. 13). Inter-edge link 1 Gb/s as the model setting; look up a published source for MEC inter-site bandwidth and add 10 Gb/s as a sensitivity only if a source supports it.
3. **Calibration first (known case).** Calibrate the copy rate and fixed overhead so that the model's reactive and EdgeWarp blocking state-migration times reproduce Table 4 (82.4 → 6.8, 134.2 → 45.5, 158.9 → 62.8 ms) within ±10% per row, using the definition of blocking time in §6.4.1 (start of the 5G handover to completion of state migration). Report each row. If a row fails, find why before any ladder run and report it.
4. **Arms, from simplest to newest.** For each arm write one paragraph in the report: what it does, its knobs, the run-time information it uses, file:line, its source and a later paper that used it as a baseline (location in that paper), or "not confirmed in the sources checked".
   - L0 no migration: the service stays on the source edge after the handover and every frame pays the old-path penalty. Find a paper that uses "no migration" or "never migrate" as a baseline.
   - L1 reactive stop-and-copy at the handover (3GPP A3/TTT handover, cold migration; EdgeWarp §6.2 "coordinated reactive", MOSE cold).
   - L2 reactive iterative pre-copy started at the handover (Clark; MOSE; ReSync compares with pre-copy).
   - L3 MOSE: per profile, choose cold or pre-copy by MOSE's rule (implement the rule as MOSE states it, with location).
   - L4 EdgeWarp: on the mobility hint, sync the static part to the predicted target, then sync the dynamic part at the handover (two-step); fall back to reactive on a wrong hint. Use EdgeWarp's hint accuracy per trace class at 100 ms lead (Fig. 9) and its lead grid.
   - L5 ReSync (TMC 2026, DOI 10.1109/TMC.2026.3716750): paywalled, the author will download it. Add the arm as NOT_RUN with an interface ready, and list what must be read.
   - REF static: one per-cell configuration tuned on train over hold time and commit rule (the old "S_WAIT_P" family). It is a reference and an ablation, not a published baseline. Label it so.
   - Radio side for every arm: the same A3/TTT grid (3GPP TS 38.331 values already in `coupling.py`), tuned per arm with the shared rule.
5. **Shared tuning rule.** For every arm and every cell, choose the knob values on the train seeds that maximise mean met frames in the fixed cohort; break ties by fewer rival frames lost, then by the simpler knob. Use grids of comparable size across arms and report the grid sizes. No special eligibility rule for any arm.
6. **Oracle.** Per test episode, the best plan over the union of every arm's plans plus a hold-the-handover and commit-time menu (state the grid). Assert per episode that the oracle is at least every arm; if not, it is a bug, stop and report. List what the oracle knows in advance.
7. **Grid.** UMa and UMi, the speeds, XR frame rates, budgets and old-path penalties already in the old model, with the sourced region recomputed for the new profiles. Write the grid with the source of each value. Keep the cell count modest for the pilot.
8. **Metrics per cell and arm:** met frames per handover in the fixed cohort (W200 main, W100 secondary), miss share of all cohort frames, blocking time in ms, inter-edge MB, rival frames lost in points against L1, RLF count. Per cell, a "best baseline on test" row and the gap of each arm to the oracle. A headroom ladder per cell: best published arm, REF static, best static in hindsight, best per seed in hindsight, oracle.
9. **Tests:** calibration rows; oracle ≥ every arm; common random numbers (same seed gives the same radio trajectory for every arm); the no-cutover control against itself gives 0 loss; one reduction to a known case (zero dynamic state makes pre-copy converge in one round).
10. **Pilot** locally on 2 pilot seeds and a handful of cells including the heaviest one; time it; project CPU-s for the full grid on train plus test seeds; write `RUN_PLAN.md` and `gcp/pipeline_ladder.sh` (set -euo pipefail, start/exit lines in a log, poweroff at the end). Do not run the full grid if the projection exceeds 20 minutes.

## Outputs in `ladder/`
`code/`, `tests/`, `pilot/` (raw and summary), `CALIBRATION.md`, `ARMS.md`, `GRID.md`, `RUN_PLAN.md`, `gcp/pipeline_ladder.sh`, `PAYWALLED.md`, `SEARCH_LOG.md`, and `REPORT_PILOT.md` in Vietnamese with first line exactly `**Người thực hiện** Codex (job L_LADDER, theo brief do Claude soạn). Tác giả chưa đọc.`

## Final message
In Vietnamese: calibration rows, arms implemented with their sources and used-by status, pilot numbers with denominators, oracle sanity, projected compute, what is pending (ReSync), and anything you changed from this brief and why.
