# Claude note for R9 (11/12/2026, 14:58)
T0 is finishing its last 4 oracle cells (tmobile weak-signal, 15 Mbps) at the same time as your review. Its REPORT.md may change while you work.
- Start with parts 2–6, which do not depend on those 4 cells.
- Do part 1 (integrity, 144 cells) last. Wait until `T0/DONE_GCP` exists and the T0 process has exited: poll every 2 minutes, up to 90 minutes. If T0 is still running after that, review the files as they are and mark part 1 PARTIAL.
- Never write into T0's folders.
