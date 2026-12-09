# Kế hoạch decision run sau L_MERGE

Doan Van Tai phụ trách nghiên cứu. Codex chuẩn bị theo brief L_MERGE ngày 09/12/2026. Claude mở decision run và điều khiển VM.

## Hai panel theo thứ tự chạy

| Thứ tự | Panel | Phạm vi | Cell | Train episode | Test episode |
|---:|---|---|---:|---:|---:|
| 1 | `main_carmap` | 3 CarMap × 2 môi trường × 3 tốc độ × 2 fps × 3 budget × 3 old-path penalty | 324 | 3.240 | 6.480 |
| 2 | `sensitivity` | 110 EMP, 330 SimApp, 21 CarMap sensitivity | 461 | 4.610 | 9.220 |
| | Tổng | Hợp hai panel | 785 | 7.850 | 15.700 |

Sensitivity gồm 432 cell factorial của EMP và SimApp cùng 29 cell mở rộng. Các cell mở rộng gồm 7 link 10 Gb/s, 7 old path 20 ms, 14 tổ hợp lead và lớp hint, 1 radio stress có 4 rival mỗi site. Panel lọc từ manifest đã xác thực theo region. [Manifest](GRID.md) · [Lọc panel và sharding](code/runs/ladder.py#L31)

Mỗi cell có 10 seed train 18000 đến 18009 và 20 seed decision 88000 đến 88019. Một episode có hai nhánh hint dùng cùng radio, release, deadline và rival. Train chọn W200 kỳ vọng theo Fig. 9, rồi rival và thứ tự lưới. W100 dùng lại cấu hình W200. Mỗi nhánh chấm 168 plan copy, 24 plan L5 và 24 plan L5-coord. L5-coord và các probe kích thước input dùng để đọc độ nhạy riêng. Raw lưu oracle copy và oracle mở rộng cùng cận trên, quyết định exact và kiểm dominance từng nhánh và cửa sổ. [Đặc tả arm](ARMS.md) · [Runner](code/runs/ladder.py#L130)

## Đồng bộ và khởi chạy

VM n2-highcpu-32, thư mục `~/p3restart/ladder`. Pipeline dùng Python tại `~/p3math/M10_v23/.venv`, tham số thật ở `~/p3math` và fixture pytest ở `pytest_inputs/p3math`. Pipeline kiểm checksum đầu vào, chạy pytest, sau đó replay panel được chọn. Mỗi run ID tạo một thư mục mới với log, manifest, raw và checksum riêng. `LADDER_NO_POWEROFF=1` được giữ khi chạy các panel. Claude quản lý trạng thái VM.

```bash
rsync -a --relative --exclude=__pycache__ code tests gcp/code.sha256 gcp/m10_params.sha256 gcp/pipeline_ladder.sh dt4n-gcp:p3restart/ladder/
ssh dt4n-gcp 'cd ~/p3restart/ladder && LADDER_MODE=full LADDER_PANEL=main_carmap LADDER_WORKERS=30 LADDER_NO_POWEROFF=1 LADDER_RUN_ID=decision_v4_main_carmap bash gcp/pipeline_ladder.sh'
ssh dt4n-gcp 'cd ~/p3restart/ladder && grep -q "^PIPELINE_EXIT rc=0 " gcp/runs/decision_v4_main_carmap/pipeline.log && sha256sum -c --quiet gcp/runs/decision_v4_main_carmap/results.sha256 && LADDER_MODE=full LADDER_PANEL=sensitivity LADDER_WORKERS=30 LADDER_NO_POWEROFF=1 LADDER_RUN_ID=decision_v4_sensitivity bash gcp/pipeline_ladder.sh'
ssh dt4n-gcp 'cd ~/p3restart/ladder && grep -q "^PIPELINE_EXIT rc=0 " gcp/runs/decision_v4_sensitivity/pipeline.log && sha256sum -c --quiet gcp/runs/decision_v4_sensitivity/results.sha256'
```

Để chia shard, đặt `LADDER_SHARD_COUNT` và `LADDER_SHARD_INDEX` từ 0 đến count trừ 1, thêm index vào run ID và giữ tổng workers chạy đồng thời ở mức tối đa 30. Sharding cắt manifest sau khi lọc panel. Với 4 shard, main có 81 cell mỗi shard và sensitivity có lần lượt 116, 115, 115, 115. Chỉ chuyển sang sensitivity sau khi tất cả shard của main thoát mã 0, checksum đúng và 324 cell riêng có raw hoàn chỉnh. Kiểm tương tự đủ 461 cell sensitivity. Mỗi cell cần 10 train và 20 test với hai nhánh, hai cửa sổ, oracle mở rộng ≥ mọi ứng viên trong miền và cận ≥ điểm khả thi. [Pipeline](gcp/pipeline_ladder.sh#L25) · [Checksum mã](gcp/code.sha256) · [Checksum M10](gcp/m10_params.sha256)

## Dự phóng từ pilot v4

| Panel và nhóm mẫu thời gian | Cell decision | CPU-s/train episode | CPU-s/pilot episode | CPU-s dự phóng | Giờ 32 vCPU | Giờ 30 workers |
|---|---:|---:|---:|---:|---:|---:|
| `main_carmap` | 324 | 18,676 trên 30 | 27,034 trên 6 | 235.688,06 | 2,27 | 2,42 |
| CarMap sensitivity | 21 | 27,566 trên 20 | 49,871 trên 4 | 26.734,58 | 0,26 | 0,28 |
| EMP sensitivity | 110 | 19,560 trên 10 | 15,489 trên 2 | 55.590,67 | 0,54 | 0,57 |
| SimApp sensitivity | 330 | 16,407 trên 10 | 35,192 trên 2 | 286.408,93 | 2,76 | 2,95 |
| `sensitivity` | 461 | | | 368.734,19 | 3,56 | 3,79 |
| Tổng | 785 | | | 604.422,25 | 5,83 | 6,22 |

Cell radio stress thuộc sensitivity nặng nhất, với 449,511 CPU-s worker. Tổng thời gian riêng của 12 episode là 449,458 CPU-s, gồm trung bình 32,423 CPU-s/train episode trên 10 và 62,614 CPU-s/pilot episode trên 2. Pilot episode nặng nhất tốn 83,459 CPU-s. Toàn pilot dùng 1.934,66 CPU-s worker và 450,292 s wall với 7 workers. [Log VM](pilot_v4/pipeline.log)

Lấy tổng CPU-s mỗi vùng bằng số cell nhân với tổng chi phí 10 train và 20 lượt chấm, dùng CPU-s trung bình của từng loại episode từ raw pilot v4. Wall time 32 vCPU dùng hiệu suất giả định 90%, chia tổng CPU-s cho 28,8. Cột 30 workers dùng cùng hiệu suất để khớp lệnh chạy. CPU theo episode bao gồm chấm các cấu hình trên hai nhánh, probe input, hai oracle ở tập chấm, và ghi raw. Độ nặng thay đổi theo radio, seed, lead và tỷ lệ tỉa của oracle. Ngoại suy EMP và SimApp mỗi họ dùng một cell đo với 2 pilot episode. [Chi phí từng cell](pilot_v4/episode_cost.csv) · [Dự phóng CSV](pilot_v4/decision_projection.csv)
