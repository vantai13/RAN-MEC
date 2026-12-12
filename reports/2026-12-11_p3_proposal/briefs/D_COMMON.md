# Brief D (common part): evidence dossier for one research question (11/12/2026)

You build the evidence dossier that a full research proposal (Vietnamese "thuyết minh", one long systems paper) will be written from. The RQ-specific part is in your lane brief `D_<RQ>.md`. Work in your lane folder; put PDFs in `pdfs/` (outside Git). Write in English, plain Markdown. Final message in Vietnamese, 10 lines at most.

## Deliverables in `out/`
1. `DOSSIER.md`, with these sections:
   1. **Requirement anchors.** Deadlines, quality targets, user counts and rates for the application class, each with a source (standard clause or paper section/page) you opened.
   2. **Closest prior, read in full.** For each of the 6–10 closest works: identity (title, venue, year, DOI/arXiv/URL, version read), setting (users, radio, GPU, workload), what it decides and at which timescale, what it assumes fixed, its baselines and metrics, its testbed or simulator, its headline numbers with locators, and its out-of-scope or future-work sentences quoted with locators. End with one table: work × (decides UL? decides GPU? quality metric? shared GPU contention? VLM? real RAN? code available?).
   3. **Recent-work check (2025–2026).** At least 8 logged queries (Semantic Scholar, arXiv, dblp, Google Scholar via paper tools), each with the query, tool, date, hits screened, and works kept. Report the works closest to the RQ and whether any already answers it; write "not found in the sources checked" when none does. Never write "novel" or "first".
   4. **Parameter anchors for the paper calculation.** The 4–6 parameters that most likely decide whether the problem exists (listed in the lane brief), each with a sourced value or range and the locator. Mark a value as ASSUMED when no source was found.
   5. **Paper calculation of the escape options.** With the anchored values, compute where each simple rule and escape option (listed in the lane brief) meets or misses the requirement: slack, capacity ratio, service-time spread, expected quality loss. Show the arithmetic. State the regime where the problem exists and the regime where it does not.
   6. **Experimental system feasibility.** Software and hardware the study would use (model versions, serving stacks, RAN stacks, simulators, traces, datasets), each with an identifier, license and whether it runs on one NVIDIA L4 (24 GB, GCP), a T4 (16 GB, Kaggle) or CPU. Verify hardware requirements on official documentation (quote the line). Flag anything that needs hardware we do not have.
   7. **Baselines.** For each candidate baseline: what it is, venue, whether code is public (URL opened), how it would be adapted, and what a faithful adaptation must keep.
   8. **Premise test design.** The cheapest experiment (≤ 1 day on one GPU) that could kill the RQ: setup, inputs, arms, metric, numeric threshold written in advance, expected cost in GPU-hours and USD on GCP L4 (look up the current on-demand price and cite the page).
   9. **Risks** with mitigation, and **open questions** for the author.
2. `refs.csv`: one row per cited work (key, title, authors (first author et al.), venue, year, DOI, arXiv, URL, version read, reading level: abstract / targeted sections / full, pdf path, what it supports).
3. `SEARCH_LOG.md`: every query with tool, filters, date, number screened, number kept, failures (403, timeouts) and the reason to stop.

## Rules
- Open every identifier you cite. Mark what you could not open as UNVERIFIED. Paywalled papers go to `out/PAYWALLED.md` for the author to download; do not use pirate libraries; do not e-mail authors.
- Quote numbers exactly with their conditions (load, hardware, dataset, baseline). Do not invent numbers or quotes.
- Prefer 2021–2026 sources; older ones only if used directly (standards, a classic baseline).
- Do not run downloaded code. Small calculation scripts of your own are fine; save them in `out/calc/`.
- Do not call the claude CLI. Stay inside your lane folder and the read-only inputs given.
