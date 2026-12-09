# P7 · Kiểm khả năng lặp lại của đảo chiều theo thời điểm burst

Người phụ trách **Doan Van Tai**. Agent SMR của Codex thực hiện theo brief P7 của Codex điều phối, ngày 07/12/2026. Thiết kế được khóa trước khi tính kết quả panel P7. Bằng chứng có phạm vi là một panel FIFO tổng hợp hữu hạn.

## Câu hỏi và dự đoán

Ở cùng 68 byte, khi chỉ dịch burst và dùng đúng cùng các profile dịch cho hai split, có xuất hiện nhóm mà thêm một Edge record duyệt được một ca an toàn mà thêm một RAN record chưa duyệt, đồng thời ở một dịch chuyển khác thì RAN duyệt được và Edge chưa duyệt? Hai chứng nhân phải cùng nhóm đã ghép và đều thực sự đạt SLO.

Dự đoán trước run gồm ít nhất một nhóm đảo chiều quyết định và không có duyệt sai ở cả hai split. Nhãn `OBSERVED` yêu cầu có ít nhất một nhóm chứng nhân và kiểm kỹ thuật đạt. `NOT_OBSERVED` dùng khi có nhóm đủ điều kiện nhưng không có nhóm đảo chiều, `NOT_EVALUABLE` khi không có nhóm với ít nhất hai ca an toàn hoặc audit kỹ thuật không khớp. Tỷ lệ mô tả theo panel, với nhóm ghép làm đơn vị của kết luận. Đảo bên có cận nhỏ hơn được ghi riêng, vì có thể cả hai đều duyệt hoặc cả hai đều chưa duyệt.

## Đầu vào và các điều kiện đã thấy

P1 đã thấy một nhóm đảo chiều đúng quyết định trong 96 nhóm ghép tại 68 byte, cùng 4/96 nhóm đảo bên có cận nhỏ hơn. P4 đã thấy trần benefit thấp cho phân đoạn và dùng lại các profile P1. P7 dùng chính codec và verifier của P1, hai split 4/3 (Edge thêm một record) và 3/4 (RAN thêm một record) so với gốc mô tả 3/3. Giá trị budget, SLO, biểu diễn, kế hoạch điểm cắt và ngưỡng quyết định được giữ nguyên. Không dùng dữ liệu các lượt này để chọn các nhóm P7 sau khi đã có kết quả.

## Panel và ghép cặp

- FIFO lossless, một chiều, 10 slot phát gói và 13 slot cadence service, long tail đủ đến deadline 4 slot. Arrival ở đầu slot, service cuối slot. Gói trễ vẫn chiếm hàng đợi. Gói backlog đầu không góp mẫu số. Một slot dài 1 ms trong mô hình. Dải SLO giữ nguyên tối đa 5% gói trễ hạn. Edge token bucket giữ rate 2 packet/slot, burst 3 packet, N_min=20. Mốc cutover C=4.
- Mỗi group giữ một trong bốn vector excess nguyên, `rising=(1,2)`, `front_pair=(2,0,1)`, `back_pair=(1,0,2)`, `plateau=(1,1,1)`. Cộng vector vào nền 2 gói/slot để tạo arrival thực và profile peak. Mọi group có 23 gói thực sau khi đặt burst tại `C + alignment`, với alignment −3, −2, −1, 0, 1, 2, 3. Phần tử zero của hai pulse được giữ. Mức tận cùng còn nằm trong 10 slot. Không có D hay SLO được chọn từ giá trị realized.
- Service floor nền 3, outage bắt đầu ở C, dài 2 hoặc 4 slot với floor 0 hoặc 1. Ngay sau outage dùng một trong ba vector service recovery ba slot `fast_decay=(5,4,3)`, `slow_ramp=(3,4,5)`, `two_pulses=(5,2,5)`, rồi trở về 3. Actual service cộng một gói khi chỉ số slot chia bốn dư ba như P1. Clock thật 0 và giữ nguyên qua các dịch chuyển. Miền clock dùng {0} hoặc {−1,0,1} theo bán kính 0 hoặc 1 slot. Giữ đúng phép shift/clamp của P1. Dùng outage 2 và 4 để panel khác P1 ở service floor, không chỉ đổi ID.
- Full factorial độc lập gồm 4 burst shapes × 3 recovery shapes × 2 outage durations × 2 outage floors × 3 deadlines (2/3/4 slot) × 2 initial backlogs (0/2) × 2 clock radii (0/1) × 7 alignments. Tổng 576 nhóm và 4.032 tọa độ. Không coi các tổ hợp hoặc shift là mẫu i.i.d. Tham chiếu P1 chỉ dùng để soát freshness và chạy positive control đã biết, nằm ngoài P7.

## Phép kiểm, mẫu số và điều kiện dừng

Label an toàn lấy từ cùng packet trace cho tất cả split. Mỗi nhóm cần ít nhất hai ca an toàn để đủ điều kiện cho phân tích đảo chiều. Báo riêng số nhóm có cả hai chiều trên mẫu số đủ điều kiện và trên toàn bộ 576 nhóm. Ghi toàn bộ chứng nhân và các chiều bất đồng, các nhóm cả hai duyệt hoặc cùng chưa duyệt, độ lớn cận từng ca, số ca không đủ điều kiện, dịch vụ trễ tính bằng số gói, bảng phân tầng theo tất cả tham số và theo từng cặp shape. Offline union và best fixed trên chính panel chỉ mô tả dư địa, không phải selector. Số duyệt sai tính trên mọi ca vi phạm, duyệt đúng trên mọi ca an toàn, dùng chung mẫu số. Mọi comparison dùng 68 byte gồm cả headers.

Preflight đối chiếu ca P1 đảo chiều đã biết, arrival hợp lệ, cùng service và tổng arrivals trong mỗi nhóm, wire alignment và deadline map, holdover gói trễ, queue đủ dài, lỗi duyệt giả. So lại độc lập actual misses bằng công thức cohort và certificate bằng dựng trực tiếp closure qua các partition trên từng interval, rồi lập trình động riêng trên cohort. Bất kỳ mismatch, sai byte, sai label hoặc duyệt sai khiến đánh giá kỹ thuật không dùng được. Mã, thiết kế và các dependency được băm trước run. Ghi raw độc quyền, đóng SHA-256 trước summary, chỉ một lần sinh raw. Diagnoses tính lại trên raw đã khóa, tách khỏi primary. Không thay SLO, sửa selector hay bổ sung hình dạng để cứu dự đoán.
