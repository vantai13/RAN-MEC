"""Fluid event model for E_PREMISE. Time is seconds and KV work is tokens."""

from dataclasses import dataclass, replace
from itertools import product
from math import ceil, floor, inf
import json
from pathlib import Path
from random import Random

CONFIG = json.loads(Path(__file__).with_name("config.json").read_text())
EPS = 1e-8
BLOCK = CONFIG["block_tokens"]


@dataclass(frozen=True)
class UE:
    handover: float
    context: int
    estimate: float
    revision: float
    revised_estimate: float
    wrong: bool
    detour_ms: float


@dataclass
class Job:
    prefix_left: float
    pending: float
    growth: float
    target: int
    started: float
    due: float
    split: float
    sent: float = 0.0
    stopped: bool = False
    finished: float = inf


def sample(k, predictor, seed):
    at_least_two, at_least_three, wrong_rate, early_p90 = CONFIG["predictor"][predictor]
    rng = Random(seed)
    low, high = CONFIG["context_tokens"]
    width = (high - low) // 4
    users = []
    for i in range(k):
        handover = CONFIG["handover_origin_s"] + rng.random() * CONFIG["handover_window_s"]
        context = low + width * ((seed + i) % 4) + rng.randrange(width)
        quantile = rng.random()
        if quantile < at_least_three:
            available = rng.uniform(3, 5)
        elif quantile < at_least_two:
            available = rng.uniform(2, 3)
        else:
            available = rng.uniform(0, 2)
        bias = early_p90 * rng.random() / .9
        error = -bias if rng.random() < .5 else bias / 2
        users.append(UE(handover, context, handover + error,
                        handover - available, handover + rng.uniform(-.1, .1),
                        rng.random() < wrong_rate, rng.uniform(*CONFIG["detour_ms"])))
    return users


def link_rate(gbps, model):
    return gbps * 1e9 / (8 * model["kv_bytes"])


def context_at(user, t, decode):
    return user.context - decode * max(0, user.handover - t)


def pallas_start(now, h_est, context, prefill, decode, rate):
    """Equations (3)–(9), with the online snapshot context as input."""
    remaining = max(0.0, h_est - now)
    limit = min(CONFIG["pallas_window_cap_s"], remaining)
    step = CONFIG["pallas_window_step_s"]
    alpha = CONFIG["pallas_alpha"]

    def objective(window):
        history = floor((context + decode * (remaining - window)) / BLOCK) * BLOCK
        hist_time = history / prefill
        suffix_delay = max(0, decode * window / rate - window)
        sit_residual = max(0, hist_time - window, suffix_delay)
        return alpha * sit_residual + (1 - alpha) * max(0, window - hist_time)

    candidates = [i * step for i in range(int(limit / step) + 1)] + [limit]
    return now + remaining - min(candidates, key=objective)


def new_job(context, now, due, target, split, growth):
    prefix = min(floor(context / BLOCK) * BLOCK, split)
    return Job(prefix, context - prefix, growth, target, now, due, prefix)


def link_alloc(active, rate, equal):
    """Work-conserving sharing, including feed-through of fluid arrivals."""
    allocation = {}
    if equal:
        unsatisfied = len(active)
        for i, job in sorted(active, key=lambda pair: inf if pair[1].pending > EPS
                             else pair[1].growth):
            share = rate / unsatisfied
            value = share if job.pending > EPS else min(share, job.growth)
            allocation[i] = value
            rate -= value
            unsatisfied -= 1
    else:
        for i, job in sorted(active, key=lambda pair: (pair[1].due, pair[0])):
            value = rate if job.pending > EPS else min(rate, job.growth)
            allocation[i] = value
            rate = max(0.0, rate - value)
    return allocation


def advance(jobs, now, end, prefill, rate, equal=False, fcfs=False, parts=None):
    """Integrate until next external event or until all stopped jobs finish."""
    while True:
        gpu = {}
        active = []
        jump = end - now
        for i, job in jobs.items():
            if parts is not None and job.stopped:
                if job.prefix_left <= EPS and parts[i][0] == inf:
                    parts[i][0] = now
                if job.pending <= EPS and parts[i][1] == inf:
                    parts[i][1] = now
            if job.stopped and job.prefix_left <= EPS and job.pending <= EPS:
                job.finished = min(job.finished, now)
            if job.prefix_left > EPS:
                key = (job.started if fcfs else job.due, i)
                if job.target not in gpu or key < gpu[job.target][0]:
                    gpu[job.target] = (key, job)
            if job.pending > EPS or job.growth > EPS:
                active.append((i, job))
        if jump <= EPS:
            return
        allocation = link_alloc(active, rate, equal)
        for _, job in gpu.values():
            jump = min(jump, job.prefix_left / prefill)
        for i, job in active:
            drain = allocation[i] - job.growth
            if drain > EPS and job.pending > EPS:
                jump = min(jump, job.pending / drain)
        if jump == inf:
            assert not gpu and not active
            return
        for _, job in gpu.values():
            job.prefix_left = max(0.0, job.prefix_left - jump * prefill)
        for i, job in active:
            job.sent += jump * allocation[i]
            job.pending = max(0.0, job.pending + jump * (job.growth - allocation[i]))
        now += jump


def optimal_block_split(max_blocks, evaluate):
    """Find the exact grid minimum of max(increasing GPU, decreasing link)."""
    lo, hi = 0, max_blocks
    while lo < hi:
        mid = (lo + hi) // 2
        gpu, link = evaluate(mid * BLOCK)
        if gpu >= link:
            hi = mid
        else:
            lo = mid + 1
    options = [max(0, lo - 1), lo, max_blocks]
    return min(options, key=lambda n: (max(evaluate(n * BLOCK)), n)) * BLOCK


def predicted_split(now, jobs, plans, due, targets, contexts, stopped, prefill, decode, rate):
    """ctHO common split and EDF with fixed proactive starts and frozen active splits."""
    pending = {i: max(now, plans[i]) for i in range(len(due)) if i not in jobs}
    if not pending:
        return 0
    max_context = max(contexts[i] + decode * max(0, pending[i] - now) for i in pending)

    def evaluate(split):
        forecast = {i: replace(j) for i, j in jobs.items()}
        parts = {i: [inf, inf] for i in range(len(due))}
        events = [(t, 0, i) for i, t in pending.items()]
        predicted_ho = [max(now, h) for h in due]
        events.extend((predicted_ho[i], 1, i) for i in range(len(due)) if not stopped[i])
        t = now
        for event_time, kind, i in sorted(events):
            advance(forecast, t, event_time, prefill, rate, parts=parts)
            t = event_time
            if kind == 0:
                history = contexts[i] + decode * max(0, min(t, predicted_ho[i]) - now)
                forecast[i] = new_job(history, t, due[i], targets[i], split,
                                      0 if stopped[i] else decode)
                forecast[i].stopped = stopped[i]
            else:
                forecast[i].stopped = True
                forecast[i].growth = 0
        advance(forecast, t, inf, prefill, rate, parts=parts)
        outstanding = [i for i in parts if i not in jobs or jobs[i].finished == inf]
        return tuple(max([0] + [parts[i][resource] - due[i] for i in outstanding])
                     for resource in range(2))

    return optimal_block_split(int(max_context / BLOCK), evaluate)


def simulate(users, model, rate, policy, true=False, windows=None, fractions=None):
    """Online arms receive observations in time order. Fixed windows define OR candidates."""
    k = len(users)
    prefill, decode = model["prefill_tps"], model["decode_tps"]
    equal = policy == "P2"
    schedules = [inf] * k
    due = [u.handover if true else u.estimate for u in users]
    wrong = [False if true else u.wrong for u in users]
    stopped = [False] * k
    revised = set(range(k)) if true else set()
    wasted = [0.0] * k
    jobs = {}

    def set_start(i, now):
        if policy == "OR":
            schedules[i] = max(now, users[i].handover - windows[i])
        else:
            schedules[i] = pallas_start(now, due[i], context_at(users[i], now, decode),
                                       prefill / k, decode, rate / k)
        schedules[i] = max(now, min(schedules[i], due[i]))

    for i in range(k):
        set_start(i, 0)
    now = 0.0
    while not all(stopped):
        revision = min((u.revision for i, u in enumerate(users) if i not in revised), default=inf)
        handover = min(u.handover for i, u in enumerate(users) if not stopped[i])
        trigger = min(schedules)
        event = min(revision, handover, trigger)
        advance(jobs, now, event, prefill, rate, equal, equal)
        now = event
        if revision == event:
            for i, u in enumerate(users):
                if i in revised or u.revision != event:
                    continue
                revised.add(i)
                if wrong[i] and i in jobs:
                    wasted[i] += jobs.pop(i).sent
                wrong[i] = False
                due[i] = u.revised_estimate
                if i in jobs:
                    jobs[i].due = due[i]
                elif not stopped[i]:
                    set_start(i, now)
        if handover == event:
            for i, u in enumerate(users):
                if u.handover != event:
                    continue
                stopped[i] = True
                due[i] = now
                if wrong[i] and i in jobs:
                    wasted[i] += jobs.pop(i).sent
                wrong[i] = False
                if i in jobs:
                    jobs[i].growth = 0
                    jobs[i].stopped = True
                    jobs[i].due = now
                else:
                    schedules[i] = now
        starting = [i for i, t in enumerate(schedules) if t <= now + EPS]
        if policy == "P3b" and (starting or revision == event):
            peek = [min(schedules[i], max(now, due[i])) for i in range(k)]
            split = predicted_split(now, jobs, peek, due, wrong,
                                    [context_at(u, now, decode) for u in users],
                                    stopped, prefill, decode, rate)
        for i in starting:
            context = context_at(users[i], now, decode)
            if policy == "OR":
                split = floor(context * fractions[i] / BLOCK) * BLOCK
            elif policy != "P3b":
                split = inf
            jobs[i] = new_job(context, now, due[i], int(wrong[i]), split,
                              0 if stopped[i] else decode)
            jobs[i].stopped = stopped[i]
            schedules[i] = inf

    advance(jobs, now, inf, prefill, rate, equal, equal)
    return tuple((max(0, jobs[i].finished - u.handover) + model["activation_s"],
                  wasted[i], jobs[i].sent)
                 for i, u in enumerate(users))


def reactive(users, model, rate):
    """P1 local re-prefill or full transfer, chosen by isolated service time."""
    jobs = {}
    now = 0.0
    prefill = model["prefill_tps"]
    for i, u in sorted(enumerate(users), key=lambda x: x[1].handover):
        advance(jobs, now, u.handover, prefill, rate, fcfs=True)
        now = u.handover
        split = inf if prefill >= rate else 0
        jobs[i] = new_job(u.context, now, now, 0, split, 0)
        if split == inf:
            jobs[i].prefix_left = u.context
            jobs[i].pending = 0
        jobs[i].stopped = True
    advance(jobs, now, inf, prefill, rate, fcfs=True)
    return tuple((jobs[i].finished - u.handover + model["activation_s"], 0.0, jobs[i].sent)
                 for i, u in enumerate(users))


def fifo_end(releases, work, rate):
    clock = 0.0
    ends = []
    for t, load in zip(releases, work):
        if load > 0:
            clock = max(clock, t) + load / rate
            ends.append(clock)
        else:
            ends.append(t)
    return ends


def ctho(users, model, rate):
    """ctHO common padded batch and actual EDF completion recurrence."""
    order = sorted(range(len(users)), key=lambda i: users[i].handover)
    tau = [users[i].handover for i in order]
    sizes = [users[i].context for i in order]
    pf = model["prefill_tps"] / (1 + (len(users) - 1) *
                                CONFIG["ctho_per_extra_user_batch_work"])
    cycle = CONFIG["ctho_batch_cycle_s"]
    launch = ceil(tau[-1] / cycle) * cycle

    def batch_end(prefix):
        return launch + prefix / pf if prefix > 0 else 0.0

    def evaluate(prefix):
        ends = fifo_end(tau, [max(0, c - prefix) for c in sizes], rate)
        return (max(0, batch_end(prefix) - tau[0]), max(c - t for c, t in zip(ends, tau)))

    split = optimal_block_split(ceil(max(sizes) / BLOCK), evaluate)
    payload = [max(0, c - split) for c in sizes]
    ends = fifo_end(tau, payload, rate)
    out = [None] * len(users)
    for i, t, end, load in zip(order, tau, ends, payload):
        out[i] = (max(end, batch_end(split)) - t + model["activation_s"], 0.0, load)
    return tuple(out)


def score(run, itl):
    hits = sum(sit * 1000 <= CONFIG["sit_slo_ms"] + EPS and gap <= CONFIG["itl_slo_ms"]
               for (sit, _, _), gap in zip(run, itl))
    return hits, max(sit for sit, _, _ in run)


def oracle(users, model, rate, itl, candidates):
    """Exact enumeration in the declared policy set, with a physical floor certificate."""
    best = min(candidates, key=lambda run: (-score(run, itl)[0], score(run, itl)[1],
                                             sum(row[1] for row in run)))
    floor_s = model["activation_s"]
    floor_hits = sum(floor_s * 1000 <= CONFIG["sit_slo_ms"] and gap <= CONFIG["itl_slo_ms"]
                     for gap in itl)
    k = len(users)
    examined = 0
    options = list(product(reversed(CONFIG["oracle_windows_s"]),
                           reversed(CONFIG["oracle_prefill_fractions"])))
    if k <= 2:
        choices = product(options + [(0, 0)], repeat=k)
    elif k == 4:
        # Every UE chooses its timing and split from four options.
        choices = product([(4, 1), (4, .5), (4, 0), (2, 1)], repeat=k)
    else:
        # At K=8 search the complete common-window/common-split set.
        choices = ((option,) * k for option in options)
    for choice in choices:
        hits, worst = score(best, itl)
        if hits == floor_hits and worst <= floor_s + EPS:
            break
        windows, fractions = zip(*choice)
        candidate = simulate(users, model, rate, "OR", True, windows, fractions)
        examined += 1
        new_hits, new_worst = score(candidate, itl)
        if (-new_hits, new_worst) < (-hits, worst):
            best = candidate
    hits, worst = score(best, itl)
    return best, examined, hits == floor_hits and worst <= floor_s + EPS
