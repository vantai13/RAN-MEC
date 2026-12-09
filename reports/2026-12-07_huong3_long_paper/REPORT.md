# Long paper RAN–MEC và kết quả vòng hai

Người phụ trách **Doan Van Tai**. Codex thực hiện ngày 07/12/2026 theo yêu cầu mở rộng hướng 3. [Bản thảo long paper](/home/vantai/brainstorm_idea-h3-paper/LONG_PAPER.pdf) · [Thiết kế](DESIGN.md) · [Đăng ký trước tập đánh giá](HOLDOUT.md)

## Quyết định khoa học

Giữ bài toán **kiểm trước cutover bằng dữ liệu biên giới hạn byte**. Chuyển phương án nghiên cứu từ mốc pha cố định sang đường bao có cả thông tin thời gian cục bộ và cận burst tích lũy, và giữ multi-bucket làm đối chứng chính. Trên 648 ca tổng hợp seed mới, cùng 64 byte và 8 ms, hybrid duyệt đúng **322/550** còn multi-bucket duyệt đúng **309/550**. Chênh **+2,36 điểm phần trăm**, dưới ngưỡng 5 điểm đã ghi trước. Xếp hạng trong panel ủng hộ chuyển sang interface có cận tích lũy. Quy mô chênh với multi-bucket chưa đủ để làm claim chính về ưu thế lớn. Dữ liệu hiện hành thích hợp cho bản thảo nghiên cứu cơ chế. [Kết quả phân bổ đã khóa](holdout_allocation.json)

## Việc đã thử và kết quả

| Phép thử | Phạm vi và số đo |
|---|---|
| Kiểm cơ học | FIFO nhỏ với 11.673 lịch arrival khả thi qua vét cạn, phép đóng interval và các bất biến kỹ thuật trong engine. |
| Khám phá | 324 ca, seed 71620261. Slot, segment, multi-bucket, hybrid. Thêm phép đóng chung và biến thể hybrid có tổng theo đoạn. Cả hai hybrid bằng nhau về duyệt đúng ở điểm chính. |
| Tuning cùng ngân sách | Thử cả 3 cách phân chia 6 record giữa hai miền cho mọi codec trên 324 ca đã thấy. Ở 64 byte/8 ms, hybrid đổi 3/3 sang 2/4 tăng 216 lên 233, multi-bucket tăng 212 lên 228. Chọn trước khi sinh tập đánh giá. |
| Tập đánh giá | 648 ca, seed 71620262, mốc chuyển thay đổi, phạm vi bucket khác và dao động service floor. 550 ca đạt SLO và 98 ca vi phạm tại 8 ms. |
| Kiểm TCP | 12 case ID đã định trước. 4.485 gói thuộc các phiên mới cộng 43 gói backlog được chuyển qua TCP loopback với đủ sequence ID. Kết quả đối chiếu khớp 421 gói trễ trên đồng hồ logic. |

Trong lần chạy khám phá đầu, một assert cho thấy cận segment đã có thể suy thêm từ phân hoạch, còn tham chiếu thô chưa có phép đóng đó. Dừng khi chưa có case đầu ra, lưu file thất bại, rồi sửa tham chiếu bằng phép đóng và chạy lại **khám phá**. Vòng tiếp theo dùng phép đóng cho mọi codec, và so thêm phân bổ byte hai miền. Chỉ sau các bước đó mới khóa tập đánh giá. [Khóa](holdout.lock.json) · [Lựa chọn phân bổ](selection.json) · [Kết quả discovery](explore_allocation.json)

## Kết quả chính trên tập mới

| Phương pháp | Record edge/RAN | Duyệt đúng trên 550 ca an toàn | Duyệt sai trên 98 ca vi phạm | Chưa đủ căn cứ trên 648 ca |
|---|---:|---:|---:|---:|
| Chia thích nghi với đỉnh từng slot | 3/3 | 38 · 6,91% | 0 | 610 |
| Cận theo tổng đoạn | 3/3 | 64 · 11,64% | 0 | 584 |
| Nhiều token bucket | 2/4 | 309 · 56,18% | 0 | 339 |
| Hybrid cận burst và đỉnh địa phương | 2/4 | 322 · 58,55% | 0 | 326 |
| Hybrid có tổng đoạn | 2/4 | 322 · 58,55% | 0 | 326 |

Ghép cặp cho thấy 309 ca cùng duyệt, 13 ca chỉ hybrid duyệt và 228 ca cùng chưa đủ căn cứ trên tập an toàn. Trong 13 ca, 7 ở họ service đổi trễ, 3 ở họ dao động, 2 khớp mốc và 1 có burst ngắn. Chuyển một record từ edge sang RAN giúp hybrid tăng 281 lên 322 và multi-bucket tăng 272 lên 309 so với chia đều 3/3 trên holdout. Phần tăng từ phân bổ thông tin vì vậy lớn hơn chênh giữa hai giao diện arrival. Full predictive hợp lệ duyệt 488/550. [Chấm ghép cặp](audit.json) · [Tổng hợp độ nhạy](holdout_summary.json)

Tắt cận tích lũy ở chính thông điệp hybrid chia 3/3 còn 11/550, so với 281/550 khi dùng đủ thông tin. Giữ cận tích lũy và bỏ quy hoạch phân hoạch vẫn duyệt 281/550, dù tổng excess-miss bound trên các ca tăng từ 68.657 lên 107.872 gói. Ở deadline 4 ms, multi-bucket duyệt nhiều hơn hybrid tại 80 và 96 byte. Tại 8 và 12 ms, hybrid hơn nhẹ ở ba mức ngân sách đối xứng đã kiểm. Điều đó xác định lợi ích chính đến từ việc giữ ràng buộc nhiều slot, còn cải thiện độ chặt không nhất thiết đổi quyết định ở ngưỡng SLO đang xét. [Bảng số liệu tái tạo](/home/vantai/brainstorm_idea-h3-paper/NUMBERS.md)

## Chạy, kiểm và tái lập

- Chạy `python3 -B experiment.py selfcheck`, `python3 -B experiment.py run explore`, rồi chạy `experiment_v2.py` cho vòng khám phá có phép đóng chung. Dùng `python3 -B allocate.py explore` để so phân bổ và ghi `selection.json`.
- Sau khóa, chạy `python3 -B experiment_v2.py run holdout`, `sha256sum -c holdout.sha256`, `python3 -B experiment_v2.py summarize holdout` và `python3 -B allocate.py holdout`. Thời gian wall-clock sinh tập giữ lại 77,01 giây, tái chấm theo cấu hình phân bổ đã chọn 26,57 giây trên máy local.
- `python3 -B audit.py` tái tính 1.944 nhãn theo lịch FIFO từng gói, đối chiếu 787.320 trường CSV và tính độc lập lại 144 cận từ wire. Không phát hiện lệch. `python3 -B tcp_replay.py` chạy qua hai replica và một receiver trên TCP loopback thật. Cả 12 ca logic khớp.
- `python3 ledger.py` trong thư mục paper kiểm số headline, bảng độ nhạy và replay TCP. Hình và bảng có artifact gốc. [Mã đánh giá](experiment_v2.py) · [Mã chọn phân bổ](allocate.py) · [Audit](audit.py) · [Mã TCP](tcp_replay.py)

Raw giữ nguyên tại [holdout.jsonl](holdout.jsonl). Bảng ca và log ở [holdout_scores.csv](holdout_scores.csv), [holdout_allocation.jsonl](holdout_allocation.jsonl), [holdout_summary.log](holdout_summary.log), [audit.log](audit.log) và [tcp_replay.json](tcp_replay.json).

## Điều kiện để mở đánh giá RAN thực

Số duyệt sai bằng 0 trong panel có điều kiện trên giới hạn tải và phục vụ đã được bảo đảm bởi trình sinh. TCP replay cung cấp tích hợp ứng dụng và trình tự gói. Nó dùng lịch phục vụ tổng hợp và đồng hồ logic, nên không đo khả năng chuỗi RAN đáp ứng cận đã khai báo. Việc còn thiếu để phát triển thành submission là dữ liệu/thử nghiệm RAN–MEC độc lập có log chung packet ID, thời điểm áp cutover, backlog đầu kỳ và service khi backlogged. Kết quả hiện tại chỉ ra ưu tiên đo chất lượng cận service và trade-off phân bổ byte trước khi thêm thuật toán phức tạp. [Rà dữ liệu đã có](../2026-12-07_huong3_feasibility/DATA_AUDIT.md)
