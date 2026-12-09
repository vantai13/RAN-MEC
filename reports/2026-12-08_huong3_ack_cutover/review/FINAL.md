**Must-fix**

1. **Incumbent comparison is hidden.** Receiver and expiry give 86/73, while the incumbent gives 87/72. EPA therefore loses one compliant episode, yet the abstract's "no reversals relative to the incumbent" implies non-inferiority. Report incumbent counts, identify that episode's failing packets, and add fixed 332 (92/80; EVA 4 inherited + 1 competing reversal). Fixed 340 ties 332 in EPA, so it is not "highest." "Four-group comparison" is undefined among seven arms.

2. **Proof time base.** Settlement uses receiver time \(u>d_i\), but \(v\) is RAN time. Define a correct notification with offset bound ε (\(u>d_i+\varepsilon\) or observed reassembly) and use it in the \(d_i\ge v\) case. The refused-packet case contradicts \(\mathcal I\) = admitted packets. State that experiments meet the common-prefix hypothesis only through the raw event-prefix audit. Change "causes no" to "shows no."

3. **Wording.** Replace "little additional deadline coverage" with "no episode-level change; four/five fewer protected packet misses." Replace "earlier" with "median 3 ms earlier (345 vs 348 ms), gate-open cases." The deadline does not "end at reassembly"; describe latency to RLC reassembly and state 12 ms/≤5% with declines counted.

**Verdict:** Complete enough for adviser review after item 1. Fix items 2–3 in the same pass.
