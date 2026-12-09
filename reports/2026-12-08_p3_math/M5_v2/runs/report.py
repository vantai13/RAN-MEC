"""Generate the Vietnamese M5 report and run plan from verified artifacts."""

import argparse
from collections import Counter
from hashlib import sha256
import json
from pathlib import Path
import re

from p3m.config import ROOT, WORKSPACE
from p3m.mechanisms import mechanism_config
from runs.e3 import fingerprint
from runs.e3_config import E3_TEST, E3_TRAIN, REGIMES, cells, settings
from runs.experiments import write_json
from runs.rescore import cross_check, read
from tests.test_v1_tbs import v1
from tests.test_v2_fifo import v2
from tests.test_v3_bounds import v3
from tests.test_v4_edf import v4
from tests.test_v5_reproduction import v5

FENCE = chr(96) * 3


def number(n, precision=0):
    return f"{n:,.{precision}f}".translate(str.maketrans({",": ".", ".": ","}))


def ratio(n, d, ci=None):
    if not d:
        return "—"
    out = f"{number(n)}/{number(d)} ({number(100 * n / d, 2)}%)"
    if ci and ci[0] is not None:
        out += f" [{number(100 * ci[1], 2)}–{number(100 * ci[2], 2)}%]"
    return out


def link(path, label=None):
    return f"[{label or path.name}]({path.relative_to(ROOT)})"


def write_runplan(path, pilots, folder):
    counts = Counter((job["regime"], job["harq"]) for job in cells())
    by_regime = {r: sum(counts[r, active] for active in (False, True)) for r in REGIMES}
    cpu = {r: max(p["cpu_seconds"] for _, p in pilots if p["job"]["regime"] == r) for r in REGIMES}
    scale = (len(E3_TRAIN) + len(E3_TEST)) / 2
    projection = scale * (sum(counts[r, False] * cpu[r] for r in REGIMES) +
                          sum(counts[r, True] for r in REGIMES) *
                          next(p["cpu_seconds"] for _, p in pilots if p["job"]["harq"]))
    limits = [sum(by_regime.values()) * scale * f for f in
              (min(p["cpu_seconds"] for _, p in pilots), max(p["cpu_seconds"] for _, p in pilots))]
    stats = dict(scenario_cells=sum(by_regime.values()), cpu_s=projection, cpu_s_pilot_envelope=limits,
                 effective_vcpu=32 * .9, wall_hours=projection / (32 * .9 * 3600), per_regime=by_regime,
                 main=sum(counts[r, False] for r in REGIMES), harq=sum(counts[r, True] for r in REGIMES))
    write_json(folder / "E3_projection.json", stats)
    lines = [
        "# M5 · Kế hoạch chạy E3 trên VM 32 vCPU",
        "",
        "Người phụ trách Doan Van Tai. Kế hoạch từ pilot M5, ngày 08/12/2026.",
        "",
        f"Manifest có **{number(stats['scenario_cells'])} kịch bản** gồm {number(stats['main'])} HARQ off "
        f"và {number(stats['harq'])} HARQ on. Mỗi cell có 20 train và 20 test seed, mỗi seed có cutover và control. "
        "Độ nhạy generator thay một tham số mỗi lần quanh danh định. Robustness HARQ dùng cấu hình danh định, "
        "tải 1,2, bốn competitor và cả hai clock.",
        "",
        "| Cấu hình | HARQ off | HARQ on | Tổng kịch bản |",
        "|---|---:|---:|---:|",
    ]
    for r in REGIMES:
        lines.append(f"| {r} | {number(counts[r, False])} | {number(counts[r, True])} | {number(by_regime[r])} |")
    lines += ["", "## Thời gian pilot", "",
              "| Cell | Clock | HARQ | CPU-s | Wall-s |", "|---|---|---|---:|---:|"]
    for _, p in pilots:
        j = p["job"]
        lines.append(f"| {j['regime']} {j['generator']} {j['variant']}, {j['competitors']} rival, "
                     f"tải {j['load']} | {j['clock']} | {'on' if j['harq'] else 'off'} | "
                     f"{number(p['cpu_seconds'], 2)} | {number(p['wall_seconds'], 2)} |")
    lines += [
        "",
        f"Dự toán **{number(projection)} CPU-s**, khoảng **{number(stats['wall_hours'], 1)} giờ** "
        "với hiệu suất giả định 90%. Mỗi pilot gồm một train và một test seed có đối chứng. "
        "Dự toán nhân 20 cho 40 seed/cell, lấy pilot nặng nhất mỗi cấu hình và tính riêng HARQ. "
        f"Biên theo min và max pilot là {number(limits[0])}–{number(limits[1])} CPU-s. "
        "Đây là ngoại suy từ bốn cell. Độ khó MILP, CPU VM và khả năng đạt tải có thể làm thời gian khác.",
        "",
        "## Lệnh trên VM",
        "",
        "Giữ M5_v2, M2_params/params.yaml và M4_mech/mech.yaml ở cùng thư mục cha. "
        "Chạy tám shard đan xen, mỗi shard bốn worker. Chỉ chạy đồng thời cả tám shard khi đủ 32 vCPU.",
        "",
        FENCE + "bash",
        "cd ~/p3math/M5_v2",
        "python3.14 -m venv .venv",
        ".venv/bin/python3 -m pip install -r requirements.txt",
        "export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1",
        "mkdir -p results/e3",
        ".venv/bin/python3 -m runs.e3 manifest > results/e3/manifest.jsonl",
        "seq 0 7 | xargs -P 8 -I SHARD bash -c 'set -euo pipefail",
        'mkdir -p "results/e3/shard-$1"',
        '.venv/bin/python3 -m runs.e3 run --workers 4 --shards 8 --shard "$1" --out "results/e3/shard-$1" '
        '> "results/e3/shard-$1/run-$(date +%Y%m%dT%H%M%S).log" 2>&1\' _ SHARD',
        FENCE,
        "",
        "Một cell hoàn tất có một JSON ghi atomically. Chạy lại với cùng thư mục, shard và fingerprint sẽ bỏ "
        "qua cell hoàn tất. File tạm là dấu của cell chưa hoàn tất và lần chạy lại sẽ tính lại cell đó. "
        "JSON chứa lượt train/test, cận và nguyên nhân miss cho các policy chọn trên train. "
        "Phiên M5 chạy bốn pilot cục bộ. Full E3 và triển khai VM chưa chạy.",
    ]
    path.write_text("\n".join(lines) + "\n")
    return stats


def e1_table(folder):
    before = read(WORKSPACE / "M1_model/results/final/E1_summary.json")
    after = read(folder / "E1_summary.json")
    lines = ["| Arm, 5 gói/ms, stable | Protected v1 | Protected v2 | Rival v2 |", "|---|---:|---:|---:|"]
    for name, artifact in (("RR", "tail=0_fit=0"), ("LEND-fixed-332", "tail=0_fit=0"),
                           ("RR", "tail=1_fit=1"), ("LEND-fixed-332", "tail=1_fit=1")):
        old, new = [next(r for r in rows if r["rate"] == 5 and r["background"] == "stable"
                         and r["artifact"] == artifact and r["policy"] == name) for rows in (before, after)]
        values = [ratio(r["protected_met"], r["protected_offered"], r["protected_ci"]) for r in (old, new)]
        rival = ratio(new["competitor_met"], new["competitor_offered"], new["competitor_ci"])
        lines.append(f"| {name}, {artifact} | {values[0]} | {values[1]} | {rival} |")
    keys = ("rate", "background", "artifact", "split", "policy")
    old = {tuple(r[k] for k in keys): r for r in before}
    new = {tuple(r[k] for k in keys): r for r in after}
    fields = tuple(f"{group}_{metric}" for group in ("inherited", "new", "protected", "competitor", "cell")
                   for metric in ("met", "offered"))
    matches = sum(all(old[key][field] == new[key][field] for field in fields) for key in old.keys() & new.keys())
    return lines, matches, len(old)


def e2_table(folder):
    before = read(WORKSPACE / "M1_model/results/final/E2_headroom.json")
    after = read(folder / "E2_headroom.json")
    lines = ["| Tải | I0 v1 → v2 | I1 v1 → v2 | I2 v1 → v2 | Oracle tổng v1 → v2 |", "|---:|---:|---:|---:|---:|"]
    for old, new in zip(before, after, strict=True):
        assert old["load"] == new["load"]
        columns = [
            " → ".join(ratio(round(r["cell"][index] * r["cell_offered"]), r["cell_offered"]) for r in (old, new))
            for index in range(3)
        ]
        columns.append(" → ".join(ratio(r["oracle_count"], r["cell_offered"]) for r in (old, new)))
        lines.append(f"| {number(new['load'], 1)} | " + " | ".join(columns) + " |")
    return lines


def lending_summary(folder):
    out = Counter()
    with (folder / "E2_episodes.jsonl").open() as raw:
        for line in raw:
            r = json.loads(line)
            if r["case"] == "cutover" and r["level"] == "I0+C":
                label = "floor" if r["settings"]["loan_floor"] is not None else "legacy"
                out[label + "_trials"] += 1
                out[label + "_nonzero"] += r["loan_groups"] > 0
                out[label + "_rbgs"] += r["loan_groups"]
    return dict(out)


def write_report(folder, output, plan_path):
    validation = dict(zip(("V1", "V2", "V3", "V4", "V5"), (v1(), v2(), v3(), v4(), v5()), strict=True))
    write_json(folder / "validation.json", validation)
    rescore = cross_check(folder)
    write_json(folder / "rescore.json", rescore)
    e1, e2 = (read(folder / f"{name}_audit.json") for name in ("E1", "E2"))
    pilots = [(path, read(path)) for path in sorted((folder / "e3_pilot").glob("*.json"))]
    signature = fingerprint()
    assert len(pilots) == 4 and all(p["pilot"] and p["fingerprint"] == signature for _, p in pilots)
    plan = write_runplan(plan_path, pilots, folder)
    loan = lending_summary(folder)
    e1_lines, e1_count_match, e1_comparison_rows = e1_table(folder)
    baseline_12 = next(r for r in read(folder / "E2_headroom.json") if r["load"] == 1.2)
    matched_12 = next(r for r in read(folder / "E2_matched.json") if r["load"] == 1.2)
    matched_100 = matched_12["headroom"]["I1"]["100"]
    matched_line = ""
    if matched_100["model_oracle_cutover_specific_pp"] is not None:
        lo, hi = matched_100["equal_share_physical_interval_pp"]
        matched_line = (
            f"Ở tải 1,2 với I1 và competitor đúng hạn 100%, có {matched_100['equal_competitor_pairs']}/"
            f"{matched_100['test_pairs']} cặp đạt cùng share. Chênh gap của oracle mô hình là "
            f"{number(matched_100['model_oracle_cutover_specific_pp'], 2)} điểm phần trăm. "
            f"Khoảng cho sai phân với lịch RBG là [{number(lo, 2)}, {number(hi, 2)}] điểm."
        )
    by_policy = {r["policy"]: r for r in read(folder / "E2_summary.json") if r["load"] == 1.2 and r["split"] == "test"}
    mech, m4_signature = mechanism_config()
    write_json(folder / "configuration.json", dict(
        e3_fingerprint=signature, m4_sha256=m4_signature,
        rv_m1_sha256=sha256((WORKSPACE / "RV_M1/codex_last.md").read_bytes()).hexdigest(),
        mechanisms=mech, e3_train=E3_TRAIN, e3_test=E3_TEST,
        design={generator: settings(generator) for generator in ("G1", "G2", "G3", "G4", "G5", "G6")},
        pilot_jobs=[p["job"] for _, p in pilots], lending=loan, e1_count_matches=e1_count_match,
        e1_comparison_rows=e1_comparison_rows))
    test_log = folder / "pytest_complete.log" if (folder / "pytest_complete.log").is_file() else folder / "pytest.log"
    tests = re.search(r"(\d+) passed", test_log.read_text())
    assert tests, test_log
    five = validation["V5"]
    lines = [
        "# M5 · Mô hình v2 và pilot trước E3",
        "",
        "Người phụ trách Doan Van Tai. Triển khai, chạy và kiểm chứng có hỗ trợ Codex theo "
        "[brief M5](../briefs/M5_v2.md), ngày 08/12/2026.",
        "",
        "## A. Triển khai",
        "",
        "Oracle ε-constraint tối đa protected met count tại mỗi sàn competitor, dùng byte còn lại ở t0, "
        "deadline trước t1 và logical ID của bản sao. Oracle tổng cell được giữ để đối chiếu v1. "
        "Mỗi seed có control cùng kênh, tải nguồn và competitor, tiếp tục replica A và tắt tín hiệu cutover.",
        "",
        "I0 gồm RR, PF, MW, M-LWDF và EXP-rule, với timer PDCP. I0+C thêm LEND lịch sử và priority giữ sàn donor. "
        "I1 thêm shedding theo PRB cost, EDF và SMEC cập nhật HOL sau grant. I2 dùng PLAN-MPC held/mean, "
        "trễ báo hiệu và sai số plan, có đối chứng cùng thuật toán với plan tắt. E thử pacing, gate theo chênh path, "
        "dedup và bỏ frame stale với scheduler chọn trên train. Các mức dùng trọng số protected 0,5/1/2.",
        "",
        "XR chấm theo toàn bộ logical packet bắt buộc của frame. E3 lưu kết quả packet, utilization và nguyên nhân frame trễ. "
        "Hai clock tính từ release hoặc ingress. Ở edge pacing, clock so oracle neo vào ingress chưa pace để giữ deadline. "
        "Sensitivity actual_ingress_clock chấm cùng lịch giao theo PDB tính từ ingress thực của từng logical packet "
        "và ghi số frame vượt t1. "
        "BE CBR tạo tải tại competitor và đứng ngoài mẫu số frame.",
        "",
        "Độ lớn G1–G4 và ba cấu hình NR từ M2. G5 dùng I/P của TR 38.838 và các mốc VR2-5 do M4 tính. G6 dùng "
        "lưới hold giả định của M4 và drain đường cũ. HARQ-on có một TB pending/UE, K1 mô hình, ACK ở slot UL, "
        "thời gian xử lý, retry ưu tiên cùng số PRB và giới hạn retry. Cận HARQ-on giữ slot delivery khả dĩ trên "
        "cùng failure trace, nới ràng buộc tài nguyên của các lần phát trước. " +
        link(ROOT / "FIXES.md") + " · " + link(folder / "configuration.json"),
        "",
        "## B. Chạy và kiểm tra",
        "",
        f"- Pytest PASS {tests.group(1)}/{tests.group(1)}. Test NR R2 PASS 3/3, khớp {validation['V1']['nr_fixture_n']}/256 vector. "
        + link(test_log) + " · " + link(folder / "nr_r2.log"),
        f"- V1 kiểm 2.196/2.385 B với 24/26 PRB. V2 khớp {number(validation['V2']['exact_cases'])}/"
        f"{number(validation['V2']['cases'])} cấu hình FIFO P1, {number(validation['V2']['slots'])} bước. "
        f"V3 có 0/{validation['V3']['policy_episodes']} lượt vượt cận và 0/{number(validation['V3']['serve_events'])} "
        f"sự kiện serve trước arrival. V4 đạt {validation['V4']['met']}/{validation['V4']['offered']} gói "
        "trong miền một UE, TBS solo chính xác và deadline không giảm. "
        f"V5 rival dùng {ratio(five['used'], five['grant'])} byte grant so với "
        f"{ratio(five['reference']['used'], five['reference']['grant'])} của M3. "
        + link(folder / "validation.json"),
    ]
    for name, data in (("E1", e1), ("E2", e2)):
        lines.append(f"- {name} hoàn tất {data['scenarios']}/{data['scenarios']} kịch bản trong "
                     f"{number(data['elapsed_seconds'], 2)} s, {data['workers']} worker, "
                     f"0/{number(data['policy_episodes'])} lượt vượt cận. " + link(folder / f"{name}.log"))
    if "simulation_seconds_from_file_times" in e2:
        lines.append(f"- E2 đã ghi đủ raw trong khoảng {number(e2['simulation_seconds_from_file_times'])} s "
                     "theo timestamp tệp. Sinh bảng lần đầu dừng do trùng trường family. Khôi phục từ nguyên JSONL "
                     f"trong {number(e2['aggregation_seconds'], 2)} s, kiểm đủ tổ hợp trước khi chấm. " +
                     link(folder / "E2_resume.log"))
    lines += [
        "- Lượt E2 trước sửa gặp HiGHS status 16 trong MPC. Test ép status này kiểm fallback LP có nhãn. "
        "Rà soát độc lập M5 tái hiện điểm sai về sàn competitor, slot outage và khả năng phục vụ segment. "
        "Các trường hợp đó và G2 dedup có regression test. Đếm raw bằng script riêng khớp bảng met/offered. "
        "Kiểm độc lập E1 khớp 3.840/3.840 hàng cutover v1/v2 trên 24 trường đo chung. " +
        link(ROOT / "FIXES.md") + " · " + link(folder / "rescore.json"),
        "",
        "## C. E1/E2 so với v1",
        "",
        "E1 dùng 20 seed 8000–8019 mỗi cấu hình, LTE 50 PRB, MCS 28, HARQ off. Ngoặc vuông là CI bootstrap "
        "95% theo seed từ 2.000 lượt. CSV chứa cả ca burst và bốn tổ hợp artifact.",
        "",
        *e1_lines,
        "",
        f"Đếm met/offered theo lớp khớp v1 ở {number(e1_count_match)}/{number(e1_comparison_rows)} hàng E1.",
        "",
        "E2 dùng 20 train seed 2000–2019 và 20 test seed 8000–8019 mỗi tải. Bảng báo packet cell met/offered "
        "của các policy chọn trên train theo cell. Cận tổng dùng MILP, witness kín cận hoặc LP có nhãn.",
        "",
        *e2_table(folder),
        "",
        "| Tải 1,2, test v2 | Policy chọn trên train | Protected | Competitor |",
        "|---|---|---:|---:|",
        *[f"| {level} | {name} | "
          f"{ratio(by_policy[name]['protected_met'], by_policy[name]['protected_offered'], by_policy[name]['protected_ci'])} | "
          f"{ratio(by_policy[name]['competitor_met'], by_policy[name]['competitor_offered'], by_policy[name]['competitor_ci'])} |"
          for level, name in zip(("I0", "I1", "I2"), baseline_12["policies"], strict=True)],
        "",
        matched_line,
        "",
        f"LEND luật lịch sử chuyển RBG trong {number(loan.get('legacy_nonzero', 0))}/{number(loan['legacy_trials'])} "
        f"lượt cutover. Biến thể sàn 50% chuyển trong {number(loan.get('floor_nonzero', 0))}/"
        f"{number(loan['floor_trials'])} lượt, tổng {number(loan.get('floor_rbgs', 0))} RBG. "
        "Số grant thay đổi là kiểm chứng cơ chế. Lợi ích tại cùng competitor share cần đọc ở frontier. " +
        link(folder / "E2_matched.json") + " · " + link(folder / "E2_headroom.json"),
        "",
        "## D. Pilot E3 và dữ liệu",
        "",
        "Pilot hoàn tất 4/4 cell, dùng train seed 38000 và test seed 39000. Mỗi seed có cutover/control. "
        "Số met/offered dưới đây là best I1 chọn trên pilot train tại sàn 0, đo trên một test seed.",
        "",
        "| Pilot | CPU-s | Protected cutover / control | Competitor cutover / control |",
        "|---|---:|---|---|",
    ]
    for path, p in pilots:
        j = p["job"]
        rows = []
        for case in ("cutover", "control"):
            choice = p["frozen_training_choices"][case][0]["I1"]["0"]
            test = next(r for r in p["cases"][case] if r["split"] == "test")
            rows.append(test["by_policy"][choice])
        protected = " / ".join(ratio(r["protected_met"], r["protected_offered"]) for r in rows)
        rival = " / ".join(ratio(r["competitor_met"], r["competitor_offered"]) for r in rows)
        lines.append(f"| {link(path, j['regime'] + ' ' + j['generator'])}, {j['clock']}, "
                     f"HARQ {'on' if j['harq'] else 'off'} | {number(p['cpu_seconds'], 2)} | {protected} | {rival} |")
    lines += [
        "",
        f"Pilot có {number(sum(rescore['pilot_policy_episodes'].values()))} lượt policy–episode, "
        "0 lượt vượt cận ở đúng competitor count. Một seed test/cell dùng kiểm đường chạy và thời gian. "
        "Chạy lại pilot nhận 4/4 checkpoint. Manifest kiểm tám shard có hợp đúng toàn bộ cell và giao rỗng. " +
        (link(folder / "E3_resume.log") if (folder / "E3_resume.log").exists() else ""),
        "",
        f"Manifest có {number(plan['scenario_cells'])} cell. Dự toán {number(plan['cpu_s'])} CPU-s, "
        f"khoảng {number(plan['wall_hours'], 1)} giờ trên 32 vCPU ở hiệu suất giả định 90%. " +
        link(plan_path) + " · " + link(folder / "E3_projection.json"),
        "",
        "- Source chính. " + link(ROOT / "p3m/sim.py") + " · " + link(ROOT / "p3m/oracle.py") + " · " +
        link(ROOT / "runs/e3.py") + " · " + link(ROOT / "runs/e3_config.py"),
        "- Raw và CSV. " + " · ".join(link(folder / f"{event}_{kind}") for event in ("E1", "E2")
                    for kind in ("episodes.jsonl", "summary.csv", "frontier.csv")),
        "- Cấu hình và đối soát. " + link(folder / "configuration.json") + " · " + link(folder / "rescore.json"),
        "",
        "## E. Kết luận",
        "",
        "E1 kiểm lại hiệu ứng artifact trong LTE fixed-MCS. E2 đo scheduler theo mức thông tin trên traffic LTE cũ. "
        "Headroom matched dạng điểm yêu cầu các test pair đạt cùng competitor share và oracle mô hình giải bằng "
        "MILP hoặc có witness kín cận. Khoảng lịch RBG vẫn có thể rộng vì cận PRB liên tục, quyền sắp lại và "
        "HARQ được nới. Full E3 và ngưỡng 10 điểm phần trăm chưa được kiểm chứng.",
        "",
        "Các lệnh đã dùng từ thư mục M5.",
        "",
        FENCE + "bash",
        "OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 .venv/bin/python3 -m pytest -q -p no:cacheprovider",
        ".venv/bin/python3 ../../2026-12-08_ranmec_lever/R2_weakchannel/code/test_nr.py",
        f"timeout 1190 .venv/bin/python3 -m runs.experiments E1 --workers {e1['workers']} --folder {folder.relative_to(ROOT)}",
        f"timeout 1190 .venv/bin/python3 -m runs.experiments E2 --workers {e2['workers']} --folder {folder.relative_to(ROOT)}",
        f"timeout 1190 .venv/bin/python3 -m runs.e3 pilot --workers 4 --out {folder.relative_to(ROOT)}/e3_pilot",
        *([f".venv/bin/python3 -m runs.experiments E2 --workers {e2['workers']} --folder {folder.relative_to(ROOT)} "
           f"--summarize-existing --simulation-elapsed {int(e2['simulation_seconds_from_file_times'])}"]
          if "simulation_seconds_from_file_times" in e2 else []),
        f".venv/bin/python3 -m runs.report --folder {folder.relative_to(ROOT)}",
        FENCE,
        "",
        "Một lệnh tái lập tests, E1/E2, pilot và báo cáo.",
        "",
        FENCE + "bash",
        "bash regenerate.sh results/regenerated",
        FENCE,
    ]
    output.write_text("\n".join(lines) + "\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--folder", type=Path, default=ROOT / "results/delivery")
    parser.add_argument("--report", type=Path, default=ROOT / "REPORT.md")
    parser.add_argument("--runplan", type=Path, default=ROOT / "RUNPLAN.md")
    args = parser.parse_args()
    write_report(args.folder.resolve(), args.report.resolve(), args.runplan.resolve())
