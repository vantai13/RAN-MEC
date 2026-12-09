# Brief L5_RESYNC · ReSync-slot arm, built in parallel and merged later (direction B)

From Claude to Codex, 09/12/2026. Working directory: `/home/vantai/brainstorm_idea/r2/reports/2026-12-09_p3_restart/ladder_l5/` (create it by copying `../ladder_v1_pilot/code` and `../ladder_v1_pilot/tests` into it). Local Python: `/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_math/M10_v23/.venv/bin/python3`, `R1A_M10_INPUTS=/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_math`, `PYTHONPATH=<ladder_l5>/code`. Network on for ssh to GCP and lookups.

## Context
The ladder for handover-coupled XR/AR state migration has L0 no migration, L1 reactive cold, L2 pre-copy, L3 MOSE, L4 EdgeWarp, REF static and a copy-based oracle (`../ladder_v1_pilot/`, report `REPORT_PILOT.md`). Another job (L_FIX) is now changing the EdgeWarp model and the pipeline in `../ladder/`. Your job builds the newest rung, L5 ReSync (IEEE TMC 25(11) 2026, DOI 10.1109/TMC.2026.3716750), in a separate copy so the two jobs never write the same files. Claude merges afterwards. The comparison will be read stage by stage (easy rungs, MOSE, EdgeWarp, then ReSync), so L5 must plug into the same scorer and the same oracle.

## Hard rules
- Do not commit. Write only inside `ladder_l5/` locally and `~/p3restart/ladder_l5/` on the VM. Never edit `../ladder/`, `../ladder_v1_pilot/`, `../resync_spec/`. Do not open `../CLAUDE_VIEW.md` or `../D_gemini/`.
- **Compute on GCP** (the author's laptop is in use). Locally only syntax checks and single tests under about 30 s CPU. Everything else on the VM: `ssh dt4n-gcp`, Python `~/p3math/M10_v23/.venv/bin/python3` (3.10, numpy 2.5.3, scipy 1.18.1), `R1A_M10_INPUTS=~/p3math`. Up to two other jobs share the VM, so use at most 6 worker processes. No sudo, poweroff or resize. rsync both ways and compare checksums.
- Seeds: train 18000–18009, pilot 88100–88101. Do not run test seeds 88000–88019. Never 68000–68999 or 38000–38999.
- Every statement about the paper carries a location. Label every modelling assumption. Never "novel" or "first". Report in Vietnamese: no dash used as punctuation, no ";", no ":" in the middle of a sentence, no "chứ không phải". Numbers with denominators.

## Read first
`../resync_spec/RESYNC_SPEC.md` (section "Đặc tả slot đề xuất" and "Thứ tự thực thi"), `../resync_spec/PLACEMENT.md`, the ReSync PDF `/home/vantai/papers/r2/p3restart/paywalled/ReSync_Coordinated_Live-Migration_for_Stateful_Containers_in_Mobile_Edge_Computing.pdf` (§III-A to §III-E, Algorithm 1, §V-C, §V-D, Table IV), and in the copied code `p3m/ladder.py` (`resync_plan` stub, `arm_plan`, `oracle_menu`, `choose_oracle`), `p3m/mobility.py` (`Plan`, `edge_departures`, cohort), `p3m/coupling.py`, `runs/ladder.py`.

## Tasks
1. **L5 ReSync-slot** in a new module `code/p3m/resync_slot.py`, called from `resync_plan`:
   - START on the shared mobility hint (same information as EdgeWarp). If the handover or RLF comes before the hint, start reactively at the handover.
   - Freeze at checkpoint, archive (state size of the profile) on the shared link, target container creation in parallel, restore, then FIFO forwarding of inputs on the same link and replay at the target with a declared capacity. Ready when caught up. At the handover drain the remaining inputs and switch.
   - Inputs: the model's own uplink frames and state updates as the input stream with their byte sizes. Replay capacity μ as a declared multiple of the input rate, μ/λ ∈ {1.5, 3, 10}. This is an assumption (the paper gives no replay rate for XR inputs); label it and keep μ as a knob tuned with the shared rule on train seeds like every other arm's knobs.
   - Wrong hint: wasted archive and FIFO bytes counted once, fallback to L1 at the handover.
   - Every cost the model has is paid: duplicated bytes on the link, the early freeze, the final drain.
   - ReSync's own coordinator trigger (Algorithm 1, Table IV values) as a separate sensitivity arm `L5-coord`, not in the main ranking.
2. **Two breaks.** ReSync has an early freeze at checkpoint and a final break at the handover. If the scorer accepts only one break, extend it minimally so frames released during either break are handled correctly, and keep the old behaviour bit-identical for every other arm (test it on the pilot raw of `../ladder_v1_pilot/`: L0–L4 and REF outcomes unchanged). List every shared function you touched in `MERGE.md` with the diff, so Claude can merge it into the L_FIX version.
3. **Oracle.** Add every L5 plan (all μ values) to the oracle candidate set. Keep the per-episode assertion that the oracle is at least every arm. If an L5 plan cannot be represented in the scorer, say so and report it beside the oracle, never above it silently.
4. **Tests on the VM:** zero input rate gives archive-only behaviour; μ → ∞ leaves no replay backlog; wrong hint falls back to L1 with wasted bytes counted once; other arms bit-identical to v1; oracle ≥ every arm including L5; common random numbers across arms.
5. **Pilot on the VM** on the same 7 cells and pilot seeds as `../ladder_v1_pilot/`, with the v1 EdgeWarp model (L_FIX's new model is merged later). Report L5 next to L0–L4, REF and the oracle, stage by stage, in frames per handover with denominators, plus blocking, early freeze, inter-edge MB and wasted MB per arm. Time it and give CPU-s per episode for L5.

## Outputs in `ladder_l5/`
`code/`, `tests/`, `pilot/` (raw and summary), `MERGE.md`, `ARM_L5.md` (what L5 does, knobs, run-time information, file:line, assumptions with labels, paper locations), and `REPORT_L5.md` in Vietnamese whose first line is exactly `**Người thực hiện** Codex (job L5_RESYNC, theo brief do Claude soạn). Tác giả chưa đọc.`

## Final message
In Vietnamese: how L5 was built and what is assumed, the bit-identity check, the pilot table stage by stage with L5, whether L5 beats the copy-based oracle anywhere and why, CPU-s per episode, and the merge notes.
