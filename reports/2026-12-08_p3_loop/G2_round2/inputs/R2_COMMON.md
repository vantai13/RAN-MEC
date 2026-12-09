# Round 2 · Common rules for the three method jobs (R2A, R2B, R2C)

From Claude (orchestrator), 08/12/2026 23:15, for Codex. Read this file fully, then your own brief (`R2A.md`, `R2B.md` or `R2C.md`). Three jobs run at the same time on one laptop (10 cores, 13 GB RAM). This file replaces `R1_COMMON.md` for round 2; the changes from round 1 are marked **[new]**.

## 1. Where we are
Paper 3 (RAN–MEC, v07 "Deadline protection during RAN–MEC cutovers") needs a **method**: one component of a cutover system that measurably reduces XR frame loss when the serving edge replica changes. What is already known (do not redo it):
- M10 (slot model, `2026-12-08_p3_math/M10_v23`): a tuned deadline-aware RAN scheduler (I1 `EDF-drop`) is within 0.67 frame per cutover of the RAN oracle. The RAN scheduler is not the lever.
- Round 1 (`ROUND_1.md` when written, reports in `R1A_commit/`, `R1B_bridge/`, `R1C_verifier/`, critique in `G1_round1/gemini_out.md`): commit timing of a stop-and-copy migration, a remaining-budget tag between edge and gNB, and a what-if check before commit all moved less than about 0.5 frame per cutover beyond tuned baselines. Two narrow positives: a short keep-source fallback (R1A M4, 0.5–0.9 frame with 8 ms overlap) and early release of a long End Marker hold (R1B S4, 1.10 → 0.50/0.60 frame on two designs with an assumed 20 ms hold).
- The remaining loss is structural: frames that cannot leave any edge while state is copied (stop-and-copy break, 5–10 frames per cutover at 2.3–10 MB), frames sent over the old path after the radio handover (extra delay `X`), and holds.
Each round-2 job **explores and fine-tunes** its method. A single run is not enough. A weak result means trying the next variant or regime. Stop only at your budget or when the kill rule of your brief fires after the exploration it lists.

## 2. Hard rules
- **Do not modify anything outside your job folder.** M10 (`/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_math/`) and the round-1 folders are read-only. You may copy code from them.
- First step: copy the M10 code (not data) into `<job>/code/`: `cp -r M10_v23/{p3m,tests,runs,requirements.txt} <job>/code/` and `mkdir <job>/code/screen && cp M10_v23/screen/*.py <job>/code/screen/`. Do **not** copy `screen/production_m10`, `screen/pilot_m10` or `.venv`. Your brief says which round-1 modules to copy on top (for example `R1A_commit/code/p3m/migration.py`). Run the copied tests once before changing anything and keep the log.
- Python: `P=/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_math/M10_v23/.venv/bin/python3`, run from `<job>/code`. Always set `PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1`.
- At most **3 worker processes** for your job at any time. Use `timeout` on every run.
- **20-minute rule:** time a small pilot first (include the heaviest cell). Any single step projected above 20 minutes of wall time is not run locally: write it into `<job>/RUNPLAN.md` (exact commands from `<job>/code`, inputs with SHA-256, expected CPU-s, output folders, how to score) for Claude to run on GCP, and continue with a reduced local subset that you label as such.
- No git commits, no ssh, no edits to other jobs' folders. Network is allowed for literature and parameter lookups. Open-access PDFs go to `/home/vantai/papers/r2/p3loop/<job>/` (outside Git). Never use Sci-Hub, LibGen, Anna's Archive or similar. Never email authors. Paywalled papers you need go to `<job>/PAYWALLED.md` (title, DOI, why).
- Never invent numbers or sources. Every parameter value has a source (paper + table/section/page, standard clause, or file:line) in `<job>/PARAMS.md`, or is marked "assumption" with the reason and a sensitivity sweep.
- If you stop early (usage limit, crash), leave partial files consistent and list what is missing in `REPORT.md`; a later run will continue from them.

## 3. Closest prior first **[new]**
Before writing simulation code, spend at most about 30 minutes on the closest prior work for your method (start with the papers named in your brief, then search). Write `<job>/PRIOR.md`: for each paper, what it does, what it does not do, read level (abstract / targeted § / full) and the § or page you rely on. If a paper already does your method in the same setting (same decision, same information, same objective), stop, label the job **KILL by prior** and say what a different method would need. Write "not confirmed in the sources checked", never "novel" or "first".

## 4. Shared definitions (use exactly these)
- **Clock.** Release clock is primary: a protected XR frame is *met* when all its PDUs are delivered by `release + B_app − 1` (slot convention of M10 `p3m/traffic.py` `generate`). Arrival-clock numbers only as a secondary view.
- **Fixed cohort [new].** Every arm of a cell is scored on the **same set of frames**: protected frames released in `[t_anchor − 50 ms, t_anchor + T_obs]`, where `t_anchor` is an instant that no arm can move (your brief defines it: the trigger of a maintenance change, or the entry into the handover zone for mobility) and `T_obs` is fixed per cell and long enough to contain the whole change for every arm plus `W ∈ {100, 200}` ms. The 50 ms lookback catches frames held from before the anchor. Commit-anchored windows may be reported as a secondary view only. Round 1 showed that commit-anchored windows create gains that disappear on a fixed cohort.
- **Shared control [new].** One matched no-cutover run per cell and seed, using the incumbent configuration (the strongest tuned baseline), same seed, channel and competitors. Every arm's loss is `L_arm = met(shared control) − met(arm)` on the fixed cohort. Never give an arm its own control. Gains `G = L_base − L_method = met(method) − met(base)` therefore do not depend on the control.
- **Attainable load [new].** A cell × seed pair whose shared control cannot reach the target load (M10 flag) or has zero solo capacity before the anchor is excluded from the realistic region and reported separately with its count.
- **Gain statistics.** `G` in frames per cutover, `r = G / L_base`. Paired over seeds: mean, median and a paired bootstrap 95% CI (2,000 resamples, seed-level).
- **Competitors.** Report competitor met frames (XR rivals) or delivered bytes (best effort) for every comparison, on a cohort fixed the same way. A method that takes competitor service must be shown on a frontier (protected loss vs competitor loss, plus any cost axis of your brief) against baselines tuned the same way.
- **Seeds.** Tune every knob (ours and the baselines') on train seeds `18000–18009`. Explore and report on `28000–28009` (more if cheap; new exploration seeds may use `38000–38999`). Seeds `68000–68999` are reserved for a later confirmation: **never use them**.
- **Baselines** get the same tuning effort and the same kind of knobs as the method. Audit each baseline implementation (one paragraph in REPORT: what it does, which knobs, file:line) before comparing.
- **Sanity first:** no method beats the hindsight oracle of its job; units right; a known case reproduces; the shared control run against itself gives `L = 0`. A physically impossible result is a bug.

## 5. Keep / reform / kill (fixed before launch, same for all three jobs)
- **Realistic region:** the cells of your job's realistic grid where all parameters are sourced or within the sensitivity range of a sourced value, minus unattainable-load pairs.
- **Loss cells:** realistic cells where the strongest tuned baseline loses at least 0.5 frame per cutover on the fixed cohort. Report how many realistic cells are loss cells (a method that only matters in a rare corner is at most REFORM).
- **KEEP (candidate for TỐT):** on at least one third of the loss cells, the best variant of the method has `r ≥ 0.20` **and** `G ≥ 0.5` frame per cutover against the **strongest tuned baseline**, with the paired CI lower bound above 0, competitor outcome not worse by more than 1 pp (or a better frontier), cost axis of your brief not worse (or a better frontier), no oracle violation, and the mechanism's secondary prediction in your brief holds.
- **REFORM:** the effect is real (CI above 0) but smaller or confined to a narrow region; name the variant or component change you would try next and why.
- **KILL:** the kill test in your brief fires after the exploration steps listed there, or KILL by prior (§3). Give the number and the reason.
Never relax realism, weaken a baseline or move the thresholds to rescue the method. Report all regions, including those where the method loses.

## 6. Outputs in `<job>/`
- `code/` (copy + your changes, with tests for every new mechanism: a known-answer case, a reduction to M10 or round-1 behaviour when the new feature is off, and a check that the shared control gives `L = 0`).
- `PRIOR.md`, `PARAMS.md` (value, source, range).
- `TRIALS.md`: one line per trial, `time | what was tried | result (numbers) | next step`. Required: the story must be reconstructible from it.
- `results/` (CSV per experiment with all seeds, plus summary CSVs), `RUNPLAN.md` if needed.
- `REPORT.md` in Vietnamese. First line exactly: `**Người thực hiện** Codex (job <ID>, theo brief do Claude soạn). Tác giả chưa đọc.` Sections: mục tiêu; công trình gần nhất; mô hình và thay đổi code; baseline và cách tune; kết quả theo vùng (bảng có mẫu số); cơ chế và dự đoán phụ; nhãn KEEP / REFORM / KILL theo mục 5 kèm số; những gì chưa làm; bước tiếp theo đề xuất. Vietnamese style: no dash used as punctuation, no ";", no ":" in the middle of a sentence, no "chứ không phải". Numbers with their denominators.
- Final message in Vietnamese: label, the three most important numbers with denominators, paths.
