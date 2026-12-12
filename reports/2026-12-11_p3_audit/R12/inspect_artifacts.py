"""Inspect the downloaded Madrid prefix and the two audited EdgeBOL configurations."""
import argparse
import ast
import csv
import json
import struct
from pathlib import Path


def describe_madrid(root):
    with (root / "MADRID-ul-1s.csv").open(newline="") as stream:
        rows = csv.reader(stream)
        print("Madrid GitLab prefix, header:", next(rows))
        first, second = next(rows), next(rows)
        print(f"Madrid GitLab first two timestamps: {first[0]}, {second[0]}")
    with (root / "MADRID-box.part").open("rb") as stream:
        while header := stream.read(30):
            if not header.startswith(b"PK\x03\x04"):
                break
            _, _, flags, _, _, _, _, size, _, name_len, extra_len = struct.unpack(
                "<I5H3I2H", header
            )
            name = stream.read(name_len).decode("utf-8")
            stream.read(extra_len)
            print(f"Madrid Box ZIP member: {name}; local flags: {flags}")
            if flags & 8 or not name.endswith("/"):
                break
            if size not in (0, 0xFFFFFFFF):
                raise ValueError("Unexpected directory payload in Box prefix")


def describe_edge(root):
    csv.field_size_limit(2_000_000)
    with (root / "EDGE-all.csv").open(newline="") as stream:
        rows = csv.DictReader(stream)
        print("EdgeBOL per-image CSV columns:", ", ".join(rows.fieldnames))
        for line, row in enumerate(rows, 2):
            if (row["gpu_platform"].strip(), row["BW"], row["img_resolution"],
                row["gpu_power"], float(row["airtime_ratio"])) not in {
                ("GeForce RTX 2080 Ti", "100", "100", "280", 0.2),
                ("GeForce RTX 2080 Ti", "100", "100", "280", 1.0),
            }:
                continue
            values = ast.literal_eval(row["end2end_delay"])
            misses = sum(value > 0.100 for value in values)
            print(f"EdgeBOL EDGE-all.csv record {line}, airtime {row['airtime_ratio']}: "
                  f"E2E > 100 ms in {misses}/{len(values)} images, "
                  f"minimum {min(values) * 1000:.6f} ms")


def describe_pm(root):
    attributes = json.loads((root / "PM-DataCite.json").read_text())["data"]["attributes"]
    print("Slovakia DataCite DOI:", attributes["doi"])
    print("Slovakia DataCite release version field:", attributes["version"])
    print("Slovakia DataCite rights:", attributes["rightsList"][0]["rightsIdentifier"])
    print("Slovakia DataCite description:", attributes["descriptions"][0]["description"])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("downloads", type=Path)
    root = parser.parse_args().downloads
    describe_madrid(root)
    describe_edge(root)
    describe_pm(root)


if __name__ == "__main__":
    main()
