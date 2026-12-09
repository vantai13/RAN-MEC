# Critique brief (independent reviewer)

Read `PROBLEM_v1.md` in this folder. It is a modeling plan for a slot-level mathematical simulation of downlink radio scheduling in a 4G/5G cell while an edge-computing replica serving one user is changed (a "cutover"). It will be implemented in Python before any packet simulator or testbed is used.

Act as a demanding reviewer from a networking venue (IEEE TNSM, IEEE/ACM ToN, INFOCOM). Work independently. Write your answer to `CRITIQUE.md` in this folder, in English, with these sections:
1. Soundness of the model (§1–§3): anything physically wrong or unrealistic, anything that makes the question trivial or decides the answer by construction.
2. Baselines and information levels (§0, §4): are the baselines the strongest reasonable ones; is the I0/I1/I2/oracle split meaningful; what baseline is missing.
3. Oracle (§5): is it a valid upper bound for every listed policy; any loophole.
4. Mechanisms of backlog at a replica change (§2): which real mechanisms are missing or misrepresented; cite sources you actually opened (URL and section) for any number you give, or say "no source".
5. What a reviewer would attack first if the final paper claimed a gain from a cutover-aware controller.
6. At most five concrete changes to the plan, ranked by importance, each with the reason.
Do not invent numbers or references. Mark your own estimates as estimates.
