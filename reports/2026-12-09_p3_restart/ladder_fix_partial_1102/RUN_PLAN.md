# Kế hoạch decision run L_FIX trên GCP

Codex, 09/12/2026, theo brief L_FIX. Tác giả phụ trách Doan Van Tai. Claude phụ trách mở decision run và điều khiển VM.

## Cấu hình và seed

Panel quyết định có 785 cell. Mỗi cell dùng 10 seed train 18000–18009 và 20 seed test 88000–88019. Tổng 7.850 train và 15.700 test episode. Pilot L_FIX đã giữ 7 cell v1 gồm cell radio stress. Pilot dùng 70 episode train và 14 episode chấm, với seed chấm 88100–88101. Kết quả pilot mang tính mô tả. [Lưới và lý do cắt 6 cell](GRID.md) · [Manifest pilot](pilot_v2/replay/grid.csv).

## Chi phí đo và dự phóng

<!-- timing -->

Dự phóng theo từng nhóm bằng số cell nhân với tổng 10 × CPU-s train trung bình và 20 × CPU-s pilot trung bình. Wall time dự phóng bằng CPU-s chia vCPU × 0,9. Giả định tốc độ mỗi vCPU ở hai cấu hình bằng nhau. Số liệu trên 7 cell và 2 seed chấm là ước lượng điểm. EMP dựa vào 1 cell, SimApp chỉ đo profile 100% và CarMap sensitivity dùng cặp link 10 Gb/s cùng radio stress. Việc tỉa plan phụ thuộc tải, radio, progress và seed nên thời gian decision có thể lệch. [Timing từng episode](pilot_v2/episodes_timing.csv) · [Timing từng cell](pilot_v2/replay/timing.csv) · [CSV dự phóng](pilot_v2/decision_projection.csv).

## Đồng bộ và chạy

Run sử dụng `~/p3restart/ladder` và mặc định lấy Python ở `~/p3math/M10_v23/.venv/bin/python3`. Interpreter VM tại đường dẫn này trả 3.14.5, NumPy 2.5.3 và SciPy 1.18.1. Cú pháp của toàn bộ 63 file Python đã được phân tích bằng grammar 3.10. Pha runner dùng các API có từ 3.10. [Pipeline](gcp/pipeline_ladder.sh) · [Checksum mã và test](gcp/code.sha256) · [Checksum tham số M10](gcp/m10_params.sha256).

```bash
ssh dt4n-gcp 'mkdir -p ~/p3restart/ladder/gcp'
rsync -a --delete --exclude=__pycache__ code/ dt4n-gcp:p3restart/ladder/code/
rsync -a --delete --exclude=__pycache__ tests/ dt4n-gcp:p3restart/ladder/tests/
rsync -a gcp/code.sha256 gcp/m10_params.sha256 gcp/pipeline_ladder.sh dt4n-gcp:p3restart/ladder/gcp/
ssh dt4n-gcp 'ps -u ubuntu -o pid,comm,args'
ssh dt4n-gcp 'cd ~/p3restart/ladder && LADDER_NO_POWEROFF=1 LADDER_WORKERS=12 LADDER_MODE=full LADDER_RUN_ID=decision_12cpu bash gcp/pipeline_ladder.sh'
```

Lệnh full do Claude chạy. Dùng 32 cho `LADDER_WORKERS` nếu Claude triển khai VM 32 vCPU. Khi job dùng chung còn hoạt động, giới hạn 10 worker và giữ `LADDER_NO_POWEROFF=1`. Khi cần bốn shard, đặt `LADDER_SHARD_COUNT=4`, `LADDER_SHARD_INDEX` từ 0 đến 3, và `LADDER_RUN_ID` khác nhau. Mỗi cell thuộc một shard theo vị trí modulo, lần lượt 197, 196, 196 và 196 cell.

Pipeline ghi `PIPELINE_START` và `PIPELINE_EXIT rc=`, kiểm 66 mục code/test/script và M2_params, xuất calibration CSV, chạy pytest ladder trước replay, rồi hash và kiểm output. Dữ liệu thô mỗi cell được ghi gzip và rename khi hoàn tất. `LADDER_NO_POWEROFF=1` tắt bước poweroff. Lấy cả thư mục run và kiểm `results.sha256` tại ladder root. Decision run kết thúc khi đủ 785 cell duy nhất, với 10 train và 20 test episode mỗi cell, hai cửa sổ, dominance của copy-based oracle qua mỗi candidate và mã thoát 0. Test seed 88000–88019 vẫn chưa chạy trong L_FIX.
