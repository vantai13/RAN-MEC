# E3 · Kế hoạch chạy trên VM

Doan Van Tai · Số đo và tham số E3 nằm trong benchmark.json.

Projection có 5,120 ca, gồm UMi và UMa, G1–G4, 1–4 rival,
tải 0,5–1,2 và 20 seed mỗi ô. Bốn pilot cho point estimate
107,406 CPU-s, khoảng theo min/max 45,031–175,706 CPU-s.
Với 12 worker và hiệu suất song song giả định 0,90, point estimate
165.7 phút. Ước lượng laptop bốn worker
là 497.2 phút. E3 đầy đủ chưa chạy.

Trên VM, đặt M2_params/params.yaml cạnh thư mục M1_model để dùng đúng nguồn.
Trong M1_model, chạy:

~~~bash
python3.14 -m venv .venv
.venv/bin/python3 -m pip install -r requirements.txt
mkdir -p results/cloud
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 .venv/bin/python3 -m runs.experiments E3 --workers 12 --folder results/cloud > results/cloud/E3.log 2>&1
~~~

Runner ghi JSONL sau từng ca. Khi chia lô bằng --shard INDEX --shards N, đặt
--folder riêng cho mỗi shard. E3 chạy sweep thăm dò. Tuning E4 có train/test riêng
cần một lượt xác nhận tiếp theo. Các nhãn assumption của M2 vẫn áp dụng.
