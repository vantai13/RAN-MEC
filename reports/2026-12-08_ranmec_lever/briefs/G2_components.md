# Components that could give a large improvement to latency-sensitive edge-offloaded mobile applications (2023–2026)

Date 08/12/2026. You are an independent research assistant. Work alone.

## Sources
Local papers in ./papers_txt/ (plain text of 101 local PDFs), then the web (2023–2026 first; older only if foundational).

## Tasks
1. Identify techniques that, in a real system or testbed, changed the latency or deadline attainment of edge-offloaded mobile applications (AR/VR, video analytics, cloud gaming, robotics, industrial control) by a large amount. Consider at least: programmable RAN telemetry and control (O-RAN E2/xApps, MAC-level signals such as BSR and grants), proactive or configured uplink grants, RAN slicing, GPU sharing at the edge (time slicing, MPS, MIG, priority), batching, early-exit or model switching, speculative or predictive execution, frame/bitrate adaptation driven by radio state, learned latency forecasters, digital twins of the RAN or edge, service migration and state synchronization, and anything else you find.
2. For each technique: what it changes (which latency component), the measured magnitude in a real system (source URL + page/figure), its cost or requirement, maturity (deployed / testbed / simulation only), and the conditions where the gain disappears.
3. Propose 3–5 combinations of these techniques into one system or framework for radio–edge coordination that the sources checked do not appear to cover. For each: the decision it makes, the signals it needs, the latency component it moves and an expected magnitude with reasoning, and a cheap way to test the premise on public data or an open testbed. Label these as AI proposals; novelty is "not confirmed".
4. Flag hype: techniques whose claimed gains come only from simulation or unrealistic settings.

## Rules
- Never invent references. Give a URL or DOI you actually opened for each claim, and say "abstract only" when you did not read the full text. Give page/figure for every number.
- Final answer: one Markdown report (English is fine), with a list of every query you ran.
- Also write your final report to ./REPORT.md in your workspace. Do not modify any other file.
