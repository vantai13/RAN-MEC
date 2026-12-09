"""Inventory public logs and config-only testbed experiments."""
from collections import Counter, defaultdict
import json

from measurements import DATA, FAMILIES, HEADER, OUT, SETTINGS, write_csv

REPO = "https://github.com/smec-project/auto-evaluation/blob/" + SETTINGS["commit"]
PAPER = "https://www.usenix.org/system/files/nsdi26-zhang-xiao.pdf"


def write_inventory(tree, blobs, logs):
    counts = defaultdict(Counter)
    directory_sizes = Counter()
    for blob in blobs:
        parent, separator, _ = blob["path"].partition("/")
        if separator:
            directory_sizes[parent] += blob["size"]
    largest, largest_bytes = directory_sizes.most_common(1)[0]
    manifest = []
    for log in logs:
        parts = log.path.relative_to(DATA).parts
        for folder in log.path.relative_to(DATA).parents:
            counts[str(folder)][log.kind] += len(log.records)
        indices = [record[0] for record in log.records]
        manifest.append(dict(
            file=log.key, kind=log.kind, schema=log.fields,
            numeric_rows=len(indices), unique_indices=len(set(indices)),
            duplicate_index_rows=len(indices)-len(set(indices)), invalid_rows=log.invalid,
            first_idx=min(indices, default=None), last_idx=max(indices, default=None),
            request_timestamp="absent", file_time=log.time.isoformat(), sha256=log.digest,
            app=parts[2] if parts[1] in FAMILIES else "synthetic_udp",
            city=parts[3] if parts[1] in FAMILIES else parts[2],
        ))
    write_csv("file_inventory.csv", manifest)
    directories = [item["path"] for item in tree["tree"]
                   if item["type"] == "tree" and item["path"].startswith("measurements")]
    lines = [
        "# Kiểm kê SMEC", "",
        "Người phụ trách Doan Van Tai. Codex kiểm kê theo brief A, 08/12/2026.", "",
        f"Cây GitHub ghim commit có {len(blobs)} blob, {sum(i['size'] for i in blobs):,} byte. "
        f"Đã xác thực SHA-1 Git từng blob. Thư mục cấp cao lớn nhất là `{largest}/` "
        f"({largest_bytes:,} byte). Danh sách thư mục vượt 2 GB rỗng. "
        f"Nhánh measurements có {len(directories)} thư mục và {len(logs)} file đo. "
        "[Cây GitHub tại commit ghim](https://api.github.com/repos/smec-project/auto-evaluation/git/trees/"
        + SETTINGS["commit"] + "?recursive=1)", "",
        "## Các phép đo và trường dữ liệu", "",
        "- **AR** là video analytics YOLO, nominal 30 fps (33,3 ms/frame). **SS** là smart stadium, "
        "video transcoding, nominal 60 fps (16,7 ms/frame). Mỗi condition ứng dụng có một luồng "
        "latency-critical trên laptop qua hotspot 5G tới edge VM. Busy có UE cạnh tranh, số UE "
        "và cell ID không được công bố theo run. Nostress không chạy stressor compute. "
        "Trong nhánh compute, sm-* là mức stress GPU, cpu-* là mức stress CPU. "
        "Scheduler của mạng thương mại không được gắn nhãn theo log. "
        "[SMEC §2.2–2.3, tr. 1760–1761](" + PAPER + "#page=3) "
        "[§7.1, tr. 1767](" + PAPER + "#page=10) "
        "[Phụ lục A, tr. 1775](" + PAPER + "#page=18)",
        "- **UDP tổng hợp** đo riêng UL/DL theo payload mã hóa trong tên file, ở từng thành phố. "
        "Các index thuộc các probe riêng. Không có cặp UL/DL theo request ứng dụng, SLO, số UE "
        "cạnh tranh, cell ID hay timestamp từng probe.",
        "- Timestamp lịch nằm trong tên file và có độ phân giải giây hoặc mili-giây tùy kiểu file. "
        "Trong file có index và duration. Độ phân giải ghi E2E là 1 ms với bản ghi nguyên "
        "và đến 0,000001 ms với bản ghi thập phân. AR processing và YOLO ghi 0,01 ms, "
        "SS processing ghi 0,0001 ms, UDP ghi 0,01 ms. Đây là độ phân giải định dạng. "
        "Không có BSR, PRB, MCS, grants, quyết định scheduler hay RAN-side capture trong bản tải.",
        "- file_inventory.csv ghi trường, số dòng hợp lệ/trùng/lỗi, khoảng index và SHA-256 từng file. "
        "Các cột dưới đây đếm dòng số hợp lệ trước gộp frame trùng. Các thư mục cha cộng dồn thư mục con.", "",
        "| Loại | Trường |", "|---|---|",
        *[f"| {kind} | {fields} |" for kind, fields in HEADER.values()], "",
        "## Mọi thư mục dữ liệu tại commit ghim", "",
        "| Thư mục | File | E2E | Process | Pipeline | Inference | UL | DL |",
        "|---|---:|---:|---:|---:|---:|---:|---:|",
    ]
    kinds = ("e2e", "process", "pipeline", "inference", "ul", "dl")
    for directory in directories:
        number = sum(log.key.startswith(directory + "/") for log in logs)
        row = " | ".join(str(counts[directory][kind]) for kind in kinds)
        lines.append(f"| {directory} | {number} | {row} |")
    lines += [
        "", "## Cấu hình testbed", "",
        "Default dùng PF ở RAN và Linux/GPU mặc định. Tutti và ARMA thay scheduler RAN, "
        "dùng mặc định ở edge. SMEC có scheduler deadline-aware riêng ở hai phía. SS, AR, VC và "
        "FT dùng chung một RAN testbed. Dynamic thay đổi tải theo §7.1. Không có cell ID theo request. "
        "VC là video conferencing với super-resolution. FT là file transfer best effort, "
        "không có SLO deadline cho từng frame. "
        "Ở dynamic, SS vẫn có 2 UE nhưng số độ phân giải đích dao động 2–4, AR và VC mỗi app "
        "dao động 0–2 UE đang phát, và 6 UE FT thay đổi kích thước file. "
        "results/ là đầu ra do README hướng dẫn sinh và bị bỏ qua trong .gitignore. "
        "Mọi thư mục kết quả dự kiến dưới đây có 0 bản ghi công khai tại commit.", "",
        "| Thư mục kết quả dự kiến | Workload | UE theo cấu hình SS/AR/VC/FT | CPU | Cấu hình |",
        "|---|---|---|---:|---|",
    ]
    ue_keys = ("transcoding_ue_indices", "video_detection_ue_indices",
               "video_sr_ue_indices", "file_transfer_ue_indices")
    for path in sorted((DATA / "config").glob("*.json")):
        config = json.loads(path.read_text())
        groups = [len(config[key].split(",")) for key in ue_keys]
        details = ", ".join(f"{key}={value}" for key, value in config.items()
                            if key not in {*ue_keys, "num_ues", "max_cpus"})
        cpu = config.get("max_cpus", "mặc định")
        workload = "dynamic" if config.get("dynamic") else "static"
        lines.append(f"| results/{path.stem}/ | {workload} | {'/'.join(map(str, groups))} | {cpu} | {details} |")
    lines += [
        "", "README mô tả controller.log từ RAN, scheduler.log từ edge và log client/server. "
        "Các log thực tế không xuất hiện trong cây dữ liệu công khai tại commit.",
        f"[README]({REPO}/README.md#running-the-evaluation) "
        f"[Mã thu log]({REPO}/src/get_results.py#L40-L167) "
        f"[SMEC §7.1]({PAPER}#page=10)",
        "",
        "Kho `smec-measurement` ngoài commit của auto-evaluation cung cấp chương trình đo "
        "dùng để đọc ý nghĩa trường. Phân tích định lượng sử dụng các file đo thuộc đúng commit "
        "auto-evaluation đã ghim.",
        "[Cây mã nguồn đo](https://api.github.com/repos/smec-project/smec-measurement/git/trees/"
        + SETTINGS["measurement_source_commit"] + "?recursive=1)",
    ]
    (OUT / "inventory.md").write_text("\n".join(lines) + "\n")
