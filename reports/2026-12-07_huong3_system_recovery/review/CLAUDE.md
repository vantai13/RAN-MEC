**Localization: partial.**
- **Gated spare.** 15 of the 25 conversions have the same last MAC submit as stock, so the loss happens after submission. In the example, spare grew the final TB from 24 to 26 PRB at MCS28 (2196 → 2385 B, likely 3 → 4 code blocks). That TB then needed HARQ retx (329/330), pushing reassembly from 325 to 332.
- **v06** is a different mechanism: submission is delayed 2–4 ms.
- Each result comes from a single episode, and 10 of the 25 gated cases are unexplained.

**Key confound: RNG coupling.** The treatment changes TB sizes and draw order, so the retx may be a reshuffled error-model draw rather than higher BLER. To check, log the model's TB BLER for both TBs, or rerun with common random numbers keyed by (RNTI, TTI, HARQ process). Also, later releases (2910) dominate misses, so the old conversions (8 and 25) aren't what drives the SLO.

**Next policy if rescue fails: HARQ-slack exclusion.** Never expand (PRB or MCS) a TB carrying an old packet's final segment when its remaining slack is under one HARQ RTT. Give those PRBs to the competitor instead. Use no refusals or expiry guard, since that guard dropped heavy app to 0/66.
