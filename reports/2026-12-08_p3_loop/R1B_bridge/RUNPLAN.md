# R1B · Kế hoạch xác minh lưới đầy đủ trên GCP

Doan Van Tai phụ trách nghiên cứu. Codex soạn lệnh theo R1B. Claude phụ trách chạy GCP theo brief.

## Phạm vi và chi phí

Premise đã hoàn thành local trên 100 design tải 0,9 và 1,1. Từ manifest 592 dòng, ghép hai clock thành 296 design. Lọc ba mức tải trong brief còn 222 design, tương ứng 1.776 cell cấu hình với 4 mức CN và 2 cửa sổ. Lượt GCP đánh giá toàn bộ G1–G6, hai số lượng đối thủ và 10 seed explore.

Pilot theo 6 design UMi tải 1,1, 4 rival ghi 35,885 CPU-s cho fit, 395,944 CPU-s cho tune, 72,405 CPU-s cho explore và 68,047 CPU-s cho mẫu oracle. Đây là hệ số chiếu từ local. Fit 60 cặp anchor và train seed thực tế mất 213 CPU-s. Tune cùng 60 cặp và quét toàn bộ ngưỡng ở mỗi CN chiếu khoảng 3.959 CPU-s. Explore 2.220 cặp design và seed chiếu khoảng 26.790 CPU-s từ pilot nặng, tương đương 2 giờ 29 phút với 3 worker nếu không có tranh chấp CPU. Chiếu từ 240 cặp compact đã chạy thực tế cho khoảng 18.248 CPU-s. Mẫu oracle 12 cặp thực tế mất 43 CPU-s. Lượt tune đầy đủ và lượt explore đầy đủ vượt 20 phút theo pilot. Lượt explore local dùng phạm vi compact, 24 design × 10 seed, cùng bốn mức CN và hai cửa sổ. Tune local giữ 4/7 ứng viên cấu trúc trên từng CN, xoay vòng để mọi giá trị cấu trúc xuất hiện trong sweep.

## Đầu vào

- Stage thư mục `R1B_bridge/code/` đã chạy kiểm thử vào thư mục job GCP. Đặt biến `P3M_WORKSPACE` thành đường dẫn tuyệt đối tới bản read-only của workspace P3-math trên GCP.
- Cần `M2_params/params.yaml`, `M4_mech/mech.yaml` và `M10_v23/screen/production_manifest_6.jsonl` theo cấu trúc nguồn. Nếu chạy test tái lập M10, giữ workspace nguồn và các dữ liệu bài trước theo các đường dẫn tương đối mà bộ test M10 khai báo.
- Đặt `R1B_PYTHON` thành đường dẫn tuyệt đối của Python đã cài các dependency trong `code/requirements.txt`. File `code/run_r1b.sh` thiết lập toàn bộ giới hạn thread. Dùng cùng một job, tối đa 3 worker và không chạy bước đồng thời.

Chạy từ trong thư mục `R1B_bridge` đã stage, với hai biến trên đã được export.

```bash
set -euo pipefail
: "${P3M_WORKSPACE:?absolute read-only P3-math workspace}"
: "${R1B_PYTHON:?absolute Python executable}"
mkdir -p results/gcp
cd code
bash run_r1b.sh 300 -m pytest -q tests screen/test_screen.py screen/test_ownpoint.py screen/test_bridge_results.py > ../results/gcp/tests.log 2>&1
bash run_r1b.sh 900 screen/bridge_eval.py fit --scope local --workers 3 --output ../results/gcp/fit.csv > ../results/gcp/fit.log 2>&1
bash run_r1b.sh 3000 screen/bridge_eval.py tune --scope local --workers 3 --fit ../results/gcp/fit.csv --output ../results/gcp/tune.csv > ../results/gcp/tune.log 2>&1
bash run_r1b.sh 11000 screen/bridge_eval.py test --scope full --workers 3 --fit ../results/gcp/fit.csv --tuning ../results/gcp/tune.csv --output ../results/gcp/test.csv > ../results/gcp/test.log 2>&1
bash run_r1b.sh 900 screen/bridge_eval.py oracle --scope local --workers 3 --fit ../results/gcp/fit.csv --tuning ../results/gcp/tune.csv --output ../results/gcp/oracle.csv > ../results/gcp/oracle.log 2>&1
bash run_r1b.sh 600 screen/bridge_results.py ../results/gcp/test.csv ../results/gcp/score > ../results/gcp/summary.log 2>&1
sha256sum ../results/gcp/*.csv ../results/gcp/*.log > ../results/gcp/checksums.sha256
```

`score_cells.csv` giữ CI, loss và gain cho từng arm, điểm frontier, cell. `score_regions.csv` tổng hợp theo vùng. `score_verdict.csv` giữ mẫu số loss cell và số vượt ngưỡng. Khoảng thời gian, competitor offered và seed còn nguyên trong `test.csv`. Oracle dùng 6 design cố định tại UMi, tải 1,1, 4 rival, 2 seed explore, chấm cả control và cutover. Tập train dùng 18000–18009. Tập explore dùng 28000–28009. Seed xác nhận dành riêng được giữ nguyên.
