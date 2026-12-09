# Kế hoạch GCP · lưới factorial đầy đủ R2C

Doan Van Tai phụ trách. Codex lập theo quy tắc 20 phút của R2_COMMON. Đây là kế hoạch bàn giao cho Claude. Máy này chỉ chạy lưới thu gọn; mọi CSV `*_v2` và `*_local` tương ứng cần đọc cùng thiết kế đã ghi trong REPORT.

## Đầu vào

Dùng nguyên thư mục `R2C_codec/` chứa `code/`, `M2_params/params.yaml` và `M4_mech/mech.yaml`. `inputs.sha256` khoá code, cấu hình và hai brief được sử dụng. Khi staging, giữ `briefs/` ở thư mục cha của `R2C_codec/` theo đúng layout trong manifest. Input mô phỏng gồm tham số và seed trong code, không cần dữ liệu M10 screen. Python và các package nằm trong `code/requirements.txt`. Kiểm phiên bản Python theo môi trường M10 (3.14) và bố trí đường dẫn interpreter M10 hoặc một venv staging cùng phiên bản ở GCP.

Lưới đầy đủ có 972 physical cell và 1.944 window cell. Mỗi physical cell dùng 10 seed train và 10 seed test riêng, W 100/200 ms được đo từ cùng episode. Tuning radio chỉ cần 36 RF cell ở codec nominal. Không dùng confirmation seeds.

## Lệnh từ R2C_codec/code

Biến `R2C_PYTHON` là đường dẫn Python tương thích ở máy đích. Nếu biến không có, dùng interpreter M10 trong layout hiện hành. Mọi run vẫn giới hạn tối đa 3 worker. Tạo thư mục riêng `results/gcp_full` để không chồng lên output máy này.

```bash
set -euo pipefail
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
P=${R2C_PYTHON:-/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_math/M10_v23/.venv/bin/python3}
timeout 60 sha256sum -c ../inputs.sha256
mkdir -p ../results/gcp_full
O=../results/gcp_full
timeout 180 "$P" -m pytest -q -p no:cacheprovider tests/test_r2c.py > "$O/tests.log" 2>&1
timeout 900 "$P" -m runs.r2c weight --design full --workers 3 --out "$O/weights.csv" > "$O/weights.log" 2>&1
timeout 12600 "$P" -m runs.r2c premise-train --design full --workers 3 --weight-file "$O/weights.csv" --out "$O/premise_train.csv" > "$O/premise_train.log" 2>&1
timeout 10800 "$P" -m runs.r2c premise-test --design full --workers 3 --weight-file "$O/weights.csv" --premise-train "$O/premise_train.csv" --out "$O/premise_test.csv" > "$O/premise_test.log" 2>&1
timeout 1800 "$P" -m runs.r2c_score --train "$O/premise_train.csv" --premise "$O/premise_test.csv" --prefix "$O/premise" > "$O/premise_score.log" 2>&1
timeout 600 "$P" -m runs.r2c_verify "$O/premise_test.csv" "$O/premise_cells.csv" > "$O/premise_verify.json"
```

Nếu premise không kích hoạt KILL trên toàn lưới, các lệnh sau chạy thiết kế M1 mean cùng hai reform p25/granted, M2 cùng hai rule PSI và baseline có đúng những rule đó. Tính lại dự toán theo timing từ máy GCP trước khi khởi động bước method. Ngân sách khoảng bốn giờ của brief có thể chỉ đủ cho tiền đề toàn lưới. Giữ subset method cục bộ như bằng chứng giới hạn nếu chưa được cấp ngân sách chạy toàn lưới method.

```bash
timeout 68400 "$P" -m runs.r2c method-train --design full --workers 3 --weight-file "$O/weights.csv" --out "$O/method_train.csv" > "$O/method_train.log" 2>&1
timeout 21600 "$P" -m runs.r2c method-test --design full --workers 3 --weight-file "$O/weights.csv" --premise-train "$O/premise_train.csv" --premise-test "$O/premise_test.csv" --method-train "$O/method_train.csv" --out "$O/method_test.csv" > "$O/method_test.log" 2>&1
timeout 1800 "$P" -m runs.r2c_score --train "$O/premise_train.csv" --premise "$O/premise_test.csv" --method-train "$O/method_train.csv" --methods "$O/method_test.csv" --prefix "$O/final" > "$O/final_score.log" 2>&1
timeout 600 "$P" -m runs.r2c_verify "$O/premise_test.csv" "$O/final_cells.csv" --methods "$O/method_test.csv" > "$O/final_verify.json"
```

## Chi phí dự kiến và cách chấm

| Bước | Episodes tối đa | Dự toán CPU-s, ở 0,20 s/episode |
|---|---:|---:|
| Weight | 1.800 | 360 |
| Premise train | 136.080 | 27.216 |
| Premise test | 106.920 | 21.384 |
| Method train | 797.040 | 159.408 |
| Method test | 252.720 | 50.544 |

Dự toán cần cập nhật theo `*.timing.csv`. Ở pilot v2 gồm 200 episode, trung bình đo 0,292 CPU-s/episode, cell UMa nặng và cell n78. Trung bình dự báo cả lưới lấy gần 0,20 CPU-s dựa trên lưới RF cân bằng, không coi thời gian pilot hai cell nặng đại diện cả lưới. Với 3 worker, bước premise train trên 2 giờ ở 0,20 s/episode. Method train vượt 14 giờ nếu giữ 3 worker. Dùng phép đo ở đích để đặt lịch, giữ trị timeout đủ dài cho bước đã được duyệt.

Giữ raw CSV, log, timing CSV và SHA-256 sau khi kéo kết quả về. `premise_regions.csv` ghi số window cell thực tế, loss cell, ΔL dưới ngưỡng và khoảng cách tới witness và cận ngoài. Tính KILL premise theo ngưỡng nghiêm hơn 2/3, ghi rõ mẫu số. Dùng gap tới cận ngoài để xác nhận baseline đã thực sự áp sát oracle. `final_comparisons.csv` ghi gain, median và CI bootstrap 2.000 cấp seed, cạnh tranh và chi phí. `final_frontier.csv` chứa frontier của cấu hình đã chọn trong menu. `final_mechanism_regions.csv` tách prediction theo variance và tải; M2 được ghép M1 có cùng estimator và cùng triplet.
