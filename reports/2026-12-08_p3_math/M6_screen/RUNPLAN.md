**Người thực hiện** Codex (job M6, theo brief do Claude soạn). Tác giả chưa đọc.

# M6 · Kế hoạch E3 screening trên 32 vCPU

## Manifest và ngân sách

[manifest.jsonl](manifest.jsonl) có **264 cell** (calculation: 3 cấu hình × 11 biến thể generator × 4 tải × 2 số competitor). Có 88 cell mỗi cấu hình. Production dùng **10 test seed/cell**, 28000–28009 từ `M5_v2/runs/e3_config.py`. Mỗi seed chạy cả control và cutover. Hai cửa sổ đọc cùng kết quả mô phỏng. Pilot dùng 49000–49009, tách khỏi E2 train, E3 train và E3 test. Lưới và knob nằm trong [REPORT.md](REPORT.md).

| Pilot, 10 seed/cell | Tải / competitor | CPU-s của worker | Wall-s của cell |
|---|---:|---:|---:|
| UMi CG 40 MHz, G1 6/3 ms | 0,7 / 1 | 11,35 | 10,06 |
| n78 SMEC 80 MHz, G2 overlap 20 ms | 1,1 / 4 | 35,99 | 26,38 |
| UMa VR 100 MHz, G3 nghỉ 159 ms | 1,1 / 4 | 30,82 | 26,13 |
| UMa VR 100 MHz, G5 I/P 3 | 1,1 / 4 | 32,93 | 27,31 |

Tổng pilot là 111,09 CPU-s theo `process_time` trong worker. G5 thử cell tải cao với frame VR lớn nhất trong lưới, còn G2 là cell chậm nhất đo được, có tải cao, bốn đối thủ XR và bản sao packet. Cell tính cả sinh trace, các policy, oracle và chấm hai cửa sổ. [Raw pilot](pilot/) · [projection.json](projection.json)

- **Calculation theo cấu hình.** Nhân 88 với CPU-s lớn nhất quan sát ở từng cấu hình rồi cộng, được **7.063,85 CPU-s**.
- **Calculation dùng cell nặng nhất.** Nhân 264 với 35,9853 CPU-s, được **9.500,12 CPU-s**.
- **Assumption về máy.** CPU-s trên VM tương đương pilot và hiệu suất đồng thời 90%. Chia cho `32 × 0,90` cho **4,09–5,50 phút** wall theo hai cách ngoại suy. Các con số tính từ bốn cell, chưa đo tốc độ trên VM. Giữ 10 seed vì cả hai dự toán dưới 2 giờ. Mỗi lời gọi MILP frontier dùng giới hạn 48 node, 60.000 cạnh, 3 giây wall trước khi có thể chuyển sang LP theo solver M5. Giới hạn này áp dụng riêng cho MILP frontier.

## Lệnh trên VM

Đặt `M6_screen/`, `M5_v2/`, `M2_params/params.yaml` và `M4_mech/mech.yaml` cùng thư mục cha `~/p3math`. Giữ [raw pilot](pilot/) trong bản chuyển để chạy kiểm tra tổng hợp. Dùng Python 3.14 và dependency đã khóa của M5. Tạo venv và dữ liệu production trong M6. Chạy 8 shard đan xen, 33 cell/shard và 4 worker/shard.

```bash
cd ~/p3math/M6_screen
set -euo pipefail
python3.14 -m venv .venv
.venv/bin/python3 -m pip install -r ../M5_v2/requirements.txt
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
.venv/bin/python3 -B -m pytest -q -p no:cacheprovider test_screen.py
mkdir -p production/raw production/logs
.venv/bin/python3 -B screen.py manifest --seeds 10 > production/manifest.jsonl
run_logs=$(mktemp -d "$PWD/production/logs/run.XXXXXX")
seq 0 7 | xargs -n 1 -P 8 bash -c '
  set -euo pipefail
  .venv/bin/python3 -B screen.py run --seeds 10 --shards 8 --shard "$2" --workers 4 \
    --out "production/raw/shard-$2" > "$1/shard-$2.log" 2>&1
' _ "$run_logs"
.venv/bin/python3 -B aggregate.py --raw production/raw --manifest production/manifest.jsonl \
  --out production | tee "$run_logs/aggregate.log"
```

Có thể chạy lại cùng lệnh sau gián đoạn. Runner đối chiếu cell, seed và fingerprint của M6, M5 và phiên bản Python, NumPy, SciPy trước khi nhận checkpoint. Mỗi JSON xuất hiện sau khi ghi xong, file tạm không được đọc. Aggregator kiểm đủ 264 cell đúng manifest và từ chối thiếu, trùng hoặc trộn fingerprint. Mỗi shard có một cặp tải/số competitor do thứ tự manifest. Thời gian hoàn tất từng shard có thể khác nhau. Kết quả production sẽ nằm trong `production/`. Lệnh production chưa được thực thi trong M6.
