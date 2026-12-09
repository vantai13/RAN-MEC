# Bàn giao L_FIX3 cho merge L5

Doan Van Tai phụ trách. Ghi theo brief L_FIX3 ngày 09/12/2026 sau khi đọc [MERGE.md của L5](../ladder_l5/MERGE.md). Không áp patch L5 trong lượt này.

| Thành phần | Điểm merge |
|---|---|
| [Plan](code/p3m/mobility.py#L62) | Thêm trường mặc định ở cuối cho state_transfers, hint_slot, rounds, residual_mb, target_met. Giữ thứ tự và nghĩa các trường cũ. Đặt early_freeze và resync của L5 ở cuối hoặc dùng keyword. |
| [edge_departures](code/p3m/mobility.py#L341) | Không đổi hàm, chữ ký hoặc cache. Hunk L5 cho khoảng đóng băng thứ hai có thể áp vào đây. |
| [Link và FIFO](code/p3m/ladder_link.py#L24) | Truyền khoảng đóng băng thứ hai vào mọi caller tính departures. Slot scorer tính ingress từ link, chạy đến HO, đưa FIFO vào link rồi cập nhật ingress sau HO. Giữ ưu tiên state, FIFO, payload. Phân loại payload xuyên site theo site radio tại mốc ingress danh định. L5 có dòng replay input mới nên cần quyết định rõ dòng này chiếm link thế nào. |
| [Score key](code/p3m/coupling.py) | Key của ladder thêm commit, end và các đoạn state transfer vì cùng ingress lạc quan vẫn có thể khác contention. Thêm dấu hiệu khoảng đóng băng thứ hai trong key nếu nó thay đổi lịch remote. |
| [Oracle](code/p3m/ladder_oracle.py) | Oracle L_FIX3 bao phủ 168 cấu hình copy-based và miền hold/commit generic. Giữ bound copy-based riêng theo brief L5. Kiểm lại cận nếu thêm copy hoặc replay tại đích nằm ngoài tập chứng nhận. |
| [Runner](code/runs/ladder.py) | API arm_plan nhận nhánh hint tường minh. Raw dùng khóa seed, branch, window. Mỗi nhánh lưu oracle feasible và upper bound. Cập nhật grid, bước tune, raw/recount và link accounting cùng lúc khi nối L5. |
