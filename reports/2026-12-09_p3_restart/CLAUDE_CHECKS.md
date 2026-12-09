# Claude's checks of agent outputs, restart 09/12/2026

Each line: what was checked, against which source, result.

## V_BASE (Codex, finished 10:46) and R_RESYNC (Codex, finished 10:47)
- ReSync lab downtime Cold 3.24/4.99/7.01 s and ReSync 0.24 s: ReSync PDF text lines ~721–725 (§V-C). CONFIRMED.
- ReSync fixed 172 ms for final input replay and handover: PDF line ~803 (§V-C). CONFIRMED.
- CSM average downtime below 12 ms for snake and Minetest, VM migration no less than 64 ms: CSM PDF line ~601–602 (§V). CONFIRMED. Abstract says "< 14 ms". Both numbers exist; use the one matching the condition.
- CSM SSIM threshold 0.85: CSM PDF lines ~698–708. CONFIRMED.
- EdgeWarp Fig. 13 text, 3 MB state, 50 updates/s per dynamic object, 2.9× better median blocking at 20% dynamic, 1.7× at 100%: EdgeWarp PDF lines ~648–668 (§6.5.2). CONFIRMED.
- Pallas multi-user numbers (worst-user SIT 237 → 283 → 359 ms for K = 1, 3, 4; ctHO 442–507 ms; resident P99 ITL 84.67 → 104.15 ms; joint allocation outside scope): Pallas raw text lines ~2070–2110, 2280–2305, 915–925 (§4.2, §6.4). CONFIRMED.
- ctHO is itself multi-UE (worst-user handover delay, backhaul schedule plus prefill length, globally optimal step-wise solution): arXiv 2603.28018v1 abstract and §III. CONFIRMED. ImpactHO 98.2–99.5% of a clairvoyant bound, default 20 Gb/s, ≥50 Gb/s makes allocation trivial: arXiv 2608.10545v1 abstract and §V. CONFIRMED.

## Consequences to carry into the ladder check
- The L4 EdgeWarp arm as briefed (static part before, dynamic part at handover) gives no proactive gain at 100% dynamic share, but EdgeWarp reports 1.7× there (Fig. 13) and 0.04 ms for EMP 0.46 MB at 100% (Table 5). The calibration fits Table 4 only (3/3 rows in sample). Fig. 13 ratios are an out-of-sample check that the ladder must pass or explain before the EdgeWarp arm is called faithful.
- "Used as a baseline by another paper" cannot be met by the newest methods (CSM, EdgeWarp, ReSync) because no later evaluation exists yet (V_BASE, R_RESYNC searches). For them the fairness criterion is peer-reviewed venue plus faithful implementation; the used-by criterion applies to the older rungs (no migration, cold, pre-copy, MOSE).
- Rungs to add from V_BASE: "follow me" (always migrate) next to no migration (Liu et al., §5.3), post-copy as a sensitivity (ReSync Fig. 16). DAPS and conditional handover are radio-side alternatives; whether they enter the ladder is open (they change the radio model, not the migration).

## V_LADDER (independent Codex review, finished 11:19) and L_FIX run 2 (finished about 11:24)
- Claude confirmed finding M04 in the code: `hint_correct` is one uniform draw per seed (`mobility.py`, `np.random.default_rng(seed + 103001)`), shared across cells. The 20 test seeds all draw below 0.81, so every hint in the planned decision run would have been correct. Fixed in L_FIX3 by evaluating both branches and weighting by Fig. 9 accuracy.
- C01 (oracle beaten by a feasible early commit, +1 frame) and M01 (tuning budget 8/24/40) accepted. L_FIX3 makes the oracle exact on the slot grid or reports an upper bound, and gives each published arm 24 configurations.
- M02 decision: L4 keeps EdgeWarp's calibrated store path (Table 4 measures that system); ablation `L1-ew` separates store from proactive sync.
- L_FIX run 2 reported radio array hashes differ between local v1 and VM v2 (0/84) while L0 scores match 1,344/1,344. All decision runs stay on the VM so they are mutually consistent; this is noted, not fixed.
- L_FIX run 2 pilot v2 (3 CarMap cells, 6 HO): best published 300/441, copy-based oracle 310/441. Superseded by pilot_v3 after the review fixes.

## S_GEMINI survey (Gemini Neon xhigh, finished 11:24; file `S_gemini/gemini_out.md`, see `S_gemini/NOTE_RUNS.md`)
24 papers (17 peer-reviewed, 7 preprints). Claude spot-checked five claims against the PDFs, all consistent:
- EdgeWarp baseline is very close to EdgeWarp when the hint is under 10 ms (EdgeWarp text near Fig. 12). CONFIRMED.
- ReSync total migration time 40–48% longer than Cold (ReSync §V-C, text line ~733). CONFIRMED.
- ImpactHO comparable to baselines at 4K context, Table II row 4K 300/211/229 (proposed 229 vs Hybrid 211, about 8.5% worse). CONFIRMED.
- ctHO: no-HO has smaller delay when D_bs < 375 m (ctHO text line ~447). CONFIRMED.
- Pallas baselines are Detour, Full-Copy, Recomputation and ctHO (Pallas §5, text line ~1115); Llumnix and ServerlessLLM are the origins cited for Full-Copy and Recomputation, not separate arms. PARTLY (wording).
Gemini reports deleting three HTML stubs and one out-of-scope arXiv PDF from its own temp folder `pdf_tmp/`. Counts in the synthesis (classes per paper, margins) are Gemini's and not recounted by Claude.

## V_MERGE (independent Codex review of the merged code, finished 12:56) and H_SPLIT (12:56)
- C01 CONFIRMED by Claude in code: `coupling.py` builds `prefix` as the padded cumulative sum, so `interval_bytes(prefix, s, d)` covers slots s..d−1, while the scorer counts `completed <= deadline` (`coupling.py` near line 226). The solo bound and `latest_ingress` therefore miss the deadline slot and can be below a replayed score.
- Decision: the first decision run (launched 12:11, code.sha256 5877d0ac) was stopped at 12:57 after 39/324 main cells, before any test outcome was read (only per-cell CPU-s lines in the log were seen). Partial output kept unread on the VM as `gcp/runs/aborted_decision_v4_main_carmap/`. Reason: C01 can crash a cell (pool exception ends the whole run) and biases oracle certificates, and M03 (asymmetric per-round cost) changes baseline scores, which needs a rerun anyway.
- H_SPLIT on pilot v4 (2 seeds, descriptive): W200 CarMap main gap T→O 7.704/6 HO splits into tuning 0.17, per-episode configuration choice 0.95, branch knowledge 0.09, extra commit/hold menu 0.07 frames/HO. Note from V_MERGE N02: T (runner best published) picks the arm on test, so a train-selected row is added in L_FIX4.
- Operational note: per-cell CPU-s under 30 workers was about 1,000–1,600 s (carmap23 cells), about 2× the 7-worker pilot, because 32 vCPU are 16 cores × 2 threads.

## L_FIX4 (Codex, 13:06–13:26)
- 160/160 tests, recount 72,576/72,576, rescore 2,352/2,352 (Codex's own checks, pilot seeds only).
- Claude found one wrong choice, caused by Claude's brief: L5 checkpoint/restore set to about 180/170 ms from ReSync's Deepface bars (archive about 190 MB, `ARMS.md` line 35, `resync_slot.py` line 14), while every other arm pays the per-application calibrated Cold model and the ladder states are 0.46–5.4 MB. L5 fell from 291.053 to 177.188/441 (CarMap main W200). Corrected in L_FIX4B: main L5 on the shared calibrated basis, Deepface values as a sensitivity row.
- Pilot v5 W200 CarMap main: train-selected best published is L4 at 298.328/441, feasible oracle 309.787, bound 312.858 (gap 11.459/6 and 14.530/6). Exact certificates 32/56 after the C01 fix (44/56 before).

## L_FIX4B (Codex, 13:27–13:49) and decision run v5 launch
- Code diff against `ladder_fix4_done/` is limited to 4 files. `resync_slot.py` now takes `phase_ms` as a parameter (default `None`, meaning the calibrated overhead `model.overhead_ms` split in half between checkpoint and restore, near line 110). `ladder.py` passes `MEASURED_PHASE_MS` only for `L5-deepface-phase` and `L5-coord` (near line 231). Main L5 therefore pays one full calibrated overhead per migration, the same total that L2/L3 pay per round (`round_overhead`, `ladder.py` near line 145). CONFIRMED in code.
- `L5-coord` keeps the Deepface phases. It is a sensitivity row outside the ranking and both oracles, so this only makes that row pessimistic. Noted, not changed.
- Pilot v5b W200 CarMap main: L5 291.617/441 (was 177.188 in v5), train-selected best published still L4 298.328, both oracles 309.787, bound 312.858. Main-panel baseline and oracle numbers are unchanged from v5, as expected (L4 was already the train pick in 3/3 CarMap main cells).
- Codex reports it tried a final review through the Claude CLI twice and both timed out (2 headless calls, within the limit of 3).
- Manifest `gcp/code.sha256` = 83c2b608… verified locally (72/72 OK) and on the VM (MANIFEST_OK). `pipeline_ladder.sh` 2428b32a identical on both sides.
- Decision run v5 launched 15:45 local with `gcp/run_decision_chain3.sh` (1f00c091): `decision_v5_main_carmap` (cap 34,000 s), then `decision_v5_sensitivity` if main exits rc=0 with a valid checksum (overall cap 72,000 s), then poweroff. VM tests 131/131 passed in the pipeline log before the runner started. The aborted v4 folder stays unread.

## M1_SELECT (Codex, 16:01–16:35)
- Checked in `methods/M1_select/artifacts/results/differences.csv`: explore W200 CarMap main (sourced_profiles, 60 HO, seeds 58000–58019) `E_r − T` +0.689 frame/HO, CI [0.305; 1.074], 13 wins 47 ties. Every causal selector and the frozen median rule give 0.000 there (60/60 ties). Over all 140 explore HO the frozen rule gives +0.0178, all from EMP (L1-ew in the wrong branch). CONFIRMED.
- Cross-cell (LOCO) on CarMap main: global static +0.132 [−0.217; 0.481], parity within the CI on 3 cells only. In sensitivity, transfer variants lose up to −8.04 frame/HO (SimApp), so tuning-free transfer fails where cells differ.
- Label for per-HO selection on hint snapshots: TỆ (M1's own label, Claude agrees on these 7 cells). Not dropped yet: M1B_DIAG launched 16:36 (PID 42379) to find which information decides the 13 winning HO and whether causal radio history predicts it.
