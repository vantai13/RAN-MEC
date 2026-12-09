# Round 1 · Common rules for the three method jobs (R1A, R1B, R1C)

From Claude (orchestrator), 08/12/2026 21:20, for Codex. Read this file fully, then your own brief (`R1A.md`, `R1B.md` or `R1C.md`). Three jobs run at the same time on one laptop (10 cores, 13 GB RAM).

## 1. What the loop is for
Paper 3 (RAN–MEC, v07 "Deadline protection during RAN–MEC cutovers") needs a **method** (one component of a cutover system) that measurably reduces XR frame loss during an edge replica change. A slot-level model (P3-math, M10) showed that the RAN scheduler is not the lever: tuned deadline-aware scheduling is within 0.67 frame per cutover of the oracle. The losses sit upstream of the gNB (migration break G3, holds G4/G6, path step G1). Round 0 (`TREND_MAP.md`) picked three single-component methods. Each job **explores and fine-tunes** its method; a single run is not enough. A weak result means trying the next variant or regime. Stop only at your budget or when the kill rule in your brief fires after reasonable exploration.

## 2. Hard rules
- **Do not modify anything under** `/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_math/` (M10 is read-only). Work only inside your job folder.
- First step: copy the M10 code (not data) into `<job>/code/`:
  `cp -r M10_v23/{p3m,tests,runs,requirements.txt} <job>/code/` and `mkdir <job>/code/screen && cp M10_v23/screen/*.py <job>/code/screen/`. Do **not** copy `screen/production_m10`, `screen/pilot_m10` or `.venv`. Run the copied tests once before changing anything and keep the log.
- Python: `P=/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_math/M10_v23/.venv/bin/python3`; run from `<job>/code` so the copied `p3m` is imported. Always set `PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1`.
- At most **3 worker processes** for your job at any time. Use `timeout` on every run.
- **20-minute rule:** time a small pilot first (include the heaviest cell). Any single step projected above 20 minutes of wall time is not run locally: write it into `<job>/RUNPLAN.md` (exact commands, inputs, expected CPU-s, outputs) for Claude to run on GCP, and continue with a reduced local subset that you label as such.
- No git commits, no ssh, no edits to other jobs' folders. Network is allowed for literature and parameter lookups. Open-access PDFs go to `/home/vantai/papers/r2/p3loop/<job>/` (outside Git). Never use Sci-Hub, LibGen, Anna's Archive or similar. Never email authors.
- Never invent numbers or sources. Every parameter value has a source (paper + table/section/page, standard clause, or M10 file:line) in `<job>/PARAMS.md`, or is marked "assumption" with the reason and a sensitivity sweep.
- If you stop early (usage limit, crash), leave partial files consistent and list what is missing in `REPORT.md`; a later run will continue from them.

## 3. Shared definitions (use exactly these)
- **Clock.** Release clock is primary: a protected XR frame is *met* when all its PDUs are delivered by `release + B_app − 1` (slot convention of M10 `p3m/traffic.py` `generate`). Report arrival-clock numbers only as a secondary view.
- **Cutover loss** for one cutover: `L = met(control) − met(cutover)`, counted over protected frames released in the window `W ∈ {100, 200}` ms after the cutover instant (M10 convention), where *control* is the matched no-cutover run with the same seed, channel and competitors. Report `L` in frames per cutover and in percentage points of offered frames.
- **Gain** of a method over a baseline: `G = L_base − L_method` (frames per cutover), **relative gain** `r = G / L_base`. Paired over seeds; report mean, median and a paired bootstrap 95% CI (2,000 resamples, seed-level).
- **Competitors.** Report competitor met frames (XR rivals) or delivered bytes (best effort) for every comparison. A method that improves protected frames by taking competitor service must be shown on a frontier (protected loss vs competitor loss) against baselines tuned the same way.
- **Old-path penalty while waiting** (used by R1A and R1C; R1B may ignore it). A cutover has a trigger instant `t_trig`. Two trigger types:
  - *maintenance*: the change must happen before `t_trig + T_max`, waiting has no other cost;
  - *mobility*: after `t_trig` the UE is served by a new cell, and frames still sent from the old edge take `X` ms extra one-way delay (forwarding over the inter-site path), so `path_a(t) = path_a + X` for `t ≥ t_trig` until the commit.
  Use `X ∈ {0, 2, 5, 10, 20}` ms and `T_max ∈ {50, 100, 200}` ms unless your sources give better-founded values (record them in PARAMS.md).
- **Seeds.** Tune every knob (ours and the baselines') on train seeds `18000–18009`. Explore and report on `28000–28009` (more if cheap). Seeds `68000–68999` are reserved for a later confirmation: **never use them**.
- **Baselines** get the same tuning effort and the same kind of knobs as the method (same grid size order). Audit each baseline implementation (one paragraph in REPORT: what it does, which knobs, which file:line) before comparing.
- **Sanity first:** no method beats the hindsight oracle of its job; units right; a known case reproduces; matched control has zero loss by construction. A physically impossible result is a bug.

## 4. Keep / reform / kill (fixed before launch, same for all three jobs)
- **Realistic region:** the cells of your job's realistic grid (defined in your brief) where the parameters are all sourced or within the sensitivity range of a sourced value.
- **Loss cells:** realistic cells where the strongest tuned baseline loses at least 0.5 frame per cutover. Cells with less loss cannot show the required gain; report how many realistic cells are loss cells (a method that only matters in a rare corner is at most REFORM).
- **KEEP (candidate for TỐT):** on at least one third of the loss cells, the best variant of the method has `r ≥ 0.20` **and** `G ≥ 0.5` frame per cutover against the **strongest tuned baseline**, with the paired CI lower bound above 0, competitor outcome not worse by more than 1 pp (or a better frontier), no oracle violation, and the mechanism's secondary prediction (in your brief) holds.
- **REFORM:** the effect is real (CI above 0) but smaller or confined to a narrow region; name the variant or component change you would try next and why.
- **KILL:** the kill test in your brief fires after the exploration steps listed there. Give the number and the reason.
Never relax realism, weaken a baseline or move the thresholds to rescue the method. Report all regions, including those where the method loses.

## 5. Outputs in `<job>/`
- `code/` (copy + your changes, with tests for every new mechanism: a known-answer case, a reduction to M10 behaviour when the new feature is off, and a check that matched controls give `L = 0`).
- `PARAMS.md` (value, source, range).
- `TRIALS.md`: one line per trial, `time | what was tried | result (numbers) | next step`. This log is required; the story must be reconstructible from it.
- `results/` (CSV per experiment with all seeds, plus summary CSVs), `RUNPLAN.md` if needed.
- `REPORT.md` in Vietnamese. First line exactly: `**Người thực hiện** Codex (job <ID>, theo brief do Claude soạn). Tác giả chưa đọc.` Sections: mục tiêu; mô hình và thay đổi code; baseline và cách tune; kết quả theo vùng (bảng có mẫu số); cơ chế và dự đoán phụ; nhãn KEEP / REFORM / KILL theo mục 4 kèm số; những gì chưa làm; bước tiếp theo đề xuất. Vietnamese style: no dash used as punctuation, no ";", no ":" in the middle of a sentence, no "chứ không phải". Numbers with their denominators.
- Final message in Vietnamese: label, the three most important numbers with denominators, paths.
