## A1 · Kết luận **NOT SUPPORTED**

Nhận định “chỉ có hiệu ứng khi nghẽn hoặc có sự cố” không đúng với các lần chạy Paper 3. Sau khi sửa lỗi HARQ, **4/12 họ kịch bản lớp N** vẫn có hiệu ứng. Cả bốn là mô phỏng AR, với tải UL/DL/GPU đều dưới 0,7. Hạ từ 8 xuống 4 Mbps giảm **1,23–6,07 điểm phần trăm** frame miss. Hai điểm đạt SLO 1% theo cả cách chấm điểm và cách chấm bảo thủ của X2. Hiệu ứng này chưa được xác nhận trên mạng thật. [Báo cáo](A1/REPORT.md) · [Số liệu từng ô AR](A1/ar_tier_checks.csv)

- **Tải cao, quá tải hoặc có transient.** **18/90 họ** vượt ngưỡng hiệu ứng. Trong **14** phép so định lượng được lối thoát đơn giản, **9** thu hồi ít nhất 70% hiệu ứng.
- **CellReplay T-Mobile tín hiệu yếu.** Ở 8 Mbps, 30 FPS và deadline 100 ms, fixed rate, bỏ frame quá tuổi và oracle lần lượt miss **21,552%**, **8,991%** và **0,572%**, trên cùng **26.726 frame**. Bỏ frame quá tuổi thu hồi **59,87%** khoảng cách tới oracle. [Tần suất và mẫu số](A1/trace_frequency.csv)

## Kiểm chứng và tệp bàn giao

Đã kiểm kê **144 họ kịch bản**, ghi **18 mục skip** và vẽ **40 điểm** có đủ tỷ lệ tải/dung lượng và metric hiệu ứng. Lệnh `python3 -I -B` chạy `build_audit.py` trên raw đã lưu, mất **1,83 CPU-s** và **1,83 giây wall time**. Kiểm tra số đếm, cohort, oracle và checksum đều **PASS** sau khi sửa lỗi locator và dấu phân cách ở lượt đầu. Không chạy lại mô phỏng. [Mã tính](/home/vantai/papers/r2/p3audit/A1/build_audit.py) · [Log](A1/check.log) · [Timing](A1/timing.log)

[Inventory](A1/inventory.csv) · [Hình](A1/effect_vs_load.png) · [CSV của hình](A1/effect_vs_load.csv) · [Quy tắc phân loại](A1/CHOICES.md) · [SHA256SUMS](A1/SHA256SUMS)