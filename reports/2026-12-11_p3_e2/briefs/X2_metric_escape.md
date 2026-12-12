# Codex brief X2: decision metric and simple escape, rescored on saved outputs, 11/12/2026

From Claude for Doan Van Tai. Read first:
- `briefs/COMMON.md`;
- the discovery `REPORT.md`;
- `../2026-12-11_p3_discovery/D3/CHOICES.md` (model equations, decisions, regret);
- `../2026-12-11_p3_discovery/R3/REVIEW.md`.

Lane folders:
- code and raw: `~/papers/r2/p3e2/X2/`;
- report: `~/brainstorm_idea/r2/reports/2026-12-11_p3_e2/X2/`.

**No new simulation.** Laptop only.

## Inputs (read-only)
- `~/papers/r2/p3disc/D3/results/arms.csv` (4 s, 1,024 Sobol + 81 grid);
- `~/papers/r2/p3disc/D3b/results/arms_long.csv` (16 and 64 s);
- `~/papers/r2/p3disc/D3c/results/arms_cov.csv` and `grid_cov.csv` (64 s coverage grid);
- the session checkpoints in the same folders, for bootstrap CIs;
- later, `~/papers/r2/p3e2/X1/results/arms_v2.csv` (lane X1, reference v2), once `READY_FOR_X2` exists there.

## Questions
1. **Is the quality decision degenerate under the D3 metric?** The reference picks the tier with the most frames on time per second (ties to high), so quality has no value. Count, per dataset and app, the regimes where "always the lowest tier" is optimal or tied within the paired CI, and its regret elsewhere.
2. **Where is M-common wrong under an SLO metric?** The reference picks the highest tier whose reference miss share is at most q; if no tier qualifies, the regime is "infeasible".
   - Find a sourced q for each app class, with a locator. For XR, for example, TR 38.838 counts a UE as satisfied when ≥ 99% of packets meet the PDB. For AR and cloud gaming, use the SMEC paper or another primary source.
   - Also report q ∈ {1%, 5%, 10%} as a sensitivity, declared before scoring.
   - Use the point estimate, and also the conservative rule (upper 95% bound ≤ q).
   - Error classes of a model's choice:
     - optimistic: picks a tier the reference rejects;
     - pessimistic: picks a lower tier than the reference allows;
     - infeasible not flagged: says a tier meets the deadline when none does;
     - false infeasible.

   Report each class's count and share, by app and by load band of the high tier's ρ_UL (< 0.7, 0.7–0.9, 0.9–1.0, > 1.0) and of ρ_gpu.
3. **Do textbook escapes remove the errors?** Use the same inputs as M-common and no parameters fitted on outcomes. Write the equations and sources in `CHOICES.md` before scoring.
   - Q0: M-common exactly as D3 (check that it reproduces D3's `quality_m` and `site_m` on every row).
   - Q1: M-common plus a queue for the uplink and downlink radio stages, using the model's own service rate (M/M/1, M/D/1, or Kingman's M/G/1 approximation with the frame-size CV; choose one main form and state its source). Mean check.
   - Q2: Q1 with a percentile check (P95 of the end-to-end delay ≤ deadline, using a sourced tail approximation).
   - Q3: a utilization headroom rule (highest tier with ρ ≤ a threshold), **only if** a primary source gives the threshold for this kind of decision. Otherwise skip it and say so.

   For each variant: the error classes of question 2, and regret under both metrics.

## Rules
- The reference outcomes are what they are: do not refit or reinterpret them.
- If the X1 outputs appear before you finish, score them with the same code and report v1 and v2 side by side. Otherwise finish on v1, and leave one command in the report that rescores the X1 outputs.
- Bootstrap by session for every CI, paired across arms, as D3 did.

## Output
- `X2/REPORT.md` (Vietnamese): the tables of the three questions, the sanity checks, and what changes between v1 and v2 if scored;
- `X2/CHOICES.md` and its sha256;
- code with tests;
- `X2/SHA256SUMS`.
