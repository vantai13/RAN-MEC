**Người soạn** Claude, 10/12/2026, viết sau khi khóa `CLAUDE_VIEW.md` và trước khi đọc đầu ra của agent (các thư mục L1, L2, L3 lúc này chưa có REPORT.md). Nguồn là việc Claude tự đọc SMEC §2.2, §2.3, §8, Phụ lục A và QCON §1, §8.

# Phụ lục quan điểm của Claude

5. **Đuôi uplink trên mạng thương mại khi ít tải, chưa được giải thích.** SMEC đo lúc 2 giờ sáng, không tranh chấp compute, thấy 7%, 20%, 47% request smart stadium trượt SLO ở Dallas, Nanjing, Seoul (SMEC tr.3). Độ trễ uplink dao động tăng theo kích thước request, downlink ổn định (Hình 2 tr.4, Hình 28 tr.19). Nguyên nhân SMEC chứng minh là tranh chấp dưới PF, nhưng chỉ dựng trên testbed srsRAN với 5 UE truyền file (tr.4). Lúc 2 giờ sáng giả thuyết tranh chấp yếu. Các nguyên nhân ứng viên Claude nghĩ tới là chu trình SR, BSR và grant cho một frame lớn, cấu hình TDD, HARQ uplink, giới hạn công suất uplink, đường uplink của NSA đi qua LTE với ngưỡng chia. Chưa có bằng chứng cho ứng viên nào. Rủi ro là không đo được tầng RAN nếu không có điện thoại và công cụ đọc log modem.
6. **Ghi chú về QCON.** QCON giải đuôi downlink cho video thời gian thực bằng kết nối kép LTE và NR trong NSA, gặp chính sách nhà mạng giữ chân LTE (QCON tr.2). Ở SA không có chân LTE. Câu hỏi còn mở là ở SA phần đuôi đó chuyển thành gì.

Cập nhật dự đoán: ứng viên 5 có xác suất qua cổng 0 khoảng 30%, ngang ứng viên 1, vì lối thoát rẻ (giảm kích thước frame hoặc tăng nén) có thể đủ.
