"""M2 radio/profile settings and one-factor mechanism sensitivity cells."""

from dataclasses import replace
from itertools import product
from math import ceil

from p3m.config import LOADS, e3_values, m2_entries, xr_scenario
from p3m.mechanisms import levels

REGIMES = ("urban_micro_cg_g1", "urban_macro_vr_g3", "n78_smec_tdd_cg_g2_g4")
GENERATORS = {
    "G1": ("g1_delta_a_ms", "g1_delta_b_ms"),
    "G2": ("common_path_ms", "g2_overlap_ms", "g2_copies_per_logical_packet"),
    "G3": ("common_path_ms", "g3_break_ms", "g3_catchup_fps"),
    "G4": ("common_path_ms", "g4_hold_ms", "g4_q_a_cap_frames", "g4_mu_a_fps"),
    "G5": ("common_path_ms", "g5_intra_ratio"),
    "G6": ("g1_delta_a_ms", "g1_delta_b_ms", "g6_hold_ms"),
}
FIELDS = {
    "g1_delta_a_ms": "path_a", "g1_delta_b_ms": "path_b",
    "g2_overlap_ms": "overlap", "g2_copies_per_logical_packet": "copies",
    "g3_break_ms": "downtime", "g3_catchup_fps": "catchup_fps",
    "g4_hold_ms": "hold_slots", "g4_q_a_cap_frames": "old_frame_cap",
    "g4_mu_a_fps": "old_frame_fps", "g5_intra_ratio": "intra_ratio", "g6_hold_ms": "hold_flush",
}
PILOT_SEEDS = (38000, 39000)
E3_TRAIN = tuple(range(18000, 18020))
E3_TEST = tuple(range(28000, 28020))


def settings(generator):
    m2 = m2_entries()["cutover"]
    return {key: tuple(dict.fromkeys((m2[key]["value"], *m2[key]["range"]))) if key in m2 else levels(key)
            for key in GENERATORS[generator]}


def variants(generator):
    design = settings(generator)
    yield "nominal", None, None
    for key, values in design.items():
        for value in values[1:]:
            a = value if key == "g1_delta_a_ms" else design.get("g1_delta_a_ms", (0,))[0]
            b = value if key == "g1_delta_b_ms" else design.get("g1_delta_b_ms", (0,))[0]
            if a < b:  # G1/G6 investigate shorter/equal new paths.
                continue
            yield f"{key}={value}", key, value


def cells():
    for regime, generator in product(REGIMES, GENERATORS):
        # Rotations keep clock and load mixed under strided sharding.
        for (variant, axis, magnitude), n, i, j in product(
                variants(generator), range(1, 5), range(len(LOADS)), range(2)):
            load = LOADS[(i + n) % len(LOADS)]
            clock = ("release", "arrival")[(j + n + i // 4) % 2]
            yield dict(regime=regime, generator=generator, variant=variant, axis=axis,
                       magnitude=magnitude, competitors=n, load=load, clock=clock, harq=False)
    # Paired HARQ sensitivity at the highest load and rival count.
    for i, (regime, generator) in enumerate(product(REGIMES, GENERATORS)):
        for j in range(2):
            clock = ("release", "arrival")[(i // 4 + j) % 2]
            yield dict(regime=regime, generator=generator, variant="nominal", axis=None,
                       magnitude=None, competitors=4, load=1.2, clock=clock, harq=True)


def scenario_for(job):
    m2 = m2_entries()
    common = m2["regimes"]["common"]["value"]
    regime = m2["regimes"][job["regime"]]["value"]
    generator, count = job["generator"], job["competitors"]
    environment, los = regime["channel"].split("_")
    base = xr_scenario(generator, count, environment=environment)
    prbs = regime["prbs"]
    radio = replace(base.radio, prbs=prbs, tdd=tuple(m2["nr_cell"][regime["tdd"]]["value"]["dl_symbols"]),
                    control_symbols=common["control_symbols"], dmrs_re=common["dmrs_re_per_prb"])
    channel = replace(base.channel, prbs=prbs, fixed_los=los == "los",
                      distance_m=(regime["ue_distances_m"]["protected"],
                                  *regime["ue_distances_m"]["competitor_pool"][:count]),
                      eirp_dbm=regime["eirp_dbm"], heights=(regime["bs_height_m"], common["ut_height_m"]))

    def slots(ms):
        return ceil(float(ms) / radio.slot_ms - 1e-9)

    protected, rival = regime["protected"], regime["rival"]
    p_mean = protected["bitrate_mbps"] * 1e6 / (8 * protected["fps"])
    r_mean = rival["bitrate_mbps"] * 1e6 / (8 * rival["fps"])
    values, _ = e3_values()
    t0 = slots(80)
    cut = t0 + slots(70)  # t0 precedes the largest modeled G4 buildup.
    end = t0 + slots(160)
    traffic = replace(base.traffic, path_a=slots(values["common_path_ms"]), path_b=slots(values["common_path_ms"]),
                      cutover=cut, offered_start=t0, offered_stop=end, competitor_stop=end,
                      deadline=slots(levels(protected["profile"].lower() + "_budget_ms")[0]),
                      rival_deadline=slots(levels(rival["profile"].lower() + "_budget_ms")[0]),
                      fps=protected["fps"], frame_mean=round(p_mean), frame_sd=round(p_mean * values["frame_std_ratio"]),
                      rival_frame_mean=round(r_mean), rival_frame_sd=round(r_mean * values["frame_std_ratio"]),
                      extra_is_be=True)
    for key, values in settings(generator).items():
        value = job["magnitude"] if job["axis"] == key else values[0]
        if key == "common_path_ms":
            traffic = replace(traffic, path_a=slots(value), path_b=slots(value))
        else:
            field = FIELDS[key]
            if key.endswith("_ms"):
                value = slots(value)
            elif value == "burst":
                value = None
            traffic = replace(traffic, **{field: value})
    lending = replace(base.lending, minimum_start=cut, end=end, budget=end - cut)
    stop = end + max(traffic.deadline, traffic.rival_deadline) + max(
        traffic.path_a, traffic.path_b, traffic.competitor_path, traffic.hold_flush)
    return replace(base, channel=channel, radio=radio, traffic=traffic, lending=lending, t0=t0,
                   score_start=t0, score_end=end, stop=stop, deadline_clock=job["clock"],
                   harq=job["harq"], harq_processing=levels("harq_processing_slots")[0],
                   harq_retries=levels("harq_max_retries")[0])
