# Gemini brief G4: critique a planned exploration before it runs (11/12/2026)

You work alone as an independent reviewer in mobile networking, real-time video and edge computing. Read the files in `in/` (reports are in Vietnamese; the design is in English):
- `T0_REPORT.md`: replay of real 5G uplink traces (CellReplay, NSDI 2025), one recording per operator × regime; late-frame shares for a fixed rate, dropping stale frames, and a hindsight oracle;
- `T1_REPORT.md`: an attempt to validate the replay against measured delays (it failed on one dataset);
- `K2_TABLE.md` and `R10_REVIEW.md`: a comparison table of related systems and its independent check;
- `P1_DESIGN.md`: the planned next exploration (not yet run).

Do not repeat the design back. Answer, with sources (section or figure) for factual claims, or mark them "unchecked":
1. **Can P1 answer its question?** Name the weakest assumption in Part A and in Part B, and what result it could fake. Check especially the information model of each policy, the now-cast reference N, the use of heavy PDO traces for a 2–15 Mbps source, and one recording per regime.
2. **Missing existing policies or baselines** that a reviewer would expect for interactive uplink video under capacity dips (2021–2026 first), and whether any of them can be implemented faithfully from public descriptions.
3. **Part B realism:** is a weak-signal UE sharing a loaded edge GPU (ρ 0.7–0.9) with good-signal UEs a realistic deployment case? Is the burst-after-dip externality already reported or handled (SMEC, ARMA, others)? Give locators.
4. **Which single outcome of P1** would most change what to do next, and what should follow it in each case (gap closed by existing policies; gap left in lag; gap left in unpredictability; externality present after SMEC-style scheduling)?
5. Anything in P1 that would waste compute or could be cut without losing the answer.

Plain Markdown, English, at most about 1,200 words.
