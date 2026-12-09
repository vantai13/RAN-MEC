# Kế hoạch decision run L_FIX trên GCP

Codex, 09/12/2026, theo brief L_FIX. Tác giả phụ trách Doan Van Tai. Claude phụ trách mở decision run và điều khiển VM.

## Cấu hình và seed

Panel quyết định có 785 cell. Mỗi cell dùng 10 seed train 18000–18009 và 20 seed test 88000–88019. Tổng 7.850 train và 15.700 test episode. Pilot L_FIX đã giữ 7 cell v1 gồm cell radio stress. Pilot dùng 70 episode train và 14 episode chấm, với seed chấm 88100–88101. Kết quả pilot mang tính mô tả. [Lưới và lý do cắt 6 cell](GRID.md) · [Manifest pilot](pilot_v2/replay/grid.csv).

## Chi phí đo và dự phóng

| Nhóm | Cell | CPU-s/train episode | CPU-s/pilot episode | CPU-s cho train + test | Giờ trên 12 vCPU | Giờ trên 32 vCPU |
|---|---:|---:|---:|---:|---:|---:|
| CarMap miền chính | 324 | 7,12 trên 30 | 8,71 trên 6 | 79.539 | 2,05 | 0,77 |
| CarMap sensitivity | 21 | 10,45 trên 20 | 16,53 trên 4 | 9.138 | 0,24 | 0,09 |
| EMP sensitivity | 110 | 6,15 trên 10 | 4,55 trên 2 | 16.767 | 0,43 | 0,16 |
| SimApp sensitivity | 330 | 6,12 trên 10 | 7,62 trên 2 | 70.481 | 1,81 | 0,68 |
| Tổng | 785 | 7,79 trên 70 | 10,20 trên 14 | 175.924 | 4,52 | 1,70 |

Thời gian CPU mỗi episode lấy trong process worker. Radio stress cần 169,80 CPU-s cho 12 episode, gồm trung bình 12,50 CPU-s trên 10 train và 22,40 CPU-s trên 2 pilot. Hai seed pilot của stress lần lượt mất 14,57 và 30,23 CPU-s. Runner chạy 7 cell với 7 worker trên VM n2-highcpu-32, hoàn tất sau 170,55 giây wall trong runner. [Log run](pilot_v2/pipeline.log).

Dự phóng theo từng nhóm bằng số cell nhân với tổng 10 × CPU-s train trung bình và 20 × CPU-s pilot trung bình. Wall time dự phóng bằng CPU-s chia vCPU × 0,9. Giả định tốc độ mỗi vCPU ở hai cấu hình bằng nhau. Số liệu trên 7 cell và 2 seed chấm là ước lượng điểm. EMP dựa vào 1 cell, SimApp chỉ đo profile 100% và CarMap sensitivity dùng cặp link 10 Gb/s cùng radio stress. Việc tỉa plan phụ thuộc tải, radio, progress và seed nên thời gian decision có thể lệch. [Timing từng episode](pilot_v2/episodes_timing.csv) · [Timing từng cell](pilot_v2/replay/timing.csv) · [CSV dự phóng](pilot_v2/decision_projection.csv).

## Đồng bộ và chạy

Run sử dụng `~/p3restart/ladder` và mặc định lấy Python ở `~/p3math/M10_v23/.venv/bin/python3`. Interpreter VM tại đường dẫn này chạy 3.14.5, NumPy 2.5.3 và SciPy 1.18.1. Kiểm cú pháp toàn bộ 63 file bằng Python hệ thống 3.10. Bộ pytest đầy đủ lấy fixture cũ từ `~/p3restart/ladder/pytest_inputs/p3math`, với các liên kết M2, M4, M9 và M10 tới `~/p3math`, cùng tham chiếu M3, trace P1 và bảng TBS srsRAN đã có trên VM. Có thể đặt `LADDER_PYTEST_INPUTS` tới cây fixture tương đương. Runner luôn dùng `R1A_M10_INPUTS` thay vì cây fixture pytest. [Pipeline](gcp/pipeline_ladder.sh) · [Checksum mã và test](gcp/code.sha256) · [Checksum tham số M10](gcp/m10_params.sha256).

```bash
ssh dt4n-gcp 'mkdir -p ~/p3restart/ladder/gcp'
rsync -a --delete --exclude=__pycache__ code/ dt4n-gcp:p3restart/ladder/code/
rsync -a --delete --exclude=__pycache__ tests/ dt4n-gcp:p3restart/ladder/tests/
rsync -a gcp/code.sha256 gcp/m10_params.sha256 gcp/pipeline_ladder.sh dt4n-gcp:p3restart/ladder/gcp/
ssh dt4n-gcp 'ps -u ubuntu -o pid,comm,args'
ssh dt4n-gcp 'cd ~/p3restart/ladder && LADDER_NO_POWEROFF=1 LADDER_WORKERS=12 LADDER_MODE=full LADDER_RUN_ID=decision_12cpu bash gcp/pipeline_ladder.sh'
```

Lệnh full do Claude chạy. Ước lượng 32 vCPU giả định một lượt được phép dùng 32 worker. Giới hạn của lượt L_FIX là 12 worker và hai lượt pilot đã dùng 7. Khi E_PREMISE còn hoạt động, chạy tối đa 10 worker. Khi cần bốn shard, đặt `LADDER_SHARD_COUNT=4`, `LADDER_SHARD_INDEX` từ 0 đến 3 và `LADDER_RUN_ID` khác nhau. Mỗi cell thuộc một shard theo vị trí modulo, lần lượt 197, 196, 196 và 196 cell. Tính tổng worker của các shard đang chạy đồng thời khi áp dụng giới hạn.

Pipeline ghi `PIPELINE_START` và `PIPELINE_EXIT rc=`, kiểm 66 mục code/test/script và M2_params, xuất calibration CSV cùng ba hàng Fig. 13 vào log, chạy toàn bộ pytest trước replay, rồi hash và kiểm dữ liệu. Dữ liệu thô mỗi cell được ghi gzip và rename khi hoàn tất. Mặc định giữ VM chạy. `LADDER_NO_POWEROFF=1` duy trì mặc định này. Lấy cả thư mục run theo cùng layout và kiểm `results.sha256` tại ladder root. Decision run kết thúc khi đủ 785 cell duy nhất, với 10 train và 20 test episode mỗi cell, hai cửa sổ, dominance của copy-based oracle qua mỗi candidate và mã thoát 0. Test seed 88000–88019 vẫn chưa chạy trong L_FIX.
