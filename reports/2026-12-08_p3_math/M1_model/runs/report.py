"""Generate the Vietnamese report and variant log from saved results."""

import argparse
import csv
from dataclasses import asdict
from hashlib import file_digest
import json
from pathlib import Path

from p3m.config import BOOTSTRAP_DRAWS, LOADS, MILP_MAX_EDGES, MILP_NODES, OLD_SOURCES
from p3m.config import ROOT, TEST_SEEDS, TRAIN_SEEDS, WORKSPACE, old_scenario
from runs.experiments import write_json
from runs.rescore import cross_check
from tests.test_v1_tbs import v1
from tests.test_v2_fifo import v2
from tests.test_v3_bounds import v3
from tests.test_v4_edf import v4
from tests.test_v5_reproduction import v5


def read(folder, name):
    return json.loads((folder / name).read_text())


def pct(value):
    return "—" if value is None else f"{value * 100:.2f}"


def pair(row, key, ci=False):
    point, low, high = row[key + "_ci"]
    text = f'{row[key + "_met"]:g}/{row[key + "_offered"]} ({pct(point)}%)'
    return text + f" [{pct(low)}, {pct(high)}]" if ci else text


def source_hash(path):
    if path.exists():
        with path.open("rb") as file:
            return file_digest(file, "sha256").hexdigest()
    return None


def link(folder, name):
    return f"[{name}]({(folder / name).resolve()})"


def validation_section(validations):
    one, two, three, four, five = validations
    reference = five["reference"]
    return [
        "## Kiểm chứng V1–V5",
        "",
        "| Mục | Số đo |",
        "|---|---|",
        f"| V1 | PASS. I_TBS 26 cho {one['lte_24']:,} B ở 24 PRB và {one['lte_26']:,} B ở 26 PRB. "
        f"Khớp {one['nr_fixture_n']}/{one['nr_fixture_n']} vector NR và chạy lại test NR gốc. |",
        f"| V2 | PASS. FIFO recursion và late count khớp {two['exact_cases']}/{two['cases']} cấu hình P1, "
        f"{two['slots']:,} bước, {two['misses']:,}/{two['offered']:,} gói trễ. |",
        f"| V3 | PASS. {three['oracle_violations']}/{three['policy_episodes']} lượt vượt cận, "
        f"{three['arrival_violations']}/{three['serve_events']:,} sự kiện serve trước arrival, "
        f"{three['capacity_slots']:,} slot qua kiểm capacity. |",
        f"| V4 | PASS với các batch khả thi theo TBS và có thứ tự deadline FIFO, "
        f"{four['met']}/{four['offered']} gói đúng hạn qua {four['cases']} ca. Dạng tổng quát trong v1 có hai phản ví dụ. "
        f"Khi thứ tự deadline đảo, EDF FIFO {four['reordered_example'][0]}/2, oracle {four['reordered_example'][1]:g}/2. "
        f"Với gói {four['relaxed_bytes']:,} B và TBS chính xác {four['exact_capacity']:,} B/slot, "
        f"EDF {four['relaxed_example'][0]}/1, cận PRB tuyến tính {four['relaxed_example'][1]:g}/1. |",
        f"| V5 | PASS về dấu hiệu định tính. Stock dùng {five['used']:,}/{five['grant']:,} B grant rival "
        f"({pct(five['used']/five['grant'])}%), M3 {reference['used']:,}/{reference['grant']:,} B "
        f"({pct(reference['used']/reference['grant'])}%). Khi lô inherited cuối có gói trễ, receiver mở ở expiry trong "
        f"{five['last_late_at_expiry']}/{five['last_late']} ca. Lần mượn thực đầu trùng expiry trong "
        f"{five['actual_first_expiry']}/{five['actual_first_count']} ca G0, M3 có {reference['expiry']}/{reference['expiry_total']}. "
        f"Fixed 332 và 340 đạt protected và rival ≥ receiver trong {five['fixed332']['at_least_receiver']}/{five['episodes']} "
        f"và {five['fixed340']['at_least_receiver']}/{five['episodes']} ca. |",
        "",
        f"V5 đối chiếu {reference['file']}. Số M3 ở 120 m, rate 5, stable, prefill 2 có ba lượt mỗi kênh. "
        "Bảng dùng cửa sổ release native cho protected và báo khoảng min–max số miss mỗi ca. "
        "Native incumbent gồm spare, gate và admission. Native fixed 340, receiver, expiry dùng cap 4 RBG, model V5 dùng cap 3. "
        "MCS động, HARQ, jitter và clock native cũng khác. "
        f"Trong các ca mượn thực được đối chiếu, lô inherited cuối trễ trong {five['last_late']}/{five['episodes']} ca G0 "
        + (f"và {reference['last_late']}/{reference['expiry_total']} ca native. " if reference.get("last_late") is not None else ". ")
        + "Phạm vi tái lập là dấu và thứ tự hiệu ứng, với sai khác định lượng còn lại.",
        "",
        "| Arm model | G0 met/offered | G0 compliant | G0 trễ/ca | EPA trễ/ca | EVA trễ/ca |",
        "|---|---:|---:|---:|---:|---:|",
    ] + [
        v5_table_row(five, reference, arm, native)
        for arm, native in zip(("stock", "fixed332", "fixed340", "receiver", "expiry"),
                               ("radio3_now", "fixed332", "timed340_g4", "ack1000_g4_r16", "expiry_g4"),
                               strict=True)
    ]


def v5_table_row(five, ref, arm, native):
    row, misses = five[arm], five["misses_by_arm"][arm]
    ranges = []
    for panel in ("truth_epa", "truth_eva"):
        numbers = ref.get("d1_120m_rate5", {}).get(panel, {}).get(native, ())
        ranges.append(f"{min(numbers)}–{max(numbers)} / 264" if numbers else "xem audit D1")
    return (f"| {arm} | {row['met']:,}/{row['offered']:,} | {row['compliant']}/{five['episodes']} | "
            f"{min(misses)}–{max(misses)} / {row['offered']//five['episodes']} | {' | '.join(ranges)} |")


def e1_section(rows):
    result = [
        "## E1 · Hai artifact của stock RR",
        "",
        f"Mỗi hàng dùng {len(TEST_SEEDS)} seed ghép cặp. tail=1 cấp RBG cuối và fit=1 xét buffer. "
        "Bảng dùng RR và fixed 332. CSV ghi cả các mốc lending, receiver, expiry, CI và frontier.",
        "",
        "| Rate gói/ms | Rival | Cấp cuối, xét buffer | RR protected | RR rival | Fixed 332 protected | Fixed 332 rival | Oracle cell |",
        "|---:|---|---|---:|---:|---:|---:|---:|",
    ]
    lookup = {(r["rate"], r["background"], r["artifact"], r["policy"]): r for r in rows}
    for rate, bg, artifact, policy in lookup:
        if policy == "RR":
            rr = lookup[rate, bg, artifact, policy]
            fixed = lookup[rate, bg, artifact, "LEND-fixed-332"]
            result.append(f"| {rate} | {bg} | {artifact} | {pair(rr, 'protected')} | {pair(rr, 'competitor')} | "
                          f"{pair(fixed, 'protected')} | {pair(fixed, 'competitor')} | {pair(rr, 'oracle')} |")
    return result


def e2_section(headroom, tuned):
    result = [
        "## E2 · Tải LTE và mức thông tin",
        "",
        "Tải danh định là tổng rate CBR với tỷ lệ protected:rival 5:2 chia TBS solo 50 PRB, trước burst cộng thêm. "
        f"Dùng {len(TRAIN_SEEDS)} seed train {TRAIN_SEEDS[0]}–{TRAIN_SEEDS[-1]} và {len(TEST_SEEDS)} seed test "
        f"{TEST_SEEDS[0]}–{TEST_SEEDS[-1]} mỗi tải. Mỗi họ có knob thử ba cấu hình. Chọn trên train theo cell met share, "
        "sau đó theo rival, protected và tên policy khi đồng hạng. Từng mức thông tin có thể dùng lại policy chọn ở mức trước. "
        "Bảng dưới báo gói cell đúng hạn và chênh điểm phần trăm. Sàn rival I1 dùng số met trên test.",
        "",
        "| Tải | I0 | I1 | I2 | Cận oracle / offered | I1−I0 | I2−I1 | Oracle−I2 | Cận protected tại sàn rival / protected I1 |",
        "|---:|---|---|---|---:|---:|---:|---:|---:|",
    ]
    for row in headroom:
        levels = [f"{pct(value)}% · {policy}" for value, policy in zip(row["cell"], row["policies"], strict=True)]
        delta = [pct(value) for value in row["delta"]]
        result.append(f"| {row['load']:.1f} | {' | '.join(levels)} | {row['oracle_count']:g}/{row['cell_offered']} "
                      f"({pct(row['oracle'])}%) | {' | '.join(delta)} | "
                      f"{pct(row['protective_bound_at_i1_competitor_floor'])}% / {pct(row['protected'][1])}% |")
    result += [
        "",
        f"Mỗi ô dưới ghi met/offered, tỷ lệ và CI percentile 95% từ {BOOTSTRAP_DRAWS:,} bootstrap draws theo seed. "
        "Điểm là tổng met chia tổng offered. CI phản ánh seed workload. Độ lỏng oracle và sai số mô hình nằm ngoài CI. "
        "E2_tuned.csv có toàn bộ các lát tải và E2_summary.csv có cả những biến thể không được chốt.",
        "",
        "| Tải | Policy chốt trên train | Protected | Rival | Cell |",
        "|---:|---|---:|---:|---:|",
    ]
    for row in tuned:
        if row["load"] in (0.5, 0.9, 1.2):
            result.append(f"| {row['load']:.1f} | {row['policy']} | {pair(row,'protected',True)} "
                          f"| {pair(row,'competitor',True)} | {pair(row,'cell',True)} |")
    return result


def announcement_section(folder):
    path = folder / "E2_announcement.csv"
    if not path.exists():
        return []
    with path.open() as file:
        rows = list(csv.DictReader(file))
    section = [
        "## Đối chứng thông báo release",
        "",
        "Mỗi cặp giữ nguyên horizon, period và thuật toán. I1 đối chứng dùng cùng bộ giải với queue hiện tại "
        "và MCS giữ nguyên. Bảng báo khoảng thay đổi số gói đúng hạn của các cặp khi bật thông báo, "
        "trên cùng gói offered và cùng seed test. Cột cuối đếm cặp cho cell met tăng.",
        "",
        "| Tải | Δ protected | Δ rival | Δ cell | Cặp cell tăng |",
        "|---:|---:|---:|---:|---:|",
    ]
    for load in LOADS:
        selected = [row for row in rows if float(row["load"]) == load]
        changes = [[int(row[k + "_with"]) - int(row[k + "_without"]) for row in selected]
                   for k in ("protected", "competitor", "cell")]
        limits = [f"{min(values):+d} đến {max(values):+d}" for values in changes]
        n_win = sum(value > 0 for value in changes[-1])
        section.append(f"| {load:.1f} | {' | '.join(limits)} | {n_win}/{len(selected)} |")
    return section


def benchmark_section(b):
    oracle = b["oracle"]
    result = [
        "## Benchmark và phạm vi kết luận",
        "",
        f"Một oracle LTE ({oracle['mode']}) có {oracle['edges']:,} cạnh gói–slot, "
        f"{oracle['cpu_seconds']:.4f} CPU-s và cận {oracle['bound']:g} gói. "
        f"Bốn pilot NR đo chi phí chạy đủ {b['full_scenarios'][0]['policy_episodes']} arm mỗi ca, "
        "dùng một cấu hình cell NR chung để dự toán.",
        "",
        "| Pilot | UE rival | Tải | Gói cell offered | Oracle | CPU-s |",
        "|---|---:|---:|---:|---|---:|",
    ]
    for p in b["full_scenarios"]:
        result.append(f"| {p['environment']} {p['gen']} | {p['comp']} | {p['load']:.1f} | "
                      f"{p['cell_offered']:,} | {p['oracle_mode']} | {p['cpu_seconds']:.3f} |")
    est = b["projected_cpu_seconds"]
    result += [
        "",
        f"Projection E3 có {b['projected_e3_scenarios']:,} ca. Từ min/max pilot, chi phí "
        f"{est[0]:,.0f}–{est[2]:,.0f} CPU-s, point estimate {est[1]:,.0f} CPU-s. "
        f"Ở bốn worker và hiệu suất 90% (assumption), point estimate "
        f"{b['projected_local_four_worker_seconds']/60:.1f} phút. "
        "Toàn bộ E3 chưa chạy. Ngưỡng headroom protected 10 điểm của các regime NR chưa được kiểm.",
    ]
    return result


def trial_log(folder, e1, e2):
    lines = ["# Nhật ký biến thể E1/E2", "",
             "Doan Van Tai · Tính từ các JSONL và bảng tổng hợp do runs/report.py sinh.", ""]
    for study, records in (("E1", e1), ("E2", e2)):
        for r in records:
            if study == "E1":
                setup = f"rate={r['rate']} rival={r['background']} {r['artifact']}"
                reason = "tách RBG cuối và xét buffer"
            else:
                setup = f"load={r['load']:.1f}"
                reason = "so mức thông tin và tuning"
            lines.append(f"- {study} {setup} {r['split']} {r['policy']} n={r['n']} · {reason} · "
                         f"protected {pair(r,'protected')} · rival {pair(r,'competitor')} · "
                         f"cell {pair(r,'cell')} · cận oracle {pair(r,'oracle')}.")
    (folder / "LOG.md").write_text("\n".join(lines) + "\n")


def runplan(folder, b):
    lo, middle, hi = b["projected_cpu_seconds"]
    workers = b["cloud_workers"]
    plan = f"""# E3 · Kế hoạch chạy trên VM

Doan Van Tai · Số đo và tham số E3 nằm trong benchmark.json.

Projection có {b['projected_e3_scenarios']:,} ca, gồm UMi và UMa, G1–G4, 1–4 rival,
tải 0,5–1,2 và {len(TEST_SEEDS)} seed mỗi ô. Bốn pilot cho point estimate
{middle:,.0f} CPU-s, khoảng theo min/max {lo:,.0f}–{hi:,.0f} CPU-s.
Với {workers} worker và hiệu suất song song giả định 0,90, point estimate
{b['projected_cloud_seconds']/60:.1f} phút. Ước lượng laptop bốn worker
là {b['projected_local_four_worker_seconds']/60:.1f} phút. E3 đầy đủ chưa chạy.

Trên VM, đặt M2_params/params.yaml cạnh thư mục M1_model để dùng đúng nguồn.
Trong M1_model, chạy:

~~~bash
python3.14 -m venv .venv
.venv/bin/python3 -m pip install -r requirements.txt
mkdir -p results/cloud
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 .venv/bin/python3 -m runs.experiments E3 --workers {workers} --folder results/cloud > results/cloud/E3.log 2>&1
~~~

Runner ghi JSONL sau từng ca. Khi chia lô bằng --shard INDEX --shards N, đặt
--folder riêng cho mỗi shard. E3 chạy sweep thăm dò. Tuning E4 có train/test riêng
cần một lượt xác nhận tiếp theo. Các nhãn assumption của M2 vẫn áp dụng.
"""
    (folder / "RUNPLAN.md").write_text(plan)


def build(folder, report_path):
    validations = [v1(), v2(), v3(), v4(), v5()]
    write_json(folder / "configuration.json", {
        "old_nominal": asdict(old_scenario()),
        "old_sources": OLD_SOURCES,
        "load_sweep": LOADS,
        "training_seeds": TRAIN_SEEDS,
        "test_seeds": TEST_SEEDS,
        "milp_max_edges": MILP_MAX_EDGES,
        "milp_nodes": MILP_NODES,
    })
    write_json(folder / "validation.json", dict(zip(("V1", "V2", "V3", "V4", "V5"), validations, strict=True)))
    rescore = cross_check(folder)
    write_json(folder / "rescore.json", rescore)
    write_json(folder / "input_hashes.json", {
        str(path.relative_to(WORKSPACE.parent)): source_hash(path)
        for path in (
            WORKSPACE / "M2_params/params.yaml", WORKSPACE / "M3_ns3ref/reference.json",
            WORKSPACE.parent / "2026-12-07_huong3_p1/raw.jsonl",
            WORKSPACE.parent / ("2026-12-08_ranmec_lever/R2_weakchannel/sources/"
                                "srsRAN_Project/tests/unittests/ran/sch/tbs_calculator_test_data.h"),
        )
    })
    e1, e2 = (read(folder, f"E{i}_audit.json") for i in (1, 2))
    rows_e1, rows_e2 = (read(folder, f"E{i}_summary.json") for i in (1, 2))
    headroom = read(folder, "E2_headroom.json")
    b = read(folder, "benchmark.json")
    tuned = read(folder, "E2_tuned.json")
    total = e1["policy_episodes"] + e2["policy_episodes"]
    maximum = max(headroom, key=lambda row: row["delta"][-1])
    n_zero_i2 = sum(abs(row["delta"][1]) < 1e-10 for row in headroom)
    protected_bound_gap = maximum["protective_bound_at_i1_competitor_floor"] - maximum["protected"][1]
    pf = e2["pf"]
    representative = {(r["artifact"], r["policy"]): r for r in rows_e1
                      if r["rate"] == 5 and r["background"] == "stable"}
    old_rr, old_lend, new_rr, new_lend = (
        representative[key] for key in (("tail=0_fit=0", "RR"), ("tail=0_fit=0", "LEND-fixed-332"),
                                        ("tail=1_fit=1", "RR"), ("tail=1_fit=1", "LEND-fixed-332"))
    )
    result = [
        "# M1 · Mô hình slot RAN–MEC",
        "",
        "**Người thực hiện** Doan Van Tai. **Provenance** Triển khai, chạy và lập báo cáo có hỗ trợ Codex theo briefs/M1_model.md.",
        "",
        f"E1/E2 có **0/{total:,}** lượt policy–episode vượt cận oracle. E2 có khoảng cách cell lớn nhất "
        f"**{pct(maximum['delta'][-1])} điểm phần trăm** ở tải danh định **{maximum['load']:.1f}**. "
        f"I2 và I1 cùng cell met share tại {n_zero_i2}/{len(headroom)} mức tải. "
        f"Ở mức tải có gap cell lớn nhất, cận headroom protected tại sàn rival I1 là {pct(protected_bound_gap)} điểm phần trăm. "
        "Kết quả áp dụng cho traffic LTE cũ và MCS cố định.",
        "",
        f"Ở E1 rate 5 gói/ms, rival ổn định, fixed 332 nâng protected từ {pair(old_rr, 'protected')} lên "
        f"{pair(old_lend, 'protected')} với stock RR. Sau khi bật cả RBG cuối và xét buffer, "
        f"RR đạt {pair(new_rr, 'protected')} và fixed 332 đạt {pair(new_lend, 'protected')}. "
        f"Rival đúng hạn {pair(new_rr, 'competitor')} trong RR đã sửa.",
        "",
        "## Cấu trúc và giả định áp dụng",
        "",
        "| Tệp | Phần mô hình |",
        "|---|---|",
        "| p3m/radio.py, lte_tbs.py, nr.py | LTE FDD, NR TDD và sizing theo PRB thật. Bản TBS NR dùng lại nguyên văn từ R2. |",
        "| p3m/config.py, channel.py, traffic.py | Bảng nguồn và fallback, fixed/trace/stochastic, old/XR/CBR/FTP/full-buffer, G0–G4 và pacing. |",
        "| p3m/sim.py, policies.py | FIFO phân đoạn, RBG, drop, HARQ, controller feedback, các scheduler và PLAN-MPC. |",
        "| p3m/oracle.py, metrics.py | HiGHS MILP/LP, cận trên cell, điểm theo lớp, compliance, padding, drop và Jain. |",
        "| tests/, runs/ | V1–V5, kiểm cơ chế, runner, đối soát và sinh báo cáo. |",
        "",
        "- **LTE.** Assumption wideband, một codeword, MCS 28 và HARQ tắt trong E1/E2. UDP 500 B được biểu diễn bằng RLC SDU 530 B. "
        "Clock dưới ms được quy về biên kế tiếp và deadline là release đã quy đổi cộng budget trừ một slot. G0 dùng chung một slot cho hai path. "
        "E1/E2 chấm theo arrival [320,369), chạy tới trước slot 416, cùng incumbent warm-up cho mọi arm, với stock trong E1 và RR đã sửa trong E2. "
        "V5 thêm cách chấm theo release v07. Queue hữu hạn theo native, gói drop là miss.",
        "- **RBG và lending.** Stock RR chia nguyên RBG theo UE có data. Biến thể tail cấp nhóm lẻ cho protected theo patch khi phần lẻ còn dư. "
        "RR sửa chia theo nhóm tới khi đủ TBS cho queue. LEND giữ một nhóm đầy cho donor và TBS đủ cho queue cộng 16 B. "
        "LEND-fixed dùng queue guard như study.py. Cổng receiver dùng deadline và phản hồi từ đầu slot, expiry làm fallback. "
        "G0 V5 cô lập stock RR và lending, bỏ admission/gate spare riêng của native v07.",
        "- **Thông tin.** I0 chỉ thấy queue bytes và rate hiện tại. I1 thêm deadline trong RLC. EDF sắp các đầu FIFO và dùng rate làm tie-break. "
        "EDF-drop so số byte còn lại với cell capacity hiện tại cộng cận capacity cực đại ở các slot tương lai theo mask công khai. "
        "SMEC dùng epsilon trong mẫu số theo mã gốc, chuyển UL request sang đầu FIFO DL, dùng remaining budget thật, giữ thứ tự gói vi phạm và PF cho BE. "
        "Mô hình bỏ SR, phép suy ra deadline UL và chu kỳ telemetry của SMEC. "
        f"PF dùng fairness exponent {pf['exponent']:g}, hằng số suy giảm {pf['efold_ms']:.4f} ms ở LTE từ {pf['source']}. "
        "Controller LEND dùng tín hiệu ngoài thông tin I0 và xuất hiện trong frontier.",
        "- **MPC và oracle.** MPC giữ MCS hiện tại và chỉ đọc arrival protected đã công bố sau cutover. "
        "MILP/LP lập kế hoạch byte. Chính sách chiếu mục tiêu byte thành nhóm PRB khả thi, vẫn phục vụ FIFO và điền cơ hội còn dư bằng EDF. "
        "Cận oracle có state warm-up chung, PRB liên tục, max TBS/PRB và quyền sắp lại gói, với tối đa một reward cho các bản sao. "
        "Khi dùng LP, lấy phần nguyên xuống cho số đếm. Cận protected tại sàn rival bằng cận cell trừ rival met ở sàn, giới hạn bởi số offered protected.",
        "- **NR.** M2 cung cấp TDD, bảng CQI/MCS, hình học UMa/UMi, phân bố frame và jitter XR, cùng độ lớn có nhãn nguồn hoặc assumption. "
        "Tiến trình kênh là wideband, LOS/NLOS theo ca, shadowing tương quan và AR(1) khớp Doppler tại lag 1. "
        "G1 đổi path, G2 bicast và chấm một gói logical, G3 bỏ frame hết hạn ở edge và giữ miss trong cohort, G4 giữ frame đã sinh rồi xả. "
        "Pacing đổi giờ phát vào path, giữ deadline và lấy cùng cohort theo arrival chưa pace. "
        "E3 giữ XR profile, thêm CBR vào rival để tăng tải khi khả thi. "
        "Thông số thực dùng và nhãn assumption nằm trong benchmark.json.",
        "- **Giản lược.** Slot loop bỏ thời gian DCI, header RLC biến thiên, PHY/HARQ chi tiết và sub-slot timing. HARQ tùy chọn dùng một TB pending mỗi UE, "
        "retry ưu tiên cùng số PRB khi đủ tải cho payload. Padding là grant trừ payload lên sóng. Jain tính theo byte nhận ở các UE. "
        "Compliance là tối đa 5% protected miss. Báo cáo E1/E2 không suy ra hiệu quả trong triển khai RF.",
        "",
        *validation_section(validations), "",
        *e1_section(rows_e1), "",
        *e2_section(headroom, tuned), "",
        f"E1 giải MILP tối ưu {e1['oracle_milp_scenarios']}/{e1['scenarios']} ca, E2 {e2['oracle_milp_scenarios']}/{e2['scenarios']} ca. "
        f"Các ca còn lại dùng cận LP. Hai lượt có {e1['checks'] + e2['checks']:,} kiểm tra slot, "
        f"thời gian {e1['elapsed_seconds']:.2f} s và {e2['elapsed_seconds']:.2f} s với {e2['workers']} worker.",
        "",
        *announcement_section(folder), "",
        *benchmark_section(b),
        "",
        "## Tái lập và tệp kết quả",
        "",
        "Từ M1_model, chạy một lệnh sau với Python 3.14. Thời gian đo sẽ thay đổi theo máy. "
        "Dữ liệu P1, fixture NR R2 và bản M2/M3 được định danh bằng SHA-256 trong input_hashes.json. "
        "Đối soát từ JSONL kiểm lại met/offered, compliance, cận cell, cặp thông báo và sàn rival trên test. "
        "Lượt đọc độc lập kiểm lại thêm CI bootstrap và hai phản ví dụ V4.",
        "",
        "~~~bash",
        "bash regenerate.sh results/reproduction",
        "~~~",
        "",
        "- E1 " + " · ".join(link(folder, file) for file in (
            "E1_episodes.jsonl", "E1_summary.csv", "E1_frontier.csv", "E1.log")) + ".",
        "- E2 " + " · ".join(link(folder, file) for file in (
            "E2_episodes.jsonl", "E2_summary.csv", "E2_tuned.csv", "E2_frontier.csv",
            "E2_headroom.json", "E2_announcement.csv", "E2.log") if (folder / file).exists()) + ".",
        "- Kiểm chứng " + " · ".join(link(folder, file) for file in (
            "validation.json", "rescore.json", "pytest.log", "nr_r2.log", "input_hashes.json", "configuration.json")) + ".",
        "- Benchmark " + " · ".join(link(folder, file) for file in ("benchmark.json", "benchmark.log")) + ".",
        f"- Cấu hình và nhật ký {link(ROOT, 'p3m/config.py')} · {link(report_path.parent, 'LOG.md')} · "
        f"{link(report_path.parent, 'RUNPLAN.md')}.",
    ]
    report_path.write_text("\n".join(result) + "\n")
    trial_log(report_path.parent, rows_e1, rows_e2)
    runplan(report_path.parent, b)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--folder", type=Path, default=ROOT / "results")
    parser.add_argument("--report", type=Path, default=ROOT / "REPORT.md")
    args = parser.parse_args()
    build(args.folder, args.report)


if __name__ == "__main__":
    main()
