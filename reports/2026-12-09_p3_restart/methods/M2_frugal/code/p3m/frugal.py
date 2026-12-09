"""M2 gates the existing EdgeWarp synchronization at the ladder hint."""

from itertools import product

from p3m.ladder import RADIO, arm_plan
from p3m.migration import slots
from p3m.mobility import HYSTERESIS, MEASURE_MS, SLOT_MS, route_radio


METHOD = "M2"
MARGINS = (("offset", -HYSTERESIS), ("a3_entry", 0.), ("extra_hysteresis", HYSTERESIS))
THRESHOLDS = dict(MARGINS)
M2_OPTIONS = tuple((METHOD, (*radio, gate)) for radio, (gate, _) in product(RADIO, MARGINS))


def observed_margin(ep, hint, offset):
    """Use the last L3 report at the hint, with the same sampling as A3."""
    if hint is None:
        return None
    if hint >= 0:
        delta = ep.delta[hint]
    else:
        cell = ep.cell
        _, reports, anchor, _ = route_radio(cell.env, cell.speed, cell.rivals, cell.los, ep.seed)
        measure = slots(MEASURE_MS, SLOT_MS)
        delta = reports[max(0, anchor + (hint - ep.anchor) // measure)]
    return float(delta - offset - HYSTERESIS)


def select_arm(hint_margin, gate):
    """Select once at the hint without knowing the branch; missing means Cold."""
    return "L4" if hint_margin is not None and hint_margin > THRESHOLDS[gate] else "L1"


def arm_choice(ep, knobs, hint):
    offset, ttt, gate = knobs
    return select_arm(observed_margin(ep, hint, offset), gate), (offset, ttt)


def gated_plan(ep, knobs, hint_correct):
    """Dispatch to an existing ladder plan, including its shared-link transfers."""
    cold_plan = arm_plan(ep, "L1", knobs[:2], hint_correct)
    arm, radio = arm_choice(ep, knobs, cold_plan.hint_slot)
    return cold_plan if arm == "L1" else arm_plan(ep, arm, radio, hint_correct)
