# R1A | Lượt lớn cho Claude trên GCP

Doan Van Tai phụ trách. Codex lập kế hoạch ngày 08/12/2026 theo brief R1A. Các lệnh dưới đây dành cho Claude. Phiên R1A chỉ chạy local trong phạm vi 20 phút mỗi bước.

## Đầu vào

- Sao riêng `R1A_commit/code/` và `R1A_commit/results/slot_core_manifest.csv`. Giữ `M2_params/params.yaml` và `M10_v23/screen/production_manifest_6.jsonl` từ P3-math cạnh code làm read-only. Các unit test R1A cần hai input đó. Bộ regression M10 đầy đủ đọc thêm hồ sơ audit, ns-3 và srsRAN từ các đường dẫn trong `tests/test_v1_tbs.py`, `tests/test_v2_fifo.py` và `tests/test_v5_reproduction.py`.
- `R1A_M10_INPUTS` trỏ thư mục chứa `M2_params/` và `M10_v23/`. `R1A_PYTHON` trỏ venv có `requirements.txt` và `pytest`. Wrapper đặt bytecode off và mỗi thư viện số một thread. Mỗi lúc chạy tối đa ba worker. Tất cả là exploration train 18000–18009, test 28000–28009. Seed 68000–68999 dành cho confirmation sau, không dùng ở đây.

```bash
cd R1A_commit/code
export R1A_M10_INPUTS=/path/to/2026-12-08_p3_math
export R1A_PYTHON=/path/to/venv/bin/python3
./run.sh 180 -m pytest -q -p no:cacheprovider tests/test_r1a.py
./run.sh 300 -m runs.r1a manifest --design full --out ../results/full_manifest.csv
./run.sh 28800 -m runs.r1a upstream --cells ../results/full_manifest.csv --workers 3 --out ../results/upstream_full > ../results/upstream_full.log 2>&1
./run.sh 21600 -m runs.r1a_score ../results/upstream_full ../results/upstream_full_scored --pick-slot 32 > ../results/upstream_full_scored.log 2>&1
./run.sh 28800 -m runs.r1a slot --cells ../results/upstream_full_scored/slot_candidates.csv --workers 3 --out ../results/slot_full > ../results/slot_full.log 2>&1
./run.sh 1000 -m runs.r1a_score ../results/slot_full ../results/slot_full_scored > ../results/slot_full_scored.log 2>&1
./run.sh 180 -m runs.r1a_analysis ../results/slot_full_scored ../results/slot_full_scored
```

`full_manifest.csv` có 139.968 tổ hợp, chưa cộng 539 ca thí nghiệm cơ chế thiết kế riêng. Hai lượt screen đủ 1.080 cell đo 408,54 và 481,10 CPU-s. Nội suy cho grid đầy đủ khoảng 53.000–62.400 CPU-s, tương đương 4,9–5,8 giờ ở ba worker nếu giữ tốc độ laptop. Thời gian GCP thực cần đo pilot lại. Raw screen cũ dùng khoảng 275 MiB cho 1.080 cell, nên dự trù khoảng 36 GiB raw và dung lượng cho phân tích. Scorer ghi kết quả từng cell và giữ một điểm xếp hạng trên mỗi cell khi chọn ca slot.

Pilot slot mới dùng 1 train và 1 test seed. Trên 10 cấu hình core, tổng 220,13 CPU-s, nặng nhất 92,40 CPU-s/cell. Nhân theo 10 seed/nhánh cho khoảng 2.201 CPU-s ở đúng 10 cell đó. Với 32 cấu hình, nội suy trung bình pilot khoảng 7.044 CPU-s, khoảng 39 phút ở ba worker. Ca T=200 ms và 4 rival có thể nặng hơn. Pilot cũ cực đại 142,05 CPU-s/cell cho 1+1 seed, tương đương khoảng 1.421 CPU-s cho ca nặng trước tối ưu. Chọn candidate bằng screen đầy đủ, sau đó pilot các cell nặng nhất và chia manifest nếu cần. Mỗi raw CSV ghi một cell và hỗ trợ tiếp tục theo cell. Giữ lại manifest và log theo mỗi lượt.

Local giữ screen phân đoạn 1.080/139.968 cùng panel slot rút gọn, các độ rộng burst và cadence thay đổi. Tệp CSV release là kết quả chính. Có thể chạy `slot --clock arrival` trên cùng manifest riêng để đối chiếu cách đặt clock, với output và log riêng. Nếu chưa chạy GCP thì mẫu số của báo cáo lấy từ tập local hoàn tất.

Đối với slot core có state 200 MB và BW 25 Gb/s ở hàng 10, có thể tái lập riêng bằng lệnh sau nếu các biến môi trường đã đặt như trên.

```bash
./run.sh 2400 -m runs.r1a slot --cells ../results/slot_core_manifest.csv --offset 9 --take 1 --workers 1 --out ../results/slot_core_heavy > ../results/slot_core_heavy.log 2>&1
./run.sh 180 -m runs.r1a_score ../results/slot_core_heavy ../results/slot_core_heavy_scored
```
