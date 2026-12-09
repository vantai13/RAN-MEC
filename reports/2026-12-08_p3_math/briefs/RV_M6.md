# Brief RV-M6 · Independent review of the E3 screening design (Codex, read-only)

You did not build M6. Read-only: modify nothing; scratch scripts only via stdin or `/dev/shm`. Read `briefs/COMMON.md`, `PROBLEM_v2.md`, `briefs/M6_screen.md`, `RV_M5/codex_last.md`, then `M6_screen/REPORT.md`, `M6_screen/RUNPLAN.md`, `screen.py`, `aggregate.py`, `test_screen.py`, `manifest.jsonl`, `pilot/` and `screen_summary.*`. A separate job (M7) is fixing the RV-M5 items in a copy; do not repeat those, except where M6 adds a new problem on top of them.

## Check
1. Pairing: control and cutover differ only by the cutover. Diff the generated inputs for one G3 and one G5 pilot seed with your own script.
2. Window and metric: recompute window frames, met counts, frames lost per cutover and the headroom (frames and pp) for the G3 and G5 pilot cells from raw, with your own script.
3. Oracle matching: the oracle is evaluated at the competitor count reached by the policy in each branch separately. When the two branches reach different competitor counts, does "I1 lost − oracle lost" still isolate the cutover? Quantify on the pilot how much of the G3 value (−2.8 frames) comes from the competitor shift. Propose the cleanest estimator (for example oracle at the control branch's competitor count in both branches, or matched pairs only) and say which numbers it changes.
4. Best-policy selection per level (lowest mean loss): can it pick a policy whose low loss comes from a low control baseline? Show a pilot example if one exists, and propose a rule that compares at equal protected or competitor share.
5. Resolution: with 12 to 13 protected frames per window and 10 seeds, how many frames per cutover is 10 pp, and can the screen tell 10 pp from 0 per cell? Is the window metric's 10 pp comparable to the PROBLEM_v2 stop rule (whole-run share)? Say how the reading should be worded.
6. Grid coverage: does the reduced grid include the cases most likely to show a lever (G5 keyframe at high load, G3 short break with catch-up burst, G4 hold and drain, competitors 4)? Name any missing case that could plausibly reach 10 pp and the cheapest way to add it.
7. Run plan: determinism, shard balance, resume checks, and whether 9,500 CPU-s is credible given the pilot (heaviest cell included?).
Final message in Vietnamese: a table (check, method, MATCH / MISMATCH with numbers / NOT CHECKED with reason), then problems ranked by severity, and which must be fixed before the cloud run.
