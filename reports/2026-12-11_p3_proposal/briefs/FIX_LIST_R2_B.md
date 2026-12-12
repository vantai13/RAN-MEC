# Danh sách sửa vòng 2, bản B (SameCell), Claude quyết định ngày 12/12/2026

Nguồn: `review/POSTFIX.md` (Codex kiểm bản v2) và `review/numbers_v2.csv`. Sửa trên `out/THUYET_MINH.v2.keyed.md`, ghi tiếp vào `out/FIXLOG_v2.md` dưới tiêu đề "Vòng 2".

1. Mục `partly` của POSTFIX: K (các phần tồn được liệt kê dưới bảng phủ) và G3.2 (các trường hợp khả thi chưa rõ trong mã giả: mẫu số, vô nghiệm, menu hết phân vùng, tải L1 bằng 0). Sửa đúng như POSTFIX mô tả.
2. Sai số đếm: số truy vấn rỗng do lỗi công cụ hoặc API là 13, không phải 14 (dòng 144). Sửa theo `dossier/SEARCH_LOG.md`.
3. Dòng 278, nhận định nghẽn giải mã 8–12 luồng trên 4 vCPU: hồ sơ không có số đo. Viết lại thành rủi ro chưa đo ("có thể nghẽn CPU khi giải mã nhiều luồng, sẽ đo ở Gate 0, giảm bằng giải mã trước ngoại tuyến theo hồ sơ §8"), không nêu con số.
4. Ghi vào FIXLOG ba chi tiết còn thiếu log: dòng 144, dòng 537 (vai trò Gemini trong nguồn gốc), dòng 731.
5. RQ2 và RQ3: giữ phần làm rõ đã thêm, ghi vào FIXLOG là thay đổi có chủ ý, câu hỏi gốc không đổi.
6. Không làm gì khác. Không đổi RQ chính, RQ1, ngưỡng hồ sơ §8, tên hệ thống.
