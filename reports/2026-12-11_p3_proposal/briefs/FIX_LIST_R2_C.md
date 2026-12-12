# Danh sách sửa vòng 2, bản C (IndexShare), Claude quyết định ngày 12/12/2026

Nguồn: `review/POSTFIX.md` (Codex kiểm bản v2) và `review/numbers_v2.csv`. Sửa trên `out/THUYET_MINH.v2.keyed.md`, ghi tiếp vào `out/FIXLOG_v2.md` với tiêu đề "Vòng 2".

1. Mọi mục `partly` trong bảng phủ của POSTFIX (G2.2, G3.1, G3.3, G3.4, K): sửa phần còn thiếu đúng như POSTFIX mô tả. Gồm:
   - Thuật toán 1: không chia cho 0 khi ablation đặt $f_{\min}=0$; cách cấp sàn khi $0<f_{\min}\Delta<1$ không được thấp hơn sàn đã đặt; công thức (10) không cho dự trữ âm khi $C_t<r^{\mathrm{tt}}$; nhánh khi goodput kéo bằng 0; đường bật lại $h_n$ khi $F\Delta>1$; cận số phép so sánh tính cả duyệt và sắp xếp.
   - Ghi giá trị hoặc quy tắc chọn cấu hình vLLM (chunked prefill, batch, token) để tái lập. Nếu hồ sơ không có giá trị, ghi "chọn trên tập phát triển ở Gate 0" và tên tham số.
   - $W$: độ dài và cách lấy mẫu, ghi "giả định thiết kế" nếu hồ sơ không có. Thống nhất GB hay GiB cho VRAM theo nguồn.
2. Ô khóa của G1 (POSTFIX G2.2): ghi rõ tổ hợp N=16, 8 Mbit/s, trace CellReplay yếu là ô do đề tài chọn từ các giá trị trong hồ sơ §8, khóa trước khi chạy, chờ tác giả xác nhận (thêm vào câu hỏi mở). Điều kiện dừng và điều kiện đi tiếp phải đối xứng và cùng chỉ số.
3. RQ1 dòng 188: giữ phần bổ sung đối chứng (khớp hồ sơ §7), ghi vào FIXLOG như một thay đổi có chủ ý.
4. 13 lượt thiếu nhãn "giả định" trong `review/numbers_v2.csv`: gắn nhãn.
5. Các tọa độ sai trong FIXLOG mà POSTFIX nêu: sửa trong FIXLOG.
6. Không làm gì khác. Không đổi RQ, ngưỡng hồ sơ §8, tên hệ thống.
