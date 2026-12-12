# Codex brief R6: independent review of X1 (R-slot v2 and reruns), 11/12/2026

From Claude for Doan Van Tai. You did not produce X1. Read first:
- `briefs/COMMON.md`, `briefs/X1_reference_v2.md`;
- `X1/CHOICES.md`, `X1/REPORT.md`;
- `G2/CRITIQUE.md` and `G2/CLAUDE_CHECK.md`.

Lane folders:
- scratch: `~/papers/r2/p3e2/R6/`;
- report: `~/brainstorm_idea/r2/reports/2026-12-11_p3_e2/R6/`.

Everything else is read-only. Laptop only, at most 6 workers; keep any replay under 20 minutes of wall time.

## 1. Integrity and lock order
- Run `sha256sum -c` on X1's manifests.
- Check that `CHOICES.md`, its sha256 and the projection predate the first sweep output.
- Check that every planned unit appears exactly once, including the 96 units finished on the laptop after the GCP CPU cap stopped the pool.
- Check how the cap stop was handled: was any unit dropped, rerun or chosen by outcome?

## 2. Engine v2 against the brief
Read `~/papers/r2/p3e2/X1/slot.cc` against the D3c original (`diff`). With file:line, check:
- HARQ:
  - the process counts;
  - max retransmissions;
  - Bernoulli 0.1 on every transmission;
  - adaptive retransmission that waits for enough PRBs instead of dropping;
  - specifically, that a retransmission no longer fails on the TDD special slot (see `G2/CLAUDE_CHECK.md`);
  - new data on free processes.
- The GPU drop rule.
- That all toggles off gives v1 behaviour.

Rerun the bit-exact V0 check on one cell, and the residual-loss unit test with a seed you choose.

## 3. Recompute the headline numbers from raw outputs
For M1 (AR110, S0331), M2 (S0599 and S0959 across variants and the ρ_gpu slice), M3 (S0583), M5 (A030060) and the site-regret maximum:
- the value per variant and its class;
- MATCH or MISMATCH, with your number.

Replay at least one M2 case under H and under S, from scratch, with the recorded seeds.

## 4. Remaining departures of v2 from 3GPP and production servers
For each point G2 raised that Claude did not check, say true or false with file:line in the **v2** engine, and whether it could change the X1 conclusions:
- shared UL/DL MCS;
- SR→BSR→PUSCH timing without a DCI slot;
- bytes of a lost frame still being sent;
- GPU trace wrap;
- XR and gaming using AR YOLO service times;
- the PF average updated on unusable slots.

## Output
- `R6/REVIEW.md` (Vietnamese): claim / X1 / R6 / label tables, then the list of departures with severity;
- the scripts and logs used;
- the final message in Vietnamese.
