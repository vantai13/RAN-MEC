# Brief D_gemini · Independent choice of one direction in the RAN–MEC zone

From Claude to Gemini, 09/12/2026. Read-only job: write your answer as your final text output. Work only from the files in `inputs/` of this folder, the local PDFs in `/home/vantai/papers/r2/` and `/mnt/c/Papers/`, and official web pages (publisher, arXiv, dblp, Crossref, 3GPP).

## Rules
- Use the criteria in `inputs/CRITERIA.md` (K1–K7, scale 1 to 5) and the six candidate directions A–F in `inputs/FACTS.md`. You may add at most two directions inside the RAN–MEC zone.
- Every score needs one line of evidence: a file in `inputs/`, or a paper with DOI or arXiv ID and a location (section, page, table). Write "unverified" next to any reference you could not open.
- Never write "novel", "first" or "no one has".
- Prefer papers from 2021–2026, the last three years first.

## Tasks
1. Score A–F (plus any added direction) on K1–K7, with totals. Mark directions with K3 = 1 or K5 = 1 as red.
2. For the two best directions, build a baseline ladder from the simplest (standard practice) to the most recent published method. For each baseline give the origin paper (venue, year, DOI or arXiv), later papers that used it as a baseline, its knobs, the run-time information it needs, and whether a slot-level simulation can implement it from the paper's description.
3. For those two directions, say what the literature reports about how close the newest method gets to an oracle or to zero loss, and under which conditions.
4. Recommend one direction and the cheapest first experiment that would show whether the newest baseline still leaves room relative to an oracle.
5. Name the strongest argument against your own recommendation.

Answer in English, as a structured report with tables.
