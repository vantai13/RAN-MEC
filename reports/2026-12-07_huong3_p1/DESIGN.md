# P1 · Kiểm độ chặt của certificate và giá trị thông tin

Người phụ trách **Doan Van Tai**. Codex soạn ngày 07/12/2026 từ mục 21 trong nhận xét tác giả bổ sung. Đây là thí nghiệm khám phá Phase 1–2, với hai mục tiêu là xác minh oracle và tìm cơ chế có thể kiểm lại trên panel khác. Giữ nguyên câu hỏi lõi, contract, byte accounting, dữ liệu đã công bố và tiêu chí của bản letter. Mọi kết quả P1 dùng một panel mới, có nhãn khám phá.

## Baseline đã thấy

Đóng dấu bản Letter v2, bản dài 12 trang, file raw 648 ca, mã verifier và kết quả phân bổ. Ở điều kiện gốc 64 byte/8 ms, split hybrid tốt nhất và hợp các split theo từng ca cùng đạt 322/550. Multiple buckets là 309/550 và 313/550. Dùng hai số chênh 0 và 4 làm baseline hậu kiểm, không dùng làm dự đoán chung về panel P1.

## Oracle đầy đủ

Mô hình FIFO lossless từng slot, arrival đầu slot, service trong slot, các gói trễ tiếp tục chiếm chỗ. Giữ một offset trong mỗi episode. Cố định arrival trace và offset, số gói trễ không giảm khi nâng initial backlog, và không tăng khi nâng capacity ở bất kỳ slot nào. Theo thứ tự FIFO, số packet đã rời hàng đợi đến từng cutoff đơn điệu theo năng lực phục vụ. Vì vậy với contract độc lập theo miền hiện tại, cực đại đạt ở q_max và floor đúng theo offset. Vét cạn các vector arrivals nguyên thỏa tất cả interval bounds và N ≥ N_min, rồi so qua mọi offset bằng một bộ mô phỏng packet độc lập. Chấm cả max số gói trễ và max tỷ lệ trễ dùng N của chính trace. Hai cực đại có thể thuộc hai trace khác nhau. Dùng chain M_actual ≤ M_worst ≤ U_full ≤ U_compact để phân rã slack theo gói; kiểm nhãn exact robust bằng max tỷ lệ riêng.

## Panel temporal alignment

- 10 slot arrival và 13 slot service, mỗi slot 1 ms theo đơn vị mô hình. Vị trí outage bắt đầu tại slot 4 (đánh số từ 0). Offset burst so với đầu outage từ −3 đến +3. Phần còn lại của mỗi bộ ghép giống hệt nhau khi dịch burst.
- Background arrival thực 2 packet/slot, burst dài 1 hoặc 2 slot có packet (4) hoặc (4, 3). Peak nền 2 và peak burst 4. Contract token bucket r=2 packet/slot, b=3 packet, N_min=20. Chỉ thay vị trí burst, tổng đến thực là 22 hoặc 23 theo độ dài.
- Service floor nền 3 packet/slot, giảm còn 0 hoặc 1 trong 1 hoặc 3 slot, sau đó hai slot recovery có floor 5. Service thực cộng 1 ở mọi slot có chỉ số chia 4 dư 3. Clock thực bằng 0 cho mọi cặp; tập lệch công bố là {0} hoặc {−1, 0, 1}; kéo dài floor bằng giá trị tại đầu/cuối như mô hình gốc.
- Deadline 2, 3 và 4 slot; backlog đầu thực và q_max bằng 0 hoặc 2. Mục tiêu miss ≤5% giữ nguyên. Toàn bộ 672 episode-coordinate được chấm, không lấy mẫu ngẫu nhiên hoặc bỏ cell. Không dùng cấu hình này để suy cho RAN thật.
- Codec hybrid dùng lại quy tắc plan-and-encode cũ. Hai miền biết mốc lịch slot 4 để phá hòa cho phân đoạn. Quyền truy cập peak/service profile vẫn ở miền tương ứng. Cộng đúng 20 byte/miền và 4 byte/record, không gửi thêm query hoặc feature.

## So sánh và cách đọc

- Các split 2/2 tại 56 byte, 3/2 và 2/3 tại 60 byte, 4/2, 3/3 và 2/4 tại 64 byte. Giá trị biên số gói của Edge hoặc RAN so với cùng gốc 2/2. Giá trị quyết định ghi số đổi approve/abstain theo cả hai chiều, cùng ngưỡng số nguyên floor(N_min/20). Profile tối ưu slack có thể repartition khi thêm record, nên biên gốc được báo có dấu. Lấy min giữa bound trước và sau chỉ là chẩn đoán nested theo ngân sách tối đa.
- So cùng budget và deadline khi đếm headroom. Mỗi nhóm có max fixed tính trên chính các ca đó, offline union trên các split hợp lệ cùng byte và mọi mẫu số. Báo gộp và phân theo deadline/clock uncertainty, kể cả nhóm không có cơ hội.
- Phân tích temporal alignment bằng nhóm có cùng tất cả yếu tố khác. Thử xem tổng đến và tổng service thực bất biến theo lượt dịch, rồi đếm nhóm thay đổi miss, compliance hoặc bên có marginal value lớn hơn. Ties ghi riêng.
- Phân tích H2 trên các ca compliant mà gốc 2/2 abstain. Dùng bins theo true headroom [0, 2.5 pp) và [2.5, 5 pp] và theo certificate excess 1, 2–3, ≥4 gói. Báo số được duyệt thêm trên đúng mẫu số từng bin cùng độ lớn bound improvement. Biên vượt ngưỡng là điều kiện toán học, không được xem tương quan tất yếu đó là xác nhận H2.
- Mọi trả lời ở mức khám phá. H1 và H2 cần điều kiện chưa dùng để kiểm xác nhận. Tách kết quả gốc tham chiếu với số liệu P1. Các bước algorithm, radio, testbed và bản journal tiếp theo phụ thuộc phát hiện thực chứng.

## Dự kiến trước khi tính

Timing có thể đổi miss với tổng bất biến. Có khả năng ưu tiên Edge và RAN thay đổi theo alignment hoặc deadline, đồng thời dịch vụ thêm chi tiết có thể thắng ở cả một nhóm. Không dự đoán tỷ lệ thành công hoặc dạng biên. Nếu offline union sát best fixed, giữ fixed làm đối chứng chính và tách câu hỏi decision-aware segmentation khỏi đếm số record.
