**Kiểm toán hệ thống SYS2 – Doan Van Tai (≤450 từ)**

**Kết luận: KHÔNG nên thêm vòng lặp trong phạm vi hiện tại.** Nếu tiếp tục, bắt buộc phải có can thiệp khác về dữ liệu/bộ lập lịch (scheduler), không phải tinh chỉnh ngưỡng.

**1. Vì sao dừng**
- Thâm hụt tích lũy: 60 biến thể, 1140 guard DCI kết hợp, không ứng viên nào đạt tiêu chuẩn hiệu dụng. Hợp nhất hậu nghiệm 78/129 chỉ hơn valid cố định 76/129 (+2), trong khi stage replay 121/129 cho thấy trần nằm ở thông tin, không ở ngưỡng.
- DCI gần như vô thông tin về tính hợp lệ của premise (AUC 0,539). RSRP/SINR có tín hiệu thật (AUC 0,774; 0,731 trên dữ liệu đã mở) nhưng guard vẫn vượt 5%: 7/143 (4,9% — sát ngưỡng nhưng kèm 38/117 đúng) trên cal, 10/141 = 7,09% trên nominal.
- Đổi guard/ngưỡng trên dữ liệu đã mở chính là điều bạn đã cấm; seed xác nhận chưa mở nên cần giữ nguyên.

**2. Quá mức số liệu/tuyên bố cần sửa**
- **Phụ thuộc:** các mẫu 129/240 nominal đã bị "phơi nhiễm" khi chọn guard/thiết kế; AUC trên nominal không còn độc lập. Khoảng tin cậy nhị thức giả định độc lập giữa các lượt chạy; nếu có cùng seed/kịch bản/UE lặp lại thì khoảng thực tế rộng hơn. 7,09% từ 10/141 cũng có khoảng rất rộng (không phân biệt được với 5%), nên "vượt ngưỡng" là điểm ước lượng, không phải bác bỏ chặt.
- **Kết quả 1/65 sai, cận trên 7,09%:** trùng số 7,09% với tỷ lệ invalid ở nominal — dễ gây nhầm hai đại lượng khác nhau; cần ghi rõ. Cận trên này vẫn **vượt** mục tiêu 5%, nên chưa đạt an toàn.
- **Tiếp cận 51/129 và "1 sai/52 phê duyệt":** mẫu nhỏ, không chứng minh an toàn; 0 sai ở (2,3) với 33/129 là độ phủ thấp, tương đương hy sinh hiệu dụng.
- **"Trùng với baseline tỷ lệ thấp"**: quyết định không khác biệt đáng kể so với baseline → không có bằng chứng về giá trị gia tăng.
- **Dự báo vs triển khai được:** RSRP/SINR phía UE là *trần thông tin phía thu* (predictive/oracle-like), kèm giả định "trễ 10 ms giả định" không phải đo. Chưa có bằng chứng eNB nhận cùng thông tin, cùng độ tuổi. Không được tuyên bố khả năng quan sát triển khai được; chỉ "khả thi như giới hạn trên".
- Không phải thuật toán mới; "feasibility có thật nhưng hạn chế" là mức tối đa chấp nhận được.

**3. Điều kiện để tiếp tục (nếu có)**
Chỉ khi có cơ chế mới *có thể bác bỏ*, dựa trên bằng chứng (ví dụ: vì sao SINR dự báo premise hợp lệ, qua nhân quả/ablation), **và** can thiệp khác: kênh báo cáo thực của eNB (độ trễ, lượng tử hóa đo được), hoặc thay đổi scheduler/thu thập dữ liệu để tạo biến thiên độc lập. Cần tiền đăng ký: gate, cỡ mẫu, đơn vị phụ thuộc (cụm theo seed), chạy một lần trên seed chưa mở.

**4. Khuyến nghị**
Đóng vòng hiện tại với trạng thái "NARROW, không nâng cấp"; báo cáo âm tính (negative result) trung thực; giữ nguyên seed xác nhận chưa mở.
