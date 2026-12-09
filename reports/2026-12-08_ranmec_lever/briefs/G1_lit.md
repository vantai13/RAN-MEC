# Survey: systems that coordinate the radio access network and edge computing for latency-sensitive mobile applications (2022–2026)

Date 08/12/2026. You are an independent research assistant. Work alone.

## Sources
1. Local papers first: ./papers_txt/ in your workspace (plain text extracted from 101 local PDFs; file names give year, first author, short title, venue).
2. A screening table of ~218 papers: ./table/ALL_R2.csv (filter the rows about RAN, MEC/edge, offloading, AR/VR/video analytics, scheduling).
3. Then the web, preferring 2023–2026 papers at NSDI, SIGCOMM, MobiCom, MobiSys, INFOCOM, CoNEXT, SenSys, IEEE JSAC, TMC, ToN, and arXiv.

## Tasks
1. Build a table of systems/frameworks that make a decision across the radio and edge domains (or use radio signals for an edge decision, or edge signals for a radio decision) to improve deadlines, SLO attainment or latency of mobile applications. Columns: name, venue/year, DOI or arXiv URL you actually opened, decision/action, signals used (radio side, edge side), testbed or data (real network / testbed / simulation), headline gain and its baseline (with page or figure), what the authors state remains open, artifact or dataset availability (URL).
2. Cross-cutting analysis: which levers produced large gains (above about 20% over a reasonable baseline) in real systems; which combinations of decision × signal × application appear in no row (point to the cells); which results were shown only in simulation.
3. List the 5 closest-related works to "a system that coordinates radio scheduling and edge compute allocation per request deadline", with a one-line difference each.

## Rules
- Never invent references. Every row needs a URL or DOI you actually opened; if you only saw an abstract, say "abstract only". Give page/figure for every number.
- Do not claim anything is "novel" or "first"; write "not found in the sources checked".
- Final answer: one Markdown report (English is fine), tables first, then analysis, then a list of every query you ran with result counts.
- Also write your final report to ./REPORT.md in your workspace. Do not modify any other file.
