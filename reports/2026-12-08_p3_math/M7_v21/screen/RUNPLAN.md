**Người thực hiện** Codex (job M8, theo brief do Claude soạn). Tác giả chưa đọc.

# M8 · Kế hoạch screening trên n2-highcpu-32

Lưới gồm **448 cell**. Calculation theo manifest, 264 cell arrival của lưới cơ sở cộng 24 cell G4 hold 66,5 ms/cap 4/drain 120 frame/s và 8 cell VR drain 240 frame/s. Ba generator G3/G4/G6 có thêm 152 bản release-clock. Giữ hai cửa sổ sau cutover 100 và 200 ms, HARQ off, năm trọng số cho mỗi scheduler và các edge action trên cả hai scheduler I1. Trong tám shard, mỗi shard có 56 cell và trộn cấu hình, tải, số đối thủ và clock. [Manifest production 6+6](pilot_m8/production_manifest_6.jsonl) · [Kiểm manifest](test_screen.py#L14)

## Đo pilot và ngân sách

Pilot dùng 10 train + 10 test seed/cell. Các số RSS là đỉnh từng process worker trên Linux, đo từ JSON pilot. [Số liệu và phép chiếu](pilot_m8/projection.json) · [Log pilot](pilot_m8/pilot.log)

| Cell | Tải / competitor | CPU-s | Wall-s | RSS (MiB) |
|---|---:|---:|---:|---:|
| n78 SMEC G2, overlap 20 ms | 1.1 / 4 | 260.52 | 262.57 | 99.60 |
| UMa VR G3, break 159 ms | 1.1 / 4 | 309.00 | 311.15 | 108.38 |
| UMa VR G4 stress, arrival | 1.1 / 4 | 335.17 | 337.14 | 107.88 |
| UMa VR G4 stress, release | 1.1 / 4 | 348.00 | 350.28 | 115.71 |
| UMa VR G4 stress, arrival | 0.9 / 1 | 202.64 | 204.66 | 98.09 |
| UMa VR G5, I/P = 3 | 1.1 / 4 | 336.05 | 338.28 | 108.03 |

- Calculation cho **10+10 seed** lấy ca chậm nhất làm ngân sách mỗi cell. `448 × 347.999` = **155.903,61 CPU-s**, tương đương **90.22 phút** mô phỏng trên 32 vCPU ở hiệu suất giả định 90%.
- Chọn **6 train + 6 test seed/cell**, giữ đủ **448 cell**. Giả định CPU tỉ lệ với số seed và CPU-s của VM tương đương local. Calculation `448 × 347.999 × 6/10` = **93.542,16 CPU-s**, khoảng **54.13 phút** mô phỏng. Seed production `18000–18005` và `28000–28005`. [Manifest 6+6](pilot_m8/production_manifest_6.jsonl)
- Hai lượt đọc và tổng hợp pilot mất **6.30 s** cho 6 cell 10+10. Chiếu tuyến tính và giữ mức này cho cả 6+6 cho khoảng **7.84 phút** tổng hợp. Tính thêm **1.04 phút** pytest local, dự toán cả quy trình sau khi cài môi trường là **63.01 phút** (6+6), so với **99.10 phút** (10+10). Dự toán dựa trên sáu pilot và chưa đo tail, I/O hoặc tốc độ CPU trên VM. [Log tổng hợp](pilot_m8/aggregate.log) · [Log oracle tag](pilot_m8/diagnostics.log)
- Worker cao nhất **118.492 KiB** (115.71 MiB). Calculation cho 32 worker là **3.62 GiB** trên VM 32 GB, chưa cộng bộ nhớ hệ điều hành và tiến trình cha. Hai bước tổng hợp chạy tuần tự sau mô phỏng và đỉnh đo ở pilot là **147.548 KiB**. Dùng raw pilot lớn nhất cho mọi cell cho dự toán **3.22 GiB** raw, chưa cộng log và CSV. [Projection](pilot_m8/projection.json)

## Lệnh chạy trên VM

Chép `M7_v21/` gồm source, test và `requirements.txt` vào `~/p3math/`, cùng cấp với `M2_params/params.yaml` và `M4_mech/mech.yaml`. Tạo venv Python 3.14 trên VM. Lệnh kiểm screening dưới đây dùng hai YAML này. Để chạy thêm toàn bộ test simulator trên VM, cần `M3_ns3ref/reference.json` dưới `~/p3math/` và `../2026-12-07_huong3_p1/raw.jsonl` tính từ `~/p3math/`.

```bash
cd ~/p3math/M7_v21
set -euo pipefail
python3.14 -m venv .venv
.venv/bin/python3 -m pip install -r requirements.txt
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
.venv/bin/python3 -B -m pytest -q -p no:cacheprovider screen/test_screen.py

seeds=6
out="screen/production_m8/s${seeds}"
mkdir -p "$out/raw" "$out/logs"
run_logs=$(mktemp -d "$PWD/$out/logs/run.XXXXXX")
.venv/bin/python3 -B screen/screen.py manifest --seeds "$seeds" > "$out/manifest.jsonl"
seq 0 7 | xargs -n 1 -P 8 bash -c '
  set -euo pipefail
  /usr/bin/time -v .venv/bin/python3 -B screen/screen.py run --seeds "$1" \
    --shards 8 --shard "$4" --workers 4 --out "$2/raw/shard-$4" > "$3/shard-$4.log" 2>&1
' _ "$seeds" "$out" "$run_logs"
/usr/bin/time -v .venv/bin/python3 -B screen/aggregate.py --raw "$out/raw" \
  --manifest "$out/manifest.jsonl" --out "$out" 2>&1 | tee "$run_logs/aggregate.log"
.venv/bin/python3 -B screen/m8_diagnostics.py --raw "$out/raw" \
  --manifest "$out/manifest.jsonl" --out "$out" | tee "$run_logs/g4_oracle.log"
```

Tiến độ ghi theo từng cell và shard. Chạy lại cùng lệnh sẽ kiểm tra và nhận JSON hoàn chỉnh có cùng design và fingerprint môi trường. Mỗi worker đặt HiGHS một luồng. MILP frontier có giới hạn 48 node, 60.000 cạnh và 3 giây wall cho mỗi lần gọi; thời gian ở ngưỡng cap có thể đổi trạng thái MILP/LP trên phần cứng khác. Aggregator đọc lần lượt các file raw và kiểm đủ manifest. Dùng thư mục khác khi đổi code, input hoặc môi trường. [Runner](screen.py#L601) · [Aggregator](aggregate.py#L282)

Full screening và thời gian VM chưa được đo trong M8.
