# Brief M3 · Reference numbers from the old ns-3 runs, and the trade-off curve (Codex)

Read `briefs/COMMON.md` and `PROBLEM_v1.md` first. Output folder: `M3_ns3ref/`. Old data are read only: `/home/vantai/brainstorm_idea/r2/reports/2026-12-08_huong3_ack_cutover/` (folders `dev_epa`, `dev_eva`, `truth_epa`, `truth_eva`, `mac_*`, scripts `study.py`, `quick.py`, `report_stats.py`, ns-3 code in `native/`), the audit scripts and outputs in `/home/vantai/brainstorm_idea/r2/reports/2026-12-08_ranmec_lever/AUDIT_paper3/`, and the old paper `~/brainstorm_idea-h3-paper/long_system_v07`. Do not rerun ns-3.

## Tasks
1. Parameter sheet `old_params.md`: every parameter of the old native experiments with file:line (packet size, protected rates, competitor demand and profile, deadline definition, injected backlog time and size, cutover time, lending start grid, lending rule and overhead allowance, PRBs, RBG size, MCS or channel model and distances, HARQ, seeds, arms). Job M1 will use it to configure its reproduction mode.
2. Reference numbers `reference.json` (with the script that produces it) that a slot-level model can be compared with, for each panel and arm where they exist:
   - met counts per class (inherited, new, competitor) and episode compliance counts;
   - per-TTI granted versus used bytes of the competitor (padding share, the audit found 48.2%), and of the protected UE;
   - first lending time per episode and its relation to the last inherited deadline (the audit found 348 ms in 18/18 rate-5 lending cases);
   - queue length of the protected UE over time around the cutover for a few representative episodes (CSV), so the model's trajectories can be overlaid.
   Reuse the audit scripts where they already compute these, and say which numbers you recomputed and which you copied.
3. Trade-off curve (audit item D1): for the dev panels (`dev_epa`, `dev_eva`), the arms `fixed332/336/340/344/348`, receiver and expiry variants and the incumbent, compute protected met share, inherited reversals in both directions (on time → late and late → on time), competitor reversals, and compliance counts. Plot protected met share against inherited and competitor harm (`tradeoff.png`, one figure per channel) and give the table. State clearly which panels are dev and which are truth, and that this is a re-analysis of saved data.
4. Count how many of the paired episodes are byte-identical across arms (the audit found 216/324) and report the effective number of distinct cases per panel.
5. `REPORT.md` in Vietnamese with the tables, the figure paths and the regeneration command.
