# SYS2 follow-up · Cận thiếu hụt submit FIFO

Người phụ trách **Doan Van Tai**, 07/12/2026. Phép khám phá dùng calibration, held-out và shift SYS2 đã mở. Không thay SYS2 gate và không sinh seed mới. Hai tạo tác tham chiếu cố định 2/3 SDU mỗi opportunity, cùng lịch arrival biết trước và qTX đúng. Deadline 12 ms, trễ tối đa 5%. Chỉ số conformal theo episode, rank ceil(.95(n+1)) trên calibration và status thực nghiệm trên hai panel đã thấy. Kết quả một panel đã xem không phải xác nhận mới.

Gọi R(t) là cumulative FIFO submit của hàng tham chiếu đến hết right edge t và S(t) là số submit thật sau mốc 320 ms. R(t) có cùng qTX và chính xác arrival cohort. S(t) có thể chứa arrivals sau cohort nhưng FIFO giữ mọi rank cohort trước chúng. Chỉ những proof cutoff của arrival bucket khác rỗng đi vào hợp đồng. Đếm qTX trong rank, giữ qIF riêng khỏi Stage 1. Mọi approval sử dụng R, qTX, lịch arrival, và tham số phát trước t0. Không dùng thực đo sau t0 trong approve.

Ba họ chỉ khác điều kiện và cận.
- Deficit B. Với cutoff j+D−L, S(t)≥R(t)−B. Gói rank r có r≤R(t)−B submit đúng hạn. Chọn B bằng order statistic số thiếu hụt lớn nhất trên mọi cutoff. Tham số L cố định, khi có bất kỳ tail exception nào thì score vô hạn.
- Lag H. S(t)≥R(max(0,t−H)). Thay B bằng dịch thời gian H. Cơ chế này không phạt cả các gói đã được hệ thực phục vụ lại sau gián đoạn. Score là H nguyên nhỏ nhất, đồng thời mọi tail trong scope phải hợp lệ.
- Lag H với tail exception count J. Với các gói eligible submit trong proof cutoff có tail >L, cộng J vào số gói mà cận Stage 1 không chứng nhận. J cố định theo budget percentage của cohort là 0%, 1%, 2%, 3%, 5% cho mỗi episode. Điều kiện tail hiệu chỉnh cùng H bằng score vô hạn nếu vượt ngân sách J. Gói cũ nằm ngoài mẫu SLO, ở dưới tiền đề qIF đầy đủ của setup. Thiếu completion khi đã hết tail tính vào J. Thiếu thời gian quan sát là model invalid và fail closed.

Đánh giá: k∈{2,3} và L∈{3,5,8,10,11} ms. B quét J=0, H quét năm J. Static đối chứng SYS1 và (3,3) báo trực tiếp. Oracle hậu kiểm cho từng họ cho biết headroom hấp thụ gián đoạn, không dùng sau quyết định dự báo. Tập candidate đã khóa trước khi đọc raw cho phép định vị bottleneck của phần abstraction. Kết quả nominal tốt nhất chỉ gợi ý một candidate cho replication mới. Dự báo có thể khai thác long-stage latency và các đoạn lỗ trống ngắn, song cụm tail-10-ms có thể ăn hết ngân sách.
