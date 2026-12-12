# Codex brief R11: independent review of P1 (existing policies vs the hindsight benchmark; shared edge GPU), 11/12/2026

From Claude for Doan Van Tai. You did not produce P1. Read first:
- `briefs/COMMON.md`, `briefs/P1_policies_gap.md`;
- `P1/CHOICES.md` (check its sha256 against `P1/CHOICES.sha256`), `P1/IMPLEMENTATION.md`, `P1/CLAUDE_NOTE.md`, `P1/RESUME.md`, `P1/REPORT.md`;
- `T0/CHOICES.md` and `R9/REVIEW.md` for the replay semantics.

Lane folders:
- scratch: `~/papers/r2/p3tr/R11/` (copy whatever you need from `~/papers/r2/p3tr/P1/` and `~/papers/r2/p3tr/T0/`, which are read-only);
- report: `~/brainstorm_idea/r2/reports/2026-12-11_p3_transient/R11/`.

Laptop only, at most 4 workers, every step under 20 minutes of wall time. Keep failed outputs. Do not edit P1's files.

## Claude's first check (11/12 17:25), to confirm or refute
From P1's Table A1 and T0's `replay_runs/*.csv`:
1. The two "best existing" policies by miss count, R1 and R2 (GCC), send at about the lowest rung: mean rung 2.0–2.8 Mbps, Q 1.95–2.73 Mbps, on the test traces and also on the stationary-good controls (Q 7.99 → 2.72 and 2.06 Mbps). T0's static policies at the 2 Mbps rung give: driving fixed 1,186 / drop-stale 1,099 misses, weak-signal 714 / 536. So drop-stale at a fixed 2 Mbps seems to match or beat the best adaptive policy at the same quality, and "gap closed" on misses alone rewards dropping quality.
2. Every policy that keeps quality near 8 Mbps does far worse than fixed 8 Mbps (A): on driving, A 3.5% vs N10 36.8%, N100 46.9%, R3 31.4%, R4-proxy 14.3%, R4-proxy+B 83.2%, R5 39.4%, L 31.0%. A now-cast with exact recent capacity doing 13× worse than a fixed rate is suspicious.

## 1. Integrity
- `sha256sum -c` on P1's three manifests; CHOICES lock before the first outcome (mtimes, logs); the R3 correction is recorded as post-outcome and both versions are kept.

## 2. Is the "best existing policy" just a low static rate?
- Build one miss-vs-Q table per recording (30 FPS, D = 100 ms) with every P1 policy plus T0's static A and B at caps 2, 4 and 8 Mbps and C at caps 2, 4 and 8 (from T0's raw outputs; recompute them, do not copy).
- Mark the Pareto front (fewer misses and higher Q). Say which adaptive policies lie on it, and which are dominated by a static rung.
- Report the gap at matched quality: for each adaptive policy, compare with the static policy or C at the nearest Q.
- Explain from the code (file:line) why R1 and R2 settle at the lowest rung on the stationary-good controls, where capacity is high. Is it the estimator (for example ACK timing vs backlog ticks, light-epoch service after restarts, the startup rung), the β factor, the ladder mapping, or a bug? Check R1 against the dash.js ThroughputRule it cites, and R2 against GCC-02, on a constant-capacity link and on a 60-s stationary-good segment.

## 3. Why do the quality-keeping policies fail?
For N100 and N10 on T-Mobile driving, R4-proxy and R4-proxy+B on driving, R5 and L on driving:
- split their misses into skipped, dropped (stale or overwritten) and sent-but-late;
- for a random sample of 30 missed frames each (record the seed), trace the decision and the service the frame actually got: estimated capacity at decision time, rung, backlog, epoch restarts, light vs heavy PDOs used;
- say for each whether the cause is a code bug, an information-model mismatch (for example now-cast capacity read from heavy PDOs while the frame is served in a light epoch after a restart), a real behaviour of the policy as its source defines it, or not known.
- Check specifically why adding B to R4-proxy raises driving misses from 14.3% to 83.2%, and why N_w is worse than B in 11/16 cells.
- If you find a bug, do not fix P1. Write a minimal patch in your scratch folder, rerun only the affected primary cells there, and report both numbers.

## 4. Recompute the headlines
With your own code from the raw outputs: Table A1 rows for A, B, R1-1000(+B), R2, N100, N500, C, C+ on the two test traces; the C+ late-send counts; the residual split (in-dip, zero PDO, dips shorter than the reaction time) for driving. Label each MATCH or MISMATCH with both numbers.

## 5. Part B
- Recompute the externality at ρ = 0.8, driving, for send-all + FIFO and send-all + SMEC-style EDF, and R1 + EDF.
- The externality compares "good UE alone" with "good UE + mobile UE", so it includes the GPU load rising from about 0.4 to 0.8. Say how much of it the load alone could explain. Report the good UE's miss when alone and when paired, per server policy.
- Explain the 37.18% miss of the good UE **alone** under L + FIFO at driving ρ = 0.8 (vs 0.72% under R1). Is it the deadline budget (UL + GPU + DL base delays against D = 100 ms), the L rule, or a bug? Show the delay budget of the good tile (base UL, base DL, service).
- Check the burst definition and the 200-ms window counts on two tiles.
- Check the priority-inversion counts on one tile by hand.

## Output
- `R11/REVIEW.md` (Vietnamese), with:
  - one table per part (claim, P1 value, R11 value, label);
  - the Pareto table of part 2;
  - the cause of each failure in part 3 (bug / information model / real behaviour / not known);
  - what most needs correction in P1's report;
  - a one-paragraph judgement: does P1 support "existing policies leave a real gap in the non-stable traces", and at what quality?
- scripts, logs and `SHA256SUMS`;
- the final message in Vietnamese, with CPU-s and wall time.
