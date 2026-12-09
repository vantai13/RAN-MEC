"""Write the W200 variant log from the saved and GCP score tables."""

import argparse
import csv
from pathlib import Path


GATES = {"M2": "Menu chung", "M2_offset": "Gate −1 dB",
         "M2_a3_entry": "Gate 0 dB", "M2_extra_hysteresis": "Gate +1 dB"}
PENALTIES = ("0", "0.125", "0.25", "0.5", "1", "2", "4", "8")


def by_condition(folder):
    if folder is None:
        return {}
    with (folder / "summary.csv").open(newline="") as source:
        return {(r["scope"], r["split"], r["policy"], r["penalty"]): r
                for r in csv.DictReader(source) if r["window_ms"] == "200"}


def fmt(value, signed=False):
    return format(float(value), "+.3f" if signed else ".3f").replace(".", ",")


def point(rows, scope, split, policy, penalty):
    r = rows.get((scope, split, policy, penalty))
    if r is None:
        return "Chưa có"
    baseline = rows[scope, split, "T", penalty]
    changed = [fmt(r["delta_frames_per_ho"], True), fmt(r["saved_pct"], True),
               fmt(r["vs_t_lambda_delta_frames_per_ho"], True), fmt(r["vs_t_lambda_saved_pct"], True),
               fmt(float(r["blocking_ms"]) - float(baseline["blocking_ms"]), True)]
    return " / ".join(changed) + f" ({r['handovers']} HO)"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pilot", type=Path)
    parser.add_argument("log", type=Path)
    parser.add_argument("--explore", type=Path)
    args = parser.parse_args()
    pilot, explore = by_condition(args.pilot), by_condition(args.explore)
    conditions = (("Train CV v5b", pilot, "train_cv"), ("Pilot v5b", pilot, "pilot"),
                  ("Train CV GCP", explore, "train_cv"), ("Explore GCP", explore, "explore"))
    lines = [
        "# M2 FRUGAL · Nhật ký biến thể",
        "",
        "Doan Van Tai phụ trách nghiên cứu. Codex, ngày 09/12/2026, theo brief M2_FRUGAL.",
        "",
        "Mỗi ô ở W200 ghi Δ frame/HO so với T, % MB tiết kiệm so với T, Δ frame/HO so với Tλ, "
        "% MB tiết kiệm so với Tλ, Δ blocking ms/HO so với T, rồi mẫu số HO. T dùng λ = 0. "
        "Tλ tối ưu cùng λ với M2. Các cột train CV giữ ngoài một seed mỗi fold trên 18000–18009. "
        "Pilot dùng 88100–88101. Explore dùng 58000–58009.",
    ]
    for scope, title in (("main_carmap", "CarMap chính"), ("sensitivity", "Sensitivity")):
        lines.extend(("", f"## {title}", "",
                      "| Biến thể | λ | " + " | ".join(name for name, _, _ in conditions) + " |",
                      "|---|---:|" + "---:|" * len(conditions)))
        for policy, name in GATES.items():
            for penalty in PENALTIES:
                values = [point(rows, scope, split, policy, penalty) for _, rows, split in conditions]
                lines.append(f"| {name} | {penalty.replace('.', ',')} | " + " | ".join(values) + " |")
    lines.append("")
    args.log.write_text("\n".join(lines))


if __name__ == "__main__":
    main()
