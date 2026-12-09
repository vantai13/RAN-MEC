"""Parameter values and provenance for mechanism and scheduler sensitivities."""

from functools import cache
from hashlib import sha256

import yaml

from .config import WORKSPACE

M4_YAML = WORKSPACE / "M4_mech/mech.yaml"

# Local fallbacks remain exploratory when the source does not measure the
# modeled boundary. Ranges below are the evaluated discrete levels.
FALLBACK = {
    "g5_intra_ratio": dict(value=2.0, range=[1.5, 2.0, 3.0], unit="I/P",
        source={"url": "https://www.3gpp.org/ftp/Specs/archive/38_series/38.838/38838-h00.zip",
                "locator": "§5.1.2.1 Table 5.1.2.1-1, Option 1B, GOP model, I/P ratios"},
        reading_level="targeted", assumption=False,
        note="The ratio is a standard evaluation value; applying it to a cutover/CG is an assumption."),
    "g6_hold_ms": dict(value=4.0, range=[0.0, 4.0, 10.0], unit="ms", assumption=True,
        note="Assumed End Marker/reordering hold at gNB ingress; also wait for old path drain."),
    "pdcp_discard_ms": dict(value=20.0, range=[10.0, 20.0, 30.0], unit="ms",
        source={"url": "https://www.etsi.org/deliver/etsi_ts/138300_138399/138331/19.01.00_60/ts_138331v190100p.pdf",
                "locator": "PDCP-Config, discardTimer enumeration"},
        reading_level="targeted", assumption=True,
        note="Values are permitted; choice for modeled bearer is an assumption."),
    "plan_delay_ms": dict(value=0.0, range=[0.0, 2.0, 10.0], unit="ms", assumption=True),
    "plan_error": dict(value=0.0, range=[0.0, 0.1, 0.25], unit="fraction", assumption=True,
        note="Uniform per frame time shift as a fraction of horizon and relative size error."),
    "harq_processing_slots": dict(value=2, range=[1, 2, 4], unit="slots", assumption=True),
    "harq_max_retries": dict(value=2, range=[1, 2, 3], unit="attempts", assumption=True),
    "mlwdf_violation": dict(value=0.01, range=[0.005, 0.01, 0.05], unit="fraction", assumption=True),
    "exp_factor": dict(value=6.0, range=[5.0, 6.0, 10.0], unit="multiplier", assumption=True),
    "exp_c": dict(value=1.0, range=[1.0], unit="offset", assumption=True),
    "cg_budget_ms": dict(value=15, range=[15], unit="ms", assumption=True),
    "vr_budget_ms": dict(value=10, range=[10], unit="ms", assumption=True),
}

# The list entries in M4 distinguish sourced operating points from the
# modeled nominal selection. Keep their records with the selected values.
def resolve(available):
    def entry(*names, value=None, sweep=None, note=None):
        records = {name: available[name] for name in names if name in available and "value" in available[name]}
        if len(records) != len(names):
            return None
        base = records[names[0]]
        chosen = base["value"] if value is None else value
        return {**base, "value": chosen, "range": [chosen] if sweep is None else sweep,
                "input": "M4:" + ",".join(names), "input_entries": records,
                **({"note": note} if note else {})}

    def get(name, default):
        return available.get(name, {}).get("value", default)

    vr_first = get("vr2_5_first_intra_over_mean_inter", None)
    vr_mean = get("vr2_5_ip_mean_ratio", None)
    result = {
        "g5_intra_ratio": entry("gop_ip_baseline", "gop_ip_optional", "paired_rate_control_ip",
                               "vr2_5_first_intra_over_mean_inter", "vr2_5_ip_mean_ratio",
                               value=get("gop_ip_baseline", [2])[-1],
                               sweep=[get("paired_rate_control_ip", 1),
                                      *([vr_mean, vr_first] if vr_mean is not None and vr_first is not None else []),
                                      *get("gop_ip_baseline", [2]), get("gop_ip_optional", 3)],
                               note="GOP and VR2-5 anchors. Applying a one-time frame-size shock to replica cutover remains a model assumption."),
        "g6_hold_ms": entry("hold_sweep", value=5, sweep=get("hold_sweep", []),
                            note="Assumed hold from fresh PDU ingress, also gated by old-path drain."),
        "pdcp_discard_ms": entry("xr_timer_sweep", "srs_example_5qi82",
                                 value=get("srs_example_5qi82", 10), sweep=get("xr_timer_sweep", []),
                                 note="The nominal is an srsRAN config example; bearer mapping is assumed."),
        "plan_delay_ms": entry("direct_plan_delay_sweep", value=0, sweep=get("direct_plan_delay_sweep", []),
                               note="Use 0, 2, and 20 ms in the three-level policy grid; the direct boundary is unmeasured."),
        "mlwdf_violation": entry("mlwdf_exppf_delay_violation_sweep", value=0.01,
                                sweep=get("mlwdf_exppf_delay_violation_sweep", [])),
        "exp_factor": entry("exp_a_factor_examples", "exp_a_factor_range",
                            value=get("exp_a_factor_examples", [6])[0], sweep=[5, 6, 10]),
        "exp_c": entry("exp_c"),
        "cg_budget_ms": entry("xr_cg_budget_profile"),
        "vr_budget_ms": entry("xr_vr_budget_profile"),
    }
    return result


def leaves(data):
    for name, value in data.items():
        if isinstance(value, dict):
            if "value" in value:
                yield name, value
            else:
                yield from leaves(value)


@cache
def mechanism_config():
    payload = M4_YAML.read_bytes() if M4_YAML.is_file() else b""
    available = dict(leaves(yaml.safe_load(payload) or {}))
    sourced = resolve(available)
    used = {key: sourced.get(key) or {**fallback, "input": "M5 fallback"}
            for key, fallback in FALLBACK.items()}
    return used, sha256(payload).hexdigest() if payload else None


def levels(key):
    entry = mechanism_config()[0][key]
    nominal = entry["value"]
    others = [value for value in entry["range"] if value != nominal]
    return tuple(dict.fromkeys([nominal, *others]))
