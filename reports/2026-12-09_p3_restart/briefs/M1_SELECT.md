# Brief M1_SELECT · A causal per-handover selector of the migration mechanism (direction B, method 1)

From Claude to Codex, 09/12/2026 16:30. Working directory `/home/vantai/brainstorm_idea/r2/reports/2026-12-09_p3_restart/methods/M1_select/` (write only here). Read `../../briefs/M_COMMON.md` first and follow it exactly.

## Idea
The decomposition on pilot v5b puts most of the gap between `T` and the oracle in per-episode choice (E−S 5.710/6 frames at W200, CarMap main). E chooses with hindsight and may change the radio pair per episode. A real controller cannot. The radio pair (A3 offset, TTT) sets when the hint and the handover happen, so it is fixed per cell before the episode. At the hint (or at the handover when RLF forces it first, or when no hint arrives) the controller can choose the mechanism and its knobs among the arm configurations that share that radio pair, using what it observes then.

## Tasks
1. **Premise on saved data.** From `candidate` and `episode` records (train seeds, plus pilot seeds as an extra set), compute for every cell, window and branch:
   - `T` with leave-one-seed-out on the 10 train seeds (tune on 9, read the 10th), and on pilot seeds with all 10;
   - `S_r`: the best static configuration restricted to radio pair r, and `E_r`: per-episode hindsight choice of mechanism and knobs with the radio pair fixed to r (branch-blind, Fig. 9 weighted), for r = T's radio pair and for the best pair per cell;
   - the causal ceiling `E_r − T` in frames per handover, by cell and region.
   List which mechanisms win per episode under `E_r` and how many configurations share each radio pair. If `E_r − T` is below 0.3 frame/HO on CarMap main, say so clearly and put the weight on task 4.
2. **Selectors (within cell).** Information set: the observations at the decision time recorded in `episode.observations[r]` (serving and target RSRP and SINR, A3 margin, time since A3 entry, hint lead, link queue bytes, RLF-forced flag where it is known at that time, check which fields are causal) plus cell descriptors (profile, state size, dirty rate, speed, environment, bandwidth, X, overhead, rivals). Try at least three: a short rule on one or two features, k-nearest neighbours over standardized features, and a small tree ensemble or regularized linear model that predicts each option's expected weighted frames or its regret. The objective is the Fig. 9 weighted W200 frames (branch unknown at decision). Tune hyperparameters with nested leave-one-seed-out on train. Ties go to the option `T` would pick.
3. **Evaluation.** Leave-one-seed-out on train and the pilot seeds. Report per cell and region the method, `T`, `S_r`, `E_r`, `O` (pilot seeds only) in frames per handover with denominators, W200 and W100, both branches and weighted, plus blocking ms and inter-edge MB of the chosen plans.
4. **Tuning-free mode (cross-cell).** Train the selector on other cells only (leave-one-cell-out, and leave-one-region-out where the cell set allows) and compare with `T` (which has train seeds of that very cell), the best single global configuration, and nearest-cell transfer (T of the most similar training cell). The claim shape here is parity with `T` without per-cell tuning data.
5. **Scale-up path.** Write every script with `--raw-dir` and `--cells` options. Claude will later give you `../data/train_main_v5/` (train-seed records only of the 324-cell CarMap main panel). Do not wait for it. Finish on pilot v5b and state what you expect at scale.

## Outputs and final message
As in `M_COMMON.md`. In `FREEZE.md` say which selector you would freeze and its hyperparameters chosen on train.
