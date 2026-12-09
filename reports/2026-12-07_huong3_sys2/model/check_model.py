#!/usr/bin/env python3
"""Independent finite SYS2 checks using integer ticks and exact ranks."""

from collections import Counter, deque
from fractions import Fraction
from itertools import combinations_with_replacement, product
from json import dumps
from math import ceil, inf


STEP = 4
BATCHES = 3
OPPORTUNITIES = 5
TAIL = 3
PROFILES = ((7, 1), (8, 1), (10, 1), (11, 2), (14, 2), (15, 3))


def observe_arrival(ingress, tail, deadline, horizon):
    observed_in_time = tail is not None and tail <= horizon
    if observed_in_time:
        return 'pass' if tail <= ingress + deadline else 'miss'
    return 'miss' if horizon >= ingress + deadline else 'unknown'


def departure_bound(arrivals, floor, tx_initial_bound, deadline):
    """Aggregate cumulative service bound and ranks, with no simulated IDs."""
    elapsed = (deadline - TAIL) // STEP
    if elapsed <= 0:
        return len(arrivals)
    count = Counter(time // STEP for time in arrivals)
    ready = tx_initial_bound
    served = 0
    cumulative = [0]
    for index, capacity in enumerate(floor):
        ready += count[index]
        served = min(ready, served + capacity)
        cumulative.append(served)
    return sum(
        tx_initial_bound + position > cumulative[index // STEP + elapsed]
        for position, index in enumerate(arrivals, start=1)
    )


def departures(arrivals, floor, qtx, qif, extra_capacity):
    """Concrete right-edge timeline. Old IF originals start outside TX."""
    queue = deque(range(-qtx, 0))
    initial_flight = range(-qtx - qif, -qtx)
    submit = dict.fromkeys(initial_flight, 0)
    complete = {packet: TAIL - position for position, packet in enumerate(initial_flight)}
    batch = 0
    for index, capacity in enumerate(floor, start=1):
        edge = index * STEP
        while batch < len(arrivals) and arrivals[batch] < edge:
            queue.append(batch)
            batch += 1
        headroom = int(extra_capacity and (index + qif) % 2 == 0)
        for _ in range(min(len(queue), capacity + headroom)):
            packet = queue.popleft()
            submit[packet] = edge
            latency = (packet + qif + index) % (TAIL + 1)
            complete[packet] = edge + latency
    return submit, complete


def check_queue_grid():
    checked = Counter()
    for counts, floor, qtx, qif, late_arrivals, extra_capacity in product(
        product(range(3), repeat=BATCHES),
        product(range(2), repeat=OPPORTUNITIES),
        range(3), range(3), (False, True), (False, True),
    ):
        arrivals = [batch * STEP + int(late_arrivals) * (STEP - 1)
                    for batch, count in enumerate(counts) for _ in range(count)]
        submit, complete = departures(arrivals, floor, qtx, qif, extra_capacity)
        checked['timelines'] += 1
        checked['timelines_with_positive_qtx_and_qif'] += bool(qtx and qif)
        for deadline, elapsed in PROFILES:
            assert (deadline - TAIL) // STEP == elapsed
            for slack in (0, 1):
                bound = departure_bound(arrivals, floor, qtx + slack, deadline)
                stage1_late = 0
                end_to_end_late = 0
                for packet, ingress in enumerate(arrivals):
                    cutoff = (ingress // STEP + elapsed) * STEP
                    stage1_late += submit.get(packet, inf) > cutoff
                    end_to_end_late += complete.get(packet, inf) > ingress + deadline
                    if submit.get(packet) == cutoff:
                        checked['on_right_edge_submissions'] += 1
                    if complete.get(packet) == ingress + deadline:
                        checked['on_deadline_completions'] += 1
                assert end_to_end_late <= stage1_late <= bound, (
                    counts, floor, qtx, qif, late_arrivals, extra_capacity,
                    deadline, slack, end_to_end_late, stage1_late, bound,
                )
                checked['inequality_checks'] += 1
                checked['nonempty_checks'] += bool(arrivals)
    return checked


def check_censoring():
    checked = Counter()
    for ingress, deadline, horizon, completion in product(
        range(3), range(1, 6), range(9), (*range(14), None),
    ):
        if completion is not None and completion < ingress:
            continue
        label = observe_arrival(ingress, completion, deadline, horizon)
        truth_late = completion is None or completion > ingress + deadline
        assert int(label == 'miss') <= truth_late <= int(label != 'pass')
        checked[label] += 1
    return checked


def check_conformal():
    base = Counter()
    scores = (-1, 0, 1, inf)
    for count, delta in product((2, 4, 5), (Fraction(1, 5), Fraction(1, 3), Fraction(1, 2))):
        rank = ceil((count + 1) * (1 - delta))
        for exchangeable_block in combinations_with_replacement(scores, count + 1):
            violations = 0
            for index, test in enumerate(exchangeable_block):
                calibration = exchangeable_block[:index] + exchangeable_block[index + 1:]
                cutoff = calibration[rank - 1] if rank <= count else inf
                violations += test > cutoff
                if cutoff == inf:
                    base['infinite_threshold_abstentions'] += 1
                base['test_placements'] += 1
            assert Fraction(violations, count + 1) <= delta
            base['exchangeable_blocks'] += 1
    return base


def falsifiers():
    late_release = 3
    edge = STEP
    short_deadline = STEP - 1
    new_before_edge = 0
    left_edge_advertised = 0
    assert left_edge_advertised < late_release <= edge
    assert (short_deadline - TAIL) // STEP == 0
    assert edge + TAIL > late_release + short_deadline
    assert departure_bound([late_release], (1,), 0, short_deadline) == 1

    assert departure_bound([new_before_edge], (1, 1), 0, 7) == 0
    assert departure_bound([new_before_edge], (1, 1), 1, 7) == 1

    submitted = edge
    assert observe_arrival(submitted, edge + TAIL, TAIL, edge + 1) == 'unknown'
    assert observe_arrival(submitted, edge + TAIL + 1, TAIL, edge + 1) == 'unknown'
    assert observe_arrival(submitted, edge + TAIL, TAIL, edge + TAIL) == 'pass'
    assert observe_arrival(submitted, edge + TAIL + 1, TAIL, edge + TAIL) == 'miss'
    assert observe_arrival(submitted, None, TAIL, edge + TAIL) == 'miss'

    partial_head, in_flight, new_sdu = -1, -2, 0
    remaining_new = {partial_head: 2, new_sdu: 5}
    pieces_at_edge = ((in_flight, 5, True), (in_flight, 5, True), (partial_head, 1, False))
    first_submissions = []
    for packet, bytes_sent, retransmission in pieces_at_edge:
        if retransmission:
            continue
        remaining_new[packet] -= bytes_sent
        if remaining_new[packet] == 0:
            first_submissions.append(packet)
    assert len(pieces_at_edge) >= 1 and not first_submissions
    assert remaining_new == {partial_head: 1, new_sdu: 5}

    qif = {in_flight: (0, 5)}
    alleged_initial_bound = 0
    assert len(qif) > alleged_initial_bound
    assert edge + (TAIL + 1) > new_before_edge + 7

    last_batch = 2 * STEP
    assert departure_bound([last_batch], (0, 0, 1), 0, 7) == 0
    assert departure_bound([last_batch], (0, 0, 0), 0, 7) == 1
    return [
        'left-edge service with a late arrival and a clipped zero horizon',
        'understated qTX hides an old head-of-line SDU',
        'censored prefix has both a passing and a failing continuation',
        'duplicate retransmissions do not create a new whole-SDU submission',
        'outstanding qIF invalidates the claimed initial domain or tail',
        'dropping service coverage at the final required right edge is unsafe',
    ]


def main():
    print(dumps({
        'alignment_and_safety': check_queue_grid(),
        'censoring_bounds': check_censoring(),
        'finite_sample_ranks': check_conformal(),
        'premise_falsifiers': falsifiers(),
    }, indent=2, sort_keys=True))


if __name__ == '__main__':
    main()
