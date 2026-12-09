"""Train selection and interval arithmetic for the own-point estimator."""

from collections import defaultdict

CASES = ("control", "cutover")
LEVELS = ("I0", "I0+C", "I1", "I2", "E")
ALL_LEVELS = (*LEVELS, "all")
EXACT = ("MILP", "witness-optimal")
TRAIN_GRID_SIZE = 5


def grid_targets(scores):
    """Pick evenly spaced ranks among the attained competitor counts."""
    values = sorted({score["competitor_met"] for score in scores.values()})
    steps = min(len(values), TRAIN_GRID_SIZE) - 1
    return {values[i * (len(values) - 1) // steps] for i in range(steps + 1)} if steps else set(values)


def oracle_intervals(scores, points):
    """Tighten train brackets using monotonicity and all scheduler witnesses."""
    attainable = sorted({row["competitor_met"] for row in scores.values()})
    solved = {int(target): point for target, point in points.items()}
    if set(solved) != grid_targets(scores):
        raise ValueError("Training grid targets")
    max_protected = next(iter(scores.values()))["protected_offered"]
    brackets = {}
    for target in attainable:
        lo = max(row["protected_met"] for row in scores.values() if row["competitor_met"] >= target)
        hi = max_protected
        for other, point in solved.items():
            if other >= target:
                lo = max(lo, point["bound"] if point["mode"] in EXACT else point["witness"])
            if other <= target:
                hi = min(hi, point["bound"])
        if lo > hi:
            raise ValueError(f"Inconsistent training frontier at competitor count {target}")
        brackets[target] = lo, hi
    return brackets


def select_own_train(training, panel):
    """Minimize the upper endpoint of train mean gap when gaps are bracketed."""
    sample = len(training)
    selected = {}
    for ms in training[0]["arms"]["control"]:
        totals = {case: defaultdict(lambda: [0, 0, 0]) for case in CASES}
        for seed in training:
            for case in CASES:
                counts = seed["arms"][case][ms]
                intervals = oracle_intervals(counts, seed["oracle"][case][ms])
                for name, row in counts.items():
                    lo, hi = intervals[row["competitor_met"]]
                    p = row["protected_met"]
                    sums = totals[case][name]
                    sums[0] += lo - p
                    sums[1] += hi - p
                    sums[2] += p

        def choose(case, names):
            def rank(name, endpoint):
                return totals[case][name][endpoint], -totals["control"][name][2], name

            winner = min(names, key=lambda name: rank(name, 1))
            lo, hi, _ = totals[case][winner]
            return dict(policy=winner, mean_gap_lower=lo / sample, mean_gap_upper=hi / sample,
                        mean_protected_control=totals["control"][winner][2] / sample,
                        certified_minimizer=all(rank(winner, 1) <= rank(name, 0)
                                                for name in names if name != winner))

        selected[ms] = {}
        for level in ALL_LEVELS:
            candidates = [name for name in panel if level == "all" or panel[name][0] == level]
            selected[ms][level] = {case: choose(case, candidates) for case in CASES}
    return selected


def selected_names(selection):
    return {choice["policy"] for level in selection.values() for choice in level.values()}


def gap_intervals(counts, point):
    """Return the relaxed frontier and physical RBG gap intervals."""
    p = counts["protected_met"]
    upper = point["bound"] - p
    witness = point["witness"] - p
    return (upper if point["mode"] in EXACT else witness, upper), (witness, upper)


def difference(cutover, control):
    return cutover[0] - control[1], cutover[1] - control[0]
