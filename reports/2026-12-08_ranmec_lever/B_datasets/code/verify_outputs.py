"""Verify the saved data and independently rescore the released gaming sample."""

import argparse
import csv
import hashlib
import json
import math
import statistics
import zipfile
from pathlib import Path


def check(condition, message):
    if not condition:
        raise ValueError(message)


def file_digest(path, algorithm):
    digest = hashlib.new(algorithm)
    with path.open("rb") as source:
        for block in iter(lambda: source.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def git_blob_digest(contents):
    header = f"blob {len(contents)}\0".encode("ascii")
    digest = hashlib.sha1(header)
    digest.update(contents)
    return digest.hexdigest()


def verify_download(entry):
    path = Path(entry["path"])
    check(path.stat().st_size == entry["bytes"], f"{path}: size")
    check(file_digest(path, "sha256") == entry["sha256"], f"{path}: SHA-256")

    if path.suffix == ".csv":
        check(git_blob_digest(path.read_bytes()) == entry["git_blob_sha1"], f"{path}: Git blob")
        with path.open(encoding="utf-8-sig", newline="") as source:
            n = sum(1 for _ in csv.DictReader(source))
        check(n == entry["csv_records"], f"{path}: CSV rows")
        return f"{n} CSV rows; Git blob matches"

    with zipfile.ZipFile(path) as archive:
        files = [item for item in archive.infolist() if not item.is_dir()]
        check(archive.testzip() is None, f"{path}: invalid ZIP")
        check(len(files) == entry["zip_files"], f"{path}: ZIP file count")
        check(sum(item.file_size for item in files) == entry["zip_uncompressed_bytes"],
              f"{path}: ZIP uncompressed size")
        if "zenodo_md5" in entry:
            check(file_digest(path, "md5") == entry["zenodo_md5"], f"{path}: Zenodo MD5")
            return f"{len(files)} ZIP members; Zenodo MD5 matches"

        tree = json.loads((path.parent / "sources" / "wolf").read_text())
        check(tree["sha"] == entry["git_tree_ref"] and not tree["truncated"], f"{path}: Git tree")
        expected = {item["path"]: item for item in tree["tree"] if item["type"] == "blob"}
        names = [item.filename.split("/", 1)[1] for item in files]
        check(len(names) == len(expected) and set(names) == set(expected), f"{path}: archive names")
        for item, name in zip(files, names):
            check(git_blob_digest(archive.read(item)) == expected[name]["sha"], f"{path}: {name}")
        data = [item for name, item in expected.items() if name.startswith("Dataset/")]
        check(len(data) == entry["data_tree_files"], f"{path}: data files")
        check(sum(item["size"] for item in data) == entry["data_tree_bytes"], f"{path}: data bytes")
        return f"{len(files)} ZIP members; all Git blobs match"


def verify_summary(output):
    meta = json.loads((output / "analysis_metadata.json").read_text())
    source_csv = Path(meta["source_csv"])
    check(file_digest(source_csv, "sha256") == meta["source_sha256"], "summary source SHA-256")
    with source_csv.open(encoding="utf-8-sig", newline="") as source:
        gaming_rows = list(csv.DictReader(source))
    check(len(gaming_rows) == meta["source_rows"], "summary source rows")
    unique_rows = {tuple(row.items()) for row in gaming_rows}
    check(len(gaming_rows) - len(unique_rows) == meta["duplicate_full_rows"], "duplicates")
    deadline = meta["deadline_ms"]
    dimensions = {"platform_type": "platform type", "access": "network type",
                  "platform_name": "platform name"}
    components = {"interactive": "interactive latency", "network": "network latency",
                  "non_network": "non-network latency"}
    with (output / "latency_summary.csv").open(newline="") as source:
        summaries = list(csv.DictReader(source))
    pooled = [row for row in summaries if all(row[key] == "all" for key in dimensions)]
    check(len(pooled) == 1 and int(pooled[0]["n"]) == len(gaming_rows), "pooled group")
    max_closure_error = max(
        abs(float(row["interactive latency"])
            - (float(row["network latency"]) + float(row["non-network latency"])))
        for row in gaming_rows
    )
    check(max_closure_error == meta["max_closure_error_ms"], "component closure")
    for summary in summaries:
        rows = [row for row in gaming_rows if all(
            summary[key] == "all" or row[column] == summary[key]
            for key, column in dimensions.items()
        )]
        check(len(rows) == int(summary["n"]), f"group size: {summary}")
        for component, column in components.items():
            values = [float(row[column]) for row in rows]
            if len(values) == 1:
                percentiles = values * 99
            else:
                percentiles = statistics.quantiles(values, n=100, method="inclusive")
            for p in (50, 95, 99):
                key = f"{component}_p{p}_ms"
                check(math.isclose(float(summary[key]), percentiles[p - 1], abs_tol=1e-10), key)
        late = [row for row in rows if float(row["interactive latency"]) > deadline]
        equality = sum(float(row["interactive latency"]) == deadline for row in rows)
        residual_late = sum(float(row["non-network latency"]) > deadline for row in rows)
        rescued = sum(float(row["non-network latency"]) <= deadline for row in late)
        expected = {
            "observed_above_deadline": len(late),
            "observed_at_deadline": equality,
            "residual_above_deadline": residual_late,
            "late_with_residual_at_or_below_deadline": rescued,
        }
        for key, count in expected.items():
            check(int(summary[key]) == count, key)
        for key, count in (("observed_above_deadline_pct", len(late)),
                           ("residual_above_deadline_pct", residual_late)):
            check(math.isclose(float(summary[key]), 100 * count / len(rows)), key)

    print(f"PASS independent arithmetic, {len(summaries)} groups / {len(gaming_rows)} rows. "
          f"Deadline {deadline:g} ms; max closure error {max_closure_error:g} ms.")
    for row in gaming_rows[:3]:
        print("Raw (interactive, network, non-network), ms:",
              tuple(float(row[column]) for column in components.values()))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    entries = json.loads((args.output / "data_manifest.json").read_text())
    for entry in entries:
        print(f"PASS {Path(entry['path']).name}: {verify_download(entry)}.")
    verify_summary(args.output)


if __name__ == "__main__":
    main()
