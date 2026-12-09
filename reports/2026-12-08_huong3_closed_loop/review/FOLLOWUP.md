**Strongest honest contribution:** A validated ns-3 RAN–MEC loop, with real socket switching and release-anchored deadlines, shows that competitor-demand-aware full-RBG lending raises SLA from 30 to 32/54 and cuts misses about 15%, with zero competitor or old-flow reversals. Naive lending buys two more SLA episodes only by adding +136 competitor misses. The route oracle (0/54) shows MEC timing isn't the lever. The gain is RAN-side.

**Reject if joint loses to fit alone:** the claim that cross-layer plan+telemetry coupling is necessary or adds value. The paper becomes a RAN lending result validated inside a MEC loop.

**Key confound:** fit is decided on BSR-reported bytes at a snapshot, which are quantized, lagged and blind to later arrivals. Harm is scored only on releases after 332 ms. Zero reversals may reflect arrival phase or tail censoring. Report post-snapshot and censored releases separately.

**Frozen plan:**
- Hash the code and parameters.
- Use disjoint seeds.
- Run baseline, fixed, fit, fit-3 and joint arms.
- Score whole-episode harm.
- Use McNemar plus paired bootstrap, powered on gate-active episodes.
- Run EVA with staler BSR.
- Pre-declare the win criteria.
