"""Compare rescored CSV fields against production after the rescore is complete."""

from collections import Counter, defaultdict
import csv
import json

from rescore import HERE, LEVELS, PRODUCTION, WINDOWS


def csv_index(path, keys):
    with path.open(encoding="utf-8", newline="") as handle:
        reader = csv.DictReader(handle)
        fields = reader.fieldnames
        rows = {}
        if not fields or len(set(fields)) != len(fields):
            raise ValueError(f"Missing or duplicate CSV headers: {path}")
        for row in reader:
            key = tuple(row[k] for k in keys)
            if key in rows or None in row or any(value is None for value in row.values()):
                raise ValueError(f"Duplicate key or malformed row: {path}, {key}")
            rows[key] = row
    return fields, rows


def compare(dataset, actual, expected, keys, mismatches):
    actual_fields, actual_rows = actual
    expected_fields, expected_rows = expected
    shared = [field for field in expected_fields if field in actual_fields]
    stats = Counter()
    by_field = Counter()
    missing_fields = sorted(set(expected_fields) - set(actual_fields))
    extra_fields = sorted(set(actual_fields) - set(expected_fields))
    for field in missing_fields:
        mismatches.writerow(dict(dataset=dataset, field=field, problem="missing column"))
    for field in extra_fields:
        mismatches.writerow(dict(dataset=dataset, field=field, problem="extra column"))
    for key in sorted(actual_rows.keys() | expected_rows.keys()):
        location = dict(zip(keys, key, strict=True))
        if key not in actual_rows or key not in expected_rows:
            problem = "missing row" if key not in actual_rows else "extra row"
            mismatches.writerow(dict(dataset=dataset, **location, problem=problem))
            stats[problem] += 1
            continue
        a, e = actual_rows[key], expected_rows[key]
        equal = True
        for field in shared:
            stats["compared"] += 1
            if a[field] == e[field]:
                stats["matched"] += 1
                continue
            equal = False
            by_field[field] += 1
            mismatches.writerow(dict(dataset=dataset, **location, field=field, problem="different value",
                                     computed=a[field], production=e[field]))
        stats["paired_rows"] += 1
        stats["matching_rows"] += equal and not missing_fields and not extra_fields
    return {
        "computed_rows": len(actual_rows), "reference_rows": len(expected_rows),
        "paired_rows": stats["paired_rows"], "matching_rows": stats["matching_rows"],
        "columns_compared_per_row": len(shared), "fields_compared": stats["compared"],
        "fields_matched": stats["matched"], "fields_mismatched": stats["compared"] - stats["matched"],
        "missing_rows": stats["missing row"], "extra_rows": stats["extra row"],
        "missing_columns": missing_fields, "extra_columns": extra_fields,
        "mismatches_by_field": dict(by_field),
    }


def extract_production_flags(summary, flag_fields):
    """Rediscover the historical switch flag from rescored rows, including 'all'."""
    windows = defaultdict(list)
    contexts = {}
    stats = Counter()
    for row in summary.values():
        windows[row["cell_id"], row["window_ms"]].append(row)
        contexts[row["cell_id"]] = row

    rows = {}
    for cell_id, context in contexts.items():
        row = {field: context[field] for field in flag_fields if field in context}
        passes = []
        for window in WINDOWS:
            subset = windows[cell_id, window]
            if {item["level"] for item in subset} != {*LEVELS, "all"}:
                raise ValueError(f"Incomplete level panel: {cell_id}, {window}")
            for column in ("h_switch_pp_lower", "h_switch_pp_upper", "h_switch_rbg_pp_lower"):
                values = [item[column] for item in subset]
                number = min(map(float, values)) if all(values) else None
                row[f"w{window}_min_{column}"] = str(number) if number is not None else ""
            pp = row[f"w{window}_min_h_switch_pp_lower"]
            rbg = row[f"w{window}_min_h_switch_rbg_pp_lower"]
            passes.append(bool(pp and rbg and float(pp) >= 10 and float(rbg) > 0))
        row["screening_flag"] = str(all(passes))
        stats["legacy_switch_flags"] += all(passes)
        rows[cell_id,] = row
    return (list(rows[next(iter(rows))]), rows), stats["legacy_switch_flags"]


def sanity_groups(computed, reference):
    groups = defaultdict(Counter)
    fieldnames = ("generator", "clock", "window_ms")
    for key in sorted(computed.keys() | reference.keys()):
        row = computed.get(key) or reference[key]
        group = groups[tuple(row[field] for field in fieldnames)]
        for label, source in (("computed", computed), ("reference", reference)):
            if key not in source:
                continue
            group[f"{label}_cells"] += 1
            gain = int(source[key]["cutover_gain"])
            group[f"{label}_cells_increased"] += gain > 0
            if gain > 0:
                group[f"{label}_net_frames_in_gaining_cells"] += gain
                if source[key]["reason"] == "Claude rà soát":
                    group[f"{label}_review"] += 1
                else:
                    group[f"{label}_earlier"] += 1
    counters = ("cells", "cells_increased", "net_frames_in_gaining_cells", "review", "earlier")
    columns = [f"{label}_{field}" for label in ("computed", "reference") for field in counters]
    with (HERE / "sanity_groups.csv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=[*fieldnames, *columns])
        writer.writeheader()
        for group, stats in sorted(groups.items()):
            writer.writerow(dict(zip(fieldnames, group, strict=True), **{c: stats[c] for c in columns}))


def threshold_counts(flags, production_flags):
    stats = Counter()
    keys = ("cell_id",)
    fields = ("generator", "clock", "regime", "variant", "load", "competitors",
              *keys, "fixed_flag_10pp", "switch_flag_10pp", "fixed_ge_5pp_windows", "switch_ge_5pp_windows")
    with (HERE / "screening_hits.csv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        for key, row in flags.items():
            stats["cells"] += 1
            qualifies = False
            for kind in ("fixed", "switch"):
                flag = row[f"{kind}_flag_10pp"] == "True"
                windows = row[f"{kind}_ge_5pp_windows"].split()
                qualifies |= flag or bool(windows)
                stats[f"{kind}_flag_10pp"] += flag
                stats[f"{kind}_ge_5pp_either"] += bool(windows)
                stats[f"{kind}_ge_5pp_both"] += len(windows) == len(WINDOWS)
                for window in WINDOWS:
                    stats[f"{kind}_ge_5pp_w{window}"] += window in windows
            legacy = production_flags.get(key, {}).get("screening_flag")
            stats["fixed_flag_cells_different_from_production"] += row["fixed_flag_10pp"] != legacy
            stats["switch_flag_cells_different_from_production"] += row["switch_flag_10pp"] != legacy
            if qualifies:
                writer.writerow({field: row[field] for field in fields})
    return dict(stats)


def main():
    summary_keys = ("cell_id", "window_ms", "level")
    sanity_keys = ("cell_id", "window_ms")
    flag_keys = ("cell_id",)
    summary = csv_index(HERE / "own_summary.csv", summary_keys)
    deadline = csv_index(HERE / "deadline_sanity.csv", sanity_keys)
    published = csv_index(PRODUCTION / "own_flags.csv", flag_keys)
    flag_table, legacy_count = extract_production_flags(summary[1], published[0])
    with (HERE / "mismatches.csv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=(
            "dataset", *summary_keys, "field", "problem", "computed", "production"))
        writer.writeheader()
        metrics = {
            "own_summary.csv": compare("own_summary.csv", summary,
                                       csv_index(PRODUCTION / "own_summary.csv", summary_keys), summary_keys, writer),
            "deadline_sanity.csv": compare("deadline_sanity.csv", deadline,
                                           csv_index(PRODUCTION / "deadline_sanity.csv", sanity_keys), sanity_keys,
                                           writer),
            "own_flags.csv": compare("own_flags.csv", flag_table, published, flag_keys, writer),
        }

    reference_deadline = csv_index(PRODUCTION / "deadline_sanity.csv", sanity_keys)
    sanity_groups(deadline[1], reference_deadline[1])
    with (HERE / "sanity_gains.csv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=deadline[0])
        writer.writeheader()
        writer.writerows(row for row in deadline[1].values() if int(row["cutover_gain"]) > 0)

    flags = csv_index(HERE / "screening.csv", flag_keys)[1]
    metrics["screening"] = threshold_counts(flags, published[1]) | {"legacy_switch_flags": legacy_count}
    output = json.dumps(metrics, indent=2, sort_keys=True) + "\n"
    (HERE / "comparison_metrics.json").write_text(output, encoding="utf-8")
    print(output, end="")


if __name__ == "__main__":
    main()
