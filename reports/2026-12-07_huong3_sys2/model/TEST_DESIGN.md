# Thiết kế kiểm tra độc lập SYS2

Phụ trách Doan Van Tai. Chỉ kiểm toán hữu hạn quan hệ giữa Stage 1, Stage 2 và bound, cùng quy tắc censoring/order statistic. Dùng ticks nguyên, thư viện chuẩn Python. Script tính thời điểm submit/complete qua mô phỏng FIFO theo ID và tính cận bằng recurrence cấp số lượng tách biệt.

- Lưới Stage 1/2 dùng 3 batch, 5 right edges, Δ=4 ticks, từng batch có 0–2 SDU, từng floor là 0 hoặc 1. qTX thực và qIF thực đều duyệt 0–2. Cùng batch, arrivals ở đầu hoặc sát cuối batch. Service bằng floor hoặc thêm headroom ở các edge tùy chỉ số và qIF. Latency UE thay đổi theo ID, edge và qIF trong 0–3 ticks, kể cả bằng 0 hoặc bằng L. Cận qTX bằng thực hoặc dư 1. Sáu giá trị deadline 7/8/10/11/14/15 ticks phủ biên đúng và phần lẻ. Tiêu chí mọi ô phải có số trễ end-to-end ≤ số trễ Stage 1 ≤ cận do recurrence trả về.
- Lưới censoring dùng ingress 0–2, deadline 1–5, stop horizon 0–8 và completion hợp lệ từ ingress đến tick 13 hoặc không bao giờ hoàn tất. Nhãn `[known miss, known miss or unknown]` phải bao true miss của mọi continuation.
- Lưới hạng conformal duyệt multisets điểm `{−1, 0, 1, +∞}`, số calibration `2/4/5`, `δ=1/5,1/3,1/2`. Lần lượt đặt từng phần tử làm test. Tiêu chí tỷ lệ vi phạm nghiêm ngặt `score > cutoff` ≤ δ trên từng multiset. Cutoff vô hạn luôn là abstention ở cấp quyết định.
- Phản ví dụ phải nhận diện service ở left edge và clipping sai khi d=0, initial qTX khai thiếu, prefix tail bị censor, HARQ copy và partial head, initial qIF khai thiếu, service kết thúc trước right edge bắt buộc.

Dự báo trước khi chạy là các bất biến và phản ví dụ đúng theo thiết kế. Đây là test kỹ thuật, phạm vi chỉ gồm lưới nêu trên.
