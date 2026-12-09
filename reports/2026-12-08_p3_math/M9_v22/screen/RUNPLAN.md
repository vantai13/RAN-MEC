**Người thực hiện** Codex (job M9, theo brief do Claude soạn). Tác giả chưa đọc.

# M9 · Screening trên n2-highcpu-32

Giữ đủ 448 cell của M8, HARQ off, W=200 và W=100 ms. Có 296 cell arrival, 152 cell release. Tám shard có 56 cell mỗi shard, trộn các mức tải, radio, số đối thủ và clock. Chọn 6 train seed `18000–18005` và 6 test seed `28000–28005`, giữ tag ở cả hai cửa sổ. [Manifest 6+6](pilot_m9/production_manifest_6.jsonl)

## Dự toán

Pilot 6 cell × (10 train + 10 test) dùng **2.170,45 CPU-s** cộng trên sáu worker và **414,87 s wall**. Cell chậm nhất là G4 tải 1,1 với 4 competitor và release clock, dùng 411,53 CPU-s trên một worker. Dùng ca chậm nhất cho cả lưới để dự toán.

| Cấu hình | CPU-s mô phỏng | Wall mô phỏng | Wall tổng hợp | Wall gồm pytest |
|---|---:|---:|---:|---:|
| 448 cell, 6+6 seed | 110.619,71 | 64,02 phút | 10,63 phút | **75,79 phút** |
| 448 cell, 5+5 seed | 92.183,09 | 53,35 phút | 10,63 phút | 65,12 phút |

Calculation giả định CPU-s tuyến tính theo seed và hiệu suất song song 90% trên 32 vCPU. Dự toán lấy thời gian tổng hợp đo trên 10+10 seed và chiếu tuyến tính theo cell, giữ nguyên tốc độ tổng hợp cho cả hai phương án. Thời gian pytest dựa trên lượt full local. Dự toán cộng đỉnh RSS từng worker là **3,76 GiB** cho 32 worker, trước chi phí OS, tiến trình cha và I/O. Dùng raw pilot lớn nhất cho mọi cell cho ngân sách **3,70 GiB**. Thời gian cài dependencies, hiệu năng CPU và I/O thực tế trên VM chưa được đo. [Số đo và phép chiếu](pilot_m9/projection.json) · [Log pilot](pilot_m9/pilot.log)

## Lệnh trên VM

Chuẩn bị VM `n2-highcpu-32` (32 vCPU, 32 GB), Python 3.14 và thư mục `~/p3math/` chứa `M9_v22/`, `M2_params/params.yaml` và `M4_mech/mech.yaml`. Cần các tệp M3/P1 trong bố cục gốc nếu muốn chạy cả suite simulator. Lệnh dưới đây chạy suite screening khi đã chép đủ hai YAML.

```bash
cd ~/p3math/M9_v22
set -euo pipefail
python3.14 -m venv .venv
.venv/bin/python3 -m pip install -r requirements.txt
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
.venv/bin/python3 -B -m pytest -q -p no:cacheprovider screen

seeds=6
out="screen/production_m9/s${seeds}"
mkdir -p "$out/raw" "$out/logs"
run_logs=$(mktemp -d "$PWD/$out/logs/run.XXXXXX")
.venv/bin/python3 -B screen/screen.py manifest --seeds "$seeds" > "$out/manifest.jsonl"
seq 0 7 | xargs -n 1 -P 8 bash -c '
  set -euo pipefail
  /usr/bin/time -v .venv/bin/python3 -B screen/screen.py run --seeds "$1" \
    --shards 8 --shard "$4" --workers 4 --out "$2/raw/shard-$4" > "$3/shard-$4.log" 2>&1
' _ "$seeds" "$out" "$run_logs"
/usr/bin/time -v .venv/bin/python3 -B screen/own_summary.py --raw "$out/raw" \
  --manifest "$out/manifest.jsonl" --out "$out" 2>&1 | tee "$run_logs/own_aggregate.log"
/usr/bin/time -v .venv/bin/python3 -B screen/aggregate.py --raw "$out/raw" \
  --manifest "$out/manifest.jsonl" --out "$out" 2>&1 | tee "$run_logs/aggregate.log"
/usr/bin/time -v .venv/bin/python3 -B screen/m8_diagnostics.py --raw "$out/raw" \
  --manifest "$out/manifest.jsonl" --out "$out" 2>&1 | tee "$run_logs/g4_oracle.log"
```

Runner checkpoint theo cell. Khi chạy tiếp với cùng code, input và môi trường, runner kiểm schema, manifest và fingerprint trước khi nhận checkpoint. Tổng hợp đọc các shard và kiểm đủ manifest. Mỗi worker và lần gọi HiGHS dùng một luồng. Oracle frontier giới hạn 48 node, 60.000 cạnh và 3 giây wall cho mỗi lần gọi MILP. Trạng thái MILP/LP có thể thay đổi theo phần cứng ở sát ngưỡng thời gian.

Các đầu ra chính là `own_summary.csv`, `own_points.csv`, `own_flags.csv`, `own_g4_tags.csv` và `own_summary.md`. Bảng phụ theo sàn nằm trong `screen_summary.csv`, `screen_summary.md`, `screen_frontier.csv`, `screen_g4_tags.csv` và `screen_g4_oracle_points.csv`. Cờ trong summary yêu cầu ngưỡng 10 pp qua mọi mức, ở cả hai W, với cận dưới RBG dương. Stop rule của PROBLEM_v2 dùng đánh giá toàn lượt ở cùng mức competitor.
