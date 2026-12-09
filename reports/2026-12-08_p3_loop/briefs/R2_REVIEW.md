# Round 2 · Independent review of one method job

From Claude, 08/12/2026 (round 2), for a reviewer that did not produce the job (Codex read-only in a fresh session, or Gemini Neon). The job ID is given in the launch prompt (`R2A`, `R2B` or `R2C`); its folder is `R2A_coupling/`, `R2B_dualexec/` or `R2C_codec/` in this loop folder.

## Read first
`briefs/R2_COMMON.md`, the job brief `briefs/<ID>.md`, then the job's `REPORT.md`, `TRIALS.md`, `PARAMS.md`, `results/` and the changed code in `code/` (compare with `/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_math/M10_v23/` using `diff -r` on `p3m/`).

## Checklist (answer each item with file:line or CSV row evidence)
1. **Numbers.** Recompute the headline numbers of REPORT.md (cutover loss per controller, gain `G`, relative gain `r`, CI, counts of loss cells and of cells meeting the keep rule) from the CSVs in `results/` with your own script. Do not import the job's code. Report every mismatch.
2. **Keep rule.** Apply `R2_COMMON.md` §5 yourself. Does the label in REPORT.md follow from the numbers? Was the loss-cell denominator computed as defined?
3. **Baselines.** For each baseline: is it implemented as the brief describes, tuned on train seeds with a grid of similar size to the method's, and in its strongest reasonable version? Point to code lines. Any tuning on exploration seeds or on seeds `68000–68999` is a defect.
4. **Sanity.** Matched control gives zero loss; no controller beats the hindsight oracle; units; the calibration cases named in the brief reproduce; time steps not silently rounded.
5. **Information leaks.** Does any method use future or realized information that a deployed system would not have (future channel, realized service, the scoring deadline when it should not know it)?
6. **Mechanism.** Were the secondary predictions of the brief tested, and do the data support them? Name alternative explanations for the effect (or for its absence) that the job did not rule out.
7. **Realism.** Are parameter values sourced in PARAMS.md? Which values drive the result and how well founded are they?
8. **Scope.** Which regions does the report claim, and are the losing regions reported?
9. **Round-2 rules.** Is every arm scored on the same fixed cohort with the anchor defined in the brief, against one shared control per cell and seed? Are unattainable-load pairs excluded and counted? Does `PRIOR.md` support the claim that the closest prior does not already do the method (check at least one cited § in the PDF or text)?
10. **What would change your mind:** the single most useful next experiment.

## Output
You work read-only. Your final message is saved by the launcher as `<job folder>/REVIEW_<reviewer>.md` (reviewer = `codex` or `gemini`); run your scripts through stdin (`$P - <<'EOF'`, with `P` from `R2_COMMON.md`) because the sandbox is read-only. First line of the final message: `**Người thực hiện** <Codex|Gemini> (review độc lập job <ID>, theo brief do Claude soạn). Tác giả chưa đọc.` Then the checklist answers in Vietnamese (no dash punctuation, no ";", no ":" in the middle of a sentence), and a final verdict: `ĐỒNG Ý` / `ĐỒNG Ý MỘT PHẦN` / `KHÔNG ĐỒNG Ý` with the label in REPORT.md, with reasons. Do not edit any file.
