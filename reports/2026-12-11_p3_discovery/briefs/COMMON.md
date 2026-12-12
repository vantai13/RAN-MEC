# Common brief for discovery lanes D1–D3 (Paper 3, RAN–MEC), 11/12/2026

From Claude (orchestrator) for the author Doan Van Tai. Read this file, then your lane brief.

## Purpose
Discovery, not method development. We study how the **existing** system behaves. Working question (draft): where, when and through which component (radio, network, GPU, endpoint) do interactive edge applications over cellular networks lose QoS (deadline misses, FPS or bitrate drops), and do the latency models commonly used for RAN–MEC decisions predict and decide those cases correctly?

## Hard rules
1. **Do not propose, design, tune or evaluate any new method, controller, scheduler or system.** Existing defaults and textbook models are objects of study, not baselines to beat.
2. Keep every regime and every null result. Exclusions only by validity rules you write in `CHOICES.md` **before** computing outcomes (parse errors, missing clocks, caps). Never exclude by outcome.
3. Do not commit. Do not call the `claude` CLI. No pirate libraries, no e-mails to anyone. Network use: public datasets and paper pages only.
4. Data folders under `~/papers/r2/rediscovery/datasets/`, `~/papers/r2/sys5/smec/` and all earlier report folders are **read-only**. Write only under your lane folders: code and raw outputs in `~/papers/r2/p3disc/<LANE>/`, the report in `~/brainstorm_idea/r2/reports/2026-12-11_p3_discovery/<LANE>/`. Other lanes own the other folders.
5. GCP (only if a step is projected above 20 minutes): `ssh dt4n-gcp`, work only in `~/p3disc/<LANE>/` on the VM, use at most the worker count in your lane brief, run long steps detached with checkpoints and logs, `rsync` results back and compare checksums. **Never resize, stop or power off the VM**; Claude controls it. Use `python3 -m venv ~/p3disc/<LANE>/.venv` on the VM.
6. Use `python3`, run Python on downloaded data with `-I`, record CPU-s and wall time of every heavy step.
7. If Codex hits a usage limit, write what you have (report marked PARTIAL) and stop.

## Required outputs
- `CHOICES.md` (written before outcomes): data used, validity rules, metrics and thresholds, covariates, budgets.
- `REPORT.md` (Vietnamese), sections:
  1. Inventory and coverage: per source, fields, units, clocks, counts (sessions, UEs, cells, frames, seconds), what is missing.
  2. What the source paper already reports (with § or page) and what we add.
  3. Regime maps: outcome against every available covariate, effect sizes in physical units with denominators and session-level uncertainty (bootstrap by session).
  4. **Odd patterns**: sign flips, non-monotonic trends, similar conditions with different outcomes, tails heavier than the sum of components, a strong default that fails in a sub-region, outcomes that collapse onto a dimensionless ratio, two "equivalent" settings that differ. For each: numbers, conditions, how many sessions or regimes, which artifacts were checked (clock, parsing, metric definition, selection, simulator default), and whether the source paper already reports it.
  5. Regions with no effect and what could not be measured.
  6. The single next measurement or comparison that would most reduce uncertainty.
- `PHENOMENA.csv`: id, lane, observation, metric, value, unit, denominator, conditions, n_units, artifact_checks, known_in_source (yes/no/unclear + locator), confidence (low/med/high).
- Code with a few tests, raw outputs with `SHA256SUMS`.

## Final message (Vietnamese)
Top odd patterns with numbers, the main null regions, CPU-s, anything ambiguous or skipped.
