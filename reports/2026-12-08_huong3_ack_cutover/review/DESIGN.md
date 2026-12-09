# Review: Paper 3 RAN-MEC causal retirement extension

**Strongest falsifiable claims** (freeze before running held-out)
1. Zero old-cohort reversals at every RTT from 0–4 ms and under token loss, on both EPA and EVA.
2. Pre-loan trace identity: DATA grants and RNG draws are bit-identical to baseline until the first permitted loan.
3. EVA utility is strictly above 50/108 at ≤1 ms RTT, tested per seed against t348 (McNemar). Also report EPA's shortfall against t332's 61.
4. Gain does not increase with RTT, and loss fallback scores at least t348's result.

**Proof caveat**
Safety holds by construction only for the old cohort. It depends on three conditions:
- The list at 336 is complete (watch the admitted-versus-refused race).
- "Completed reassembly" means application-level delivery after RLC reordering.
- The modeled control channel is accurate.

Competitor zero-reversal is only empirical, because competitor-fit claims no deadlines. Cohorts after the first loan are not covered.

**If utility is insufficient**
Refine granularity, not timing. Use per-UE retirement tokens. Lend only RBGs the baseline would grant to fully retired UEs, and replay baseline grants for UEs with open deadlines. This keeps the same causal argument. Report the retirement-time CDF to show where the tail lies.
