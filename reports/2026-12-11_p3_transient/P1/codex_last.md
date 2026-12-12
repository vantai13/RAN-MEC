Đã hoàn thành **P1 Part A và Part B**. [Báo cáo tiếng Việt](/home/vantai/brainstorm_idea/r2/reports/2026-12-11_p3_transient/P1/REPORT.md)

### Kết quả chính

Ở **30 FPS, trần 8 Mbps, deadline UL 100 ms**:

| Recording | A fixed rate | B bỏ frame quá tuổi | R1 dẫn đầu | C / C+ | Gap B→C thu hồi, CI 95% |
|---|---:|---:|---:|---:|---:|
| T-Mobile driving, 54.966 frame | 3,495% | 3,076% | 2,052% | 1,274% / 1,255% | 56,81% [33,46%; 85,48%] |
| T-Mobile weak-signal, 26.726 frame | 21,552% | 8,991% | 2,679% | 0,572% / 0,572% | 74,98% [56,51%; 92,84%] |

R1 giảm miss nhưng quality goodput giảm từ **7,754 xuống 1,961 Mbps** ở driving và từ **7,281 xuống 1,948 Mbps** ở weak-signal. C+ cứu thêm **10 frame** ở driving và **1 frame** ở Verizon stationary-good, với lần lượt **7** và **1** lượt gửi trễ để giữ epoch. CI mô tả biến thiên trong từng recording. [Số liệu Part A](/home/vantai/papers/r2/p3tr/P1/raw/a_metrics.csv)

Ở **GPU load 0,8**, khi UE driving gửi mọi frame, externality trên UE tốt giảm từ **+4,165 điểm phần trăm** với FIFO xuống **+1,100 điểm phần trăm** với SMEC-style EDF. Cả **60/60** tổ hợp vẫn có CI externality trên 0 trong replay. Phép đo khi thêm UE bao gồm cả phần tăng tải GPU. EDF dùng dự báo trung bình 10 job theo cấu hình đã khóa. Bản SMEC đầy đủ dùng median và CUDA tiers vẫn ở trạng thái **NOT RUN**. [Số liệu Part B](/home/vantai/papers/r2/p3tr/P1/raw/b_metrics.csv)

### Đã chạy và kiểm chứng

- **PASS** `bash build.sh`, `./test_t0`, `./test_p1 inputs/test.down.txt` và `python3 -I edge.py --test`. Đối chiếu **60/60** ô A/B/C với T0 và **200/200** phép so C/C+ bằng vét cạn.
- **PASS** `python3 -I analyze.py` và `python3 -I verify.py`. Đếm lại **4.379.127 dòng frame GPU** trong **720 ô ghép cặp**. SHA-256 khớp cho báo cáo, khóa `CHOICES.md` và dữ liệu lưu.
- Chạy lại bốn ô R3 sau khi sửa phép chặn packet spacing theo Salsify. Miss driving **5.089 → 17.285**, weak-signal **6.659 → 6.158**. Giữ cả hai phiên bản. Danh sách policy được chọn khớp từng byte, nên dùng lại raw sensitivity và GPU. [Hồ sơ sửa R3](/home/vantai/brainstorm_idea/r2/reports/2026-12-11_p3_transient/P1/RESUME.md)
- Tổng thời gian các bước có log là **594,23 CPU-s / 439,58 wall-s**. Lượt tiếp tục dùng **162,35 CPU-s / 152,41 wall-s**. [Log và thời gian](/home/vantai/papers/r2/p3tr/P1/logs)

Các lỗi lịch sử đã xử lý và giữ log gồm `R9/REVIEW.md: FAILED`, `sha256sum: WARNING: 1 computed checksum did NOT match`, `what():  heavy or light trace has insufficient support` và `RuntimeError: tmobile-driving__30-8-100__A-online@heavy: exit 1: unknown policy: A-online@heavy`.

[Mã replay](/home/vantai/papers/r2/p3tr/P1/p1.cpp) · [Mã mô phỏng GPU](/home/vantai/papers/r2/p3tr/P1/edge.py) · [Cấu hình thí nghiệm](/home/vantai/papers/r2/p3tr/P1/raw/b_config.csv) · [Manifest raw](/home/vantai/papers/r2/p3tr/P1/raw/SHA256SUMS)

Phép đo tiếp theo là ghi đồng bộ UL và hàng GPU trong nhiều phiên hai UE, rồi so các lượt có và ít burst ở cùng tải GPU để định lượng phần externality do burst.