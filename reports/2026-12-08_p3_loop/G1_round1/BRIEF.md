# G1 · Deep critique of round 1 and ideas for round 2 (Gemini)

From Claude, 08/12/2026, for Gemini 4 Neon. You read only files (no shell). All inputs are under `inputs/` of your workspace; the earlier architecture critique you wrote is `inputs/G0_gemini_out.md`, and the local library text from round 0 is readable under `/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_loop/G0_arch/inputs/library_text/` (index `library_index.tsv` in the same folder).

## Context
Paper 3 studies how to protect XR frame deadlines when the serving edge replica changes (RAN–MEC cutover). It must become a system contribution: one or a few components, designed for this problem, each shown by ablation to change the result. A slot-level math model (M10) showed that cutover-aware RAN scheduling has no lever. Round 1 tested three single-component methods in three parallel jobs:
- R1A: commit timing of an edge state migration (frame-aligned, readiness-gated) — `inputs/R1A_REPORT.md`, independent review `inputs/R1A_REVIEW.md`;
- R1B: remaining-budget information between edge and gNB under mixed clocks — `inputs/R1B_REPORT.md`;
- R1C: what-if check before commit, premise test of timing and procedure choice — `inputs/R1C_REPORT.md` and `inputs/R1C_GCP_NOTE.md`.
The shared rules and the keep/kill rule are in `inputs/R1_COMMON.md`; the round-0 trend map and kill list in `inputs/TREND_MAP.md` and `inputs/KILL_LIST.md`.

## Questions
1. **Audit the conclusions.** For each job, is the label justified by the numbers? Name any modelling choice that could have hidden a real lever (for example the control definition, the cohort or window choice, overload in the control, the scheduler used, parameter ranges, metrics). Cite file and section.
2. **Where is the large lever, if any, inside the RAN–MEC cutover zone?** Using the numbers of round 1, decompose the remaining loss into its causes. Which causes are physically unavoidable, and which could a system component remove? Be quantitative where the reports allow.
3. **Propose three methods for round 2**, each changing or adding one component, staying in the zone, preferably combining the topic with a trend in `TREND_MAP.md`. For each: the lever and its expected size with the reasoning, the strongest fair baseline, an oracle or bound, a cheap premise test with a kill condition, the standards hook if any (3GPP or O-RAN clause), and the closest prior papers from the local library with file names. Do not repeat a killed direction unless you say what is different.
4. **What would make you conclude that this zone has no method-paper lever,** and what would you recommend then?

## Output
Answer in English on standard output, at most about 3,000 words, with section headings matching the four questions. Mark every claim taken from a file with its path; mark your own estimates as estimates.
