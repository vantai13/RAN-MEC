# Brief I: research questions for one long systems paper (11/12/2026)

You work alone. Nobody else's answer is given to you, and you must not look for other agents' outputs. Read only the files in your workspace folder `inputs/` and public web pages (arXiv, dblp, publisher and conference pages) to check identities and facts. Write in English, plain Markdown.

## Context
A survey of one problem family has just been completed (`inputs/`):
> Many devices (cameras, phones, headsets, vehicles, robots) send video, frames or visual tokens over a shared wireless uplink (5G, toward 6G) to a shared edge GPU. Edge models (vision models or VLM/LLM) answer with a deadline and a quality target. Systems choose stream configuration, frame or token selection, radio scheduling, GPU scheduling or batching, placement, or admission.

Inputs:
- `SURVEY_REPORT.md`: synthesis in Vietnamese, with the map of prior work, the open limitations L1–L8, the trends and the integration angles (digital twin, 6G/AI-RAN, LLM/VLM, reinforcement learning, world models).
- `merged.csv`: 211 coded works (codebook in `CODEBOOK.md`). The core set is the 108 rows with `C1` not `na` and not `nr`.
- Lane reports: `S1_REPORT.md`, `S1_STRONGEST.md` (core systems), `S2_REPORT.md` (integration angles), `S3_REPORT.md`, `S3_TREND.md`, `S3_CHALLENGES.md`, `S3_STANDARDS.md`, `S3_ARTIFACTS.md` (trends, standards, public artifacts), `R15_REVIEW.md` (independent review), `CLAUDE_CHECK_S1.md` (PDF spot checks), `sparse_cells.md`.
- `PRIOR_EVIDENCE.md`: measured facts from earlier experiments. **Read it carefully**: it shows which problems are already easy for simple rules.
- `SYSTEM_CHECKS.md`: the checks a systems problem must pass before a method is designed.

## Task
Propose **five** candidate research questions (RQs), each for **one long systems paper** that proposes a system or framework (target: IEEE/ACM Transactions such as TMC, ToN, TNSM, JSAC, or a conference such as INFOCOM, MobiSys, MobiCom, NSDI, SEC). Then rank them and pick your **top three**.

Each RQ must:
1. Come from evidence in the inputs (an empty or sparse cell, a limitation stated by a paper, a trend) and name it.
2. Have a hardness source that simple rules cannot track: heterogeneity across users or requests, contention on shared state, hidden information between owners or layers, a timescale mismatch, or a large search space. Say why each of these simple rules fails there: static low configuration, drop stale frames, EDF or expired-job drop at the GPU, static priority, equal or proportional share, static GPU partition (MIG), and the escape options (stay, wait, over-provision, degrade).
3. **Not** be a deadline-miss-only problem that `PRIOR_EVIDENCE.md` shows simple rules already solve, and not a single-user problem with accurate hints.
4. Use integration angles (digital twin, 6G/AI-RAN, LLM/VLM as workload or controller, RL, world model) only where they add a real capability; say so when they do not.

## For each of the five RQs, give
1. **RQ statement** in one or two sentences, and a short name.
2. **Setting and requirement**: application class, number of users, deadline and quality target, each with a source (paper, standard) and an identifier you opened.
3. **Gap evidence**: rows of `merged.csv` (IDs), limitations stated by papers (with section/page from the inputs), sparse cells.
4. **Hardness source** and why each simple rule above fails, with a paper calculation where possible (capacity ratio, slack, service-time variation). If you cannot show that simple rules fail, say so and lower the rank.
5. **Closest prior** (3–5 works, with identifiers) and the **assumption of the closest work that this RQ removes**.
6. **Key insight to measure first**: the signal or structure the system would exploit, and when it breaks.
7. **Proposed system sketch**: 2–4 components, each answering one challenge, with timescale, inputs, where it runs (UE, RAN, edge), and what must not be modified (UE firmware, vendor scheduler).
8. **Experimental system without SDR hardware**: what can run on a cloud GPU (one NVIDIA L4 or T4), open-source RAN stacks (srsRAN or OpenAirInterface with the ZMQ/RF simulator), public traces and datasets, with identifiers; and which claim each tier supports.
9. **Baseline ladder**: production default, tuned simple rule, 2–3 published systems adapted (which ones have code), oracle or bound.
10. **Premise test**: the cheapest experiment (≤ 1 day on one GPU) that could kill the RQ, with a numeric threshold written in advance.
11. **Expected contributions** (3–4) and the **main risks**.
12. **Scores** 1–5: gap strength, hardness (simple rules fail), feasibility for a small team without SDR hardware in about 6–9 months, impact and fit with 2024–2026 trends, publishability as a long paper. Give a one-line reason per score.

## Rules
- Every paper you cite needs an identifier (DOI, arXiv ID or official URL) that you opened; mark anything you could not open as UNVERIFIED. Do not invent numbers, quotes or results.
- Do not write "novel" or "first". Write "not found in the sources checked".
- State your confidence (high, medium, low) for each key claim.
- Final section: **Top 3** with one paragraph each on why it beats the other two, and one paragraph on what you would drop and why.
- Length: about 4,000–6,000 words.
