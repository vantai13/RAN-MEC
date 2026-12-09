# Memo cố vấn, vòng 2 (gửi Đoàn Văn Tài)

## 1. Kiểm tra tính đúng đắn của phần hiệu chỉnh chứng minh

- **Phản ví dụ Prefix A đúng.** Một ngưỡng chung n_ref+m+τ không thể dùng khi cutoff khác nhau theo từng gói. Đếm rank vượt max(0, R(c_i)−m) riêng theo deadline từng gói là sửa đúng.
- **Phần sửa chỉ loại bỏ một chứng minh sai.** Nó không chứng minh rằng một guard hợp lệ tồn tại. 26/60 biến thể có rank hữu hạn nhưng 0 correct trên nominal, nên đây là kết quả âm thật.
- **Cảnh báo đa so sánh.** 39.366 kiểm tra, 1.140 tổ hợp A∧B và 828 guard DCI là một không gian tìm kiếm lớn. Mọi tín hiệu dương còn sót từ đây chỉ là giả thuyết, không phải bằng chứng.
- **Tuyến rủi ro thống kê.** Với 1 false trên 65 approval, cận Clopper–Pearson 7,09% là đúng và không thể đạt 5%.
  - Muốn ≤5% cần 0 false trên ≥59 approval, hoặc 1 false trên ≥93.
  - 65/65 quyết định trùng baseline rate1 đã biết, nên tuyến này không có giá trị tăng thêm.
  - Nên đóng, không mở confirmation/shift.
- **Điều kiện issued ≥24.** Với 0 false trên 24 approval, cận CP vẫn khoảng 11,7%. Ngưỡng 24 chỉ hợp lý như bộ lọc khám phá, không phải mức đủ chứng minh.

## 2. Phương án khám phá cuối: trần thông tin UE RSRP/SINR (đề xuất làm, một lần)

Thí nghiệm này đáng làm vì nó phân loại được nguyên nhân thất bại:
- **Nếu âm** dù UE-side đầy đủ hơn mức eNB thấy, thì không quan sát nào của eNB cứu được. Có thể dừng dứt khoát.
- **Nếu dương**, đó mới là trần, chưa phải guard.

**Phân biệt hai loại quan sát:**
- **eNB thực sự có:** DCI/MCS/TBS, HARQ ACK/NACK, CQI (lượng tử hóa, có chu kỳ, trễ), SRS/UL.
- **Simulator receiver trace:** RSRP/SINR liên tục ở UE. Một triển khai thật không có thông tin này ở eNB với độ trễ đó.
- Vì vậy mọi kết quả dương chỉ có nghĩa "thông tin tồn tại", không có nghĩa "eNB dùng được".

**Sanity check bắt buộc:**
1. Trace không-telemetry giống từng byte so với bản gốc (sink không đổi RNG hay lịch).
2. Assert trong code rằng mọi mẫu có timestamp ≤ t0−10 ms.
3. Kiểm tra cadence thực tế của `ReportCurrentCellRsrpSinr`: số mẫu mỗi cửa sổ, và việc RSRP có thể được lọc/cập nhật thưa. Cadence quá thưa thì âm tính là do thiếu mẫu, không phải thiếu thông tin.
4. Đặc trưng chốt trước, tối đa 4: giá trị cuối, trung bình, độ dốc, min. Không thêm đặc trưng sau khi xem kết quả.
5. CV theo nhóm seed, không trộn mẫu cùng seed.
6. Đối chứng âm: dịch cửa sổ ra xa t0 và xáo nhãn. AUC phải về ~0,5.
7. Báo AUC tăng thêm so với baseline đã biết (rate1/arrival envelope, DCI 0,54), không chỉ AUC tuyệt đối.

**Tiêu chí dừng (chốt trước):**
- **Dừng, đóng nhánh, giữ NARROW** nếu cận dưới bootstrap 95% theo seed của AUC tăng thêm <0,05, hoặc AUC tuyệt đối <0,65, hoặc không có guard cố định nào đạt invalid/issued ≤5% với issued ≥24 trên seed cũ.
- **Dương (đủ để tiếp tục, chưa kết luận):** cận dưới AUC ≥0,70 **và** có ít nhất một guard cố định đạt điều kiện trên.
- Không chỉnh ngưỡng quanh kết quả yếu. Không có vòng thứ hai trên seed cũ.

## 3. Nếu tín hiệu sống sót: validation mới cần gì

1. **Đóng băng** đặc trưng, mô hình, ngưỡng và guard trước khi sinh seed mới. Seed cũ không tính là bằng chứng.
2. **Cỡ mẫu theo CP, không theo issued ≥24:** cần ≥59 approval với 0 false (hoặc ≥93 với 1 false). Với tỷ lệ approval ~27% như ở trên, cần khoảng 220 episode tối thiểu, nên chuẩn bị ~300 để có biên.
3. **Giai đoạn riêng cho khả năng thực thi:** thay SINR UE bằng proxy eNB có thật (CQI với chu kỳ, lượng tử hóa, trễ xác định; ACK/NACK). Đây là một gate độc lập, và thất bại ở đây nghĩa là trần không khai thác được.
4. **Panel shift** (tốc độ, tải) giống gate gốc. Gate gốc giữ nguyên, kết quả hiện tại vẫn là NARROW.
5. **Kiểm soát đa so sánh:** ghi nhận đây là tuyến thứ N, chia alpha hoặc nêu rõ số tuyến đã thử.

## Kết luận

Làm đúng một lần pilot passive sink, với tiêu chí dừng ở trên. Nếu âm thì dừng và coi kết quả là bằng chứng về trần thông tin. Chưa viết giao thức hay bản thảo.
