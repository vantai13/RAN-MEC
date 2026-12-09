# Brief RV-M1 · Independent review of the mathematical model M1 (Codex, read-only)

You did not build M1. Review it independently. Read-only: modify nothing, write nothing except your final message (scratch scripts only under `/tmp` if it is writable, otherwise run them from stdin). Read `briefs/COMMON.md`, `PROBLEM_v1.md`, `briefs/M1_model.md`, then `M1_model/REPORT.md`, `M1_model/LOG.md`, the code in `M1_model/p3m/`, the tests and the results.

## Check
1. **Model against the specification.** For each item of PROBLEM_v1 §1–§6, say whether the code implements it as written (file:line). List every deviation and whether it changes any number in the report.
2. **Oracle is an upper bound.** Check the MILP constraints line by line against §5 (capacity linearization with ρ_u(t) = max over n of TBS/(8n), arrival and deadline windows, same initial state at t0 as the policies). Try to build a small case where a policy beats the oracle; report it if you find one.
3. **Information levels.** Check that each policy reads only the information of its level (I0, I1, I2). Flag any policy that sees future arrivals, future channel or packet deadlines when it should not.
4. **Baselines are fair.** PF, MW, EDF, SMEC are buffer-aware and use all RBGs (except RR-ns3, which must reproduce the stock artifact). The SMEC adaptation matches `../2026-12-08_ranmec_lever/R2_weakchannel/SMEC_RULES.md`. Tuned knobs got the same grid size across policies.
5. **Validation.** Rerun `pytest -q`. Check that V1–V5 test what they claim (a test that cannot fail is a finding). Recompute, in your own short script that does not import `p3m`, the queue trajectory and met counts of at least three episodes (one old-paper reproduction, one with EDF, one with lending) from the model's event logs or by independent simulation, and compare.
6. **Numbers.** Recompute at least five numbers of the E1/E2 tables from the saved raw results, and rerun the one regeneration command if it takes under 10 minutes, comparing field by field.

## Final message (Vietnamese)
A table: check, method, result (MATCH / MISMATCH with numbers / NOT CHECKED with reason). Then the problems ranked by severity, and whether any changes a conclusion of the report.
