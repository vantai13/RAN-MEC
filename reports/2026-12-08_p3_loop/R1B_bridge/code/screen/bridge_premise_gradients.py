"""Match the premise by every factor except load or rival count."""

from argparse import ArgumentParser
from collections import defaultdict
from csv import DictReader
from pathlib import Path
from statistics import mean

from bridge_experiment import TEST
from bridge_summary import interval, loss, write_csv


def gradients(raw):
    pairs = defaultdict(dict)
    keys = ("generator", "regime", "variant", "offset_ms", "window_ms")
    with open(raw, newline="") as f:
        for row in DictReader(f):
            context = tuple(row[k] for k in keys)
            key = (*context, int(row["seed"]), row["load"], row["competitors"])
            assert row["arm"] not in pairs[key]
            pairs[key][row["arm"]] = loss(row)
    assert len(pairs) == 8000 and all(set(x) == {"S0", "S2"} for x in pairs.values())
    gains = {key: arm["S0"] - arm["S2"] for key, arm in pairs.items()}
    contrasts = defaultdict(lambda: defaultdict(list))
    for (*context, seed, load, rivals), gain in gains.items():
        generator, ms = context[0], context[-1]
        if load == "0.9":
            label = generator, ms, "load_1.1_minus_0.9"
            contrasts[label][seed].append(gains[(*context, seed, "1.1", rivals)] - gain)
        if rivals == "1":
            label = generator, ms, "rivals_4_minus_1"
            contrasts[label][seed].append(gains[(*context, seed, load, "4")] - gain)
    for (generator, ms, axis), buckets in sorted(contrasts.items()):
        assert set(buckets) == set(TEST)
        means = [mean(buckets[seed]) for seed in TEST]
        lo, hi = interval(means)
        yield dict(generator=generator, window_ms=ms, contrast=axis, matched_design_offsets=len(buckets[TEST[0]]),
                   seeds=len(TEST), delta=mean(means), ci_lo=lo, ci_hi=hi)


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("raw", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    rows = list(gradients(args.raw))
    if args.check:
        with args.output.open(newline="") as f:
            expected = list(DictReader(f))
        assert [{k: str(v) for k, v in row.items()} for row in rows] == expected
        print(f"PASS: {len(rows)} matched premise contrasts")
    else:
        write_csv(args.output, rows)


if __name__ == "__main__":
    main()
