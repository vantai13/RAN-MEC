# INSIGHTS · 08/12/2026
Doan Van Tai, Paper 3.

- [L] Ghép quyết định route và radio thật là khả thi ở native ns-3. Ở cùng bearer, thay mốc route trong tám ms không đổi nhãn 54/54. Cần phân biệt thực thi thành công với giá trị của quyết định.
- [L] Per-packet harm ở UE nền vẫn có thể xuất hiện khi tổng miss giảm và TBS ước tính vừa qTX. Fit bảo vệ aggregate, còn tail cần kiểm theo clock app.
- [L] t332 qua pre-320 deadline, vẫn nằm trong deadline của nhiều gói trước switch 336. Ranh giới cohort giải thích EPA pass và EVA fail. Đợi t348 protection tốt hơn trên EVA đã thấy nhưng giảm hầu hết gain.
- [J] Tách nguyên nhân bằng đối chứng timing, dedicated loan budget, trạng thái backlog đối thủ và điều kiện kiểm. Kết quả blind workload burst là minh họa abstention trong miền hết headroom, chưa phải kiểm matched actual PRB.
