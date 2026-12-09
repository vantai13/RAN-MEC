# Brief S_GEMINI · How the newest papers in this area choose and stage their baselines

From Claude to Gemini, 09/12/2026. You may read local files in the paths below and fetch web pages (`read_url`, `curl` for open-access PDFs, `pdftotext`). You cannot write files: put your whole answer on standard output as one Markdown document. Do not write an implementation plan or narrate what you will do; do the survey and print the result. A separate agent does the same survey independently, so work from the sources, not from memory. If you download an open-access PDF with curl, save it only under `/home/vantai/brainstorm_idea/r2/reports/2026-12-09_p3_restart/S_gemini/pdf_tmp/`.

## Why
The author (09/12): "coi thử khảo sát coi các bài mới nhất coi người ta làm như nào, so sánh với gì, làm giống người ta trước, dễ tới khó, chứ đừng vào so sánh với cái khó, coi cải thiện dần". Before our own comparison goes further, we need to know how recent papers on the same problem build their evaluation: which baselines, how many, how simple or strong, in what order, against which metrics, and how much better the proposed method ends up. Our comparison will copy the common practice first and then add harder rungs step by step.

## Scope
- Problem: mobility-driven or handover-coupled migration of edge application or service state (MEC, 5G, O-RAN, AI-RAN), including XR/AR, vehicular, cloud rendering, container or VM live migration triggered by user mobility, and edge-LLM KV-cache handover. Also scheduling of several such migrations at once.
- Years 2023–2026, newest first. Peer-reviewed first, preprints labelled. Stay in networking and edge systems venues (INFOCOM, MobiCom, MobiSys, SEC, NSDI, CoNEXT, ToN, TMC, JSAC, TNSM, TWC, IoTJ, TVT, Comms Letters and similar). Do not drift to unrelated fields because a word matches.
- Local PDFs you may read: `/home/vantai/papers/r2/` (subfolders `p3loop/`, `final_check/`, `p3restart/` incl. `paywalled/` and `E/`) and `/mnt/c/Papers/`. Then search (keyword, forward from EdgeWarp DOI 10.1145/3769102.3770610, MOSE DOI 10.1109/TNSM.2025.3579051, CSM DOI 10.1109/TMC.2023.3331773, ReSync DOI 10.1109/TMC.2026.3716750, Pallas arXiv 2608.16477, ctHO arXiv 2603.28018, ImpactHO arXiv 2608.10545).
- Aim for 15 to 25 papers that actually evaluate a method, read at the level needed to extract the evaluation design (evaluation section, baseline list, figures and tables). No limit if more are clearly in scope. Paywalled ones you cannot read go to section (5) of your output for the author.

## Hard rules
- No pirate libraries (Sci-Hub, LibGen, Anna's Archive and mirrors), no emails to authors. Every paper you list must come with a DOI or arXiv ID you actually saw in a source during this session; never fill one from memory. If you only saw the abstract, say so and do not extract baselines you did not read.
- Every extracted fact carries its location (section, figure, table, page). Separate what the paper says from your classification. Never "novel" or "first".
- Report in Vietnamese: no dash used as punctuation, no ";", no ":" in the middle of a sentence, no "chứ không phải". Counts with denominators.

## Per paper, extract
venue, year, status (published or preprint), problem, proposed method in one line, evaluation type (testbed, emulation, trace-driven simulation, analytic), and for each baseline:
- name and what it does,
- class: `trivial` (no migration, always migrate, random, static), `classic` (cold, pre-copy, post-copy, standard handover rule), `prior method` (a named published method, with its year and whether it was from the same group), `ablation` (the proposed method minus a part), `bound` (oracle, offline optimum, MILP, clairvoyant),
- re-implemented, adapted (how) or taken from released code,
- whether the prior method was tuned and how.
Also: number of baselines, metrics, the headline improvement over the strongest baseline and over the simplest one (numbers with conditions), whether the method ever loses or ties somewhere and how the paper presents that, and whether the paper reports a gap to an oracle or bound.

## Synthesis
1. The common pattern: how many baselines, which classes, in what order, how often a bound appears, how often the newest prior method is included, how often the comparison is only against trivial and classic rungs plus ablations.
2. How strong the "strongest baseline" usually is, and the typical margin over it (median and range). How papers handle parity or small wins (another axis such as cost, bytes, CPU, robustness).
3. A recommended staged ladder for our problem (handover-coupled XR/AR state migration in a slot model), in the order the literature supports: which rungs to build first, which prior method to include at which stage, and which metrics to report, each recommendation with the papers that support it.

## Output (standard output, one Markdown document)
First line exactly `**Người thực hiện** Gemini (job S_GEMINI, theo brief do Claude soạn). Tác giả chưa đọc.` Then: (1) a table with one row per paper and baseline (paper, DOI or arXiv ID, venue and year, status, reading level, baseline name, class, re-implemented or adapted or code, tuned how, metrics, headline margin over strongest and simplest baseline with conditions, location); (2) one short block per paper; (3) the synthesis; (4) a search log (queries, sources, counts screened and kept, failures, why you stopped); (5) paywalled papers you could not read.

