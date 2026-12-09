# Brief H_SPLIT · Where does the headroom come from, and how much of it can a causal policy reach?

From Claude to Codex, 09/12/2026. Working directory `/home/vantai/brainstorm_idea/r2/reports/2026-12-09_p3_restart/H_split/` (write only here). Read only `../ladder/` (never edit it or any other folder). Do not ssh or use GCP (the VM is busy). Local compute only, light (the pilot raw is 3.9 MB). Default service tier.

## Question
The pilot shows best published 302,083/441 against the copy-based oracle 309,787/441 (W200, CarMap main, `../ladder/pilot_v4/`). Decompose that gap into parts a method could and could not reach, so that the method is designed for the reachable part.

## Levels, computed per episode, branch and window from raw candidate rows only (do not import `runs.ladder` or `ladder_rescore` scoring, write an independent reader)
- T: train-tuned best published, as the runner selects it (reproduce the runner's number exactly first, per cell, and stop if it does not match).
- S: best single fixed configuration per cell chosen with hindsight on the evaluated seeds (static hindsight), per arm and over all published arms L0 to L5.
- E: per-episode best configuration among all arm configurations, branch-blind (one plan per episode, scored by the Fig. 9 weighted expectation over both branches, since arms learn the branch only at HO).
- B: per-episode best configuration knowing the branch (same menu, chosen per branch).
- O: copy-based oracle and its upper bound (as saved), and the extended oracle.
Gaps S−T (tuning), E−S (per-episode adaptivity without branch knowledge), B−E (branch knowledge), O−B (extra commit and hold menu). Report in frames per handover with denominators, per cell, per branch, W200 and W100, main and sensitivity separately.

Also report, for the E level, which features available before the decision (hint lead, order of hint and A3 anchor, RSRP/SINR at the hint, state size, speed class) separate the winning configurations, as a descriptive table only. No fitting of a policy and no claims about generalization (two pilot seeds).

## Deliverables
A standalone script `split.py` that takes a raw directory and writes CSVs, so Claude can run it later on the decision-run raw unchanged. `REPORT.md` in Vietnamese, first line exactly `**Người thực hiện** Codex (job H_SPLIT, theo brief do Claude soạn). Tác giả chưa đọc.` Usual Vietnamese rules. Final message in Vietnamese with the decomposition table for W200 CarMap main and sensitivity.
