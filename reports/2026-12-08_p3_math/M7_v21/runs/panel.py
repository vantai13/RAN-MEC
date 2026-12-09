"""Shared policy panel and fair training grid for LTE and NR explorations."""

from dataclasses import replace
from itertools import product

from p3m.config import pf_defaults
from p3m.mechanisms import levels
from p3m.policies import RR, Spec

WEIGHTS = (0.5, 1.0, 2.0)
FLOORS = (0, 25, 50, 75, 100)


def scheduler_panel(scenario, *, nr=False):
    slot = scenario.radio.slot_ms
    exponent, default_ms, _ = pf_defaults(slot)
    cutover = scenario.traffic.cutover
    timer = round(levels("pdcp_discard_ms")[0] / slot)
    qos = scenario.traffic.deadline * slot
    quantize = lambda ms: round(ms / slot)
    arms = [("RR", replace(RR, discard_timer=timer)),
            ("MW", Spec("MW", "MW", discard_timer=timer)),
            ("EDF", Spec("EDF", "EDF")),
            ("SMEC", Spec("SMEC", "SMEC", pf_ms=default_ms, pf_alpha=exponent))]
    for variant, ms in zip(("default", "500", "1000"), (default_ms, 500, 1000), strict=True):
        arms.append(("PF", Spec(f"PF-{variant}", "PF", pf_ms=ms, pf_alpha=exponent, discard_timer=timer)))
    for method in ("M-LWDF", "EXP-rule"):
        grid = levels("mlwdf_violation" if method == "M-LWDF" else "exp_factor")
        for v, value in enumerate(grid[:3]):
            arms.append((method, Spec(f"{method}-{v}", method, pf_ms=default_ms, discard_timer=timer,
                                      qos_ms=qos, exp_c=levels("exp_c")[0],
                                      **({"qos_violation": value} if method == "M-LWDF" else {"exp_factor": value}))))
    for margin in (0, 530, 1060):
        arms.append(("EDF-drop", Spec(f"EDF-drop-{margin}", "EDF-drop", drop_margin=margin)))
    for margin in (0, scenario.radio.rbg_size, 2 * scenario.radio.rbg_size):
        arms.append(("shed", Spec(f"shed-{margin}", "shed", drop_margin=margin)))
    for method, gate in product(("RR", "PF"), ("fixed", "receiver", "expiry")):
        family = f"LEND-{method}-{gate}"
        for v, (offset, groups) in enumerate(zip((-4, 0, 4), (1, 2, 3), strict=True)):
            start = cutover + quantize(offset) if gate == "fixed" else cutover
            historical = Spec(f"{family}-{v}", method, loan=gate, start=start,
                              groups=None if gate == "fixed" else groups,
                              discard_timer=timer, pf_alpha=exponent, pf_ms=default_ms)
            arms.append((family, historical))
            priority = f"{family}-priority"
            arms.append((priority, replace(historical, name=f"{priority}-{v}", loan_floor=0.5)))
    timers = levels("pdcp_discard_ms")
    timer_grid = [timers[0], min(x for x in timers if isinstance(x, (float, int)) and x != timers[0]),
                  max(x for x in timers if isinstance(x, (float, int)) and x != timers[0])]
    for family, spec in tuple(arms):
        if spec.level in ("I0", "I0+C") and spec.name in (
                "RR", "MW", "PF-default", "M-LWDF-0", "EXP-rule-0"):
            arms.extend((family, replace(spec, name=f"{spec.name}-timer{ms:g}", discard_timer=quantize(ms)))
                        for ms in timer_grid[1:])
    for forecast in ("held", "mean") if nr else ("held",):
        delays, errors = levels("plan_delay_ms"), levels("plan_error")
        delays = (delays[0], min(delays[1:], key=lambda value: abs(value - 2)), max(delays))
        configurations = [(f"h{h}-p{r}", h, r, delays[0], errors[0])
                          for h, r in ((8, 4), (12, 4), (16, 8))]
        configurations += [(f"delay{delay:g}", 8, 4, delay, errors[0]) for delay in delays[1:]]
        configurations += [(f"error{error:g}", 8, 4, delays[0], error) for error in errors[1:]]
        for label, h, r, delay, error in configurations:
            spec = Spec(f"PLAN-MPC-{forecast}-{label}", "MPC", horizon=quantize(h), period=quantize(r),
                        forecast=forecast, signal_delay=quantize(delay), plan_error=error)
            arms.append((f"PLAN-MPC-{forecast}", spec))
            if delay == delays[0] and error == errors[0]:
                arms.append((f"PLAN-MPC-{forecast}-no-plan",
                             replace(spec, name=spec.name.replace("PLAN-MPC-", "PLAN-MPC-no-plan-", 1),
                                     uses_plan=False)))
    return [(family, replace(spec, name=f"{spec.name}@{weight:g}", weight=weight))
            for family, spec in arms for weight in WEIGHTS]


def effective_spec(spec, scenario):
    """Share results across policies with identical inputs on the no-cutover trace."""
    canonical = replace(spec, name="")
    if scenario.traffic.generator == "none":
        canonical = replace(canonical, loan=None, loan_floor=None, start=None, groups=None,
                            uses_plan=False, signal_delay=0, plan_error=0)
    return canonical
