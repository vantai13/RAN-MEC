# Quan điểm của Claude cho vòng 3, khóa trước khi đọc phản biện G2 (09/12/2026, 00:55)

Người viết Claude. Tác giả chưa đọc. Băm SHA-256 trong `logs/claude_view.sha256`.

## Đọc kết quả vòng 2
- R2B KILL và R2C KILL. Không đề xuất làm tiếp hai hướng này.
- R2A là tín hiệu lớn nhất từ đầu vòng lặp nhưng hẹp. Ở UMa, 50 MB qua 1 Gb/s, giữ handover theo độ sẵn sàng của edge thắng incumbent 6 tới 20 frame mỗi cutover và thắng đồng bộ tĩnh kiểu Ngo (B3S) 8 tới 23 frame ở 7/10 loss cell. Ngoài vùng copy dài, gain gần 0 hoặc âm.
- Phân tích hậu kiểm trên seed 28000 (`R2A_coupling/results/claude_gcp2_methods_scored/claude_oracle_vs_method.txt`): ở cặp có headroom lớn, oracle giữ handover lâu hơn phương pháp (trung bình 189 so với 126 ms ở 50 MB, 1 Gb/s), và phương pháp dừng vì `wait_cap` ở 199/343 cặp. Đòn bẩy là thời gian giữ UE trên cell A, giới hạn bởi an toàn radio. Phần thua luật chủ yếu do đối thủ trên cell A mất airtime, do copy tăng và do r nhỏ.
- UMi và bốn đối thủ gần như không có seed đạt tải. Đây là hạn chế của định nghĩa tải, chưa phải bằng chứng về phương pháp.

## Đề xuất vòng 3 (một job chính, Claude tự làm vì Codex hết credit)
1. **R3A, giữ handover theo độ sẵn sàng có ngân sách airtime cho đối thủ.** Thay `wait_cap` cố định bằng điều kiện dừng theo radio và theo chi phí cho đối thủ. Giữ handover khi còn an toàn radio và khi tỷ lệ capacity của UE trên cell A so với cell B chưa xuống dưới ngưỡng ρ. Chọn knob trên train bằng cách tối đa frame đúng hạn với ràng buộc đối thủ không giảm quá 1 pp so với incumbent trên train. Dự đoán cơ chế: gain tăng theo thời gian copy (S/BW) và theo X, chi phí đối thủ giảm khi ρ tăng.
2. **Đo trên seed explore mới chưa dùng**, giữ train 18000–18009, không dùng 68000–68999. Baseline giữ nguyên lưới và cách tune của vòng 2, thêm M_SAFE vòng 2 làm ablation.
3. **Kiểm độ nhạy định nghĩa tải** (tải theo capacity trung bình của cell thay cho MCS của UE ở mép cell) chỉ như phép kiểm phụ, áp cho mọi arm, báo riêng.

## Điều kiện dừng
Nếu R3A trên seed mới không đạt luật §5 ở vùng copy dài (S/BW ít nhất 80 ms) hoặc không giữ được đối thủ trong 1 pp, Claude coi hướng giữ handover là REFORM hẹp cuối cùng. Khi đó Claude báo tác giả rằng vùng RAN–MEC trong mô hình này chỉ còn đòn bẩy ở trạng thái lớn, rồi chờ tác giả chọn.
