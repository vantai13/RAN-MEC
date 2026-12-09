# Kế hoạch chạy toàn lưới trên GCP

Ngày 09/12/2026. Doan Van Tai phụ trách nghiên cứu. Codex chuẩn bị theo brief L_LADDER. Claude phụ trách chạy GCP.

## Đo tại máy local

Pilot dùng 7 worker, 7 cell, 10 seed train và 2 seed pilot trên mỗi cell. Tổng 84 episode. Runner đo 362,856 giây wall time, đồng hồ ngoài tiến trình đo 383,43 giây. Tổng process CPU của worker là 1.614,07 giây. Cell radio stress mất 340,98 CPU-s và 350,66 giây wall time. [Timing từng cell](pilot/replay/timing.csv) · [Log](pilot/replay.log) · [Ledger](pilot/aggregate.json)

| Miền | Số cell toàn lưới | Train CPU-s mỗi episode | Held-out CPU-s mỗi episode | CPU-s dự phóng |
|---|---:|---:|---:|---:|
| Profile có neo nguồn | 756 | 17,348 từ 50 episode | 16,736 từ 10 episode | 384.205 |
| Sensitivity | 35 | 23,461 từ 20 episode | 27,346 từ 4 episode | 27.354 |
| Tổng | 791 | 7.910 train episode | 15.820 test episode | 411.559 |

Dùng công thức số cell nhân với tổng 10 × thời gian train và 20 × thời gian held-out, theo hai miền. Dự phóng 114,3 giờ CPU cho 23.730 episode. Ở hiệu suất song song giả định 90%, khoảng 10,6 giờ wall trên 12 vCPU hoặc 4,0 giờ trên 32 vCPU nếu tốc độ mỗi vCPU tương đương máy pilot. Đây là ước lượng từ hai seed chấm và 7/791 cell. Chênh lệch phiên bản CPU, contention, cache và số ứng viên vượt cận solo có thể đổi wall time. Trần local là 20 phút. Full run chờ GCP.

## Đầu vào và lệnh

Môi trường dùng Python 3.14, NumPy và SciPy theo code/requirements.txt. Truyền thư mục ladder, file M2_params/params.yaml đúng checksum và venv Python theo mặc định hoặc LADDER_PYTHON. Pipeline lấy R1A_M10_INPUTS từ biến môi trường hoặc thư mục math cùng cấp với restart. Checksum được lưu riêng cho code và tham số M10.

```bash
export R1A_M10_INPUTS=/path/to/2026-12-08_p3_math
LADDER_WORKERS=12 LADDER_SHARD_COUNT=4 LADDER_SHARD_INDEX=0 bash gcp/pipeline_ladder.sh
```

Chạy index 0, 1, 2 và 3 để bao phủ đủ 791 cell. Kiểm manifest khô cho 198/198/198/197 cell, mỗi cell thuộc đúng một shard. Dùng các shard độc lập trên cùng cấu hình 12 vCPU nếu muốn giới hạn mỗi lượt khoảng 2,6 giờ theo ước lượng. Pipeline cũng nhận LADDER_SHARD_COUNT=1 và LADDER_SHARD_INDEX=0 nếu chạy nguyên lưới trong một lượt. Mỗi invocation chọn cell theo vị trí modulo shard count, log một thư mục riêng và gọi poweroff khi thoát. Khởi động VM lại giữa các shard nếu dùng cùng VM. [Script GCP](gcp/pipeline_ladder.sh) · [Checksum code](gcp/code.sha256) · [Checksum M10](gcp/m10_params.sha256)

Từng invocation ghi PIPELINE_START và PIPELINE_EXIT rc, kiểm hash, chạy lại calibration và pytest rồi mới replay. Mỗi cell hoàn tất có raw gzip riêng. Các CSV summary, headroom và timing được ghi tăng dần. Giữ log, manifest, raw gzip và results.sha256 của cả bốn shard khi lấy kết quả. Kiểm đủ 791 cell duy nhất, 10 train và 20 test episode mỗi cell, trạng thái L5 và hai cửa sổ. Seed test theo brief là 88000–88019. Kế hoạch cũ từng dành 88000–88009, nên trước khi gọi đây là held-out mới cần đối chiếu các lần chạy ngoài phạm vi audit đã ghi. [Kiểm seed](SEARCH_LOG.md)
