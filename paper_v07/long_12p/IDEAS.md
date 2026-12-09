# Hướng phát triển long paper RAN–MEC

Người phụ trách **Doan Van Tai**. Codex tổng hợp ngày 07/12/2026 sau khi giao Claude phản biện kỹ thuật và Gemini phản biện thông điệp bằng cùng bộ bằng chứng v2. [Claude](reviews/claude_ideas.md) · [Gemini](reviews/gemini_retry.md)

## Phương án dùng trong bản 12 trang

Giữ một quyết định duy nhất là **kiểm deadline trước khi chuyển phiên mới giữa hai replica**. Tin nhắn edge và RAN có chung ngân sách. Kết quả đánh giá cho biết độ chặt của từng loại thông tin và số quyết định đổi được ở ngưỡng cụ thể. Phần LTE kiểm xem có thể thu được loại thông tin service mà certificate cần ở đúng độ phân giải hay không.

- Theo hướng Gemini đề xuất, bản thảo dùng phép chia byte làm trục bài. Ở 64 byte và 8 ms, hybrid đổi từ 3/3 sang 2/4 có 41 ca được duyệt thêm và 0 ca mất duyệt. Multiple buckets có 40 ca được thêm và ba ca mất, tức tăng ròng 37. Giữ split 2/4 và đổi arrival code giúp thêm 13 ca, với 309 ca cùng duyệt.
- Theo Claude, bản dài tách các nguyên nhân chưa đủ căn cứ. Trong 228 ca mà cả hai mã compact abstain ở split 2/4, bản giữ nguyên toàn bộ input bảo đảm được 166 ca. Còn 62 ca hợp lệ theo hiện thực mà ngay cả input đầy đủ cũng chưa bảo đảm theo decoder hiện tại. Hai nhóm gợi các cách cải thiện khác nhau.
- Bổ sung điều kiện toán học để chuyển cận tổng service theo khối thành cận trước deadline. Nếu một khối có tổng service tối thiểu và ta biết công suất tối đa ở phần sau deadline, lấy hiệu hai cận cho lượng service tối thiểu đã có trước deadline. Tính hợp lệ được kiểm bằng chứng minh và vét cạn mô hình nhỏ. Phép đo LTE hiện có vẫn ở biên socket. [Bảng bằng chứng và hash](extended_numbers.json)

## Ba hướng nghiên cứu tiếp theo

| Hướng | Cơ chế và đối chứng | Khi nào bằng chứng đủ để phát triển |
| --- | --- | --- |
| **1. Đo service tại hàng đợi được bảo vệ** | Dùng cùng packet ID, mốc cutover, backlog và lịch cấp phát. So service đo qua probe backlogged, scheduler commitment và reserve theo khối có cận công suất. Dùng service thực sau cutover để chẩn đoán khoảng cách tới giới hạn của verifier. | Các cận phải đủ chặt ở khoảng thời gian trước deadline, vẫn đúng trên ca độc lập và đổi được quyết định so với baseline cùng byte. Nếu reserve theo slot vẫn rỗng hoặc reserve theo khối chủ yếu đến sau deadline, hướng này chưa có lợi ích admission. |
| **2. Chọn khoảng service cần mô tả theo deadline** | Thay việc cố chọn một trong ba split hiện hữu bằng ưu tiên các đoạn trước deadline mà sai số service làm đổi quyết định. Trừ toàn bộ byte truy vấn và phản hồi. So với 2/4 cố định, mã adaptive độc lập và tham chiếu offline xài cùng thông tin. | Hybrid đã chạm trần 322/550 trong ba split 64 byte. Muốn đánh giá ý tưởng mới, cần một lớp mã hóa hoặc trao đổi khác và một panel độc lập. Điều kiện để tiếp tục là tham chiếu offline của lớp mới còn khoảng cải thiện có ý nghĩa. |
| **3. Hợp đồng đồng hồ khi có drift trong cutover** | So cách quét một offset, cận lấy min từng slot và mô hình đường đi của offset có giới hạn drift. Giữ cùng backlog, deadline và budget. | Mô hình drift phải loại được duyệt sai khi offset biến thiên và giữ độ phủ tốt hơn cận lấy min từng slot ở cùng điều kiện an toàn. Nếu độ phủ giảm mạnh, giá trị nằm ở khả năng giữ đồng bộ trong cửa sổ thay vì tăng độ phức tạp decoder. |

**Ưu tiên hướng 1.** Đây là điểm chung giữa đề xuất đo của Claude và cách diễn giải LTE của Gemini. Nó nối bài với digital twin cho 6G edge bằng một đầu vào có thể đo và kiểm chứng. Hướng 2 chỉ đáng thử khi thay đổi được loại thông tin gửi. Hướng 3 phù hợp khi đã có log sai lệch đồng hồ cho thấy offset thay đổi trong chính cửa sổ đánh giá.

Bản 12 trang ghi rõ trạng thái của cả ba hướng. Các mức cải thiện trong bài đến từ đánh giá FIFO và LTE đã lưu. Kế hoạch đo tại hàng đợi là bước đánh giá tiếp theo.
