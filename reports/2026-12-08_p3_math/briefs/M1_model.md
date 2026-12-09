# Brief M1 · Build the slot-level mathematical model of Paper 3 (Codex)

Read `briefs/COMMON.md` and `PROBLEM_v1.md` first. Output folder: `M1_model/`. Two other jobs run in parallel: M2 collects sourced parameters into `M2_params/params.yaml`, M3 extracts reference numbers from the old ns-3 runs into `M3_ns3ref/`. Do not wait for them. Read their files if they appear while you work (read only), and otherwise use clearly labeled placeholder parameters in one config file.

## Goal
A small, readable Python package that implements PROBLEM_v1 §1–§7, passes the validation list V1–V5, and can run the explorations E1–E2 on the laptop. The author wants a structure that can be rebuilt and extended (later to ns-3, Mininet or srsRAN), so keep modules separate and simple.

## Layout (suggested, adjust if you have a better reason)
```
M1_model/
  p3m/
    radio.py       # slots, TDD mask, RBG sizes, TBS (LTE table from ns-3 lte-amc.cc, NR reuse of ../../2026-12-08_ranmec_lever/R2_weakchannel/code/nr.py copied, not imported across folders)
    channel.py     # MCS processes: fixed MCS; trace replay; a placeholder stochastic process until M2 supplies the sourced one
    traffic.py     # packet generators: old-paper mode, XR mode (placeholder until M2), competitors, cutover generators G0–G4
    sim.py         # slot loop: per-UE FIFO queues with segmentation, HARQ flag, drop handling, event log
    policies.py    # RR-ns3, RR, PF, MW, LEND-fixed/receiver/expiry, EDF, SMEC, EDF-drop, PLAN-MPC (CERT optional, later)
    oracle.py      # the MILP of PROBLEM_v1 §5 with HiGHS, plus the LP relaxation
    metrics.py     # met shares by class, compliance, padding, drops, Jain
    config.py      # one dataclass or YAML per scenario; every parameter has a 'source' field ('M2:<key>', 'old-paper:<file:line>', or 'assumption')
  tests/           # pytest, one file per validation item V1–V5 plus unit tests
  runs/            # scripts for E1 and E2, each writing CSV/JSON into results/
  results/
  LOG.md           # one line per variant tried during exploration (what, why, outcome)
  REPORT.md        # Vietnamese
```

## Tasks
1. Read the old code for the exact old-paper parameters (packet size, rates, competitor demand, deadline, injected backlog time and size, cutover and lending times, PRBs, RBG size, MCS, lending rule with its overhead allowance): `~/brainstorm_idea/r2/reports/2026-12-08_huong3_ack_cutover/native/` (C++ ns-3 code and build script), `study.py` in the same folder, and the patched scheduler `.../native/rr-ff-mac-scheduler.cc` versus stock `~/research/simulators/ns-3-dev/src/lte/model/rr-ff-mac-scheduler.cc` (lines 437 and 893–905). Write them into `config.py` with file:line sources.
2. Implement the modules. Policies must only use the information of their level (PROBLEM_v1 §0). PLAN-MPC reuses the oracle program on a rolling horizon with the channel held at its current value.
3. Tests V1–V5. For V5 compare with M3's reference numbers if `M3_ns3ref/reference.json` exists; otherwise compare with the numbers quoted in `../2026-12-08_ranmec_lever/AUDIT_paper3/AUDIT_REPORT.md` (sections C1, C2, C4, D1) and say which you used. A mismatch is not a failure to hide: report it, find the cause (model simplification or bug), fix bugs, and keep the simplifications documented.
4. E1 and E2 from PROBLEM_v1 §8 with old-paper traffic. At least 20 seeds per cell where randomness exists. Report per policy the protected and competitor met shares with 95% bootstrap CIs over seeds, the oracle bound, and the headroom decomposition by information level. Sweep load 0.5–1.2 of capacity.
5. Benchmark one oracle solve and one full scenario. Project the cost of E3 (PROBLEM_v1 §8) with NR, 1–4 competitors, G1–G4, 20 seeds per cell. If it exceeds 20 minutes locally, write `RUNPLAN.md` (command, workers, CPU-seconds) for a cloud VM and do not run it.
6. `REPORT.md` in Vietnamese: structure of the code, every assumption, validation results (V1–V5 with numbers), E1/E2 tables, what the model cannot capture, one command that regenerates every number.

## Checks
`pytest -q` passes. No policy above the oracle in any episode (assert, and count). Every number in REPORT.md regenerable by the one command.
