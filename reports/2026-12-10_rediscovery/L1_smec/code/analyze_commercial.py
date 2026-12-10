"""Recount commercial E2E misses and describe episodes using publication artifacts."""

import argparse
import csv
import hashlib
import re
from collections import defaultdict
from pathlib import Path


SLO_MS = 100
FPS = {"ar": 30, "ss": 60}
FRAME = re.compile(r"(\d+)\s+(\d+(?:\.\d+)?)\s*ms")


def read_csv(path):
    with path.open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def write_csv(path, rows):
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def read_frames(path):
    raw = path.read_bytes()
    lines = raw.decode("utf-8").splitlines()
    if not lines or not lines[0].lstrip().startswith("Frame"):
        raise ValueError(f"Unexpected E2E header: {path}")
    rows = []
    frames = {}
    for line in lines[1:]:
        match = FRAME.fullmatch(line.strip())
        if match:
            number, latency = int(match[1]), float(match[2])
            rows.append(latency)
            frames[number] = min(latency, frames.get(number, latency))
    return hashlib.sha256(raw).hexdigest(), rows, frames


def quantile(values, percentile):
    values = sorted(values)
    if not values:
        return ""
    position = (len(values) - 1) * percentile / 100
    lower = int(position)
    upper = min(lower + 1, len(values) - 1)
    return values[lower] + (position - lower) * (values[upper] - values[lower])


def percent(numerator, denominator):
    return 100 * numerator / denominator


def episodes(frames):
    """Yield maximal runs of consecutive observed IDs with latency > SLO."""
    start = previous = None
    for number, value in sorted(frames.items()):
        if start is not None and (number != previous + 1 or value <= SLO_MS):
            yield start, previous
            start = None
        if value > SLO_MS and start is None:
            start = number
        previous = number
    if start is not None:
        yield start, previous


def boundary(frames, neighbor):
    if neighbor in frames:
        return "observed_pass"
    if min(frames) <= neighbor <= max(frames):
        return "missing_id"
    return "file_boundary"


def record_file(entry, root):
    path = Path(entry["file"])
    _, study, app, city, folder, _ = path.parts
    key = (study, app, city, folder.removeprefix("result-"))
    digest, raw, frames = read_frames(root / path)
    if (digest, len(raw), len(frames)) != (
        entry["sha256"], int(entry["numeric_rows"]), int(entry["unique_indices"])
    ):
        raise ValueError(f"Raw input differs from the existing manifest: {path}")
    return key, frames, raw


def summarize(key, file_rows, run_count, missing, lengths, start_gaps, bounded,
              recurrence_intervals):
    study, app, city, condition = key
    data = [latency for _, frames in file_rows for latency in frames.values()]
    misses = sum(latency > SLO_MS for latency in data)
    if misses != sum(lengths):
        raise AssertionError(f"Episode counts do not reconcile for {key}")
    frames_per_second = FPS[app]
    span_frames = len(data) + missing
    by_second = lambda frames: frames / frames_per_second if frames != "" else ""
    return {
        "study": study, "app": app, "city": city, "condition": condition,
        "files": run_count, "fps_nominal": frames_per_second, "frames": len(data),
        "misses": misses, "miss_pct": percent(misses, len(data)),
        "exactly_at_slo": data.count(SLO_MS), "missing_ids": missing,
        "e2e_p50_ms": quantile(data, 50), "e2e_p95_ms": quantile(data, 95),
        "e2e_p99_ms": quantile(data, 99), "episodes": len(lengths),
        "episodes_bounded_by_pass": bounded,
        "nominal_span_minutes": span_frames / frames_per_second / 60,
        "episodes_per_nominal_minute": len(lengths) * 60 * frames_per_second / span_frames,
        "episodes_len_1": lengths.count(1),
        "episodes_len_2_5": sum(2 <= length <= 5 for length in lengths),
        "episodes_len_6_30": sum(6 <= length <= 30 for length in lengths),
        "episodes_len_ge_31": sum(length >= 31 for length in lengths),
        "episode_len_p50_frames": quantile(lengths, 50),
        "episode_len_p95_frames": quantile(lengths, 95),
        "episode_len_p99_frames": quantile(lengths, 99),
        "episode_len_max_frames": max(lengths, default=0),
        "episode_p50_nominal_s": by_second(quantile(lengths, 50)),
        "episode_p95_nominal_s": by_second(quantile(lengths, 95)),
        "episode_p99_nominal_s": by_second(quantile(lengths, 99)),
        "episode_max_nominal_s": by_second(max(lengths, default=0)),
        "adjacent_start_gaps_n": len(start_gaps),
        "adjacent_start_gap_p50_nominal_s": by_second(quantile(start_gaps, 50)),
        "adjacent_start_gap_p95_nominal_s": by_second(quantile(start_gaps, 95)),
        "gap_free_confirmed_restart_gaps_n": len(recurrence_intervals),
        "gap_free_confirmed_restart_p50_nominal_s": by_second(quantile(recurrence_intervals, 50)),
    }


def score_group(key, file_rows):
    detailed = []
    lengths = []
    start_gaps = []
    recurrence_intervals = []
    bounded = missing = 0
    for entry, frames in file_rows:
        present = sorted(frames)
        index = {number: i for i, number in enumerate(present)}
        missing += present[-1] - present[0] + 1 - len(present)
        previous_start = None
        for start, end in episodes(frames):
            length = end - start + 1
            lengths.append(length)
            left, right = boundary(frames, start - 1), boundary(frames, end + 1)
            bounded += left == right == "observed_pass"
            gap = ""
            gap_free = ""
            if previous_start is not None:
                gap = start - previous_start
                start_gaps.append(gap)
                gap_free = index[start] - index[previous_start] == gap
                if gap_free:
                    recurrence_intervals.append(gap)
            previous_start = start
            detailed.append({
                "file": entry["file"], "start_frame": start, "end_frame": end,
                "frames": length, "duration_nominal_s": length / FPS[key[1]],
                "left_boundary": left, "right_boundary": right,
                "previous_start_gap_frames": gap, "previous_start_gap_free": gap_free,
            })
    summary = summarize(key, file_rows, len(file_rows), missing, lengths,
                        start_gaps, bounded, recurrence_intervals)
    return summary, detailed


def replicate(raw_groups):
    """Reproduce artifact threshold convention and expose frame-count sensitivity."""
    reported = {
        ("ss", "Dallas", "nostress"): 7,
        ("ss", "Nanjing", "nostress"): 20,
        ("ss", "Seoul", "nostress"): 47,
        ("ss", "Dallas", "busy"): None,
        ("ar", "Dallas", "nostress"): None,
        ("ar", "Nanjing", "nostress"): None,
        ("ar", "Seoul", "nostress"): None,
        ("ar", "Dallas", "busy"): None,
    }
    results = []
    for (app, city, condition), paper in reported.items():
        selected = raw_groups[("e2e-results", app, city, condition)]
        raw = [latency for _, rows, _ in selected for latency in rows]
        frames = [x for _, _, values in selected for x in values.values()]
        raw_strict_misses = sum(latency >= SLO_MS for latency in raw)
        strict_pct = percent(raw_strict_misses, len(raw))
        results.append({
            "app": app, "city": city, "condition": condition,
            "author_pct_rounded": "" if paper is None else paper,
            "author_text_bound": ">98%" if app == "ar" and condition == "busy" else "",
            "raw_rows": len(raw), "raw_exactly_at_slo": raw.count(SLO_MS),
            "raw_miss_ge_n": raw_strict_misses, "raw_miss_ge_pct": strict_pct,
            "raw_miss_gt_n": sum(x > SLO_MS for x in raw),
            "unique_frames": len(frames), "unique_miss_gt_n": sum(x > SLO_MS for x in frames),
            "unique_miss_gt_pct": percent(sum(x > SLO_MS for x in frames), len(frames)),
            "raw_minus_author_pp": "" if paper is None else strict_pct - paper,
            "raw_above_lower_bound_pp": strict_pct - 98 if app == "ar" and condition == "busy" else "",
        })
    return results


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--artifact", type=Path, required=True)
    parser.add_argument("--prior", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()

    groups = defaultdict(list)
    raw_groups = defaultdict(list)
    study_hashes = set()
    manifest = [row for row in read_csv(args.prior / "file_inventory.csv") if row["kind"] == "e2e"]
    for entry in manifest:
        key, frames, raw = record_file(entry, args.artifact)
        raw_groups[key].append((entry["file"], raw, frames))
        identity = (*key, entry["sha256"])
        if identity not in study_hashes:
            study_hashes.add(identity)
            groups[key].append((entry, frames))

    old = {
        tuple(row[field] for field in ("study", "app", "city", "condition")): row
        for row in read_csv(args.prior / "decomposition.csv")
    }
    if groups.keys() != old.keys():
        raise AssertionError("Commercial group coverage differs from decomposition.csv")
    summaries, all_episodes, partition = [], [], []
    for key, files in sorted(groups.items()):
        summary, runs = score_group(key, files)
        reference = old[key]
        for new, old_name in (("frames", "e2e_n"), ("misses", "miss_n"),
                              ("missing_ids", "missing_inside_span_n")):
            if summary[new] != int(reference[old_name]):
                raise AssertionError(f"Counting differs from decomposition.csv for {key}: {new}")
        summaries.append(summary)
        all_episodes.extend(runs)
        fields = ("miss_n", "attributable_miss_n", "unattributed_miss_n",
                  "compute_only_n", "network_only_n", "both_n", "neither_n",
                  "compute_only_pct", "network_only_pct", "both_pct", "neither_pct")
        available = {field: reference[field] for field in fields}
        classified = int(available["attributable_miss_n"])
        if classified and sum(int(available[field]) for field in fields[3:7]) != classified:
            raise AssertionError(f"Decomposition does not sum for {key}")
        partition.append({**dict(zip(("study", "app", "city", "condition"), key)), **available})

    args.out.mkdir(parents=True, exist_ok=True)
    replication = replicate(raw_groups)
    write_csv(args.out / "replication.csv", replication)
    write_csv(args.out / "burst_summary.csv", summaries)
    write_csv(args.out / "bursts.csv", all_episodes)
    write_csv(args.out / "decomposition_reused.csv", partition)
    print(f"Verified {len(manifest)} E2E file hashes and {len(groups)} groups against prior counts")
    print(f"Detected {len(all_episodes)} episodes without joining files or inventing missing IDs")
    for result in replication:
        print(result)


if __name__ == "__main__":
    main()
