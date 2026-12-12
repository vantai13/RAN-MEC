# Nguyên tắc chọn sửa sau review (Claude, 12/12/2026)

Áp dụng cho cả ba thuyết minh. Đầu vào: phản biện Gemini (`CRITIQUE.md`) và kiểm tra Codex (`review/CHECK.md`, `review/numbers.csv`, `review/refs_check.csv`). Claude quyết định nhận hay bác từng góp ý theo các nguyên tắc dưới. Danh sách sửa của từng bản ở `FIX_LIST.md` trong workspace bản đó.

## Nhận (sửa ngay)
1. Lỗi nhất quán nội bộ: công thức, thuật toán, ký hiệu, đơn vị, tên một khái niệm, số mục, bảng không khớp lời văn.
2. Số lệch nguồn, thiếu nhãn "giả định" hoặc "ước lượng", câu nói quá so với hồ sơ (STRETCHED, CONTRADICTED).
3. Logic cổng dừng Gate 0, giữ nguyên các con số ngưỡng trong hồ sơ §8:
   - một định nghĩa duy nhất cho cách gộp ô (theo hồ sơ §8);
   - quyết định dừng dùng bộ tối ưu hậu kiểm khả thi; cận nới lỏng chỉ báo cáo kèm;
   - đi tiếp cần cả ngưỡng điểm và cận dưới khoảng tin cậy 95% của mức lợi lớn hơn 0;
   - không kết luận được trong ngân sách Gate 0 thì dừng và báo cáo, không tăng ngân sách hay đổi ô để cứu;
   - lối thoát đơn giản mạnh nhất mà hồ sơ đã nêu phải có mặt trong Gate 0.
4. Baseline mà hồ sơ đã liệt kê hoặc đã đọc (bài gần nhất), kèm nhãn cách tinh chỉnh. Mọi phương pháp dùng chung một ngân sách tinh chỉnh trên tập phát triển.
5. Đoạn phân biệt trực tiếp với các bài gần nhất có trong hồ sơ.
6. Thu gọn phạm vi: tầng srsRAN/OAI và các bộ dữ liệu phụ ra khỏi đường găng thành tùy chọn. Gate 0 có thời gian thực tế.
7. Hạn chế của tìm kiếm (truy vấn lỗi trong `SEARCH_LOG.md`) ghi một lần ở B1.3 như phạm vi.

## Bác hoặc để tác giả quyết
1. Ngưỡng số mới không có trong hồ sơ (ví dụ 8 điểm %, 2 điểm %, 16 camera dưới 70% GPU). Ghi vào câu hỏi cho tác giả nếu đáng cân nhắc.
2. Đổi mục tiêu hay RQ (ví dụ đưa sàn công bằng vào hàm mục tiêu). Thay bằng chỉ số báo cáo kèm (lớp kém nhất, UE kém nhất) và kiểm tra lách chỉ số.
3. Bài hoặc bộ dữ liệu không có trong `refs.csv`. Có thể ghi trong danh sách "cần kiểm thêm" ở B2.7, không trích.
4. Chi phí không có đơn giá trong hồ sơ (đĩa, VM CPU). Ghi "chưa tính" ở B2.5, không tự đặt giá.

## Cách làm
- Gemini sửa phần chữ trên bản có khóa trích dẫn (`out/THUYET_MINH.keyed.md`), ghi ra `out/THUYET_MINH.v2.keyed.md` và nhật ký `out/FIXLOG_v2.md` (mục FIX_LIST, dòng, câu cũ, câu mới, nguồn).
- Codex dựng lại B4 bằng `out/build_refs.py`, chạy kiểm văn phong, so khác biệt v1–v2 để chắc chỉ các mục trong FIX_LIST bị đổi, và kiểm lại số.
- Claude kiểm cuối các mục nặng.
