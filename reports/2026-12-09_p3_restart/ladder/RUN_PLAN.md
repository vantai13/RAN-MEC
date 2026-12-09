# Kế hoạch decision run sau L_FIX4B

Doan Van Tai phụ trách nghiên cứu. Codex chạy pilot và đo runtime theo brief L_FIX4B ngày 09/12/2026. Decision run thuộc lượt riêng.

## Hai panel theo thứ tự chạy

| Thứ tự | Panel | Phạm vi | Cell | Train episode | Test episode |
|---:|---|---|---:|---:|---:|
| 1 | `main_carmap` | 3 CarMap × 2 môi trường × 3 tốc độ × 2 fps × 3 budget × 3 old-path penalty | 324 | 3.240 | 6.480 |
| 2 | `sensitivity` | 110 EMP, 330 SimApp, 21 CarMap sensitivity | 461 | 4.610 | 9.220 |
| | Tổng | Hợp hai panel | 785 | 7.850 | 15.700 |

Mỗi cell dùng 10 seed train 18000 đến 18009. Decision dùng 20 seed 88000 đến 88019. Pilot v5b và batch đo thời gian chỉ dùng hai seed đánh giá 88100 và 88101. Chọn cấu hình và danh tính baseline chính từ điểm W200 train, với trọng số Fig. 9. W100, W200, nhánh đúng, nhánh sai và kết quả kỳ vọng trên tập đánh giá dùng cùng lựa chọn ấy. Báo các dòng lựa chọn trên tập đánh giá với tiền tố `hindsight_`. Mỗi nhánh có 168 plan copy và thêm 24 L5 chính trong miền xếp hạng. Có thêm 24 L5-coord, 24 L5-deepface-phase và hai probe input. [Lưới](GRID.md) · [Luật chọn](code/runs/ladder.py#L353) · [Hai oracle](code/p3m/ladder_oracle.py#L86)

## Đồng bộ và chạy

VM dùng `n2-highcpu-32`, Python từ `~/p3math/M10_v23/.venv`, tham số chính trong `~/p3math` và fixture pytest trong `pytest_inputs/p3math`. Pipeline kiểm SHA-256 của mã và tham số trước pytest, ghi log và SHA-256 kết quả theo từng run ID. Mỗi run ID yêu cầu thư mục mới.

```bash
rsync -az --relative --exclude=__pycache__ code tests gcp/code.sha256 gcp/m10_params.sha256 gcp/pipeline_ladder.sh dt4n-gcp:p3restart/ladder/
ssh dt4n-gcp 'cd ~/p3restart/ladder && LADDER_MODE=pilot LADDER_WORKERS=30 LADDER_TIMING_30=1 LADDER_RUN_ID=pilot_v5b_fix4b_measured bash gcp/pipeline_ladder.sh'
```

Khi chạy decision, dùng run ID mới và mode `full`. Main phải thoát mã 0, đủ 324 raw cell theo manifest và qua checksum trước khi mở sensitivity. Sensitivity kiểm tương tự với 461 cell. Mỗi panel có thể chia shard theo manifest sau khi lọc, với tổng số worker đồng thời tối đa 30. Dùng `LADDER_SHARD_COUNT` và `LADDER_SHARD_INDEX` từ 0 tới count trừ 1. Với 4 shard, main có 81 cell mỗi shard, sensitivity có 116, 115, 115 và 115 cell.

```bash
ssh dt4n-gcp 'cd ~/p3restart/ladder && LADDER_MODE=full LADDER_PANEL=main_carmap LADDER_WORKERS=30 LADDER_RUN_ID=decision_v5b_main_carmap bash gcp/pipeline_ladder.sh'
ssh dt4n-gcp 'cd ~/p3restart/ladder && grep -q "^PIPELINE_EXIT rc=0 " gcp/runs/decision_v5b_main_carmap/pipeline.log && sha256sum -c --quiet gcp/runs/decision_v5b_main_carmap/results.sha256 && PYTHONPATH=code ~/p3math/M10_v23/.venv/bin/python3 -m runs.ladder_rescore gcp/runs/decision_v5b_main_carmap/data gcp/runs/decision_v5b_main_carmap/rescored && LADDER_MODE=full LADDER_PANEL=sensitivity LADDER_WORKERS=30 LADDER_RUN_ID=decision_v5b_sensitivity bash gcp/pipeline_ladder.sh'
ssh dt4n-gcp 'cd ~/p3restart/ladder && grep -q "^PIPELINE_EXIT rc=0 " gcp/runs/decision_v5b_sensitivity/pipeline.log && sha256sum -c --quiet gcp/runs/decision_v5b_sensitivity/results.sha256 && PYTHONPATH=code ~/p3math/M10_v23/.venv/bin/python3 -m runs.ladder_rescore gcp/runs/decision_v5b_sensitivity/data gcp/runs/decision_v5b_sensitivity/rescored'
```

Rescorer duyệt `grid.csv` và tên raw, kiểm đủ seed, nhánh, cửa sổ, cấu hình, cả hai oracle và probe trước khi ghi đầu ra. Pilot ghi đặc trưng tại hint và lần vào A3 đầu tiên quan sát được của mỗi cấu hình. Dấu RLF và lead thực là nhãn hồi cứu. Byte queue đo trước enqueue của slot sự kiện, gồm payload đủ điều kiện chờ tại shared link. Reservations state/input tiêu thụ dung lượng theo lịch của chúng. FIFO RLC chỉ gia nhập lúc HO, sau snapshot đặc trưng nếu hai mốc trùng nhau. [Rescorer](code/runs/ladder_rescore.py#L59) · [Đặc trưng](code/runs/ladder.py#L151) · [Pipeline](gcp/pipeline_ladder.sh#L25)

## Đo và ngoại suy với 30 workers

Pilot 7 cell và 23 cell timing chạy chung một wave với 30 workers. Nhóm timing dùng cùng seed pilot và train. Thời gian mỗi process được lưu theo CPU-s và wall-s. Kiểm giao của 30 khoảng chạy bằng timestamp của từng cell. Dự phóng 10 train và 20 lượt chấm mỗi cell từ chi phí theo episode đo với 30 workers, cộng phần ngoài replay đo được mỗi cell. Dùng công suất hiệu dụng 30 × 90% để đổi CPU-s sang giờ. Đây là ngoại suy từ hai seed pilot, phụ thuộc tải radio và độ tỉa oracle. [Thời gian từng cell](pilot_v5b/episode_cost.csv) · [Dự phóng](pilot_v5b/decision_projection.csv) · [Khoảng chạy đồng thời](pilot_v5b/concurrency.json)

Đo được 15.864,501 CPU-s qua 30 cell, trong đó cả 30 workers cùng chạy trong 402,073 s. CPU-s mỗi cell tăng từ 431,945 lên 528,817 trên cùng 30 cell so với v5, tương đương 22,43%. Mức tăng là 21,95% trên 10 cell đo của `main_carmap` và 22,65% trên 20 cell đo của `sensitivity`. Dự phóng cập nhật cho `main_carmap` là 456.586,780 CPU-s và 4,697 giờ trên 324 cell. Dự phóng cho `sensitivity` là 636.043,655 CPU-s và 6,544 giờ trên 461 cell. [So sánh v5 và v5b](pilot_v5b/timing_comparison.csv) · [Bảng dự phóng](pilot_v5b/decision_projection.csv)
