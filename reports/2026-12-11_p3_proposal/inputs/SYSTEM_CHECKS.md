# Checks for a systems problem (condensed from a study of five recent top systems papers: SMEC NSDI'26, QCON NSDI'26, Zipper NSDI'24, EdgeRIC NSDI'24, ARMA MobiSys'25)

Top systems papers work in this order: measure a large user-facing failure, show why the obvious fixes fail, name the source of hardness, and only then design 2–3 components, one per challenge.

0. **Escape option and paper calculation.** Name the cheapest action that makes the problem disappear (stay, over-provision, drop or degrade, wait). For deadline problems: slack = deadline − fixed path delays − service time. Capacity ratio = demand / capacity inside the decision window. How often does the triggering event happen in deployment, with a source.
1. **User and requirement.** One application class and a numeric requirement with a source.
2. **Measured failure or unmet capability.** "N% miss in condition C", with the requirement drawn on the figure; or evidence that existing systems cannot provide a needed capability.
3. **Which stage causes the failure** (uplink, RAN, transfer, queue, compute), with controlled perturbations.
4. **Headroom against the strongest simple rule.** In the cheapest model that contains the hardness source, compute the oracle and a bound, compared with a tuned static rule (not the default). Add a joint optimizer that uses only decision-time information next to the clairvoyant oracle. Build the model in levels, one hardness source per level, and include the natural heuristic of each level (EDF, SRPT, greedy value per resource, a load threshold).
5. **Source of difficulty:** contention among users for a shared resource; information one owner or layer needs but cannot see; a timescale mismatch; a search space too large for brute force. Identical users often stay easy: find which difference between users changes the optimal decision.
6. **Deployment constraints:** who owns the RAN and the edge, what may not be modified, which standard interface carries each signal (BSR, 5QI, E2/KPM, PDU set, delay status report).
7. **Closest prior and the assumption removed.** Read the closest system's "out of scope" sentences. A model calibrated from the closest system's own tables reproduces its home setting.
8. **Key insight, measured before the design uses it**, with its failure condition.
9. **Each component answers a measured challenge**, split by timescale; any learned part is justified against a simpler one.

Baselines: production default; a tuned strong simple rule with the same tuning budget; recent research systems adapted, with each adaptation written down; a naive combination when the claim is about coupling; helpers given to every scheme (e.g. early drop for all); oracle and bound; one ablation per component; the escape option.

Evaluation order: end-to-end headline on the tail metric; per-stage breakdown; estimator accuracy; ablations; sensitivity; overhead; cost to non-target users; at least two regimes; limitations.

Anti-patterns: harsher parameters without a source to make baselines fail; motivation by assertion; a controller that uses state its owner cannot see; gains without their cost to others.
