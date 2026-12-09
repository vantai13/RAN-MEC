**Kết luận: NARROW. Có một đóng góp hẹp và bảo vệ được, nhưng chưa đạt gate.**

**1. Claim hợp lệ (EPA, 240 cặp fresh, đã đóng băng)**
- Compliance thực tế là 126/240 ở cả hai nhánh, không cặp nào đổi. Cả hai đều issued 74, true approval 74, false 0. Scheduler không đổi quyết định phê duyệt.
- Contract-invalid giảm từ 13/74 xuống 6/74: 7 cặp được rescue, 0 cặp bị hại. Exact McNemar hai phía p = 2·0,5⁷ ≈ 0,016. Đây là phân tích phụ, không thay cho gate.
- Gate tiền định thất bại: 8,11% > 5% (CI 3,03–16,82%).
- Goodput lệch 0,008 Mb/s (~0,07%). Không thấy tổn thất capacity, nhưng chưa được gọi là non-inferior vì thiếu margin tiền định và CI cặp. NACK 197→156 và tail >3 ms 862→807 là số đếm gộp, tương quan trong episode, nên chỉ dùng để mô tả.

Phát biểu bảo vệ được: *"Trong phạm vi EPA, cap theo hàng đợi RLC giảm phê duyệt vi phạm hợp đồng, không làm hại cặp nào, không đổi compliance; chưa đạt ngưỡng 5%."*

**2. Giới hạn**
- EVA 1/39 (2,56%) chỉ là ước lượng điểm; cận trên 13,48% không loại trừ được >5%. Không gộp EPA+EVA hậu kiểm để "qua" gate. Hai tập dùng cùng luật khoảng cách/tải, nên chưa chứng minh được khả năng chuyển giao.
- Với n=74 issued, gate điểm đòi ≤3 lỗi, còn cận trên exact <5% đòi gần 0 lỗi. Power thấp là giới hạn cấu trúc.
- Ứng viên được chọn từ 792 tiến trình khám phá, nên hiệu ứng fresh nhỏ là phù hợp với winner's curse.
- Kết quả 159/160 (120 m) thuộc thí nghiệm khác, không cộng dồn. Không có bảo đảm cho từng ca.
- Byte-equality chỉ kiểm trên 240 cal cũ; 720 arm-episode fresh chỉ được replay nhãn và cận.

**3. Câu hỏi tải cao còn lại**
Ở pilot tải cao, xoá tail tại thời điểm submit cố định cứu được 0/24. Điều này gợi ý thất bại chủ yếu do trễ hàng đợi khối chứ không phải tail. Tuy vậy, đó không phải cận cho một scheduler kết hợp.

Câu hỏi mở: trên cùng tài nguyên (PRB, chuỗi CQI, luật tải), có lịch nào, kể cả phi nhân quả, đạt 12 ms/5% ở các episode đó không?

**4. Một cải tiến đáng làm**
Không nên tinh chỉnh cap hay ngưỡng thêm. Cả 6 lỗi còn lại đều có tail ~10 ms mà adaptive không loại được. Mọi thay đổi dựa trên 360 kịch bản fresh đều là tuning trên outcome.

Việc đáng làm là tính cận khả thi bằng oracle phi nhân quả (LP/MILP trên trace pilot/khám phá, không dùng fresh):
- **Nếu oracle cũng trượt:** tải cao là giới hạn provisioning. Đóng góp dừng ở độ hợp lệ của chứng nhận và công bố dạng NARROW.
- **Nếu oracle đạt, có margin:** scheduler kết hợp submit/tốc độ/admission là một can thiệp khác biệt. Nó cần một cơ chế giải thích được tail ~10 ms, một bản tiền định mới, và một bộ fresh mới đủ cỡ để cận trên dưới 5%.
