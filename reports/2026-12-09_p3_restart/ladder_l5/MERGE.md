# Bàn giao L5 vào nhánh L_FIX

Doan Van Tai phụ trách nghiên cứu. Codex lập diff ngày 09/12/2026 theo brief L5_RESYNC.

[Diff đầy đủ trên mốc ladder_v1_pilot](merge_l5.patch) gồm module mới, các điểm tích hợp, runner, bộ chấm lại và test. Đối chiếu từng hunk với L_FIX, nơi mô hình L4 và pipeline được phát triển song song.

| Tệp | Điểm tích hợp và thay đổi |
|---|---|
| [mobility.py](code/p3m/mobility.py#L66) | `Plan` có hai trường mặc định `early_freeze` và `resync` ở cuối. Giữ thứ tự các trường cũ để caller positional tương thích. |
| [mobility.py](code/p3m/mobility.py#L119) | `route_radio` tách quá trình lấy mẫu toàn tuyến khỏi `local_radio` để coordinator dùng lịch sử nhân quả. `local_radio` tiếp tục dùng cùng crop, dữ liệu radio và draw cũ. |
| [mobility.py](code/p3m/mobility.py#L348) | `EpisodeInputs.edge_departures` áp hai khoảng nửa mở vào release clock, giữ expiry và catch-up cũ. Cache nhận cả khoảng freeze. `EpisodeInputs.ingress` truyền freeze và tiếp tục lấy epoch theo release. |
| [ladder.py](code/p3m/ladder.py#L28) | `EXTRAS`, `GRIDS` và `PUBLISHED` nhận L5. `L5-coord` có grid riêng. `COPY_BASED_ARMS` giữ bộ ứng viên oracle v1. |
| [ladder.py](code/p3m/ladder.py#L80) | `resync_plan` thay stub, dùng `static_radio` và callback đến `cold`. `arm_plan` dispatch L5 và L5-coord. Giữ logic L4 của L_FIX khi ghép. |
| [ladder.py](code/p3m/ladder.py#L180) | `remote_frame_bytes` truyền hai break vào departures để dùng cùng đường với scorer. `oracle_menu` và `choose_oracle` giữ logic v1. |
| [coupling.py](code/p3m/coupling.py#L187) | Scorer và memo nhận kết quả `ep.ingress(plan)` qua interface cũ. Kiểm lại cả đường exact evaluator và cận solo sau khi ghép scorer của L_FIX. |
| [runs/ladder.py](code/runs/ladder.py#L69) | `metrics` thêm thời lượng freeze sớm. `replay` chấm L5, L5-coord và probe kích thước input. Oracle chính nhận bộ `MAIN_OPTIONS` gồm 24 plan L5. Copy oracle được tính từ đúng 112 lựa chọn v1 và menu v1. `score_cell` ghi cả hai oracle và sensitivity, bỏ placeholder L5. |
| [runs/ladder_rescore.py](code/runs/ladder_rescore.py#L15) | `read_cell` nhận cả hai loại oracle trong raw để chấm lại cùng quy tắc train. |
| [runs/ladder_pilot_ledger.py](code/runs/ladder_pilot_ledger.py#L40) | `aggregate` thêm `early_freeze_ms`. |
| [resync_slot.py](code/p3m/resync_slot.py) · [test_resync_slot.py](tests/test_resync_slot.py) | Thêm model và kiểm thử. Oracle vẫn lấy tối đa theo frame đạt trong mỗi episode và cửa sổ. |

Runner v1 được dùng cho pilot này. Khi ghép, truyền toàn bộ 24 plan L5 vào oracle chính ngay cả nếu chỉ phát một cấu hình train lên bảng. Truyền `early_freeze` qua các caller tính ingress hoặc byte theo frame. Duy trì cùng cohort và PHY cho mọi arm. Với hàm scorer hoặc schema raw mới của L_FIX, nối lại rescore và kiểm digest để xác nhận số liệu theo pipeline mới.

Bộ so sánh v1 trong [audit_pilot.py](audit_pilot.py) dùng raw v1 làm mốc cố định, chuẩn hóa hai trường Plan mới và trường freeze trước khi so legacy. Sau khi ghép L4 mới, dùng raw L5 hiện tại làm witness cho bộ chấm hai break và mốc pilot v1 làm bằng chứng riêng cho phần legacy đã kiểm tại đây.
