# Gemini brief G1: map of known phenomena (RAN–MEC interactive applications), 11/12/2026

From Claude for Doan Van Tai. You work only in this workspace, read-only, and write one file: `out/KNOWN.md`. Do not edit anything else.

## Context
We are in a discovery phase. Other lanes are scanning measurement data and a model sweep for odd patterns. Your job is to say which phenomena are already **measured and explained** in the literature, so that we do not call a known effect new.

## Inputs in this workspace
- `in/L3_survey_REPORT.md`, `in/L3_survey_TABLE.csv`, `in/L3_survey_SOURCES.csv` (46 sources collected on 10/12).
- `in/L1_smec_REPORT.md`, `in/L2_qcon_REPORT.md`, `in/SYNTHESIS_PHASE2.md`, `in/SYS_RULES_SYNTHESIS.md`.
You may read public web pages of papers (venue pages, arXiv, DOI landing pages).

## Task
1. A table of measured phenomena for interactive applications over cellular networks with edge compute (AR/XR, cloud gaming, video conferencing, teleoperation, LLM or vision assistants), 2021–2026, including: phenomenon, setting (network, app, scale), magnitude with unit, mechanism the authors give, **evidence level for the mechanism** (measured with a control, inferred, assumed), and an exact locator (paper, section, figure or page).
2. A second table: open questions the authors themselves state (quote the sentence and locator).
3. Group the phenomena by component: radio scheduling, uplink, handover and mobility, transport and congestion control, endpoint buffering, GPU and compute contention, cross-layer interaction.
4. Mark which phenomena would be **contradicted or refined** if a model with mean latencies were compared against a slot-level reference.

## Rules
- Every row needs a locator you actually opened. If you could not open it, mark it "unverified". Never invent DOIs, venues or numbers.
- No proposals of methods or systems.
- Final answer in Vietnamese, the tables in `out/KNOWN.md`.
