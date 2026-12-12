# Codex brief R4: independent review of lane D3b (longer sessions, several servers), 11/12/2026

From Claude for Doan Van Tai. You did not produce these results. Review them independently. **Read-only** on everything except your own folder `R4/` (this round folder), where you write `R4/REVIEW.md`, your scripts and logs. If you rerun the simulator, copy it into `R4/` first. Laptop only, at most 4 processes and 20 minutes of reruns in total. Do not touch GCP, Kaggle, Colab, or lane D3c, which is running. Do not call the `claude` CLI.

Inputs: `D3b/REPORT.md`, `D3b/PHENOMENA.csv`, `D3b/CHOICES.md`, `D3b/RUN_PLAN.md`, `D3b/CLAUDE_NOTE.md`, `D3b/codex_last.md`; code and results in `~/papers/r2/p3disc/D3b/` (`results/arms_long.csv`, `results/change_counts.csv`, `results/cross_server.csv`, `results/server_manifest.csv`, `results/server_events.csv`, `logs/`, `SHA256SUMS`); D3 results in `~/papers/r2/p3disc/D3/results/`; review R3 (`R3/REVIEW.md`, `R3/transient.csv`).

## Checks
1. **Integrity:**
   - run `sha256sum -c`;
   - every regime appears exactly once per length (1,105 at 16 s and at 64 s), apart from the declared cross-server units;
   - after the Kaggle errors (`StopIteration`, missing `/usr/bin/time`) and the account-switch restart, were any shards run twice or partly? If so, which copy was kept, and was that rule declared before outcomes?
2. **Timing of the choices:** `CHOICES.md` and `RUN_PLAN.md` hashes and file times against the first outcome in the logs. List any change made after outcomes were seen.
3. **Recompute from `arms_long.csv`** with your own script: S0331 and S0798 regrets at 16 s and 64 s with CIs; the miss shares; the R² of the miss error on the two load axes at 4/16/64 s; the change counts (point and CI classes). Label each MATCH, MISMATCH (with your value) or NOT RECOMPUTABLE.
   - Compare S0331 and S0798 with R3's independent rerun (`R3/transient.csv`), which used other seeds.
4. **Precision:** only 146/1,105 regimes meet the CI target on all four arms at 64 s, against 977 at 4 s.
   - How many "stable" or "unchanged" labels are only wide CIs?
   - Restate the change counts with three classes: changed beyond the CI, unchanged within a CI narrower than ±1 pp, and unresolved.
5. **The new sign flip** (S0599: 4 Mbps minus 8 Mbps on-time share from +6.59 to −2.83 pp FPS; S0959: +3.16 to −5.46). Is each flip beyond the CIs? Then test the artifact explanations, rerunning both regimes on the laptop if needed:
   - warm-up length and drain or censoring at the window end;
   - a start-up transient of the 8 Mbps arm (SR/BSR, HARQ ramp, initial queue);
   - background load not yet at steady state;
   - the realized ρ_UL of each arm.

   Report on-time frames per second by time since session start (for example 1 s bins), for both arms, at 64 s. Say what the flip is most likely due to, and label it likely real (in the simulator), likely artifact (which), or unresolved.
6. **Cross-server:** confirm from `cross_server.csv` and the raw files that Colab = GCP byte for byte, and that the Kaggle difference is at most 1.82e-12 ms.

## Output `R4/REVIEW.md` (Vietnamese, short)
- one table (claim, D3b value, your value, label);
- the precision restatement;
- the sign-flip analysis with its time profile;
- one paragraph: what in D3b can be carried into the merged phenomena list, and what cannot.

Final message in Vietnamese: at most 10 lines.
