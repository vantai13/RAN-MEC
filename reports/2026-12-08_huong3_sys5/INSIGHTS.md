# Bài học SYS5 · 08/12/2026

- [L] Đo headroom trên cùng tập kế hoạch khả thi trước khi phát triển controller. Trong phép thử 12 ms, mọi mốc trong cả hai cấu hình radio có cùng nhãn SLA trên 72 ca dị thể. Oracle từng ca giảm 33/5.897 misses so với baseline theo profile/kênh, đồng thời có hai ID gói cũ thành trễ.
- [L] Timestamp app release trước compute phải giữ nguyên khi candidate đổi replica. Cần chạy lại hàng đợi compute, egress và RAN theo candidate để giữ tác động của mốc chuyển.
- [L] Dữ liệu từ bài gần nhất có thể cho thấy sự sai khác về workload. SMEC AR công bố 100 ms và có 28.784/28.784 mẫu inference ổn định quá 12 ms. Giữ phạm vi phân tích và không ghép trace khác clock thành một so sánh paired.
