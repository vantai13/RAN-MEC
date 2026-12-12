# Common brief for E2 lanes X1, X2, K1 (Paper 3, RAN–MEC), 11/12/2026

From Claude (orchestrator) for the author Doan Van Tai. Read this file, then your lane brief.

## Context
A discovery round (`~/brainstorm_idea/r2/reports/2026-12-11_p3_discovery/`, read `REPORT.md` there first, then the reviews named in your brief) compared a mean-sum latency model ("M-common") with a slot-level NR simulator ("R-slot", engine `~/papers/r2/p3disc/D3c/slot.cc` + Python driver) and scored decision regret. It left these candidates:

| ID | Candidate | Where |
|---|---|---|
| M1 | M-common's mean deadline check picks the 8 Mbps AR tier when its uplink is near or above capacity; 4 Mbps gives more frames on time | D3 S0331, D3c AR grid (peak 21.14 frames/s at ρ_UL 1.10) |
| M2 | Sign flip with session length: 4 Mbps better in short sessions, 8 Mbps better at 64 s, because uplink loss at 8 Mbps feeds fewer frames into an overloaded near GPU | D3b S0599, S0959; R4 probe |
| M3 | The mean check predicts 100% miss where most frames are on time | D3 S0583 |
| M5 | High miss at low load (37.8% at ρ_UL 0.3), mostly uplink loss | D3c A030060 |

Two concerns raised by Claude before this stage. **Do not take them as true; test them.**
1. **R-slot's retransmission rule.** In `Direction::slot` of `slot.cc`:
   - a UE has at most one pending retransmission per direction and sends no new data until it is served;
   - the retransmission keeps the original PRB count and is dropped if the UE's current MCS cannot carry the TB (`Buffer::fail`);
   - a retransmission never fails again, and there is no second one.

   Review R5 found 23.6% / 37.8% frame loss at ρ_UL 0.3 and heavy head-of-line blocking when the cap was removed.
2. **The quality-regret metric.** The reference picks the tier with the most frames on time per second (`D3/CHOICES.md` line 33), so higher quality has no value, while M-common picks the highest tier that meets the deadline. The two decisions optimize different objectives.

## Hard rules
1. Do not propose, design, tune or evaluate any new method, controller or system. The objects of study are the existing models, the reference and the metric.
2. Keep every regime and every null result. Exclusions only by validity rules in your `CHOICES.md`, written **before** outcomes. Never exclude by outcome. Every modelling choice (HARQ numbers, overload policy, SLO targets, queue formulas) needs a source with a locator, or is labelled "unsourced" and kept out of claims.
3. Do not commit. Do not call the `claude` CLI. No pirate libraries (Sci-Hub, LibGen, Anna's Archive), no e-mails to anyone. Network use: public papers, standards, documentation and datasets only.
4. Read-only: everything under `~/papers/r2/p3disc/`, `~/papers/r2/sys5/`, `~/papers/r2/rediscovery/` and every report folder except your own. Write only to:
   - code and raw outputs: `~/papers/r2/p3e2/<LANE>/`;
   - report: `~/brainstorm_idea/r2/reports/2026-12-11_p3_e2/<LANE>/`.
5. Laptop: at most 6 worker processes. Any step projected above 20 minutes runs on GCP. GCP (`ssh dt4n-gcp`) is controlled by Claude, with this hand-off:
   1. Write your projected CPU-s and worker count into `<report folder>/READY_GCP`.
   2. Wait (poll every 60 s, up to 3 hours) until `<report folder>/GCP_UP` exists. Claude starts the VM as an n2-highcpu-32 and creates the file.
   3. Work only in `~/p3e2/<LANE>/` on the VM. Use at most 30 workers. Run detached with checkpoints and logs. Rebuild the native library there and record compiler and Python versions. GCP's python3 lacks `venv`: use `pip install --user` or apt packages and record which.
   4. `rsync` the results back and compare checksums.
   5. Write `<report folder>/DONE_GCP`.

   **Never stop, resize or power off the VM.**
6. Use `python3`, run Python on downloaded data with `-I`, record CPU-s and wall time of every heavy step.
7. If Codex hits a usage limit, write what you have (report marked PARTIAL) and stop.

## Required outputs
- `CHOICES.md` with its sha256 (written before outcomes).
- `REPORT.md` in Vietnamese:
  - what was done, with exact counts and denominators;
  - results per candidate, with CIs;
  - sanity checks;
  - what could not be done;
  - the single next measurement that would most reduce uncertainty.
- Code with tests, raw outputs with `SHA256SUMS`.
- Final message in Vietnamese: the main numbers, CPU-s and wall time per server, failures with their exact messages.
