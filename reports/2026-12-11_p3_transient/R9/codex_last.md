Đã hoàn thành [review độc lập R9](/home/vantai/brainstorm_idea/r2/reports/2026-12-11_p3_transient/R9/REVIEW.md). **Kết quả hỗ trợ tiền đề trong replay. Tỷ lệ frame trễ trên ứng dụng chạy thực tế vẫn cần đo trực tiếp.**

| Trace, 8 Mbps, 30 FPS, D = 100 ms | C₁₀₀ < 8 Mbps | Fixed rate | Bỏ frame quá tuổi | Oracle T0 |
|---|---:|---:|---:|---:|
| T-Mobile driving | 4,207% | 3,495% | 3,076% | 1,274% |
| T-Mobile weak-signal | 14,724% | 21,552% | 8,991% | 0,572% |
| Verizon walking | 0,002% | 0,005% | 0,005% | 0,003% |

- **Replay:** T0 và T1 cho cùng số miss ở **16/16 cấu hình** kiểm tra trên các đoạn 120 giây. Timestamp từng frame lệch tối đa **36 ms**. Đổi Verizon sang F = 7 ms làm tỷ lệ miss thay đổi tối đa **0,041861 điểm phần trăm**.
- **Oracle:** C đạt ít nhất điểm A/B ở **144/144 ô**. DP độc lập khớp miền T0 đã khóa. Khi cho phép gửi frame trễ để giữ epoch active, **8/100 ca tổng hợp** có thêm frame đúng hạn. Vì vậy C chỉ nên được gọi là benchmark hindsight trong miền lịch đã khóa.
- **Toàn vẹn:** Xác minh **465/465 mục GCP** và **144/144 shard interval**, không thiếu hay trùng ô. Manifest lịch sử còn `run_shards.py: FAILED`, `raw/replay.csv: FAILED` và `raw/replay_summary.csv: FAILED`. Tệp khóa R9 ban đầu nằm ở thư mục cha, đã được chuyển vào đúng thư mục với SHA-256 và mtime giữ nguyên.

Các lượt kiểm chạy bằng `g++`, `python3 -I -B` và `sha256sum -c`. **5/5 test PASS**. Tổng **99,97 CPU-s**, **97,51 giây tường cộng theo lệnh**, và **13 phút 46 giây** từ lúc khởi tạo scratch đến khi đóng gói. [Mã, CSV, JSON và log](/home/vantai/papers/r2/p3tr/R9/) · [SHA256SUMS](/home/vantai/papers/r2/p3tr/R9/SHA256SUMS)

Phép đo tiếp theo là thu timestamp phát–nhận video 8 Mbps, 30 FPS cùng log UL qua nhiều phiên driving có đoạn tín hiệu yếu, rồi đối chiếu miss thực với replay ở D = 100 ms.