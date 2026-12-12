# Codex brief R5: independent review of lane D3c (coverage grid, 64 s sessions), 11/12/2026

From Claude for Doan Van Tai. You did not produce these results. Review them independently. **Read-only** on everything except your own folder `R5/` (this round folder), where you write `R5/REVIEW.md`, your scripts and logs. If you rerun the simulator, copy it into `R5/` first. Laptop only, at most 4 processes and 25 minutes of reruns in total. The GCP VM is stopped and must stay stopped; do not use Kaggle or Colab. Review R4 (lane D3b) is running: do not touch its folder. Do not call the `claude` CLI.

Inputs: `D3c/REPORT.md`, `D3c/PHENOMENA.csv`, `D3c/CHOICES.md`, `D3c/CHOICES.addendum.2026-12-11.md`, `D3c/CLAUDE_NOTE.md`, `D3c/codex_last.md`; code and results in `~/papers/r2/p3disc/D3c/` (`results/grid_cov.csv`, `results/design_cov.csv`, `results/manifest.csv`, `logs/`, `SHA256SUMS`); D3 `SOURCES.md`; reviews `R3/REVIEW.md` and `briefs/D3c_coverage_grid.md`.

## Checks
1. **Integrity:** `sha256sum -c` on both SHA256SUMS; 288 IDs, 147 feasible, each feasible cell exactly once; the cross-server checks.
2. **Timing:**
   - `CHOICES.md`, the addendum and their hashes against the first outcome in the logs;
   - was the infeasibility rule (141 cells) fixed before outcomes?
   - list every change made after outcomes were seen.
3. **Coverage:**
   - Which (app, ρ_radio, ρ_gpu) cells are infeasible, and why? The GPU profile and FPS were fixed at D3 values, so ρ_gpu could not go low.
   - Draw the map of covered and missing cells.
   - Is the D3 gap "only overloaded near GPU for gaming" still there? Say so plainly.
4. **Recompute from `grid_cov.csv`** with your own script: the AR quality regret of 21.14 frames/s (CI 20.86–21.40) at ρ_UL 1.10; on-time 1.94 vs 23.08 frames/s; the onset at ρ = 0.90; the site regret of 0.161; the low-load cell 0.30/0.60 (0% predicted against 37.83% measured, UL loss 14,034 of 14,526 misses); gaming 35/35 zero regret; XR 47,145/1,474,560. Label each MATCH, MISMATCH (with your value) or NOT RECOMPUTABLE.
   - Check the realized ρ against the targets (±0.01) for the cells used in claims.
5. **HARQ assumption (most important).**
   - The simulator uses BLER 0.1 with **one** HARQ retry after 4 ms, and frame loss when a TB fails.
   - Find what NR allows and what is typical, with locators: maximum HARQ retransmissions as configured by RRC, RLC AM recovery, and what papers on XR/AR over NR assume.
   - Rerun on the laptop the low-load cell (0.30/0.60), the onset cell at ρ_UL 0.90, and the peak cell at ρ_UL 1.10, with (a) up to 3 HARQ retries, and (b) BLER 0.1 with retries until success. Same seeds, fewer sessions if needed for time (declare how many).
   - For each cell, report the miss share and the regret under each variant.
   - Say which D3c claims survive a realistic HARQ setting.
6. **XR:** is the PDB 10 ms (TR 38.838 §5.1.1.3, Table 5.3.1-1) applied to the matching segment (gNB→UE)? Are the denominators right?

## Output `R5/REVIEW.md` (Vietnamese, short)
- one table (claim, D3c value, your value, label);
- the coverage map;
- the HARQ sensitivity table with sources;
- one paragraph: what in D3c can be carried into the merged phenomena list, and what cannot.

Final message in Vietnamese: at most 10 lines.
