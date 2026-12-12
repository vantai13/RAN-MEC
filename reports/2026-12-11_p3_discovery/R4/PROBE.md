# Probe hậu kiểm R4

Doan Van Tai phụ trách. Codex thực hiện ngày 11/12/2026 theo brief R4.

So near 4/8 Mbps ở S0599 và S0959, 40 session ghép cặp với đúng seed 64 s của từng ID (role 6417531). Cùng seed giữa mọi biến thể. So baseline cohort 64 s với tiền tố 4 s của nó và với phiên dừng ở 4 s. Đo theo giây phát frame, kể từ lúc app bắt đầu và so cả mốc bắt đầu cohort. Kiểm các cặp kết quả theo CI bootstrap session 95% và kiểm đếm frame theo checkpoint gốc. Đối chiếu tải offered UL đo được, tỷ lệ PRB thực cấp, số frame vào GPU, công việc GPU và thời gian chờ để tìm nguồn đảo dấu.

- Warm-up mọi nguồn 8 s và warm-up nền riêng 8 s với app chỉ chạy 1 s trước cohort.
- Duy trì nguồn nền qua drain 10 s, app vẫn dừng ở cuối cohort. Dùng phép thử này cả ở cửa sổ 4 s và 64 s.
- Bỏ chờ SR/BSR và lỗi HARQ của app UL trong đúng giây đầu kể từ lúc app chạy, vẫn lấy số ngẫu nhiên HARQ như cũ.
- Hạ GPU nền đồng thời ở cả hai arm từ 30 xuống 15 job/s để kiểm vai trò của GPU gần quá tải. Giữ các thành phần radio.

Đây là probe cơ chế trên chính hai regime đã chọn sau sweep. Mức tải UL đo được chuẩn hóa theo 0,9 × tổng TBS full-band theo MCS của UE ứng dụng trong các slot thực, cùng quy ước haircut 0,9 của D3b. Với toàn cell, đây là một mẫu số quy đổi theo kênh UE ứng dụng. Tỷ lệ PRB thực cấp được lưu riêng. Chạy nối tiếp trên laptop, giới hạn 18 phút wall cho lần chạy chính.
