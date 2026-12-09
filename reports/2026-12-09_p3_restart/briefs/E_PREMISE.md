# Brief E_PREMISE · Cheap premise test for multi-UE KV-cache migration at handover (direction E)

From Claude to Codex, 09/12/2026. Working directory: `/home/vantai/brainstorm_idea/r2/reports/2026-12-09_p3_restart/E_premise/`. Shell: `python3`, `grep`, `pdftotext -layout`. Local venv with numpy/scipy: `/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_math/M10_v23/.venv/bin/python3`. Network on for lookups and for ssh to GCP.

**Compute goes to GCP (author's request 09/12: the laptop is in use and lags).** Locally run only unit tests and checks that take under about 30 seconds of CPU. Run the grid, the oracle search and anything heavier on the VM:
- `ssh dt4n-gcp` (already running, now 32 vCPU, 32 GB; Claude controls start and stop). Your folder on the VM is `~/p3restart/E_premise/` only; create it, do not touch other VM folders, do not power off or resize the VM, no sudo.
- Python on the VM: `~/p3math/M10_v23/.venv/bin/python3` (numpy 2.5.3, scipy 1.18.1, Python 3.10, so avoid 3.12-only syntax).
- Sync code with `rsync -a code/ dt4n-gcp:~/p3restart/E_premise/code/`, run detached with `ssh -n -f dt4n-gcp 'cd ~/p3restart/E_premise && setsid nohup bash run.sh > run.log 2>&1 < /dev/null &'` or in the foreground for short runs, use at most 10 worker processes (another job may share the VM), then rsync `results/` back and compare checksums on both sides.
- The 20-minute cap now applies to VM wall time. Shrink the grid if the projection is larger and say so.

## Context
Three agents scored candidate directions for Paper 3 in the RAN–MEC zone. Two chose single-UE handover-coupled migration (B, being tested in `../ladder/`). One chose E: scheduling of concurrent migrations of many UEs over a shared inter-edge link and a shared target GPU, with edge-LLM KV-cache handover as the main case. Its evidence: Pallas (arXiv 2608.16477, Aug 2026, preprint) leaves joint multi-user resource allocation open (PDF lines near "Joint multi-user resource allocation remains outside" and "Future work will explore joint resource allocation"), and its multi-UE run with FCFS GPU and equal-share backhaul degrades. Its own strongest objection: production inter-site links may be 10–25 Gb/s, which would remove link contention, and a detour through the old edge may cost little against LLM inter-token budgets. This job decides cheaply whether E's premise stands, before anyone designs a method.

Claude's own reading before launch (09/12, 10:45, to be re-checked by you independently): ctHO already jointly selects the prefill length and schedules backhaul KV delivery to minimize the worst-user handover delay for multiple UEs, with a step-wise globally optimal solution given the handover times τ_i (arXiv 2603.28018v1, abstract and §III). ImpactHO allocates backhaul across simultaneous handovers by weighted water-filling, reports 98.2–99.5% of a clairvoyant upper bound, uses 20 Gb/s as its default and states that ≥50 Gb/s makes allocation trivial (arXiv 2608.10545v1, abstract and §V). Pallas reports multi-user ctHO worst-user SIT 442–507 ms vs Pallas 237–359 ms for K = 1–4 at 1 Gb/s aggregate, Qwen3-14B, 2,000 tokens (§6.4). So the slice that may still be open is proactive preparation combined with multi-user allocation when handover times and targets are uncertain. The test must target that slice.

## Hard rules
- Do not commit. ssh only to `dt4n-gcp` as described above. Write only inside `E_premise/` (locally) and `~/p3restart/E_premise/` (VM). Do not edit other jobs' folders. Do not open `../CLAUDE_VIEW.md`.
- PDFs (outside Git, read-only): `/home/vantai/papers/r2/p3restart/E/2608.16477.pdf` (Pallas), `2603.28018.pdf` (ctHO), `2608.10545.pdf` (ImpactHO); He et al. TMC 2024 at `/home/vantai/papers/r2/final_check/A/he-tmc24.pdf`. No pirate libraries.
- Every claim about a paper has a location. Separate what papers report from your own computation. Never write "novel" or "first".
- Report in Vietnamese: no dash used as punctuation, no ";", no ":" in the middle of a sentence, no "chứ không phải". Numbers with denominators.
- The decision rule in Task 4 is fixed now, before you compute. Do not change it after seeing numbers.

## Tasks
1. **Verify the sources.** For Pallas, ctHO (arXiv 2603.28018, check whether IEEE TVT 2026 has published it and under which DOI), ImpactHO (arXiv 2608.10545) and He et al. (TMC 2024): status, setting, the multi-UE results, the baselines each compares against (location), and the exact numbers the scoring agent quoted (Pallas multi-UE SIT 237 → 359 ms at K = 4, resident P99 ITL 104.15 ms; ImpactHO 98.2–99.5% of a MILP bound; He 1.9 s to 299.89 s). Mark each CONFIRMED, DIFFERENT (give the right number) or NOT_FOUND.
2. **Realism inputs with sources.** Inter-site or inter-gNB link capacity available to MEC migration in 5G deployments (operator, O-RAN, 3GPP or measurement papers; give ranges and what share is usable for migration), KV-cache sizes for edge LLM sessions (model, context length, bytes per token), decode and prefill rates on edge GPUs, LLM inter-token latency budgets, detour (Xn or UPF) added latency, and how often several UEs with live LLM sessions hand over to the same target within a few seconds. Say what is sourced and what is assumed.
3. **Analytic premise model** using Pallas's own preparation model (§4.1, its equations, with location) for K UEs that hand over to one target within a window, sharing one link of capacity B and one target GPU. Compare on the same sampled inputs (handover times, context lengths, prediction errors from Pallas Table 3 or the source you found):
   - P0 detour (stay at the source and forward tokens),
   - P1 reactive recovery after handover,
   - P2 Pallas per UE with FCFS GPU and equal-share link (its own multi-UE setting),
   - P3 a strong simple multi-UE policy: Pallas with earliest-predicted-handover-first link and prefill ordering,
   - P3b the strongest combination of published parts: Pallas proactive start times plus ctHO's optimal worst-user backhaul schedule and prefill split computed on the predicted handover times, re-planned when a prediction changes,
   - P4 ImpactHO's allocation rule if its paper gives enough detail (else skip and say why),
   - ctHO itself (reactive, its own optimal schedule on the true handover times) as the published multi-UE reference,
   - OR a clairvoyant schedule that knows true handover times, targets and link capacity (exact search or MILP on small K; state its decision space and assumptions).
   Metrics: share of UEs whose SIT ≤ 200 ms and whose ITL stays within budget, worst-user SIT, mean ITL penalty, wasted bytes. Grid: K ∈ {1, 2, 4, 8}, B over the sourced range, plus 10 Gb/s and 25 Gb/s as the objection's setting, two LLM sizes, prediction error over Pallas's range, 30 seeds per cell. Keep the total under 20 minutes locally; otherwise shrink the grid and say so.
4. **Decision rule (fixed now).**
   Let BEST be the better of P3 and P3b in each cell (per-cell best, which favours the baselines).
   - PREMISE STANDS if OR beats BEST by at least 10 points of SLO-met share, or by at least 100 ms worst-user SIT, in at least 25% of the sourced grid cells, and this still holds in at least some cells at the largest sourced link capacity.
   - PREMISE NARROW if it holds only below the sourced capacity range or only at K ≥ 8.
   - PREMISE FAILS if BEST is within 5 points of OR in at least 75% of sourced cells, or if detour P0 already meets the SLO in most sourced cells.
   - Also run BEST with the true handover times and targets, and split the OR − BEST gap into a timing-uncertainty part (BEST with true times − BEST) and an allocation part (OR − BEST with true times). The allocation part is mostly covered by ctHO and ImpactHO, so the timing part is what a new method could claim.
5. **Literature count:** 2025–2026 papers on multi-UE or multi-user KV-cache or stateful migration at handover; list them with status.

## Outputs in `E_premise/`
`SOURCES.md` (task 1 and 2 with locations), `code/` (premise model, with a test that reproduces one Pallas single-UE number within 10%), `results/` (raw per seed and summary), `SEARCH_LOG.md`, and `REPORT.md` in Vietnamese whose first line is exactly `**Người thực hiện** Codex (job E_PREMISE, theo brief do Claude soạn). Tác giả chưa đọc.`

## Final message
In Vietnamese: verdict per the fixed rule with the counts, the verified and corrected numbers, the realism ranges with sources, and the main limits.
