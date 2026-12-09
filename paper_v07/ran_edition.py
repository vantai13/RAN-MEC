"""Assemble the revised manuscript from the archived draft and recorded LTE results."""

import json
from pathlib import Path


ROOT = Path(__file__).resolve().parent
RESULTS = ROOT.parent / "brainstorm_idea/r2/reports/2026-12-07_huong3_ran_validation"


def load(name):
    return json.loads((RESULTS / name).read_text(encoding="utf-8"))


def frac(num, den):
    return f"{num:,}/{den:,} ({100 * num / den:.1f}%)"


def body():
    test, stress, v2, v3, sat, ceiling = map(load, ("test_summary.json", "stress_summary.json", "v2_summary.json",
                                                   "v3_summary.json", "saturation.json", "allocation_ceiling.json"))
    rows = []
    for method, label in (("goodput", "Recent payload goodput"), ("grant", "Recent MAC grants"),
                          ("knn_simple", "Nearest neighbor with scenario features"),
                          ("knn_telemetry", "Nearest neighbor with telemetry"),
                          ("shadow_flat", "Group-matched flat probe"), ("shadow_phase4", "Four-slot probe profile"),
                          ("shadow_phase12", "Twelve-slot probe profile"),
                          ("shadow_adjusted", "Four-slot probe profile with MAC adjustment")):
        x = test["decision"][method]
        rows.append(f"| {label} | {frac(x['true_approve'], x['safe'])} | {frac(x['false_approve'], x['unsafe'])} |")
    service = []
    for width in ("1", "4", "8", "12"):
        x = test["service"][width]
        y = stress["service"][width]
        service.append(f"| {width} | {100*x['reserved_share_of_probe']:.1f}% | {x['empirical_floor_violations']}/{x['episodes']} | "
                       f"{100*y['reserved_share_of_probe']:.1f}% | {y['empirical_floor_violations']}/{y['episodes']} |")
    names = {
        "add_mean": "Mean with additive margin", "add_localmin": "Historical minimum with additive margin",
        "scaled_mean": "Mean with local scale", "scaled_localmin": "Minimum with local scale",
        "scaled_mask2": "Masked minimum with local scale",
    }
    refinement = []
    for method, label in names.items():
        row = v2["results"]["8"][method]
        refinement.append(f"| {label} | {frac(row['retained_packets'], row['received_packets'])} | "
                          f"{frac(row['episodes_violating_floor'], row['probe_count'])} |")
    rlo, rhi = v2["results"]["8"]["add_mean"], v2["results"]["8"][v2["selection"]]
    tolerance = []
    for method, name in (("add_mean", "Additive mean"), ("scaled_mask2", "Scaled minimum")):
        for key, label in (("marginal", "Marginal"), ("tolerance", "Tolerance")):
            v = v3["results"]["8"][method][key]
            tolerance.append(f"| {name} | {label} | {frac(v['retained_packets'], v['received_packets'])} | "
                             f"{frac(v['episodes_violating_floor'], v['probe_count'])} |")
    tlo, thi = (v3["results"]["8"][m]["tolerance"] for m in ("add_mean", "scaled_mask2"))
    phase = stress["decision"]["shadow_phase4"]
    return rf"""## 8. Packet-Level LTE Evaluation

### 8.1 Measuring a service proxy at the boundary

The queue-level study assumes that the two domains can publish valid predictive envelopes. We examine that premise with a packet-level simulation in ns-3 3.47. One 25-resource-block Long-Term Evolution (LTE) cell serves a target user equipment (UE) and a competing UE. We exercise round-robin and proportional-fair scheduling with competing demand that is either stable or rises during the transition. Two User Datagram Protocol (UDP) sources connect to the packet gateway on separate links with propagation delays of 0.4 and 0.9 ms. The target sequence is redirected to the second source at time 336 ms. Eligible packets are sent during the 48 ms evaluation window beginning at time 320 ms. The UE remains on the same bearer. The packet metric spans the source socket to the receiving UE. It includes the radio, transport, queueing, and retransmission effects present in that configuration.

We record application sequence identifiers and timestamps separately from medium access control (MAC) grant transport-block sizes. The grant counter exceeds delivered application bytes in all 96 in-domain saturated probes. The counter reflects scheduler allocation and can include bytes associated with overhead, retransmission, or data that have yet to complete. We therefore use packets successfully received in a separate overload probe as an empirical service proxy. The source probe attempts 30 packets of 500 bytes per millisecond. In 12 matched discovery placements, doubling the attempt rate from 30 to 60 leaves the delivered count unchanged in each replay, with {sat['sum_30']:,} packets over the measured windows in both settings. This supplies a saturation check under the simulated scheduler. A backlogged UE offered this probe is an observable reference for the empirical analysis. Its future trace and the strict service curve of an arbitrary target traffic stream are distinct quantities.

### 8.2 What can be reserved at short timescales

For a block width $w$, let $\widehat{{s}}_j$ be the mean number delivered in block $j$ among independent discovery overload probes from the same scheduler, distance, and background class. Short final blocks use their actual duration. For a calibration episode, take the maximum of $\widehat{{s}}_j-s_j$ across all blocks. We choose the one-sided order statistic at rank $\lceil(n+1)(1-\alpha)\rceil$ on $n$ separate calibration episodes. Subtract this margin from each block, truncate at zero, and round down to an integer count. Under episode exchangeability this controls the marginal probability that at least one block falls below its reserve. One episode contributes one maximum to the calibration, so the calculation allows dependence among blocks.

The in-domain model uses the Extended Pedestrian A (EPA) fading trace. The transfer setting uses the Extended Vehicular A (EVA) fading trace and changes the set of target distances.

| Nominal block width (ms) | EPA retained delivery | EPA violated episodes | EVA retained delivery | EVA violated episodes |
|--:|--:|--:|--:|--:|
{chr(10).join(service)}

Table 3. Sum of reserved payload divided by total packets delivered under overload. A violation means at least one block count is below its reserve. EPA is the in-domain fading model. EVA and new distances form the transfer stress case.

At one slot, the calibrated reserve is zero in every in-domain episode. At eight slots, the in-domain reserve preserves approximately one third of delivered payload with seven violations. Longer blocks can retain more capacity because they pool short service gaps. They also have coarser time resolution and can cross a packet's deadline, so the usable service for a deadline cannot be inferred from a longer block total alone. Under transfer, at eight slots the violation count increases to 11 of 60. The nominal risk level applies to the calibrated domain and does not carry over to the new channel and distances.

### 8.3 Episode-level deadline admission

The initial discovery panel yielded zero episodes meeting the five-percent miss target at an 8 ms end-to-end deadline. We set the principal packet-level evaluation to 20 ms before collecting calibration and test traces, and retain the short deadline as a sensitivity result. At 20 ms the independent EPA panel contains 103 compliant and 137 noncompliant episodes. The corresponding counts at 8, 12, and 25 ms are 0, 31, and 109 compliant episodes out of 240. The paper's queue-boundary study uses a different measurement boundary and keeps its original deadline.

To score an episode we combine known launch and congestion phases, preceding telemetry, and one of several service forecasts. We calibrate each fixed scoring rule on independent episodes that violate the deadline objective. For a score where smaller values indicate a safer episode, the unsafe conformal rank is one plus the number of unsafe calibration scores no larger than the candidate score, divided by the number of unsafe calibration episodes plus one. Approval requires a rank at most 0.10. Unsafe calibration and unsafe test episodes from the calibrated distribution are exchangeable conditional on the independently fitted scoring rule. The inclusive rank treats ties conservatively. The probability statement concerns false approval conditional on a truly unsafe episode and is marginal over the calibration set. The observed finite-panel rates are shown separately.

| Risk score | Approved compliant episodes | False approvals on unsafe episodes |
|:--|--:|--:|
{chr(10).join(rows)}

Table 4. Calibrated admission at the 20 ms socket-to-UE deadline on independent synthetic LTE episodes.

The two discovery-selected probe forecasts both classify all 103 compliant episodes as admissible. The four-slot version approves ten unsafe episodes, and the flat version approves eleven. Thus the fine-grained phase forecast has no increase in coverage in this panel. The high coverage of the flat forecast also leaves no room for further improvements on these compliant episodes. On the unfiltered EVA stress split, the frozen four-slot rule approves {phase['false_approve']} of {phase['unsafe']} unsafe episodes. The applicable-domain gate abstains on these changed settings. This illustrates the distinction between calibration on a defined deployment population and transfer across channel models.

### 8.4 Refinement on a new probe split

The refinement uses an empirical lower center per block, a scale based on the variation among discovery probes, and a mask to reserve zero for blocks with instability near zero. As with the additive method, a single calibrated worst-block residual defines the coverage statement. For a positive center, the calibrated margin is multiplied by the block's scale before subtracting it. We compare alternative centers and scales using 120 new calibration and 180 independent evaluation probes, with the eight-slot comparison chosen before capture.

| Reserve construction | Retained delivered packets | Episodes with a floor violation |
|:--|--:|--:|
{chr(10).join(refinement)}

Table 5. Eight-slot service reserve after refinement, using fresh EPA probes.

The selected rule retains {100*rhi['retained_share']:.1f}% against {100*rlo['retained_share']:.1f}% for the additive mean. Its change is {v2['gain_pp_at_8ms']:+.2f} percentage points, with {rhi['episodes_violating_floor']} violated probes out of {rhi['probe_count']}. Both exceed the ten-percent target on this panel. A marginal statement over calibration draws does not impose a population risk bound for each realized calibration set.

We then use a one-sided binomial tolerance rule. Choose the smallest order-statistic index $k$ satisfying $\Pr\{{\operatorname{{Bin}}(n,0.9)\geq k\}}\leq0.025$. For continuous scores this bounds the probability that the selected cutoff falls below the population 90th percentile. With ties, the bound remains conservative for the strict exceedance event. Applying the rule to two fixed methods gives a joint confidence of at least 95% for their respective risk constraints under independent calibration episodes from the calibrated population. The experiment uses 240 new calibration and 240 test probes. The eight-slot tolerance rank is {v3['rank']} of 240.

| Reserve construction | Calibration rule | Retained delivered packets | Episodes with a floor violation |
|:--|:--|--:|--:|
{chr(10).join(tolerance)}

Table 6. Eight-slot service reserves with both marginal and tolerance calibration on the final independent probe split.

At the tolerance setting, the scaled method retains {100*thi['retained_share']:.1f}% against {100*tlo['retained_share']:.1f}% for the additive method, a change of {v3['gain_pp']:+.2f} percentage points. The observed violation count is {thi['episodes_violating_floor']}/{thi['probe_count']} for scaled and {tlo['episodes_violating_floor']}/{tlo['probe_count']} for additive. These reserve curves describe the completed UDP payload under the common saturating workload. Applying them to a sparse or priority-scheduled production class requires matching service evidence.

![Block-length trade-off, transfer stress, and calibration sensitivity on independent probe panels.](ran_validation_figure.pdf){{width=95%}}

### 8.5 Opportunity for per-episode byte reallocation

We also evaluate an offline chooser on the original 64-byte FIFO panel. The chooser sees every resulting approval from the three legal splits before choosing a split. This upper bound on possible approvals is {ceiling['totals']['hybrid']['union']} for the hybrid, equal to its fixed two-edge/four-RAN allocation, and {ceiling['totals']['bucket']['union']} for multiple buckets compared with {ceiling['totals']['bucket']['fixed_edge_2']} for the fixed split. This diagnostic identifies little opportunity for a dynamic policy within these choices and on these particular schedules. This comparison guides the emphasis toward a transferable service representation and away from tuning a split selector on the same data.

"""


if __name__ == "__main__":
    old = (ROOT / "MAIN.md").read_text(encoding="utf-8")
    old = old.replace('subtitle: "Long-paper research draft"', 'subtitle: "Long-paper research draft with packet-level radio evaluation"')
    old = old.replace("An application replay over Transmission Control Protocol (TCP) checks sequence handling for the scheduled transition.",
                      "An application replay over Transmission Control Protocol (TCP) checks sequence handling. In packet-level radio simulation, the phase-aware forecast ties the flat baseline on compliant episodes, and service reservations expose a trade-off between time resolution and retained capacity.")
    old = old.replace("## 8. Deployment Conditions", body() + "## 9. Deployment Conditions")
    old = old.replace("## 9. Conclusion", "## 10. Conclusion")
    old = old.replace("before making operational performance claims.",
                      "before making operational performance claims. The LTE measurements quantify the problem. A one-slot reserve can be vacuous, a coarser reserve retains more capacity, and transfer to different radio conditions changes coverage.")
    old = old.replace("Under episode exchangeability this controls", "Under episode exchangeability, conformal calibration [11] controls")
    old += "\n11. A. N. Angelopoulos and S. Bates, \"Conformal Prediction: A Gentle Introduction,\" Foundations and Trends in Machine Learning, 2023. [DOI](https://doi.org/10.1561/2200000101)\n"
    (ROOT / "MAIN_RAN.md").write_text(old, encoding="utf-8")
