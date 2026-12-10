# Independent critique: does this problem exist? (Gemini, 10/12/2026)

You are an independent, skeptical reviewer for an IEEE networking journal. Work only in this folder. Write your answer to `GEMINI_GATE0.md`. Do not read files outside this folder.

## The proposed problem
Several users of a latency-sensitive edge application hand over, within about 100 ms of each other, from cells served by edge site A to cells served by edge site B (for example passengers of one train or bus, or vehicles crossing the same cell border). For each user, a coordinator decides whether to migrate its application state to B now, defer the migration, keep serving it from A (traffic detours between sites), or move it to a third site. The users' states share the link between sites during the handover warning time, and the new arrivals share the GPU at site B with users already served there. The claim to be tested is that this contention makes users miss frame deadlines, and that a coordinator can do clearly better than a tuned simple rule.

Applications considered: vehicle perception sharing (total budget 100 ms, of which roughly 80 ms processing and 20 ms network, per the EdgeWarp paper, arXiv 2412.10927, footnote 6), multiplayer gaming (under 17 ms per the same paper), mobile AR object detection (about 100 ms end to end). Typical state per user in the EdgeWarp paper is about 3 MB with a 100 ms handover prediction lead.

## Your tasks
1. **Escape options.** List every cheap way an operator could make this problem disappear without a coordinator (for example: keep serving from site A and accept the detour; stay now and migrate users later one by one; replicate state to neighbouring sites continuously; over-provision the link or GPU; degrade quality; anything else). For each, state the condition under which it is enough, as a formula with the parameters it depends on.
2. **Decisive parameters.** List the parameters that decide whether the problem exists (for example the slack of the deadline after base network delay and compute, the detour delay, the inter-site link rate, the number of users handing over together, state size, GPU load). For each, give the realistic range you believe applies in deployed 5G networks today and where that belief comes from. Mark clearly which values you are sure of and which you are not. Do not invent citations: if you name a source, give its title and year, and say if you are unsure it exists.
3. **Paper calculation.** With your ranges, compute for each application where the escape options are enough and where they fail. Show the arithmetic.
4. **Verdict and the corner.** Say whether the problem exists, and if only in a corner of the parameter space, describe that corner and how likely it is in deployment.
5. **Strongest objection** a reviewer would raise against the problem, in three sentences.

Write in English. Be concrete and short. Numbers with units.
