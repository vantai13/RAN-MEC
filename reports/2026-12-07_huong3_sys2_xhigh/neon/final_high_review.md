**1. Đánh giá đóng góp và giới hạn**
Công trình **đã có đóng góp hệ thống–thực nghiệm hẹp nhưng bảo vệ được**, song **chưa đạt cổng (gate)** và cần can thiệp riêng nếu muốn thoát NARROW.

* **Tuyên bố hợp lệ:** Quy tắc thích ứng nhân quả tiền đăng ký (CQI cap14 khi hàng đợi RLC cuối ≤1060B; cấp floor3/tail3 chỉ khi planned rate=1) tránh suy giảm dung lượng của cap tĩnh (pilot36: 12/11/6 vs stock 17), giảm rõ vi phạm hợp đồng: EPA 13/74→6/74 (8.11%), EVA độc lập 8/39→1/39 (2.56%). Cả hai cứu đúng 7 ca, 0 ca hại (McNemar chính xác hai phía p=1/64≈0.0156 mỗi tập), giữ nguyên tuân thủ thực tế 12ms/5% (126/240 EPA; 68/120 EVA), 0 phê duyệt sai, bảo toàn goodput (11.795 vs 11.787 Mb/s), giảm NACK (197→156) và đuôi >3ms (862→807). Đo lường đã kiểm chứng độc lập (stdout khớp byte 240 cal cũ; replay 720 arm-episodes).
* **Giới hạn thống kê & hệ thống:** Cả cổng rộng lẫn EPA tập trung vẫn **NARROW**. EPA invalid 8.11% vượt cổng 5% (95% CI chính xác: 3.03–16.82%). EVA đạt 2.56% nhưng cận trên 95% là 13.48%, chưa chứng nhận <5%. EPA, EVA và 120m trước đây (159/160 hợp lệ, 56/95 hữu ích) là phạm vi tách biệt; không gộp mẫu, không bảo đảm từng ca. Thuật toán có 0 thay đổi ghép cặp về tuân thủ vật lý (chỉ nâng hợp lệ EPA 61→68/126); mọi ca invalid còn lại đều có đuôi ~10ms. Cấm tinh chỉnh thêm trên tập fresh.

**2. Câu hỏi tải cao còn bỏ ngỏ**
Do adaptive cứu 0 ca ngoài tuân thủ (114/240 EPA; 52/120 EVA), câu hỏi mở là: **liệu bộ lập lịch liên kết (join
