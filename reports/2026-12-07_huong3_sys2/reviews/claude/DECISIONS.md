# SYS2 · Phản hồi sau phản biện Claude

Người phụ trách **Doan Van Tai**, 07/12/2026. Claude Sonnet đọc gói SYS1/SYS2, định nghĩa, kết quả khóa, kiểm toán và xác nhận 120 m. Nhận xét được đối chiếu với source và trace trước khi áp dụng. [Bản phản biện](CLAUDE_REVIEW.md) · [Xác thực phiên](AUTH_RECHECK.md)

| Nhận xét | Đối chiếu và quyết định |
|---|---|
| Validity của floor 0 dễ bị đọc thành chứng nhận có ích | Đồng ý về cách trình bày. `(0,11)` là cặp hữu hạn trong ladder, vẫn kiểm tail, arrival và state. Sentinel là điểm vô hạn và dẫn tới không phát hợp đồng. Floor 0 làm sàn stage 1 đúng hiển nhiên. Với cohort không rỗng, verifier cận toàn bộ gói trễ và không duyệt ca nào. |
| 120 m chọn sau khi xem dữ liệu | Đúng về bước chọn miền. Sau khi cố định miền, dùng 160 calibration và 160 truth mới độc lập. Giữ claim lab có điều kiện. Khoảng cách trong lab biết trước, còn độ tin cậy của số đo hoặc guard ở deployment chưa được thiết lập. |
| True approval lẫn ca có contract sai | Đúng. (53/57) approval SYS1 nominal và (4/24) shift có premise hợp lệ. Báo số này cạnh số quyết định đúng nhãn. |
| Cùng RNG run và cùng tổng PRB chưa tách hết nguyên nhân | Đúng. Diễn giải E1/E2 theo cấu hình ghép và cơ chế phát lại quan sát được. Tổng công suất cấu hình, số cell, carrier, RBG và RNG realization hạn chế kết luận thuần về cách ly. |
| Right edge, RLC, censoring | Proof dùng đầu bucket b_j với cutoff b_j + floor((D−L)/Δ)Δ, nên cutoff cộng tail không vượt b_j+D ≤ a_i+D. Right edge dùng để lập lịch submit. Native yêu cầu đúng RLC UM ở C++ dòng 167, nối callback TxDrop bên phát. Censoring của các panel chính không làm mất nhãn tại 12 ms. |
| PHY/HARQ khi tắt fading | Cấu hình bật các flag tương ứng. Native DCI scorer không ghi retransmission protected trong mode C ở grid đã thử. Chưa có bộ đếm NACK để suy BLER. |
| Gợi ý A, giới hạn audit vào cutoff | Đã thực hiện. Cal mất sàn 38/240 ở horizon đầy đủ và 30–32/240 sau thu hẹp khi L đổi từ 3 đến 11 ms. Ngưỡng để hạng 229 còn chọn được sàn dương là nhiều nhất 11 ca mất sàn. Tail >3 ms trên tập gói cần cận giảm từ 41 xuống 29 ca với L=3, nên rút horizon có ảnh hưởng nhưng chưa đủ. |
| Gợi ý B, guard bằng telemetry trước cutover | Đã thực hiện exploration với qTX, qIF và tỷ phần PRB phát lại trong 40 ms trước quyết định. Từng guard thử đủ hai hướng. Không biến nào có ngưỡng giữ ít nhất 24/240 ca calibration với invalid rate ≤5% cho contract 3/3. Cả ba abstain. Kết quả giới hạn ở ba biến vô hướng và hai dạng ngưỡng đã thử. |

Không thay gate NARROW. Các follow-up đều đọc raw đã lưu, không mở seed mới. [Quy tắc thử](TRACE_FOLLOWUP_DESIGN.md) · [Scorer](trace_followup.py) · [Kết quả JSON](trace_followup.json)

Lượt Claude qua safe mode cũng trả đầy đủ. Đối chiếu thêm bằng per-episode JSONL: cả 2 nominal và 3 shift false approvals của cặp tĩnh (3,3) ở 12 ms đều cùng có shortfall sàn và tail trễ. Không có phản ví dụ dưới premise hợp lệ trong năm ca này. E2 practical đổi nhãn +21/−0 khi tăng phổ và +4/−0 giữa hai bố trí 50 PRB. So sánh 120 m dùng hai verifier trên cùng raw trace, nên nhận xét về RNG lệch không áp dụng cho +18/−0 đó. Cận 2,82% của 0/129 là đầu trên của khoảng Clopper–Pearson hai phía 95%. [Phản biện safe mode](CLAUDE_REVIEW_SAFE_RETRY.md) · [Chi tiết nominal](../../frontier/eval01/heldout_decisions.jsonl) · [Chi tiết shift](../../frontier/eval01/shift_decisions.jsonl)

Gợi ý cân tổng công suất được giữ cho lần thiết kế đối chứng E2 riêng. Giảm công suất mỗi eNB đồng thời đổi SNR và PSD, trong khi topology và RBG vẫn khác. Hai phép hậu kiểm hiện tại xử lý câu hỏi chính về contract và không cần thay đổi native runs.
