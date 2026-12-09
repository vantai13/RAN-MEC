**Người thực hiện** Codex (job M10, theo brief do Claude soạn). Tác giả chưa đọc.

# M10 · Screening trên n2-highcpu-32

Lưới có 592 cell, mỗi clock 296 cell. So với M9 production, giữ đủ 448 cell và thêm 144 cell release cho G1, G2 và G5. HARQ off, với W=200 và W=100 ms. Mỗi cell có 6 train seed `18000–18005` và 6 test seed `28000–28005`. Tám shard có 74 cell/shard, mỗi shard dùng 4 worker. [Manifest 6+6](production_manifest_6.jsonl)

## Dự toán

Pilot M10 chạy bốn cell arrival, mỗi cell 10+10 seed. Tổng thời gian là **336,76 s wall** và **957,73 CPU-s**. Cell chậm nhất của M10 pilot là G6 hold 5 ms, dùng **334,14 CPU-s**. Vì pilot M10 chỉ chạy arrival, dự toán dùng ca G4 release stress M9 làm mốc chậm hơn **411,53 CPU-s/cell**. Calculation cho 592 cell × 6/10 là **146.176 CPU-s**, tương đương **84,59 phút wall** với 32 vCPU và hiệu suất song song 90% (assumption). Tổng hợp chiếu từ pilot là **13,96 phút**. Cộng 59,63 s wall của full pytest local cho ngân sách **99,55 phút**. [Dự toán JSON](pilot_m10/projection.json) · [Log pilot](pilot_m10/pilot.log) · [Dự toán M9](../../M9_v22/screen/pilot_m9/projection.json)

Dự toán dùng đỉnh bộ nhớ worker lớn hơn trong hai pilot, tương ứng **3,76 GiB** cộng trên 32 worker, và **4,38 GiB** raw JSON nếu mọi cell có kích thước bằng raw pilot lớn nhất được dùng để chiếu. Thời gian cài dependency và hiệu năng CPU/I/O thực tế của M10 trên VM chưa được đo.

## Lệnh trên VM

Chuẩn bị `n2-highcpu-32` (32 vCPU và 32 GB RAM) với Python 3.14. Bố cục `~/p3math/` gồm `M10_v23/`, `M2_params/params.yaml` và `M4_mech/mech.yaml`. Lệnh chạy suite screening trên VM với hai tệp YAML. Full pytest đã được bố trí chạy trong workspace có thêm tệp tham chiếu P1 và M3.

```bash
cd ~/p3math/M10_v23
set -euo pipefail
python3.14 -m venv .venv
.venv/bin/python3 -m pip install -r requirements.txt
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1

seeds=6
out="screen/production_m10/s${seeds}"
mkdir -p "$out/raw" "$out/logs"
run_logs=$(mktemp -d "$PWD/$out/logs/run.XXXXXX")
.venv/bin/python3 -B -m pytest -q -p no:cacheprovider screen 2>&1 | tee "$run_logs/pytest.log"
.venv/bin/python3 -B screen/screen.py manifest --seeds "$seeds" > "$run_logs/manifest.jsonl"
cmp screen/production_manifest_6.jsonl "$run_logs/manifest.jsonl"
cp "$run_logs/manifest.jsonl" "$out/manifest.jsonl"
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

Checkpoint theo cell dùng schema 4. Khi chạy tiếp, runner kiểm design, fingerprint và môi trường. Mỗi worker và HiGHS dùng một luồng. Oracle frontier dùng `time_limit=None`, giới hạn 48 node và 60.000 cạnh theo M9 production. Các bảng đầu ra chính gồm `own_summary.csv`, `own_points.csv`, `own_flags.csv`, `own_g4_tags.csv`, `deadline_sanity.csv` và `own_summary.md`. `own_summary.md` ghi số cell cutover met cao hơn control theo generator, clock và cửa sổ cùng danh sách cell cần Claude rà soát. Bảng phụ theo sàn và tag oracle tiếp tục được xuất.
