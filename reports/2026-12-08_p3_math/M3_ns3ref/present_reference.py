"""Render M3's dev figures and Vietnamese report from reference.json data."""
import csv
from pathlib import Path
from statistics import median
import tempfile


FIXED = [f"fixed{t}" for t in (332, 336, 340, 344, 348)]
DEV = ("dev_epa", "dev_eva")
TRUTH = ("truth_epa", "truth_eva")
RECEIVER_DEV = "ack1000_r16_queue"
RECEIVER_TRUTH = "ack1000_g4_r16"


def percent(n, d):
    return f"{100 * n / d:.2f}%"


def met_share(arm):
    return 100 * arm["protected_met"] / arm["protected_offered"]


def arm_order(arms):
    return [k for k in ("radio3_now", *FIXED, "timed340_g4", "expiry_g4") if k in arms] + [
        k for k in arms if k not in {"radio3_now", *FIXED, "timed340_g4", "expiry_g4"}]


def metric_rows(panel, arms):
    for name in arm_order(arms):
        arm = arms[name]
        reversals = arm["reversals_vs_incumbent"]
        yield {
            "panel": panel, "arm": name,
            "protected_met": arm["protected_met"], "protected_offered": arm["protected_offered"],
            "protected_met_pct": met_share(arm),
            "inherited_met_to_late": reversals["inherited"]["met_to_late"],
            "inherited_late_to_met": reversals["inherited"]["late_to_met"],
            "competitor_met_to_late": reversals["competitor"]["met_to_late"],
            "competitor_late_to_met": reversals["competitor"]["late_to_met"],
            "compliant_episodes": arm["compliant_episodes"], "paired_episodes": arm["episodes"],
            "compliance_wins": arm["compliance_wins_vs_incumbent"],
            "compliance_losses": arm["compliance_losses_vs_incumbent"],
        }


def draw_tradeoff(panel, arms, outfile):
    import matplotlib.pyplot as plt
    from matplotlib.ticker import PercentFormatter

    fig, axes = plt.subplots(1, 2, figsize=(10.6, 5.6), sharey=True)
    incumbent = arms["radio3_now"]
    fixed = [arms[name] for name in FIXED]
    receiver = [arm for name, arm in arms.items() if name.startswith("ack")]
    selected = arms[RECEIVER_DEV]
    for ax, cohort, label in zip(
        axes, ("inherited", "competitor"), ("Gói kế thừa mới trễ", "Gói UE cạnh tranh mới trễ")
    ):
        def values(group):
            return ([a["reversals_vs_incumbent"][cohort]["met_to_late"] for a in group],
                    [met_share(a) for a in group])

        ax.plot(*values(fixed), color="#1c5f92", linewidth=1.4, marker="o", zorder=3,
                label="Mốc cố định (ms)")
        ax.scatter(*values(receiver), color="#0b7762", s=29, marker="x", zorder=4, alpha=.75,
                   label="Các arm receiver")
        ax.scatter(*values([selected]), edgecolors="#0b7762", facecolors="none", s=110,
                   linewidth=1.25, zorder=5, label="Receiver 1 ms, reserve 16 B, queue")
        ax.scatter(*values([incumbent]), color="#252f3d", s=49, marker="D", zorder=6,
                   label="Incumbent")
        for i, (name, a) in enumerate(zip(FIXED, fixed)):
            coordinate = values([a])
            x, y = coordinate[0][0], coordinate[1][0]
            xoffset = -24 if i in (1, 3) else 12
            yoffset = 5 if i % 2 == 0 else -4
            if x > 0:
                xoffset, yoffset = 10, 6
            if i == 4:
                xoffset, yoffset = 13, -8
            ax.annotate(name.removeprefix("fixed"), (x, y), xytext=(xoffset, yoffset),
                        textcoords="offset points", color="#154c77", fontsize=9, va="center")
        ax.set_xlabel(label + " so với incumbent (số gói)")
        upper = max(values(fixed + receiver + [incumbent])[0])
        ax.set_xlim(-.85 if upper else -.5, upper + .75 if upper else .5)
        ax.set_xticks(range(upper + 1))
        ax.yaxis.set_major_formatter(PercentFormatter(decimals=1))
        ax.grid(True, alpha=.25)
        ax.spines[["top", "right"]].set_visible(False)

    axes[0].set_ylabel("Tỷ lệ gói bảo vệ đúng hạn")
    fig.suptitle(f"{panel} · dữ liệu phát triển đã lưu", fontsize=15, y=.96)
    fig.text(.5, .88, f"Mỗi arm có {incumbent['episodes']} ca ghép cặp và "
             f"{incumbent['protected_offered']:,} gói bảo vệ trong cửa sổ SLA.",
             ha="center", color="#333e49", fontsize=10)
    handles, labels = axes[0].get_legend_handles_labels()
    fig.legend(handles, labels, loc="lower center", bbox_to_anchor=(.5, .025),
               ncol=2, frameon=False, fontsize=9)
    fig.subplots_adjust(left=.11, right=.97, bottom=.23, top=.82, wspace=.15)
    outfile.parent.mkdir(exist_ok=True)
    fig.savefig(outfile, dpi=190)
    plt.close(fig)


def add_tradeoff_table(lines, name, panel):
    rows = list(metric_rows(name, panel["arms"]))
    incumbent = panel["arms"]["radio3_now"]["class_counts"]
    inherited, competitor = (incumbent[k] for k in ("inherited", "competitor"))
    lines += [
        f"### {name}", "",
        f"Mẫu số ở incumbent là {inherited['met']:,}/{inherited['offered']:,} gói kế thừa "
        f"và {competitor['met']:,}/{competitor['offered']:,} gói cạnh tranh đúng hạn. "
        "Mỗi đảo chiều đúng→trễ xuất phát từ tập đúng hạn, mỗi đảo chiều trễ→đúng từ phần còn lại.", "",
        "| Arm | Bảo vệ đúng hạn / offered | Kế thừa đúng→trễ / trễ→đúng | Cạnh tranh đúng→trễ / trễ→đúng | Ca đạt SLA |",
        "|---|---:|---:|---:|---:|",
    ]
    for row in rows:
        met, offered = row["protected_met"], row["protected_offered"]
        lines.append(
            f"| `{row['arm']}` | {met:,}/{offered:,} ({percent(met, offered)}) | "
            f"{row['inherited_met_to_late']} / {row['inherited_late_to_met']} | "
            f"{row['competitor_met_to_late']} / {row['competitor_late_to_met']} | "
            f"{row['compliant_episodes']}/{row['paired_episodes']} |"
        )
    lines.append("")


def report(reference, out):
    panels = reference["panels"]
    tti_counts = sum(a["episodes"] for p in panels.values() for a in p["arms"].values())
    anchors = reference["v5_anchors"]
    witnesses = anchors["truth_rate5_ack1ms_with_actual_lending"]
    n_witness = len(witnesses)
    n_late = sum(not e["last_admitted_inherited_met"] for e in witnesses)
    n_same_actual = sum(e["first_actual_lending_tti_ms"] == 348 for e in witnesses)
    n_expiry = sum(e["discrete_expiry_tti_ms"] == 348 for e in witnesses)
    n_ack_by_enable = sum(e["receiver_reply_ns"] is not None and
                          e["receiver_reply_ns"] <= 348_000_000 - 10 for e in witnesses)
    deadlines_ms = sorted({e["last_admitted_inherited_deadline_ns"] / 1_000_000 for e in witnesses})
    true_distinct = sum(panels[name]["paired"]["audit_data_distinct_cases"] for name in TRUTH)
    closed_identical = sum(panels[name]["paired"]["gate_closed_identical_audit_data_events"] for name in TRUTH)
    total_truth = anchors["pooled_truth_matched_cases"]
    lines = [
        "# M3 · Tham chiếu native ns-3 v07 cho mô hình slot-level", "",
        "**Người thực hiện** Doan Van Tai. **Provenance** 08/12/2026, theo `briefs/M3_ns3ref.md`, phân tích có hỗ trợ Codex.", "",
        f"Tái phân tích {tti_counts:,} arm-episode từ chín panel đã lưu. SHA-256 của từng CSV khớp manifest; "
        "số offered, miss, decline, nhãn SLA, tập inherited miss, miss cạnh tranh và mốc bật mượn khớp "
        "`scored.jsonl`. Từ đây, mọi tổng hợp được ghi là **calculation** trên raw trace.", "",
        "## Thiết lập và cách đếm", "",
        "- **Dev** `dev_epa/dev_eva` gồm lưới mốc cố định và receiver. `boost_epa/boost_eva` và "
        "`mac_epa/mac_eva` dùng lại seed dev theo kênh. **Truth** `truth_epa/truth_eva` là panel v07 "
        "với seed riêng. `mac_confirm` là panel truth EVA riêng cho MAC drain. "
        "Hai thư mục capture dev bị gián đoạn được giữ ở nguồn, ngoài tập panel có manifest hoàn tất. "
        "Toàn bộ roster, seed và nguồn từng tham số nằm trong [old_params.md](old_params.md).", "",
        "- Deadline 12 ms tính từ release đến tái lắp ở RLC cho protected và đến UDP RX cho competitor. "
        "Cửa sổ offered của SLA protected là [320,368) ms, của competitor là [320,388) ms. "
        "Gói bị từ chối vẫn nằm trong offered và tính miss. Nhãn SLA là miss ≤5% số offered protected.", "",
        "- Inherited trong bảng đảo nhãn gồm mọi packet ID offered trước cutover (336 ms + 100 ns), "
        "kể cả prefill và warm-up. Mục `inherited_scored` cùng `new` trong JSON cho phép cộng lại đúng "
        "mẫu số SLA. Hai chiều đảo nhãn ghép theo episode + packet ID với `radio3_now`. "
        "Incumbent ở đây là RR v07 có admission và spare theo gate.", "",
        "## Mốc V5 từ các panel truth", "",
        "### Byte cấp và byte sử dụng theo TTI", "",
        "Proxy audit lấy byte nhận trong [320,368) ms chia cho TBS cấp mới cùng cửa sổ. "
        "Với UE cạnh tranh, mỗi UDP RX 500 B được quy thành 530 B RLC; trace chỉ ghi grant và RX cho UE này. "
        "Vì grant và RX khác tầng, lệch thời điểm và có HARQ, phần bù của proxy chỉ là ước lượng byte không dùng. "
        "Với UE bảo vệ, `piece/pdu` cho phép đo trực tiếp byte SDU/PDU chuyển xuống MAC ở TTI cấp mới "
        "và phần TBS cấp mới chưa chứa PDU đã quan sát.", "",
        "| Panel, incumbent, profile | n | TBS mới competitor (B) | RX quy đổi competitor (B) | RX/TBS mới | Phần bù proxy | TBS mới protected (B) | PDU protected (B) | Grant mới protected chưa dùng |",
        "|---|---:|---:|---:|---:|---:|---:|---:|---:|",
    ]
    for name in TRUTH:
        panel = panels[name]
        base = panel["arms"]["radio3_now"]["episodes_detail"]
        for profile, byte in panel["incumbent_bytes_by_competitor_profile"].items():
            c, p = byte["competitor"], byte["protected"]
            n = sum(e["background"] == profile for e in base)
            c_new, c_rx = c["new_tbs_B"], c["received_rlc_sdu_bytes_B"]
            p_new, p_pdu = p["new_tbs_B"], p["new_rlc_pdu_bytes_submitted_B"]
            lines.append(f"| {name}, {profile} | {n} | {c_new:,} | {c_rx:,} | {percent(c_rx, c_new)} | "
                         f"{percent(c_new-c_rx, c_new)} | {p_new:,} | {p_pdu:,} | "
                         f"{p['unused_new_grant_B']:,} B ({percent(p_new-p_pdu, p_new)}) |")
    lines += [
        "", "Mốc **48,2%** của audit là tỷ lệ *sử dụng* ước lượng ở profile 0 của `truth_epa`. "
        "Phần bù tương ứng là **51,8%**. CSV nén theo panel giữ grant mới, HARQ retry, MCS, PRB, "
        "byte RX theo TTI [220,460) ms và cột byte sử dụng tại MAC của protected. "
        "Ô trống cho byte dùng competitor biểu thị giá trị thiếu ở biên MAC. [Các CSV theo TTI](tti/)", "",
        "### Thời điểm bật mượn và mượn thực tế", "",
        f"Ở rate 5 và arm `{RECEIVER_TRUTH}`, **{n_witness}/{n_witness}** ca có mượn thực "
        f"bật ở 348 ms; **{n_same_actual}/{n_witness}** cấp RBG mượn đầu tiên ngay TTI đó, "
        f"và **{n_expiry}/{n_witness}** có TTI expiry bằng 348. Gói admitted kế thừa cuối trễ ở "
        f"**{n_late}/{n_witness}** ca; còn **{n_witness - n_late}/{n_witness}** gói cuối đúng hạn. "
        f"Deadline cuối quan sát được là {', '.join(f'{t:.3f}' for t in deadlines_ms)} ms. "
        f"Ở thời điểm kiểm tra trước TTI 348 là 347.999990 ms, đã nhận reply ở {n_ack_by_enable}/{n_witness} ca. "
        "Điều kiện ACK và expiry đều thỏa khi enable trong các ca này, nên trace chỉ xác định được "
        "mốc hành động chung. "
        "JSON giữ từng deadline gốc, reassembly, reply và hai mốc mượn để phân biệt các trường hợp. "
        "Suy ra đã mượn từ hai DCI mới trong cùng TTI có enable: đối thủ nhận dưới tám nhóm, "
        "bằng phần RR tám nhóm trừ số nhóm thực cấp. HARQ được ghi riêng.", "",
        "### So sánh arm trên truth", "",
    ]
    for name in TRUTH:
        add_tradeoff_table(lines, name, panels[name])
    exact_labels = sum(
        {e["id"]: e["compliant"] for e in panels[name]["arms"][RECEIVER_TRUTH]["episodes_detail"]}
        == {e["id"]: e["compliant"] for e in panels[name]["arms"]["expiry_g4"]["episodes_detail"]}
        for name in TRUTH
    )
    lines += [
        f"So theo nhãn từng ca, receiver 1 ms và fixed expiry cho cùng kết quả ở {exact_labels}/{len(TRUTH)} truth panel. "
        "Các bảng vẫn giữ đảo nhãn protected/competitor ở mốc cố định để đối chiếu trade-off, "
        "cùng cả hai chiều win/loss trong JSON.", "",
        "## D1 · Đường đánh đổi trên dev", "",
        "Trục ngang đếm đúng→trễ so với incumbent theo từng lớp. Trục dọc là tỷ lệ gói bảo vệ đúng hạn "
        "gộp theo packet. Điểm chồng nhau là các cấu hình đạt cùng hai metric. `fixed348` là comparator "
        "fixed-expiry cap 3 của hai panel này. Cả hai hình đều dùng dữ liệu đã lưu.", "",
        "[Hình dev EPA](dev_epa/tradeoff.png) · [Hình dev EVA](dev_eva/tradeoff.png) · [Bảng CSV all arms](tradeoff.csv)", "",
    ]
    for name in DEV:
        add_tradeoff_table(lines, name, panels[name])
    lines.append("So sánh trên dev với cùng mẫu số gói và episode:")
    lines.append("")
    for name in DEV:
        arms = panels[name]["arms"]
        base, early, receiver = (arms[k] for k in ("radio3_now", "fixed332", RECEIVER_DEV))
        worst_inherited = max(arms, key=lambda k: arms[k]["reversals_vs_incumbent"]["inherited"]["met_to_late"])
        harmed = arms[worst_inherited]["reversals_vs_incumbent"]["inherited"]["met_to_late"]
        harm_text = (f"`{worst_inherited}` có {harmed} gói kế thừa đổi đúng→trễ."
                     if harmed else "Không ghi nhận gói kế thừa đổi đúng→trễ.")
        lines.append(f"- `{name}` có {base['compliant_episodes']}, {early['compliant_episodes']} và "
                     f"{receiver['compliant_episodes']} ca đạt trên {base['episodes']} theo thứ tự incumbent, "
                     f"`fixed332` và receiver 1 ms reserve 16 B mode queue. {harm_text}")
    lines.append("")
    lines.extend([
        "## Số ca khác biệt trong từng panel", "",
        "Cột **CSV trùng** so SHA-256 toàn file. Cột **dữ liệu trùng** so chuỗi dòng nguyên văn của "
        "`DATA_KINDS` theo audit, giữ thứ tự các dòng được chọn và bỏ qua sự kiện điều khiển. Cột **dữ liệu khác** đếm "
        "episode có ít nhất một arm khác ở các dòng đó. Cột **mượn thực** đếm episode có ít nhất "
        "một lần chuyển RBG ở bất kỳ arm nào; số tọa độ gộp các lần lặp theo khoảng cách, profile, prefill và rate.", "",
        "| Panel | Ca ghép / tọa độ | CSV trùng | Dữ liệu trùng | Dữ liệu trùng lúc gate đóng | Dữ liệu khác / tọa độ | Mượn thực / tọa độ |",
        "|---|---:|---:|---:|---:|---:|---:|",
    ])
    for name, panel in panels.items():
        p = panel["paired"]
        n, d = p["matched_cases"], p["coordinates"]
        data, whole = (len(p[f"all_arms_identical_{kind}_case_ids"])
                       for kind in ("audit_data_events", "full_csv"))
        same_closed = p["gate_closed_identical_audit_data_events"]
        lines.append(f"| {name} | {n} / {d} | {whole}/{n} | {data}/{n} | "
                     f"{same_closed}/{p['gate_closed_cases']} | "
                     f"{p['audit_data_distinct_cases']} / {p['audit_data_distinct_coordinates']} | "
                     f"{len(p['actual_lending_case_ids'])} / {p['actual_lending_coordinates']} |")
    lines.extend([
        "", f"Hai truth panel có **{closed_identical}/{total_truth}** ca đóng gate với dữ liệu trùng, "
        f"đúng phạm vi đã đếm trong audit. Mở rộng phép đối chiếu cho cả ca mở gate cho "
        f"**{anchors['pooled_truth_identical_audit_data_events']}/{total_truth}** ca dữ liệu trùng và "
        f"**{true_distinct}/{total_truth}** ca dữ liệu khác. "
        f"SHA-256 toàn CSV trùng ở **{anchors['pooled_truth_identical_full_csv']}/{total_truth}** "
        "vì các arm vẫn ghi dữ liệu điều khiển. Hai panel truth độc lập về seed; số ca khác nhau là "
        "mẫu số mô tả, không dùng làm cỡ mẫu độc lập suy luận.", "",
    ])
    for name in TRUTH:
        p = panels[name]["paired"]
        e = panels[name]["arms"][RECEIVER_TRUTH]["episodes_detail"]
        actual = [row for row in e if row["actual_lending_ttis"]]
        subset = [row["first_lending_enabled_tti_ms"] for row in actual]
        burst_fixed = sum(row["background"] == 1 and row["actual_lending_ttis"] > 0
                          for row in panels[name]["arms"]["fixed332"]["episodes_detail"])
        lines.append(f"- `{name}` có {len(actual)}/{len(e)} ca receiver 1 ms thực sự mượn, "
                     f"{sum(r['background'] == 1 for r in actual)}/{len(actual)} ca thuộc profile burst. "
                     f"`fixed332` có thêm {burst_fixed} ca profile burst được chuyển RBG. "
                     f"Trung vị bật trong tập có mượn thực là {median(subset):g} ms. "
                     f"Incumbent giữ cùng nhãn SLA qua mọi lần lặp ở "
                     f"{p['repeated_coordinates_stable_incumbent_compliance']}/{p['repeated_coordinates']} tọa độ.")
    lines.extend([
        "", "## Tái lập và giới hạn", "",
        "- **Tái tính từ raw** mọi số trong JSON, CSV và hình. Script tái sử dụng hàm chấm "
        "`summarize` của `rescore_receiver.py` và bộ lọc sự kiện của `competitor_and_gate.py`; "
        "đối chiếu kết quả với audit đã lưu cho truth và MAC confirm. Hai số tổng byte của từng profile "
        "ở `competitor_padding.txt` chỉ dùng làm giá trị kỳ vọng để kiểm tra. "
        "[Mã tái tạo](build_reference.py) · [Audit gốc](../../2026-12-08_ranmec_lever/AUDIT_paper3/AUDIT_REPORT.md)", "",
        "- `queue_trajectories.csv` lấy các ca 120 m, lặp 0 ở mỗi truth panel, gồm tải 5 với prefill 2 "
        "ở hai profile, tải 4 với prefill 2 ở profile ổn định và tải 5 với prefill 0 ở profile ổn định. "
        "Mỗi ca có incumbent, fixed332, timed340, expiry và receiver 1 ms. "
        "Queue là phần SDU chưa chuyển xuống MAC, lấy mẫu cuối TTI [310,380) và thêm snapshot gate ở "
        "320 ms + 100 ns. [CSV queue](queue_trajectories.csv)", "",
        "- `reference.json` có tổng hợp theo toàn bộ panel/arm, số met/offered theo lớp, chi tiết từng "
        "episode, seed, hash và hai định nghĩa đồng nhất. Mốc 48,2% và các thời điểm lending dùng "
        "làm tham chiếu hồi cứu. Kiểm định V5 của mô hình toán cần được chạy trên mô hình của M1. "
        "[Reference JSON](reference.json) · [Log tái tạo](regeneration.log)", "",
        "Từ thư mục `2026-12-08_p3_math`, tạo venv và chạy bộ tái tạo:", "",
        "```bash",
        "python3 -m venv M3_ns3ref/.venv",
        "M3_ns3ref/.venv/bin/python3 -m pip install --no-cache-dir 'matplotlib==3.11.2'",
        "set -o pipefail",
        "M3_ns3ref/.venv/bin/python3 -B M3_ns3ref/build_reference.py 2>&1 | tee M3_ns3ref/regeneration.log",
        "```", "",
        "Bộ tái tạo đọc trace và source đã lưu rồi ghi kết quả vào thư mục M3. "
        "Chưa đo chính xác byte MAC dùng của UE cạnh tranh. Phân tích này dùng trace đã lưu. "
        "Hai hình dev mô tả đánh đổi trong chính lưới đã quan sát. "
        "So sánh với scheduler buffer-aware nằm ngoài tập trace này.", "",
    ])
    (out / "REPORT.md").write_text("\n".join(lines), encoding="utf-8")


def present(reference, out):
    rows = [row for name in DEV for row in metric_rows(name, reference["panels"][name]["arms"])]
    with (out / "tradeoff.csv").open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    import os

    with tempfile.TemporaryDirectory(prefix=".mpl-", dir=out) as cache:
        os.environ.setdefault("MPLBACKEND", "Agg")
        os.environ.setdefault("MPLCONFIGDIR", cache)
        for name in DEV:
            draw_tradeoff(name, reference["panels"][name]["arms"], out / name / "tradeoff.png")
    report(reference, out)
    print(f"PASS wrote {len(rows)} dev arm rows, 2 figures and REPORT.md", flush=True)


if __name__ == "__main__":
    import json

    output = Path(__file__).resolve().parent
    present(json.loads((output / "reference.json").read_text()), output)
