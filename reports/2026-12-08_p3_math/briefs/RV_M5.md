# Brief RV-M5 · Independent review of model v2 (Codex, read-only)

You did not build M5. Read-only: modify nothing; scratch scripts only via stdin or `/dev/shm`. Read `briefs/COMMON.md`, `PROBLEM_v2.md`, `briefs/M5_v2.md`, `RV_M1/codex_last.md`, then `M5_v2/REPORT.md`, `M5_v2/FIXES.md`, the code, tests, results and `M5_v2/RUNPLAN.md`.

## Check
1. Each item of PROBLEM_v2 C1–C4 and each RV-M1 problem: implemented as written (file:line)? List deviations and whether they change a number.
2. Frontier oracle: is it an upper bound for every policy at the same competitor count, including pacing, duplicates, frames and the no-cutover control? Try to break it on small cases (MILP versus exhaustive search).
3. Lending: does any lending arm now actually transfer RBGs that the competitor needed (count loans and their cost to the competitor)?
4. Information levels: no policy reads information above its level (future arrivals, future channel, deadlines, plan) unless it is the designated level.
5. Cutover-specific headroom: the control run differs from the cutover run only by the cutover (same seeds, channel, competitors). Verify on two scenarios by diffing inputs.
6. Frame metric: recompute frame met counts for two XR episodes with your own script.
7. E3 runner: shard independence, resume safety, deterministic seeds, and whether the pilot CPU-seconds support the run plan.
Final message in Vietnamese: a table (check, method, MATCH / MISMATCH with numbers / NOT CHECKED with reason), then problems ranked by severity and whether any must be fixed before the cloud run.
