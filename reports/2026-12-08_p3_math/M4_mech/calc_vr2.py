"""Calculate intra/inter frame sizes from the public TR 26.926 VR2-5 S-Trace."""
import csv
import io
import json
import sys
from collections import defaultdict
from pathlib import Path
from statistics import mean, median
from zipfile import ZipFile


def calculate(path):
    frames = defaultdict(dict)
    with ZipFile(path) as archive:
        config, = (name for name in archive.namelist() if name.endswith(".encoder[0].json"))
        trace, = (name for name in archive.namelist() if name.endswith("S-Trace_VR2-5[0].csv"))
        encoder = json.loads(archive.read(config))
        with archive.open(trace) as raw_trace:
            for row in csv.DictReader(io.TextIOWrapper(raw_trace, encoding="utf-8")):
                frame = frames[int(row["frame_index"])]
                eye = int(row["buffer"])
                if eye in frame:
                    raise ValueError("VR2-5 must have one row per eye and frame")
                frame[eye] = (int(row["type"]), int(row["size"]))

    by_type = {"1": [], "2": []}
    gop = encoder["ErrorResilience"]["parameter"]
    assert sorted(frames) == list(range(encoder["total_frames"]))
    for frame_index, eyes in sorted(frames.items()):
        kind = 1 if frame_index % gop == 0 else 2
        assert eyes.keys() == {0, 1} and all(t == kind and size > 0 for t, size in eyes.values())
        by_type[str(kind)].append(sum(size for _, size in eyes.values()))

    intra, inter = by_type["1"], by_type["2"]
    return {
        "trace_member": trace,
        "config_member": config,
        "fps": encoder["frame_rate"],
        "target_bitrate_mbps": encoder["Bitrate"]["bitrate"] / 1e6,
        "observed_bitrate_mbps": 8 * (sum(intra) + sum(inter)) * encoder["frame_rate"] / len(frames) / 1e6,
        "gop_frames": gop,
        "stereo_frames": len(frames),
        "intra_frames": len(intra),
        "inter_frames": len(inter),
        "intra_mean_bytes": mean(intra),
        "inter_mean_bytes": mean(inter),
        "intra_median_bytes": median(intra),
        "inter_median_bytes": median(inter),
        "intra_to_inter_mean_ratio": mean(intra) / mean(inter),
        "intra_to_inter_median_ratio": median(intra) / median(inter),
        "first_intra_bytes": intra[0],
        "first_intra_over_mean_inter": intra[0] / mean(inter),
    }


if __name__ == "__main__":
    print(json.dumps(calculate(Path(sys.argv[1])), indent=2))
