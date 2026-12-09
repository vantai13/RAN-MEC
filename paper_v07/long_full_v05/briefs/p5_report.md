# P5 · Chứng nhận từ block service

Người phụ trách **Doan Van Tai**, 07/12/2026. Kết quả chính tại 64 byte và 8 ms trên 600 episode FIFO tổng hợp, gồm 490 compliant và 110 noncompliant. Slot floor duyệt đúng 212, block total duyệt 0, block+cap có tính phí duyệt 0. Split conformal nhắm tới cùng mức miscoverage marginal 10% theo từng arm. Các tần suất empirical vi phạm lần lượt là 30, 37, 52 trên 600. Cả ba duyệt sai 0/110. Block+cap giữ 95,8% tổng capacity native, block-only 94,5% và slot 70,6%. Retained capacity là số gói cam kết cộng trên cửa sổ, không cho biết số gói chắc chắn được phục vụ trước deadline trong block. [Thiết kế](DESIGN.md) · [Kết quả đầy đủ](coverage.csv)

| Byte tại 8 ms | Slot đúng / vi phạm | Block-only đúng / vi phạm | Block+cap đúng / vi phạm | Cap ngoài ngân sách đúng / vi phạm |
|---:|---:|---:|---:|---:|
| 64 | 212 / 30 | 0 / 37 | 0 / 52 | 4 / 37 |
| 80 | 246 / 46 | 0 / 43 | 64 / 46 | 95 / 43 |
| 96 | 260 / 58 | 0 / 36 | 210 / 48 | 211 / 36 |
| 128 | 214 / 0 | 138 / 48 | 278 / 49 | 276 / 48 |

Các mẫu số là 490 compliant và 600 episode tương ứng. Tham chiếu chẩn đoán full-arrival, realized service và offset đúng duyệt 474/490 ở 8 ms. Cap tính phí dùng một record 4 byte, nên gửi ít hơn một block. Cap ngoài ngân sách giữ mọi block boundary và calibration margin của block-only. Cap là hard upper bound hợp lệ theo quy luật sinh, do đó phép so này giữ cùng các episode vi phạm ở cả hai vế. Tại 96 byte, thêm cap ngoài ngân sách cho 211 lượt duyệt mới so với 0; tại 128 byte, 138 ca duyệt chung, 138 chỉ nhánh có cap duyệt. Mức tăng của phép chẩn đoán xác nhận tác dụng của Eq. (13), với side information thêm vào. Nhánh tính phí tại 96 byte đạt 210/490, vẫn thấp hơn 260 của slot floor. Tại 128 byte, 278/490 so với 214/490 đi cùng mức thực nghiệm 49/600 so với 0/600. Kết quả này chưa xác nhận cap vượt slot floor tại cùng realized risk. Trong giao các ca compliant mà cả ba primary contracts đều hợp lệ, 128 byte cho 185/435 lượt với slot và 248/435 với cap. Đây là phân tích trên tập con điều kiện sau khi quan sát outcome, nên báo cùng kết quả toàn panel.

Trong các arm tính phí, 64 byte 8 ms không đạt mốc cải thiện 5 điểm. Ở 12 ms, 128 byte, slot, block và cap lần lượt duyệt 305/550, 309/550 và 383/550. Kết quả giữa các ngân sách không nhất thiết đơn điệu vì mỗi arm và byte có calibration margin riêng. Slot 128 byte dùng margin 4 gói/slot, ở 96 byte là 3. Tỷ lệ vi phạm của slot tương ứng giảm từ 58 xuống 0 trên 600. Đây là điểm cần giữ khi diễn giải số duyệt giảm. [Margin](calibration.json) · [Bảng paired](paired.csv)

Lượt này chạy bốn unit test gồm 35 cấu hình block và mọi interval trong fixture sáu boundary, kiểm end effects của clock, byte layout và tái lập verifier slot. Preflight đầu bắt một kỳ vọng sai cho interval dịch trái, sửa fixture trước khi tạo raw. Đã kiểm độc lập 1.800 packet labels, 9.600 contract và 816 miss bounds. Không có false approval trong các tổ hợp test đã chạy, kể cả khi một số contract bị vi phạm. Xác suất thật tại protected radio queue cần đo ở P6, vì cap trong mô phỏng là điều kiện của generator. [Log chấm](score.log) · [Raw và SHA](raw.sha256)
