# Brief M6 · E3 screening run design (Codex)

Read `briefs/COMMON.md` (including the provenance line), `PROBLEM_v2.md`, `M5_v2/REPORT.md`, `M5_v2/RUNPLAN.md` and `M5_v2/runs/e3.py`. Output folder: `M6_screen/` (create it). Do not modify `M5_v2/`: import its package read-only (for example by adding `../M5_v2` to `sys.path`) so that the reviewed code is the code that runs. A separate read-only review of M5 (RV-M5) runs in parallel; if it finds a bug that affects the screening, Claude will ask for a fix afterwards.

## Why
The full E3 manifest (12,132 cells, about 433 h on 32 vCPU) is too large. The pilot also showed that an episode holds about 10 protected frames and that a cutover changes at most one or two of them, so a whole-episode met share mostly measures load. The screening below measures the cutover itself.

## Metric (cutover window)
- Window frames: protected frames released in [t_c − D, t_c + W], with D the frame deadline and W = 200 ms (state the frame count this gives per configuration). Also report W = 100 ms as a sensitivity.
- Per seed and policy: frames lost to the cutover = (met window frames in the control run) − (met window frames in the cutover run), same seed, channel, load and competitors. Competitor frames met in the same window are reported beside it.
- Per scenario: mean frames lost per cutover for the best policy of each information level, and for the oracle at the competitor count that policy reached (frontier oracle, MILP when solved, otherwise labeled bound). Recoverable headroom = (frames lost by the best I1 policy − frames lost under the oracle), in frames and in points of window frames.

## Reduced grid
- The three M2 configurations, PDB clock (deadline from gNB arrival), HARQ off.
- Generators at their nominal sourced values plus one stress value each where a source gives a range: G1 nominal path pair and the largest sourced difference; G2 nominal and the longest sourced overlap; G3 7 ms (EdgeWarp pre-sync) and 159 ms (EdgeWarp baseline upper value); G4 nominal; G5 ratio 2 and 3 (TR 38.838); G6 5 ms and 20 ms. Use the values already in `M5_v2/p3m/mechanisms.py` and `M2_params/params.yaml`, and list them.
- Loads 0.7, 0.9, 1.0, 1.1; competitors 1 and 4.
- 10 test seeds per cell. Knobs fixed from the E2 train selection or from defaults, stated per policy (no per-cell tuning in screening).
- Policies: per level the best two of E2 v2 (I0: EXP-rule and srsRAN-style PF with head-of-line/PDB weight if implemented, otherwise PF; I0+C: priority lending with the 50% donor floor; I1: shed and EDF-drop; I2: PLAN-MPC with the mean-rate forecast and 2 ms signaling delay; E: the best edge-only variant), plus the frontier oracle.

## Tasks
1. `M6_screen/screen.py` with manifest, sharding, resume-safe one-file-per-cell output, and an aggregator `aggregate.py` producing `screen_summary.csv` and `screen_summary.md` (per cell: window frames, frames lost per level and oracle, recoverable headroom, frame-loss causes: source expiry, RAN queue, channel).
2. Tests: control and cutover runs differ only by the cutover (diff the inputs); window selection; aggregator recomputes from raw.
3. Pilot locally on four cells including the heaviest; measure CPU-seconds per cell. Write `M6_screen/RUNPLAN.md`: exact command for a 32-vCPU VM, shards and workers, projected CPU-seconds and wall time. Target under 2 hours wall on 32 vCPU; if the grid exceeds that, reduce seeds to 6 before dropping any generator or load, and say so.
4. `M6_screen/REPORT.md` in Vietnamese with the pilot results and the run plan. Do not run the full screening.
