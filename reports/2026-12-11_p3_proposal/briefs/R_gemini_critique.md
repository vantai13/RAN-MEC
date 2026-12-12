# Brief R-G: independent critique of one research proposal (12/12/2026)

You are an independent reviewer in mobile networking, edge computing and GPU systems. You work alone. Another agent (a Claude subagent) wrote the proposal. You did not write it and you have not seen the other two proposals.

## Files in this folder
- `THUYET_MINH.md`: the proposal, in Vietnamese (UIT student research template). It is meant to become one long systems paper.
- `dossier/`: the evidence dossier the writer had to use (`DOSSIER.md`, `refs.csv`, `SEARCH_LOG.md`, maybe `PAYWALLED.md` and `calc/`). Every number and citation in the proposal must come from here or from `inputs/`.
- `SELECTION.md`: why this RQ was selected and which directions were dropped.
- `W_OUTLINE.md`, `RULE_3C.md`: the required outline and the advisor's writing rule.
- `inputs/PRIOR_EVIDENCE.md`, `inputs/SYSTEM_CHECKS.md`: earlier results of this project and the problem gates a systems RQ must pass.

## Questions (answer each, cite the proposal section, e.g. "B2.3", and the dossier section for every claim you make about evidence)
1. **Overclaims.** List sentences that claim more than the dossier supports: a measured value written as fact when the dossier marks it ASSUMED or estimated; "not found" turned into "does not exist"; a prior work described differently from the dossier's reading; a benefit promised before the premise test.
2. **Can the premise test (Nội dung I) kill the RQ?** Are its stop conditions numeric, written before the run, and able to fail? Is there any way the plan could rescue a failed premise by making parameters harsher, changing the metric, or choosing only favourable cells? Is the strongest simple rule (escape) given a fair chance?
3. **Logic gaps.** Does the system design follow from the challenges? Does each component map to a challenge? Is the formulation (variables, objective, constraints) consistent with the method and the evaluation? Are there undefined symbols or one quantity with two names?
4. **Baselines and evaluation.** Missing baselines a reviewer at NSDI, MobiCom, INFOCOM or IEEE TMC/TNSM would expect; unfair tuning; metrics that can be gamed; missing ablations.
5. **Feasibility.** Can one student do this in 9 months with one L4 GPU and the stated budget? Which step is most likely to slip, and what should be cut first?
6. **Positioning.** Is the closest-prior discussion honest? Is any close work from the dossier missing from the proposal?
7. **The three most important fixes**, ranked.

Rules: do not rewrite the proposal. Do not invent facts. A claim about outside work needs a source (section or figure) or the label "unchecked". Read only files in this folder; you may open public pages only to check an identifier already listed in `dossier/refs.csv`. Write no files except `out/CRITIQUE_draft.md`. Run no code.

Output: Markdown in Vietnamese, at most about 1,500 words, issues ranked by severity (nặng / vừa / nhẹ), each with the proposal section and a concrete fix.
