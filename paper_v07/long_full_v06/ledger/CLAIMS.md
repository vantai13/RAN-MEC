# Claim ledger
Doan Van Tai • Paper 3 v06.

| Claim | Inputs | Boundary |
|---|---|---|
| A valid contract implies safe approval in the model | Proposition 1, Appendix A, P1 independent replay | Single FIFO, valid arrival, service, backlog and clock assertions |
| Information changes approval at fixed budget | P1 table, P7 generalization, v05 legacy evidence replay | Existence on a controlled profile and sensitivity across families |
| A charged cap supplies useful partial-block capacity | P5 summary and calibrated block table, same 600 traces | 0/490 totals, 210/490 with a cap, 260/490 slot floor at 96 bytes and 8 ms. Contract violations 36/48/58 per 600, respectively. |
| Grant and completion clocks differ | P6 native queue audit, dedicated development JSON, app frontier | 0/18 heavy compliant with app clock and 15/18 with later ingress clock under Burst10. Step-4 capacity thresholds are diagnostic with fixed backlog/clock. |
| Shared-cell capacity plus budgeted discards improves new-cohort compliance | shared truth JSON and independent rescore | 92/97/140/139 of 180 in stock/spareFIFO/Burst7/Prefix. 8 previously timely old packets reverse in all spare variants. |
| Starting interventions only after old deadlines preserves old classification | expiry truth JSON, hash-fixed source and matched pre-deadline traces | 88/180 for every arm, app-clock benefit disappears, late counts change. This keeps the classification of the snapshot cohort. |
| Immediate backlog gate fails old preservation | gated truth JSON and independent rescore | 125/180 burst vs stock79; 25 old reversals, 4 recoveries. |
| Source overlap narrows positioning | Literature protocol log and source locators | Partial RBG is LTE specification; deadline admission and general twin orchestration have established prior. Conditional certificate is analytically different from its native stress test. |

All new raw and derived audit files are under /home/vantai/brainstorm_idea/r2/reports/2026-12-07_huong3_cutover_sched.
