"""Scenario definitions and provenance for all parameter groups."""

from dataclasses import dataclass, replace
from functools import cache
from math import log1p
from os import environ
from pathlib import Path

from .channel import Channel, Geometry
from .migration import MigrationPlan
from .radio import Radio

ROOT = Path(__file__).resolve().parents[1]
WORKSPACE = Path(environ.get("P3M_WORKSPACE", ROOT.parent)).resolve()
OLD_CODE = "../2026-12-08_huong3_ack_cutover/"
CLOSED = "../2026-12-08_huong3_closed_loop/"
AUDIT = "../2026-12-08_ranmec_lever/AUDIT_paper3/AUDIT_REPORT.md"

# Each field in these dataclasses has a source in the maps below.
OLD_SOURCES = {
    "radio.mode": "old-paper:" + OLD_CODE + "native/native.cc:530-535",
    "radio.prbs": "old-paper:" + CLOSED + "experiment.py:50",
    "radio.rbg_size": "old-paper:~/research/simulators/ns-3-dev/src/lte/model/rr-ff-mac-scheduler.cc:31-36,436-437",
    "radio.tdd,control_symbols,dmrs_re,overhead_re,layers,rbg_config,bwp_start":
        "assumption (LTE FDD one codeword, table accounts for PHY allocation)",
    "channel.mode,mcs": "old-paper:" + AUDIT + ":64,148 (fixed representative MCS for this model)",
    "channel.trace,radius,change_probability": "assumption (unused in E1/E2)",
    "traffic.bytes": "old-paper:" + OLD_CODE + "native/native.cc:56 and native/controller.h:12 (UDP 500, RLC 530)",
    "traffic.first,competitor_stop": "old-paper:" + OLD_CODE + "native/native.cc:677-705",
    "traffic.rates,base_before": "old-paper:" + CLOSED + "experiment.py:16; " + OLD_CODE + "native/native.cc:688-696",
    "traffic.offered_start,offered_stop": "old-paper:" + OLD_CODE + "native/controller.h:9-12",
    "traffic.burst_offset,burst_width,burst_extra,burst_jitter": "old-paper:" + OLD_CODE + "native/native.cc:673-696",
    "traffic.prefill": "old-paper:" + OLD_CODE + "native/native.cc:689-692",
    "traffic.cutover": "old-paper:" + OLD_CODE + "native/controller.h:9",
    "traffic.deadline": "old-paper:" + OLD_CODE + "native/native.cc:383-385,783-784",
    "traffic.internal_admission_budget": "old-paper:" + OLD_CODE + "native/native.cc:367,701-702",
    "traffic.competitor_profile,competitor_rate,competitor_burst": "old-paper:" + OLD_CODE + "native/native.cc:675-683",
    "traffic.native_path_us": "old-paper:" + OLD_CODE + "native/native.cc:555 (400 and 900 us)",
    "traffic.path_a,path_b": "assumption (G0 uses a common one-slot RLC delay to isolate artifacts)",
    "lending.starts,groups,budget,threshold,reserve,feedback": "old-paper:" + OLD_CODE + "study.py:21-40",
    "lending.end,expiry_floor": "old-paper:" + OLD_CODE + "native/native.cc:436,823-847",
    "lending.fit": "old-paper:" + OLD_CODE + "native/rr-ff-mac-scheduler.cc:928-955",
    "lending.radio_gate,spare_activation,reference_declines": "old-paper:" + CLOSED + "experiment.py:51-53",
    "scenario.t0,score_start,score_end,stop": "assumption (shared warm-up and arrival-based scoring window)",
    "scenario.harq,bler,harq_delay": "assumption (E1/E2 disable HARQ, optional fixed-BLER model)",
    "scenario.queue_limit": "old-paper:" + OLD_CODE + "native/native.cc:527-529 (default no overflow at tested loads)",
    "scenario.generator,competitors,mode,load,seed": "assumption (experimental factors from brief)",
    "policy.pf_alpha,pf_window": "M2:scheduler.model_pf_fairness_exponent,model_pf_update_alpha (see run metadata); assumption for v1 fallback",
    "policy.grid,oracle_limits,bootstrap": "assumption (experiment and solver configuration below)",
}

PACKET_BYTES = 530
UDP_BYTES = 500
NATIVE_PATH_US = (400, 900)
INTERNAL_ADMISSION_BUDGET_MS = 9
REFERENCE_DECLINES = 7
REFERENCE_RADIO_GATE_BYTES = 10_000
REFERENCE_SPARE_ACTIVATION_MS = 323
OLD_RATES = (3, 4, 5)
OLD_STARTS = (332, 336, 340, 344, 348)
PREFILLS = ((0, 0), (317, 8), (319, 32))
LOADS = (0.5, 0.6, 0.7, 0.8, 0.9, 1.0, 1.1, 1.2)
TRAIN_SEEDS = tuple(range(2000, 2020))
TEST_SEEDS = tuple(range(8000, 8020))
E3_SEEDS = tuple(range(18000, 18020))
BOOTSTRAP_DRAWS = 2000
BOOTSTRAP_SEED = 27183
MILP_MAX_EDGES = 3600
MILP_NODES = 4
MPC_MILP_MAX_EDGES = 850
PF_ALPHA = 1
PF_WINDOW_MS = 1000


@dataclass(frozen=True)
class Traffic:
    mode: str = "old"
    generator: str = "G0"
    bytes: int = PACKET_BYTES
    first: int = 220
    offered_start: int = 320
    offered_stop: int = 368
    competitor_stop: int = 404
    base_before: float = 1
    protected_rate: float = 5
    competitor_rate: float = 2
    competitor_profile: str = "stable"
    competitors: int = 1
    competitor_burst: tuple[int, int, int, int, int] = (1, 12, 8, 20, 4)
    burst_offset: int = 14
    burst_width: int = 8
    burst_extra: int = 3
    burst_jitter: int = 3
    prefill: tuple[int, int] = PREFILLS[2]
    cutover: int = 336
    deadline: int = 12
    path_a: int = 1
    path_b: int = 1
    overlap: int = 0
    downtime: int = 0
    old_queue: int = 0
    old_rate: int = 1
    hold_slots: int = 0
    old_frame_cap: int = 0
    old_frame_fps: float | None = None
    catchup_fps: float | None = None
    competitor_path: int | None = None
    rival_frame_mean: int | None = None
    rival_frame_sd: int | None = None
    extra_competitor_packets_per_slot: float = 0
    pace: int | None = None
    pace_always: bool = False
    pace_delay: int = 0
    intra_ratio: float = 3.0
    hold_flush: int = 8
    copies: int = 2
    suppress_duplicates: bool = False
    stale_edge: bool = False
    migration: MigrationPlan | None = None
    rival_deadline: int | None = None
    extra_is_be: bool = False
    fps: float = 60.0
    frame_mean: int = 62_500
    frame_sd: int = 6_250
    frame_jitter: int = 0
    frame_jitter_sd: float = 0
    frame_size_bounds: tuple[float, float] = (0.5, 1.5)
    packet_max: int = 1500
    ftp_file_bytes: int = 500_000
    ftp_mean_idle_ms: float = 500.0


@dataclass(frozen=True)
class Lending:
    groups: int = 3
    minimum_start: int = 324
    end: int = 368
    budget: int = 44
    threshold: int = 2120
    reserve: int = 16
    feedback: int = 1
    expiry_fallback: bool = True


@dataclass(frozen=True)
class Bridge:
    """Mixed clocks and optional edge actions, with all times in slots."""

    cn: int
    tag: bool = False
    tag_rivals: bool = True
    window: int = 0
    extra_offset: int = 0
    min_budget: int | None = None
    hold_budget: int | None = None
    rival_cn: int | None = None
    discard_at_gnb: bool = True
    ingress_budget: int | None = None

    def __post_init__(self):
        if min(self.cn, self.window, self.extra_offset) < 0:
            raise ValueError("Core budget and window parameters must be nonnegative")
        if any(v is not None and v < 0 for v in (
                self.min_budget, self.hold_budget, self.rival_cn, self.ingress_budget)):
            raise ValueError("Budget thresholds must be nonnegative")


@dataclass(frozen=True)
class Scenario:
    radio: Radio
    channel: Channel | Geometry
    traffic: Traffic
    lending: Lending = Lending()
    t0: int = 320
    score_start: int = 320
    score_end: int = 369
    stop: int = 416
    queue_limit: int | None = 262144
    harq: bool = False
    bler: float = 0.1
    harq_delay: int = 8
    announce: bool = True
    deadline_clock: str = "release"
    harq_processing: int = 0
    harq_retries: int = 1
    bridge: Bridge | None = None

    def __post_init__(self):
        if not 0 <= self.score_start < self.score_end <= self.stop or not 0 <= self.t0 < self.stop:
            raise ValueError("Invalid episode or scoring interval")
        if not 0 <= self.bler <= 1 or self.harq_delay < 1 or self.harq_processing < 0 or self.harq_retries < 0:
            raise ValueError("Invalid HARQ parameters")
        if self.bridge is not None and (self.traffic.mode != "xr" or self.deadline_clock != "release"):
            raise ValueError("The bridge requires XR with application release-clock scoring")
        if self.deadline_clock not in ("release", "arrival"):
            raise ValueError("Unknown deadline clock")


def old_scenario(rate=5, background="stable", prefill=2, load=None):
    traffic = Traffic(protected_rate=rate, competitor_profile=background, prefill=PREFILLS[prefill])
    radio = Radio("LTE", 50)
    channel = Channel("fixed", (28, 28))
    if load is not None:
        # Keep the old offered composition 5:2 while scaling both typical rates.
        # This is offered cell load before the fixed +3 packet/ms burst.
        capacity_packets = radio.capacities(28, 14)[radio.prbs] / PACKET_BYTES
        offered = capacity_packets * load
        traffic = replace(traffic, protected_rate=offered * 5 / 7,
                          competitor_rate=offered * 2 / 7)
    return Scenario(radio, channel, traffic)


# Single fallback configuration for E3. Sensitivity values are exploratory assumptions.
E3_PLACEHOLDERS = {
    "prbs": (217, (51, 106, 217)),
    "tdd": ((14, 14, 14, 14, 14, 14, 8, 0, 0, 0), ()),
    "control_symbols": (2, (1, 2, 3)),
    "dmrs_re": (12, (6, 12, 18)),
    "fps": (60.0, (30.0, 60.0, 90.0)),
    "frame_mean": (62_500, (31_250, 62_500, 93_750)),
    "frame_sd": (6_250, (3_125, 6_250, 12_500)),
    "frame_jitter": (0, (0, 1, 2)),
    "packet_max": (1500, (1200, 1500)),
    "deadline_ms": (15.0, (10, 15, 20)),
    "path_a_ms": (3.0, (1, 3, 5)),
    "path_b_ms": (1.0, (0.5, 1, 2)),
    "overlap_ms": (5.0, (2, 5, 10)),
    "downtime_ms": (8.0, (4, 8, 16)),
    "old_queue_packets": (40, (10, 40, 80)),
    "old_rate_packets_per_slot": (20, (10, 20, 40)),
    "mcs": (23, (12, 18, 23, 27)),
    "mcs_radius": (4, (2, 4, 6)),
    "mcs_change_probability": (0.15, (0.05, 0.15, 0.30)),
    "ftp_file_bytes": (500_000, (100_000, 500_000, 1_000_000)),
    "ftp_mean_idle_ms": (500, (250, 500, 1000)),
    "warmup_ms": (80, (50, 80, 120)),
    "origin_after_warmup_ms": (20, (10, 20, 40)),
    "offered_ms": (160, (80, 160, 240)),
    "competitor_profile": ("xr", ("xr", "ftp", "cbr", "full-buffer")),
}
E3_PLACEHOLDERS.update({
    "overhead_re": (0, (0, 6, 12, 18)),
    "rbg_config": (1, (1, 2)),
    "bwp_start": (0, (0,)),
    "layers": (1, (1, 2)),
    "environment": ("umi", ("umi", "uma")),
    "distance_protected": (120, (60, 120, 250)),
    "distance_competitors": ((140, 160, 180, 200), (60, 250)),
    "cqi_floor": (2, (1, 2)),
    "sinr_margin": (0, (-3, 0, 3)),
    "frame_jitter_sd_ms": (0, (0, 2)),
    "frame_jitter_bounds_ms": ((0, 0), ((-4, 4), (-5, 5))),
    "frame_size_bounds": ((0.5, 1.5), ()),
    "frame_std_ratio": (None, (0.03, 0.105)),
    "common_path_ms": (3.0, (0.5, 1, 3, 6)),
    "hold_ms": (20, (0, 5, 10, 20, 40, 66.5)),
    "old_cap_frames": (2, (0, 1, 2, 4)),
    "old_fps": (120, (90, 120, 240)),
    "catchup_fps": (120, (60, 120, 240)),
    "rival_mean": (16_667, (16_667, 62_500)),
    "rival_sd": (1750, (1750, 6562.5)),
    "harq_bler": (0.1, (0, 0.2)),
    "harq_retry_slots": (8, (4, 16)),
})

# Each tuple contains the M2 key and optional path within its value.
E3_PARAM_MAP = {
    "prbs": ("nr_cell.prbs_by_bandwidth_mhz", 80),
    "tdd": ("nr_cell.tdd_smec", "dl_symbols"),
    "control_symbols": ("nr_cell.control_symbols",),
    "dmrs_re": ("nr_cell.pdsch_dmrs_re",),
    "overhead_re": ("nr_cell.pdsch_xoverhead",),
    "rbg_config": ("nr_cell.rbg_configuration",),
    "bwp_start": ("nr_cell.bwp_start_prb",),
    "layers": ("nr_cell.pdsch_layers",),
    "harq_bler": ("nr_cell.harq_first_tx_failure",),
    "harq_retry_slots": ("nr_cell.harq_retry_slots",),
    "fps": ("xr.frame_rate_fps",),
    "frame_mean": ("xr.frame_size_examples", 30, "mean"),
    "frame_sd": ("xr.frame_size_examples", 30, "sd"),
    "frame_std_ratio": ("xr.frame_std_ratio",),
    "frame_size_bounds": ("xr.frame_size_bounds_ratio",),
    "frame_jitter_sd_ms": ("xr.jitter_ms", "sd"),
    "frame_jitter_bounds_ms": ("xr.jitter_ms", "bounds"),
    "deadline_ms": ("xr.cg_pdb_ms",),
    "packet_max": ("xr.max_packet_bytes",),
    "ftp_file_bytes": ("competitors.ftp3_file_bytes",),
    "ftp_mean_idle_ms": ("competitors.ftp3_interarrival_mean_ms",),
    "path_a_ms": ("cutover.g1_delta_a_ms",),
    "path_b_ms": ("cutover.g1_delta_b_ms",),
    "common_path_ms": ("cutover.common_path_ms",),
    "overlap_ms": ("cutover.g2_overlap_ms",),
    "downtime_ms": ("cutover.g3_break_ms",),
    "hold_ms": ("cutover.g4_hold_ms",),
    "old_cap_frames": ("cutover.g4_q_a_cap_frames",),
    "old_fps": ("cutover.g4_mu_a_fps",),
    "catchup_fps": ("cutover.g3_catchup_fps",),
    "rival_mean": ("xr.frame_size_examples", 8, "mean"),
    "rival_sd": ("xr.frame_size_examples", 8, "sd"),
    "carrier": ("channel.carrier_ghz",),
    "speed": ("channel.speed_mps",),
    "heights": ("channel.height_defaults",),
    "eirp": ("channel.eirp_dbm",),
    "rx_gain": ("channel.rx_gain_dbi",),
    "noise_figure": ("channel.noise_figure_db",),
    "inr": ("channel.interference_to_noise_db",),
    "sigma": ("channel.shadow_sigma",),
    "shadow_decorrelation": ("channel.shadow_dcor",),
    "k_db": ("channel.los_k_db",),
    "cqi_thresholds": ("channel.awgn_cqi1_thresholds",),
    "cqi_mcs": ("channel.dl_cqi_to_mcs", "table1"),
}


@cache
def m2_entries():
    path = WORKSPACE / "M2_params/params.yaml"
    if path.exists():
        import yaml
        return yaml.safe_load(path.read_text()) or {}
    return {}


def pf_defaults(slot_ms):
    entries = m2_entries().get("scheduler", {})
    exponent = entries.get("model_pf_fairness_exponent", {}).get("value")
    ewma = entries.get("model_pf_update_alpha", {}).get("value")
    if exponent is not None and ewma is not None:
        return (float(exponent), -slot_ms / log1p(-float(ewma)),
                "M2:scheduler.model_pf_fairness_exponent,model_pf_update_alpha")
    return PF_ALPHA, PF_WINDOW_MS, "assumption"


@cache
def e3_values():
    """Read M2 entries mapped to explicit model keys, with all gaps tagged."""
    values = {key: value for key, (value, _) in E3_PLACEHOLDERS.items()}
    sources = {key: "assumption" for key in values}
    entries = m2_entries()
    for key, (source_key, *selectors) in E3_PARAM_MAP.items():
        section, field = source_key.split(".")
        entry = entries.get(section, {}).get(field, {})
        if "value" not in entry:
            continue
        value = entry["value"]
        for selector in selectors:
            value = value[selector]
        values[key] = value
        sources[key] = f"M2:{source_key}"
        if entry.get("assumption", True):
            sources[key] += " (assumption)"
    return values, sources


def xr_scenario(generator, competitors, pace=None, environment=None):
    values, _ = e3_values()
    radio = Radio("NR", int(values["prbs"]), tuple(values["tdd"]),
                  int(values["control_symbols"]), int(values["dmrs_re"]), int(values["overhead_re"]),
                  int(values["layers"]), int(values["rbg_config"]), int(values["bwp_start"]))
    mcs = int(values["mcs"])
    channel = Channel("stochastic", (mcs,) * (competitors + 1), radius=int(values["mcs_radius"]),
                      change_probability=float(values["mcs_change_probability"]))
    needed = ("carrier", "speed", "heights", "eirp", "rx_gain", "noise_figure", "inr",
              "sigma", "shadow_decorrelation", "k_db", "cqi_thresholds", "cqi_mcs")
    if all(key in values for key in needed):
        env = environment or values["environment"]
        distance = (values["distance_protected"], *values["distance_competitors"][:competitors])
        channel = Geometry(
            env, distance, values["carrier"], values["speed"], radio.slot_ms, radio.prbs,
            (values["heights"][env + "_bs"], values["heights"]["ut"]), values["eirp"][env],
            values["rx_gain"], values["noise_figure"], values["inr"],
            tuple(values["sigma"][env + suffix] for suffix in ("_los", "_nlos")),
            tuple(values["shadow_decorrelation"][env + suffix] for suffix in ("_los", "_nlos")),
            (values["k_db"][env + "_mean"], values["k_db"][env + "_sd"]),
            tuple(values["cqi_thresholds"]), tuple(values["cqi_mcs"]),
            int(values["cqi_floor"]), values["sinr_margin"],
        )

    def slots(ms):
        return round(ms / radio.slot_ms)

    t0 = slots(values["warmup_ms"])
    cutover = t0 + slots(values["origin_after_warmup_ms"])
    end = t0 + slots(values["offered_ms"])
    d = slots(values["deadline_ms"])
    traffic = Traffic(
        mode="xr", generator=generator, first=0, offered_start=t0, offered_stop=end,
        competitor_stop=end, competitors=competitors, cutover=cutover, deadline=d,
        competitor_profile=str(values["competitor_profile"]),
        path_a=slots(values["path_a_ms"] if generator == "G1" else values["common_path_ms"]),
        path_b=slots(values["path_b_ms"] if generator == "G1" else values["common_path_ms"]),
        competitor_path=slots(values["common_path_ms"]),
        rival_frame_mean=round(values["rival_mean"]), rival_frame_sd=round(values["rival_sd"]),
        overlap=slots(values["overlap_ms"]), downtime=slots(values["downtime_ms"]),
        old_queue=int(values["old_queue_packets"]), old_rate=int(values["old_rate_packets_per_slot"]),
        hold_slots=slots(values["hold_ms"]), old_frame_cap=int(values["old_cap_frames"]),
        old_frame_fps=float(values["old_fps"]),
        catchup_fps=(None if values["catchup_fps"] == "burst" else float(values["catchup_fps"])),
        fps=float(values["fps"]), frame_mean=round(values["frame_mean"]), frame_sd=round(values["frame_sd"]),
        frame_jitter=max(int(values["frame_jitter"]), slots(max(values["frame_jitter_bounds_ms"]))),
        frame_jitter_sd=values["frame_jitter_sd_ms"] / radio.slot_ms,
        frame_size_bounds=tuple(values["frame_size_bounds"]), packet_max=int(values["packet_max"]),
        ftp_file_bytes=int(values["ftp_file_bytes"]), ftp_mean_idle_ms=float(values["ftp_mean_idle_ms"]),
        pace=pace,
    )
    lending = Lending(minimum_start=cutover, end=end, budget=end - cutover, threshold=0,
                      feedback=slots(1))
    return Scenario(radio, channel, traffic, lending, t0, t0, end, end + d + traffic.path_a,
                    bler=values["harq_bler"], harq_delay=values["harq_retry_slots"])


def xr_load(scenario, trace, load):
    """Add CBR to intact XR traffic; flag a target below the XR-only load."""
    radio, traffic = scenario.radio, scenario.traffic
    capacity = sum(radio.capacities(trace[t][0], radio.symbols(t))[radio.prbs]
                   for t in range(scenario.t0, traffic.cutover)) / (traffic.cutover - scenario.t0)
    per_slot = radio.slot_ms / 1000
    fixed = (traffic.frame_mean + traffic.competitors * traffic.rival_frame_mean) * traffic.fps * per_slot
    achievable = capacity * load >= fixed
    extra = max(0, capacity * load - fixed) / (traffic.bytes * traffic.competitors)
    traffic = replace(traffic, extra_competitor_packets_per_slot=extra)
    return replace(scenario, traffic=traffic), capacity, (fixed / capacity if capacity else None), achievable


def realized_xr_load(control, capacity, nominal):
    """Paired workload label from released bytes in [t0, cutover), on the control trace."""
    s = control.scenario
    offered = {p.logical: p for p in control.packets if s.t0 <= p.release < s.traffic.cutover}
    total = sum(p.size for p in offered.values())
    xr_only = sum(p.size for p in offered.values() if p.frame is not None)
    budget = capacity * (s.traffic.cutover - s.t0)
    realized = total / budget if budget else None
    xr_load = xr_only / budget if budget else None
    return dict(pre_cutover_source_bytes=total, pre_cutover_xr_bytes=xr_only,
                realized_pre_cutover_load=realized, realized_pre_cutover_xr_load=xr_load,
                realized_xr_over_nominal=xr_only > nominal * budget)
