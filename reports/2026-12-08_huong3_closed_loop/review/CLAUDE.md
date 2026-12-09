**Key counterfactuals.** Pair all of these on the same 48 releases and seeds.

1. **Oracle-timed loan.** Pick the best start and duration per episode in hindsight. If it adds ≤1/54, stop. Timing cannot help, just as route shift could not.
2. **Always-on vs same-duration fixed vs gated.** This separates timing information from simply having extra PRBs.
3. **Free-only loan of equal size.** Take no competitor RBG. This separates "more resources" from "taking resources from the competitor."
4. **TB-size-capped loan.** Keep blocks ≤ the old failing 26-PRB size. This retests the BLER .27/.14 mechanism.
5. **MEC-only, RAN-only and joint gate at equal loan budget.** Joint value counts only if it beats both.

**Report two levels separately.**
- **Packet harm (per release ID):**
  - Target on-time→late and late→on-time.
  - Competitor on-time→late, added delay and deferred bytes.
  - Any target on-time→late versus stock is a hard regression, whatever the net count.
- **Episode-level:**
  - Miss rate including declines, with exact binomial CI.
  - Paired McNemar versus radio-only.
  - Margin-to-deadline distribution, because binary labels saturate.

**Likely failure.** The 54 labels stayed identical under every variant. That suggests misses are set by first-transmission HARQ failures, not capacity: the ~8 ms retransmission round trip consumes most of the 12 ms budget. A loan builds larger TBs, which raises TB BLER. It could recreate the old failure, or simply move misses to the competitor.

**Defensible alternative.** Stop adding actuators. Test deadline-flagged conservative link adaptation: use lower MCS/BLER targets for critical TBs and charge the extra PRBs as cross-UE cost. Also publish oracle upper bounds per actuator family plus a calibrated, causal decline certifier, evaluated on a fresh preregistered panel. A rigorous negative bound on MEC route control is a legitimate result.
