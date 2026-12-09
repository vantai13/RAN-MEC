# R1B · Remaining-budget bridge between the edge and the gNB under mixed clocks

Job folder: `/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_loop/R1B_bridge/`. Read `briefs/R1_COMMON.md` first. Budget: about 4 hours.

## Why this method
In 3GPP, the PDU Set Delay Budget is measured between the PSA UPF N6 interface and the UE, and the access network budget is the PDB minus a static core-network budget (TS 23.501 §§5.7.3.4, 5.7.7; TS 38.300 §16.15; summary in `S2_ran_app/TREND.md` lines 45–50). An XR frame's application deadline counts from its release at the edge server, which includes pre-UPF holds and catch-up. So a deployed gNB schedules and discards by an **arrival-based** deadline while the application scores the **release-based** one. M10 never ran this mixed case: its scheduler and its scorer always use the same deadline (`p3m/traffic.py` `generate`, lines 196–216). Frames delayed upstream (G3 catch-up, G4 hold-and-drain, G6 End Marker hold, G1 path step) look fresh to the gNB. Some of them are already dead and waste airtime; others are urgent and get no priority. The one component of this job is the **information that crosses the edge–RAN boundary**: a per-frame remaining budget, with an edge-side gate as a variant.

## Model to add (in your copy of `p3m`)
- **Mixed-clock mode.** Each protected and rival packet carries two deadlines:
  - `d_app = release + B_app − 1`, used only for scoring (release clock, as M10);
  - `d_gnb = ingress + (B_app − c_CN) − 1`, used by the scheduler, its drop rule and any gNB discard, where `ingress` is the frame's first PDU arrival at the gNB in that branch (as M10's arrival clock computes it) and `c_CN` is the static core-network budget configured at the gNB.
  When the upstream delay equals `c_CN`, the two coincide. Add a test for this reduction and a test that M10 behaviour is unchanged when mixed mode is off.
- Policies in `p3m/policies.py` read the scheduler deadline through one accessor, so each variant below changes only which deadline the gNB sees or what the edge forwards.

## Variants (all tuned on train seeds with the same knob grid sizes)
| ID | What the system does | Knobs |
|---|---|---|
| S0 | Status quo: gNB uses `d_gnb` for EDF-drop and discard; the edge may drop frames already past `d_app` (M10 `stale_edge`, the trivial `t_now > d_f` rule, tuned on/off) | `c_CN` (static offset, tuned), `stale_edge`, scheduler knobs as in M10 I1 |
| S0w | S0 plus a static extra offset applied only inside a known cutover window (the "uniform PDB reduction" simple rule) | offset, window length |
| S1 | S0 plus an edge egress gate: the edge or UPF drops a frame whose remaining release-clock budget at egress is below `L_min` (path plus minimum air time) | `L_min` |
| S2 | Remaining-budget tag: each PDU carries `d_app` (or the remaining budget at UPF egress plus a known UPF–gNB delay); the gNB schedules and discards by it | scheduler knobs |
| S3 | S2 + S1 | both |
| S4 | For G6 only: the hold releases a held new-path frame early when its remaining budget falls below a threshold (per-frame scoring, report reordering counts) | threshold |
| OR | Oracle: M10 frontier on `d_app` (`p3m/frontier.py`, `p3m/oracle.py`), the bound for any scheduler. Use it on a sample of cells if it is expensive | none |

Scheduler families: M10's tuned I1 policies (EDF-drop and the other deadline-aware policies M10 tunes). Tune them for S0 and for S2 with the same grid.

## Realistic grid
Use the M10 production designs (`M10_v23/screen/production_manifest_6.jsonl`, 592 designs): generators G1, G3, G4, G6 as the test set and G2, G5 as controls; loads 0.7, 0.9, 1.1; competitors 1 and 4; both windows. Add `c_CN ∈ {nominal path_b, +1, +2, +5}` ms. Use M10's G3/G4/G6 parameter ranges (`p3m/config.py` lines 199–230). Start with loads 0.9 and 1.1 and the G4/G6/G3 cells, where the mechanism predicts the effect.

## Cheap premise check first (before building variants)
From your copy, run S0 (arrival-based scheduling, release scoring) and the M10-style release-informed scheduler (equivalent to S2) on the same seeds for the G1/G3/G4/G6 cells at load ≥ 0.9. The difference bounds what any remaining-budget information can add with this scheduler. Report it per generator before building S1, S3 and S4. If it is below 0.5 frame per cutover on all cells, still try S1 and S4 (they act at the edge, not the gNB), then decide.

## Mechanism and secondary predictions (test them)
1. The gain concentrates on frames whose remaining budget at ingress lies between 0 and `B_app − c_CN` (urgent but salvageable) and on airtime freed from frames already dead at the application. Report the counts of each class per cell.
2. The gain is near zero in G2 and G5 (no extra upstream delay) and grows with load and with the number of competitors.
3. Competitor met frames do not fall (S2 should help or be neutral for rivals because dead protected frames stop taking airtime).

## Kill test
After the premise check, the variants above, and at least two reformulations (e.g. a different `c_CN` reading, discard at the gNB versus at the edge, a different scheduler family): if no variant reaches `G ≥ 0.5` frame per cutover and `r ≥ 0.20` against the best of S0 and S0w (each tuned) on one third of the loss cells (`R1_COMMON.md` §4), label KILL or REFORM.
