# Brief RV-A · Independent review of job A (Codex, read-only)

You did not produce job A. Review it independently. Read-only: do not modify any file; write nothing except your final message. Read `briefs/COMMON.md` and `briefs/A_smec.md` first, then `A_smec/REPORT.md`, `A_smec/inventory.md`, the CSV files and `A_smec/code/`. Data are in `/home/vantai/papers/r2/ranmec/smec_full/`; the SMEC paper is `/home/vantai/papers/r2/prior/nsdi26-zhang-xiao-SMEC.pdf`.

## Check
1. **Joins.** Client E2E files and server processing files are paired by filename timestamps (with an 8-hour shift for Nanjing and tolerances of 60 s and 25 s), then by frame ID. Is each pairing unambiguous? Recompute, in your own short script (in /tmp, not importing job A's code), the number of joined frames and the negative-network count for at least six client files, including one Nanjing file. Say whether a wrong pairing could change any decomposition share by more than 5 points.
2. **Decomposition and attribution.** Recompute miss share, p50/p95/p99 of E2E, processing and network, and the four attribution shares (compute-only, network-only, both, neither) for three rows of `decomposition.csv` (one AR, one SS, one busy row if present). Report any mismatch above 0.1 point.
3. **Scheduler figures.** `schedulers.csv` values are read from the PDF figures. Check six values against the PDF (page and figure), and check that "SMEC fixed reaches the oracle in 6/6 cells" follows from them.
4. **Headroom.** Recompute the window oracle and the best simple policy for the Dallas SS cpu-20/cpu-30 pair at 1 s and for one AR pair at 5 s. Check that EWMA uses only feedback completed before the decision time. Check whether the per-request oracle (1 − (1 − pA)(1 − pB)) is described as an optimistic bound and not used as evidence of a realizable gain.
5. **Labels.** For each KEEP / KILL / NEEDS-DATA line in the report, say whether the number supports it under the +10 point rule in `COMMON.md`.
6. **Reproducibility.** Run the one-command regeneration written in the report into a temporary folder (not over job A's files) if it takes under 10 minutes, and compare outputs byte by byte or field by field.

## Final message (Vietnamese)
A table: check, method, result (MATCH / MISMATCH with numbers / NOT CHECKED with reason). Then the problems you found ranked by severity, and whether any changes a KILL/KEEP label.
