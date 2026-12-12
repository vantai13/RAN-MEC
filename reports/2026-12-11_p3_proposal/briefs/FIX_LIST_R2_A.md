# Danh sách sửa vòng 2, bản A (CoToken), Claude quyết định ngày 12/12/2026

Nguồn: `review/POSTFIX.md` (Codex kiểm bản v2) và `review/numbers_v2.csv`. Sửa trên `out/THUYET_MINH.v2.keyed.md`, ghi tiếp vào `out/FIXLOG_v2.md` dưới tiêu đề "Vòng 2".

1. Mọi mục `partly` trong bảng phủ của POSTFIX (K, G1.4, G1.5, G2.1, G3.1, G3.2 và các mục partly khác): sửa phần còn thiếu đúng như POSTFIX mô tả. Gồm:
   - G1.4: cột (1) và (6) ở dòng 123 theo hồ sơ dòng 36 và 67.
   - G1.5: bỏ tên Beaver ở phần phân công nếu không có khóa trong `refs.csv`.
   - G2.1: viết rõ luật ba trạng thái của ĐK 2. Dừng khi cận trên $H_{\mathrm{ub}}-B_0<5$ điểm %. Chỉ được đi tiếp khi nghiệm khả thi $H_{\mathrm{feas}}-B_0\ge 5$ điểm % và các điều kiện khác đạt. Ở giữa hai mức là chưa kết luận, dừng và báo cáo. Ghi một câu rằng luật này theo FIX_COMMON, thay cho đề xuất cũ dùng riêng cận trên.
   - G3.1: Thuật toán 1 không lấy thời điểm bắt đầu đã qua khi chạy lại, không chia cho 0 khi không có UE đang truyền, đưa cập nhật mốc xong của $Q_{tx}$ vào mã giả.
   - G3.2: (7) không để $k$ tự do ở vế trái. Diễn đạt lịch truyền $x_r(t)$ theo cùng luật PF cho mọi chính sách M1.
2. Một giả định thiếu nhãn trong `review/numbers_v2.csv`: gắn nhãn.
3. Ba điểm dùng nguồn ngoài `dossier/` và `inputs/` mà POSTFIX nêu: dùng nguồn trong hồ sơ hoặc bỏ.
4. Không làm gì khác. Không đổi RQ, ngưỡng hồ sơ §8, tên hệ thống.
