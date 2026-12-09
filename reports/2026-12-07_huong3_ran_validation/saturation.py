"""Matched discovery-only saturation check at double the offered probe load."""

import csv
import gzip
import json
import statistics
import subprocess

from capture import FAD, FADING, ROOT, sha


if __name__ == "__main__":
    initial = ROOT / "dev_probe.jsonl.gz"
    assert sha(initial) == (ROOT / "dev_probe.sha256").read_text().split()[0]
    result = []
    with gzip.open(initial, "rt") as file:
        entries = [json.loads(line) for line in file]
    for ix in range(0, len(entries), 6):
        entry = entries[ix]
        c = entry["case"]
        cmd = [str(ROOT / "saturation_60"), f"--distance={c['distance']}", f"--scheduler={c['scheduler']}",
               f"--background={c['background']}", f"--run={c['run']}", "--probe=1",
               f"--fading={FADING / FAD[c['channel']]}"]
        output = subprocess.run(cmd, check=True, text=True, capture_output=True, timeout=20)
        csv_path = ROOT / f"saturation_60_case_{ix}.csv"
        with csv_path.open("x", encoding="utf-8") as out:
            out.write(output.stdout)
        late = sum(
            row["kind"] == "rx" and 320 <= (int(row["t_ns"]) + 1) // 1_000_000 < 380
            for row in csv.DictReader(output.stdout.splitlines())
        )
        original = sum(
            kind == "rx" and 320 <= (t + 1) // 1_000_000 < 380
            for kind, t, *_ in entry["events"]
        )
        result.append({"case": ix, "original_30": original, "double_60": late,
                       "relative_change": (late - original) / original if original else None,
                       "raw_sha256": sha(csv_path)})
    summary = {"size": len(result), "sum_30": sum(row["original_30"] for row in result),
               "sum_60": sum(row["double_60"] for row in result),
               "median_abs_relative_difference": statistics.median(abs(r["relative_change"]) for r in result),
               "rows": result}
    with (ROOT / "saturation.json").open("x", encoding="utf-8") as file:
        json.dump(summary, file, indent=2)
        file.write("\n")
    print(json.dumps(summary, indent=2))
