# Brief G0 · Deep architecture analysis of a RAN–MEC cutover system (Gemini Neon xhigh)

From Claude (orchestrator), 08/12/2026. Your workspace is the current folder. Everything you need is in `inputs/`. You may read the paper libraries `/mnt/c/Papers` (index `00_DANH_MUC.csv`), `/home/vantai/papers/r2` and `/home/vantai/papers/safe_te/AIRAN` for ideas, and the web. Do not edit any file. Write your whole answer to standard output.

## Material
- `inputs/v07_sections/*.tex` and `inputs/RAN_MEC_Long_Paper_System_v07.pdf`: a draft system paper, "Deadline protection during RAN–MEC cutovers". Start with `abstract.tex`, `introduction.tex`, `system.tex`, `method.tex`.
- `inputs/p3math/`: a later slot-level model of the same problem. `PROBLEM_v2.md` defines it. `REPORT_part1.md` and `REPORT_part2.md` summarize the results. `M10_REPORT.md`, `RS_M10_REPORT.md` and `distribution.csv` hold the final numbers (592 configurations, six cutover mechanisms G1–G6, five information levels).
- `inputs/TNSM_example_paper_type.pdf`: an example of system-design thinking. The goal is a system contribution designed for this problem. It is not a problem or a structure to copy, and no component is required just because that paper has it.

## Tasks
1. **Architecture as built.** List the components of the v07 system (controller, receiver notification, lending, certificate, and any other) and what each is meant to achieve. Cite the file and section.
2. **Evidence per component.** Using the slot-level results, say for each component whether it moves deadlines measurably, with the numbers and their files. Separate what the data show from what you infer.
3. **Where the losses are.** For each cutover mechanism G1–G6, where do frames miss deadlines (source, edge, transport, RAN queue, channel), and which part of a system could act there?
4. **Three to five proposals, each changing or adding one component only.** Keep the system recognizable; do not redesign it. For each give:
   - the component changed or added and how it works;
   - the lever (which resource, time or information it changes) and a mechanism that predicts something else that can be checked;
   - why its effect could be large, with numbers from the inputs or from cited papers;
   - the strongest fair baseline and a simple rule it must beat;
   - a cheap test on the slot-level model and what result would kill it;
   - supporting papers: local ones with path and page; external ones with DOI or arXiv ID, marked "to verify".
5. **System design fit.** Which proposals would make a strong system contribution for this problem. Add a component only when the problem needs it and it changes the result. Say how an ablation would show that, and what evaluation (simulation, emulation, testbed or real traces) the claim would need.
6. **Risks.** What could make each proposal give no gain, based on the results already measured.

## Rules
- Do not invent numbers, papers, DOIs or quotes. If you are not sure a paper exists, leave it out.
- Do not write that anything is novel. Write "not confirmed in the sources checked".
- English, at most about 3000 words, with headings for tasks 1–6.

## Practical notes (added 20:57)
- Text versions of the PDFs are in `inputs/*.txt`; use them instead of the PDFs.
- Do not run shell commands; they are refused in this mode and stop the job. Use only your file-reading tool.
- `inputs/library_index.tsv` maps IDs L001–L575 to 575 PDFs already on this machine. `inputs/library_text/Lnnn.txt` holds the first two pages of each (title, abstract, introduction). Use these to find related papers; cite them by ID and path, and say "first two pages read".
