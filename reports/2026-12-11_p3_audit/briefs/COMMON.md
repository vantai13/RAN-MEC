# Common brief for the Paper 3 audit lanes (A1, K3), 11/12/2026

From Claude (orchestrator) for the author Doan Van Tai. Paper 3 is in the RAN–MEC zone: interactive edge applications (AR/XR, teleoperation, real-time video, cloud gaming) over 4G/5G to an edge GPU, with cutovers, handovers and transients. Since 07/12/2026 about 30 stages have been run; almost all ended below the benefit threshold or as artifacts. The stage list with verdicts is in `~/brainstorm_idea/r2/reports/INDEX.md` (rows from 07/12/2026 on).

The author's claim, in his own words (11/12/2026): "các bài toán tôi thấy chỉ có ảnh hưởng thật sự ở trường hợp nghẽn, hay có vấn đề các thứ, chớ bình thường thì chả cần hệ làm gì". In English: in every problem so far, the real impact appeared only under congestion or when something went wrong; in normal conditions no system is needed. He asks to check this against all runs since the start of Paper 3, and to redesign the data around it.

## Hard rules
1. Read-only everywhere except your lane folders:
   - scratch: `~/papers/r2/p3audit/<LANE>/`;
   - report: `~/brainstorm_idea/r2/reports/2026-12-11_p3_audit/<LANE>/`.
2. Do not propose a new method, controller or system. Do not rerun simulations except tiny recomputations from saved raw outputs (each under 20 minutes, at most 4 workers, laptop only).
3. Every number with its file and line or column, or a paper with section/figure. If something cannot be recovered from the files, write "not recoverable" with the reason. Keep null and contrary results.
4. Do not commit. Do not call the `claude` CLI. No pirate libraries, no e-mails. Public sources only; record licences.
5. Use `python3 -I`; record CPU-s and wall time of heavy steps.
6. If Codex hits a usage limit, write what you have (report marked PARTIAL) and stop.

## Output
- `CHOICES.md` and its sha256 before any outcome (definitions, thresholds, classification rules).
- `REPORT.md` in Vietnamese, with denominators, what could not be done, and at most three questions the author should be able to answer after reading it.
- `SHA256SUMS` for outputs; the final message in Vietnamese.
