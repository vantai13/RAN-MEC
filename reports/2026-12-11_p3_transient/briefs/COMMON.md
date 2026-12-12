# Common brief for lanes T0, T1, K2 (Paper 3, RAN–MEC, transient regimes), 11/12/2026

From Claude (orchestrator) for the author Doan Van Tai. Read this file, then your lane brief.

## Context
Earlier rounds studied interactive edge applications over cellular networks (AR, teleoperation, real-time video; uplink-heavy, deadline about 100 ms) in **steady-state** regimes, using a slot-level simulator. The E2 report (`~/brainstorm_idea/r2/reports/2026-12-11_p3_e2/REPORT.md`) showed two things:
- the simulator had a HARQ bug;
- in steady state a textbook queue model already decides well.

The author asks for exploration **only where the system is not stable** (mobility, handovers, weak signal, crowded cells, load surges), **with real impact**, and with a **correct instrument**. This round measures first, on real traces, how often uplink capacity falls below the application's needs and what that costs. Nothing here proposes a method.

## Hard rules
1. Do not propose, design or tune a new method, controller or system. Existing policies (fixed rate, GCC-like or SCReAM-like rate control, dropping stale frames, dropping late jobs at the server) and a hindsight oracle are objects of study.
2. Keep every trace and every null result. Exclusions only by validity rules in your `CHOICES.md`, written **before** outcomes. Every application parameter (bitrate ladder, FPS, deadline) needs a source with a locator.
3. Do not commit. Do not call the `claude` CLI. No pirate libraries, no e-mails. Network: public papers, documentation and datasets only. Record each dataset's licence.
4. Read-only: `~/papers/r2/rediscovery/datasets/`, `~/papers/r2/p3disc/`, `~/papers/r2/p3e2/` and every report folder except your own. Write only to:
   - code and raw outputs: `~/papers/r2/p3tr/<LANE>/`;
   - report: `~/brainstorm_idea/r2/reports/2026-12-11_p3_transient/<LANE>/`.

   Unzip into your own folder.
5. Laptop: at most 6 worker processes. Any step projected above 20 minutes needs GCP. GCP is controlled by Claude, with this hand-off:
   1. Write the projected CPU-s and worker count into `<report folder>/READY_GCP`.
   2. Wait (poll every 60 s, up to 3 hours) until `<report folder>/GCP_UP` exists. Use at most 30 workers, in `~/p3tr/<LANE>/` on `ssh dt4n-gcp`.
   3. `rsync` back, check checksums, and write `<report folder>/DONE_GCP`.

   Never stop or resize the VM.
6. Use `python3`, run Python on downloaded data with `-I`, record CPU-s and wall time of every heavy step.
7. If Codex hits a usage limit, write what you have (report marked PARTIAL) and stop.

## Required outputs
- `CHOICES.md` and its sha256, written before outcomes.
- `REPORT.md` in Vietnamese:
  - inventory and coverage;
  - results with denominators and CIs (bootstrap by trace or session);
  - sanity checks;
  - what could not be done;
  - the single next measurement that would most reduce uncertainty.
- Code with tests, raw outputs with `SHA256SUMS`.
- Final message in Vietnamese: the main numbers, CPU-s and wall time, failures with their exact messages.
