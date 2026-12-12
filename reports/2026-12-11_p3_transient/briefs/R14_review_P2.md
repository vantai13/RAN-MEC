# Codex brief R14: independent review of P2 (shared-GPU burst externality), 11/12/2026

From Claude for Doan Van Tai. You did not produce P2. Read first:
- `briefs/COMMON.md`, `briefs/P2_burst_check.md`;
- `P2/CHOICES.md` (check its sha256 and that it predates the first outcome), `P2/REPORT.md`;
- `R11/REVIEW.md` §3 and §5, `P1/REPORT.md` Part B.

Lane folders:
- scratch: `~/papers/r2/p3tr/R14/` (copy what you need from `~/papers/r2/p3tr/P2/`, `P1/`, `R11/`; those are read-only);
- report: `~/brainstorm_idea/r2/reports/2026-12-11_p3_transient/R14/`.

Laptop only, at most 4 workers, every step under 20 minutes. Keep failed outputs. Do not edit P2's files.

## 1. Integrity
`sha256sum -c` on P2's manifests; lock order (CHOICES before the first outcome, from mtimes and logs).

## 2. The uplink models
- Read the U1 code (time-varying base) and say exactly what it does: which base series, how it is interpolated, how light vs heavy PDOs are chosen, how FIFO order is kept. Does it match `P2/CHOICES.md`? Is any part of the epoch rule still in U1 (for example light PDOs after a restart)?
- On two driving tiles, recompute per-frame uplink delivery times for U1 with your own implementation of the written definition, and compare (share differing > 1 ms, max difference).

## 3. Recompute the headlines
With your own GPU scheduler code from P2's raw uplink outputs, recompute at driving, ρ_GPU = 0.8, U1:
- alone, paired, C-load, externality and remainder for send-all × {FIFO, expired-drop, SMEC-EDF, priority, round-robin}, and for B × FIFO;
- the mobile miss and Q in each;
- total on-time frames.

Label each MATCH or MISMATCH with both values. Also recompute the U0/U1/U2 remainders for send-all + FIFO and send-all + EDF.

## 4. The controls
- **C-smooth** moves 1,886 mobile arrivals that were late on the uplink to before their deadline. That changes the mobile UE's own outcome as well as the arrival shape. Say how much of C-smooth's "100% removal" could come from this, for example by recomputing C-smooth with every frame that was late on the uplink kept late (arrival unchanged or dropped), and report the result.
- **C-respace:** check on one tile by hand that arrivals are re-spaced as written and load is equal.
- **C-load:** check that its offered load matches the paired case on every tile.

## 5. Burst origin
Recompute the burst-origin counts for driving, send-all, ρ = 0.8, U0 and U1, from the raw. Explain why 0 bursts fall in epochs with base > 100 ms while R11 found 263–392 ms epochs (different policies? different tiles?). Check the "neither" class on 10 random bursts (record the seed): what precedes them?

## 6. Judgement
Say in one paragraph whether P2 supports: "the burst externality is not an epoch artifact; a single simple rule at the UE (drop stale) or the server (expired-drop, EDF, priority, round-robin) removes most of it, leaving about 0.2–0.3 pp". Name what most needs correction in P2's report.

## Output
- `R14/REVIEW.md` (Vietnamese), one table per part (claim, P2 value, R14 value, label);
- scripts, logs and `SHA256SUMS`;
- the final message in Vietnamese, with CPU-s and wall time.
