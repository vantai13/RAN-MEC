# SYS4 · Giá trị của phản hồi receiver tại cutover

Doan Van Tai, 08/12/2026. Thiết kế từ nhận xét v07 do tác giả gửi. Câu hỏi giữ nguyên là khi nào receiver feedback đem lại lợi ích thực nghiệm so với chờ hết deadline của cohort cũ. Đóng băng PDF, ZIP, source và dữ liệu v07. SYS4 chỉ dùng một bản sao có thêm đo lường, kịch bản và tham chiếu oracle. Không tạo v08.

## Đối chứng và ca thử

Cùng incumbent, deadline 12 ms, SLA tối đa 5% gói trễ, cùng release, refusal, seed, đối thủ và 50 PRB trong mỗi bộ paired. Giữ logic queue threshold 2.120 B, early gate 10 kB, cap bốn RBG, competitor-fit 16 B, tối đa 44 yêu cầu, cutover 336 ms. So no lending bổ sung, fixed 348 ms, receiver event-driven zero delay, cùng mẫu polling 0/0,5/1/2/4/8 ms, mất reply và MAC-drain 0/2 ms. Zero-delay event-driven chỉ là tham chiếu latency. Polling 0 ms tách riêng 0,25 ms nhận biết. No lending bổ sung giữ chính sách incumbent của v07, trong đó vẫn có partial RBG sẵn có.

Panel 324 ca v07 chỉ dùng tái lập và phân tích dữ liệu đã thấy. Development dùng seed khác với v07, đủ 54 cấu hình mỗi EPA/EVA, một lượt trên mỗi tổ hợp, không tìm cấu hình dương rồi loại ca khác. Ngoài kịch bản gốc, mỗi panel đổi độc lập tuổi burst cũ (dịch sớm hai/bốn slot, giữ số gói), khối lượng burst cũ (giữ nguyên các mức có sẵn 0/8/32 gói) và pha burst mới (dịch ±4/8 slot, giữ độ rộng/tổng release burst). Đây là sensitivity quanh các mốc 1-ms TTI và cutover của v07, không ước tính tần suất vận hành. Báo cả cổng mở và đóng, tải cạnh tranh steady/burst, distance, profile. Exact equality trước can thiệp được đo qua traces; raw data path sau đó có thể khác.

## Thời gian và cơ hội

t_settled tái dựng từ completion thực tế và deadline gốc; dùng min(completion, deadline) theo từng ID, max theo cohort admitted pre-336, với equality được xử lý bảo thủ trong controller. Chỉ dùng hậu kiểm. t_notify là receipt, t_request là lệnh đầu, t_loan là scheduler thực cấp grant có borrowed full RBG. Đo cả count/PRB-slot được thực cấp, cùng tổng grant và PRB của hai bearer. Đo overlap theo release windows của gói mới bị trễ dưới fixed expiry. Với mỗi slot, gói cần thỏa điều kiện đã release, còn byte chưa chuyển xuống MAC dưới fixed expiry và slot chưa sau deadline. Báo thêm một cửa sổ heuristic trừ 3 ms từ deadline. Đó là cửa sổ cơ hội lý tưởng và sensitivity, không phải bằng chứng một slot đó cứu được gói trên PHY. Counterfactual cặp đôi kiểm riêng việc gói đổi nhãn và episode đổi SLA. Không dùng completion tương lai để chọn hành động runtime.

## Chi phí và correctness

Bytes message ứng dụng, độ trễ/loss mô hình, số lần receiver scan và thời gian xử lý nội bộ trong simulator (host wall time, không phải đo trên UE/RAN vật lý). So compatibility của Property 1 khi đổi clock, stale/duplicate, thiếu ID và thay data path trước loan trong audit riêng. Nếu giao thức gốc giả định một epoch và không kiểm các trường đó, ghi rõ giả định, không đổi kiến trúc hay đánh tráo proof.

## Quy tắc đánh giá

V07 giữ mọi verdict. Primary là paired compliance so expiry, giữ gói cũ và competing đo độc lập, báo wins/losses, packet misses, harms và tài nguyên cùng denominator. NARROW khi chỉ có lợi ích đo ở phạm vi hẹp hoặc dịch timing nhanh hơn, STOP đề xuất tối ưu giao thức trong workload đã kiểm nếu reference zero-delay cũng không có lợi đáng kể. Cân nhắc GO chỉ khi một regime có cơ sở thực tế được tái lập ngoài mẫu với lợi ích ứng dụng, bảo vệ các cohort và chi phí được định lượng. Thước đo của v07 giữ nguyên. Không tạo v08 trước researcher review.
