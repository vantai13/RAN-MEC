# Codex brief R3: independent review of lane D3 (common latency model vs slot-level reference), 11/12/2026

From Claude for Doan Van Tai. You did not produce these results. Review them independently. **Read-only** on everything except your own folder `R3/` (this round folder), where you write `R3/REVIEW.md`, your scripts and logs. Do not edit D3 or its raw files. If you rerun the simulator, copy it into `R3/` first. **Laptop only:** the GCP VM is stopped and must stay stopped. Keep every rerun under 20 minutes wall time in total (use at most 8 processes). Do not call the `claude` CLI.

Inputs: `D3/REPORT.md`, `D3/PHENOMENA.csv`, `D3/CHOICES.md`, `D3/CHOICES.prepilot.md`, `D3/SOURCES.md`, `D3/codex_last.md`; code and results in `~/papers/r2/p3disc/D3/` (`run.py`, `results/arms.csv`, `logs/`, `SHA256SUMS`).

## Checks
1. Verify `SHA256SUMS`. Check that `CHOICES.md` and `CHOICES.prepilot.md` match their `.sha256` files, and that they predate the outcomes (file times against the logs). List every change between the prepilot and the sweep CHOICES, and whether outcomes had been seen when it was made.
2. **M-common, written down independently.**
   - From `CHOICES.md`, write the M-common equations in your own script and recompute its predictions for S0331, S0798, S0004 and S0583: the mean latency and the decision it takes.
   - Does M-common include any queueing on the radio side, or only bytes / mean rate?
   - What does it do when ρ ≥ 1 on the radio or the GPU?
3. **Transient artifact check (most important).** The case regimes have loads around or above 1 (S0331 ρ_UL 0.792→1.122; S0798 ρ_gpu 1.079 near; the full grid ρ_gpu 1.079–2.157), and each session lasts 4 s.
   - With ρ > 1 the queue grows without bound. Are the "frames on time" at the overloaded option only the first frames of each session, before the queue builds up?
   - Rerun S0331 and S0798 (both options, the same seeds as the holdout if recorded) with sessions of 4 s, 16 s and 64 s, and report the on-time frames per second and the regret for each length.
   - State whether each regret survives longer sessions.
4. **Range validity.**
   - Is each range used (XR deadline 20 ms with far RTT ≥ 20 ms, GPU service profiles, ρ values above 1) sourced in `SOURCES.md` with a locator?
   - Why does the full grid cover only ρ_gpu ≥ 1.079? Was that the declared design or a bug in mapping the grid to the parameters?
   - Is the XR saturation (342/342 regimes with 0 frames on time on all arms) a property of the system or of the benchmark ranges?
5. **The R² = 0.907 claim:** recompute the out-of-fold R² of the miss error on bins of ρ_radio × ρ_gpu from `results/arms.csv`. Does it remain when regimes with ρ ≥ 1 are excluded?
6. Recompute every `PHENOMENA.csv` value from `results/arms.csv`: MATCH, MISMATCH (with your value), or NOT RECOMPUTABLE.
7. Give each row your own label: likely real, likely artifact (transient, overload, range, simulator default, tiny n), or unresolved.

## Output `R3/REVIEW.md` (Vietnamese, short)
- one table (claim, D3 value, your value, label);
- the transient result with its session-length table;
- the range findings;
- one paragraph: what in D3 can be carried into the merged phenomena list, and what cannot.

Final message in Vietnamese: at most 10 lines.
