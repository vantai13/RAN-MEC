# R6 · Lựa chọn kiểm độc lập

Doan Van Tai phụ trách. Codex thực hiện theo `briefs/R6_review_X1.md`, ngày 11/12/2026. Các claim X1 đã công bố trước khi R6 bắt đầu.

- Đối chiếu tất cả mục SHA của report, khóa, input, code, output và từng bản GCP của X1. Kiểm đủ checkpoint theo khóa đã lưu, các bản bổ sung và các khóa thiết kế khả thi. Giữ cả null và khóa nằm ngoài sweep để kiểm xuất xứ.
- Tái tính từ mảng session và bảng thiết kế. Dùng công thức X1 đã khóa, seed bootstrap và 600 lượt như X1, với ghép cặp session và Wilson guard cho miss. Giữ toàn bộ lát GPU, các biến thể chính lẫn độ nhạy đã có. Đối chiếu CSV đến sai số làm tròn số thực 1e-10 và số in trong báo cáo đến đúng độ chính xác hiển thị.
- Replay V0 A030060 toàn bộ 20 seed × 4 arm từ checkpoint D3c. Replay M2 S0599 ở 64 s, tải gốc, toàn bộ 40 seed × 4 arm dưới mỗi H và S. So sánh byte các mảng dữ liệu và đếm chênh riêng cho near-low/near-high.
- Chạy lại native unit low-load 5.000.000 TB mỗi cap. Đổi seed cơ sở của fixture X1 thành 681271, cộng cap để tạo hai chuỗi. Giữ định nghĩa PASS của X1, gồm khoảng dự báo binomial 99,9%, không nới ngưỡng khi thấy số. Thêm một kiểm cơ học cho special slot với engine v2.
- Laptop, một worker cho mỗi phép replay. Lưu lệnh, log gốc, CPU-s, wall và SHA. Đọc mã và điều khoản nguồn để đánh giá mức độ; không suy ra ảnh hưởng định lượng cho các sai khác chưa chạy ablation.
