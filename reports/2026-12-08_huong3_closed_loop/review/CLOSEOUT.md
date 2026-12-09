**If only EPA passes:** "In a simulated-PHY paired RAN–MEC testbed with real socket route switching, a preregistered post-deadline (t332) demand-aware RBG loan improved on-time delivery over radio-only under EPA (k/108, exact p). It caused no observed old-deadline or competitor reversals. It did not replicate under EVA." Report EVA as a failure and don't pool. Zero harm in 108 flows still allows a 95% upper bound of about 3%.

**Next falsification:** Run a demand-blind loan at t332 with the same timing and PRB count, under competitor-burst stress. Score competitor latency and deadline misses, not just reversals. If it matches, the gain comes from lending after old deadlines, not from demand-awareness.

**Novelty:** No. Fewer PRBs with no observed harm is an efficiency result, and its delivery only matches static fit. Novelty must come from scheduling coupled to the route switch, shown to beat both the route-time oracle and timing-only controls.
