**Dự báo của Claude cho E2, 11/12/2026.**
- Viết trước khi giao X1, X2, K1, G2; sha256 ở `CLAUDE_FORECAST.sha256`.
- Claude đã thấy các kết quả D3, D3b, D3c, R3, R4 và R5. Chưa thấy đầu ra nào của E2.
- Đây là dự báo của AI, không phải của tác giả.

| ID | Dự báo | Xác suất |
|---|---|---|
| E2-F1 | Với HARQ v2, mất frame ở đường lên tại ô A030060 (tải 0,3) giảm từ khoảng 23–38% xuống dưới 1%, và miss tổng ở 4 Mbps dưới 5%. M5 là artifact của luật phát lại | 85% |
| E2-F2 | Với HARQ v2 và GPU FIFO, ô AR110 vẫn có miss 8 Mbps ≥ 50% và miss 4 Mbps ≤ 10%. Gate trung bình vẫn chọn sai theo cả thước đo cũ lẫn thước đo SLO q = 5% | 70% |
| E2-F3 | Với HARQ v2, quality regret theo thước đo cũ ở các ô có ρ_UL(8 Mbps) ≤ 0,6 giảm xuống dưới 0,5 frame/s. Phần lớn regret còn lại nằm ở ρ_UL(8 Mbps) ≥ 0,9 | 75% |
| E2-F4 | Đổi chiều M2 ở 64 s biến mất (4 Mbps ≥ 8 Mbps hoặc CI chứa 0) ở cả S0599 và S0959 khi bật HARQ v2. Khi chỉ bật GPU bỏ job quá hạn, nó cũng biến mất | 65% / 70% |
| E2-F5 | Ở 64 s, theo thước đo SLO q = 5%, không mức nào của S0599 và S0959 đạt SLO. Quyết định giữa hai mức vì vậy không có ý nghĩa ở đó | 85% |
| E2-F6 | Theo thước đo cũ trên dữ liệu D3 4 s, "luôn chọn mức thấp" là tối ưu hoặc hòa (trong CI) ở ≥ 90% regime AR và gaming | 75% |
| E2-F7 | Trên dữ liệu v1, một biến thể hàng đợi sách giáo khoa (M/M/1 hoặc Kingman cho radio, kiểm P95) giảm ≥ 50% số regime M-common chọn quá lạc quan theo thước đo SLO q = 5%, nhưng tăng lỗi bi quan | 60% |
| E2-F8 | K1 thấy dạng tổng quát của M1 (mô hình trung bình bỏ qua hàng đợi hoặc đuôi nên quyết định sai) đã được báo cáo | 80% |
| E2-F9 | K1 không thấy M2 ở dạng cụ thể (mất gói UL làm giảm tải GPU nên phiên dài có lợi cho mức cao), nhưng thấy dạng chung (cắt tải phía trước giúp nút nghẽn phía sau) trong lý thuyết hàng đợi | 55% / 80% |
| E2-F10 | Sau cả bốn lane, còn ít nhất một ứng viên vừa đứng được với tham chiếu và thước đo đã sửa, vừa không tầm thường, vừa chưa thấy trong nguồn đã kiểm | 25% |

**Lý do chính:**
- Mất TB khi MCS giảm, cộng với việc chặn UE trong lúc chờ phát lại, tạo ra mất frame tỷ lệ thuận với số TB mỗi frame. Mức 8 Mbps có nhiều TB hơn nên bị phạt nặng hơn.
- M2 cần mất gói UL để giảm tải GPU. HARQ chuẩn gần như xóa mất gói, còn bỏ job quá hạn xóa sự bùng nổ hàng đợi FIFO.
- Riêng M1 ở tải UL gần 1 còn lại vì hàng đợi radio là thật và M-common không có nó. Tuy vậy, một mô hình hàng đợi đơn giản có thể đã thoát được.
