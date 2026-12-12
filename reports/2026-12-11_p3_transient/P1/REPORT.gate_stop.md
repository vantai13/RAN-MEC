# P1 · Dừng tại bước kiểm tra oracle

**Người phụ trách** Doan Van Tai. Báo cáo kỹ thuật có hỗ trợ của Codex ngày 11/12/2026 theo `briefs/COMMON.md` và `briefs/P1_policies_gap.md`.

**Trạng thái: STOPPED.** Brief quy định dừng trước khi tính kết quả P1 nếu R9 ghi `MISMATCH` ở phần 2 hoặc phần 3. `R9/REVIEW.md` xuất hiện trong lúc chờ và ghi hai mục `MISMATCH` ở phần 3. Part A và Part B đều có trạng thái **NOT RUN**. [Brief P1](../briefs/P1_policies_gap.md) · [R9 §3](../R9/REVIEW.md#3-oracle) · [Log điều kiện dừng](gate.final.log)

## Kết quả độc lập từ R9

| Phép kiểm | Kết quả R9 |
| --- | --- |
| Hai bản replay với A, 30 FPS, 2 và 8 Mbps, D = 100 ms | Khớp 43.200/43.200 timestamp trên sáu đoạn dài 120 s sau khi dùng cùng cách làm tròn. Với B, tỷ lệ miss khớp trong bốn ô được kiểm và timestamp vẫn chênh ở ba ô do cách xử lý hết hạn. |
| C trong miền lịch T0 đã khóa | DP độc lập khớp 100/100 ca tổng hợp, seed 20261211. C đạt điểm ít nhất bằng A và B ở 144/144 ô của T0. |
| C trên toàn miền chọn rung hoặc bỏ từng frame | Cho phép gửi frame trễ tăng số frame đúng hạn ở 8/100 ca tổng hợp. Thêm 1/100 ca tăng tổng rung với cùng số frame đúng hạn. Ba đoạn thật ngắn cho cùng nghiệm giữa hai miền. |
| Phản ví dụ xác định, D = 100 ms | A, B và C của T0 đều có 0/6 frame đúng hạn. Gửi ở rung 2 Mbps tại frame 0 và 2 và bỏ bốn frame còn lại cho 1/6 đúng hạn. Frame 0 về trễ ở 101 ms, giữ epoch active. Frame 2 phát ở 66 ms và cũng về ở 101 ms, trong hạn. |

C của T0 tối ưu trong miền lịch đã khóa. Miền đó chỉ cho DP nhận những frame kịp hạn và bổ sung nguyên lịch A và B. Phản ví dụ cho thấy mở rộng miền tới mọi dãy chọn rung hoặc bỏ từng frame có thể cho điểm cao hơn. R9 ghi nguyên văn `MISMATCH với cách hiểu cận trên toàn miền` và `MISMATCH toàn miền`. [R9 §2–3](../R9/REVIEW.md#2-hai-hiện-thực-replay-và-độ-nhạy-f) · [Đối chiếu DP và phản ví dụ](/home/vantai/papers/r2/p3tr/R9/raw/oracle.json)

## Độ phủ và trạng thái P1

| Phần | Đầu vào theo brief | Độ phủ thực hiện |
| --- | --- | --- |
| A · Uplink | Bốn recording CellReplay. T-Mobile driving và weak-signal là hai trace test. T-Mobile và Verizon stationary-good là hai đối chứng. Repo GPL-3.0. Giấy phép riêng của ZIP chưa được xác nhận. | 0/4 recording được replay ở P1. Chưa có bảng policy, CI bootstrap 30 s hoặc 120 s, phân rã chênh lệch với C hay phân loại frame trễ. |
| B · Uplink và GPU | Hai regime di động T-Mobile và các trace stationary-good. Hồ sơ SMEC AR Dallas trong T1 có 7.200 mẫu từ bốn log, gồm mẫu khởi động. T1 ghi giấy phép artifact Apache-2.0. | 0/3 mức tải GPU được chạy. Chưa lọc mẫu khởi động hoặc đo externality, burst hay priority inversion. |

Nguồn và dữ liệu được đối chiếu qua T0, T1, K2 và R10. Folder báo cáo P1 có `codex_last.md` rỗng từ lượt trước. Folder mã P1 rỗng và không có `CLAUDE_NOTE.md` tại thời điểm kiểm. [T0 kiểm kê](../T0/REPORT.md#kiểm-kê-và-cách-đo) · [T1 kiểm kê](../T1/REPORT.md) · [K2](../K2/TABLE.md) · [R10](../R10/REVIEW.md) · [Hồ sơ SMEC](/home/vantai/papers/r2/p3tr/T1/raw/smec/profile.json)

## Lệnh và thời gian

- Đọc brief và hồ sơ bằng `cat` và `sed`. Kiểm trạng thái tệp bằng `test -f` và `ls`. Lệnh dò định kỳ thấy tệp tại 15:12:32 giờ Việt Nam. Trích hai hàng `MISMATCH` trong §3 bằng `awk` và lưu SHA-256 của hai brief và báo cáo R9 bằng `sha256sum`. Hai lần gom bằng chứng đều exit 0, tổng **0,00 CPU-s và 0,02 s tường** ở độ phân giải của `/usr/bin/time`. [Log đầu](gate.log) · [Thời gian lượt đầu](gate.time) · [Log cuối](gate.final.log) · [Thời gian lượt cuối](gate.final.time)
- Lượt kiểm SHA-256 theo log đầu gặp `R9/REVIEW.md: FAILED` và `sha256sum: WARNING: 1 computed checksum did NOT match` khi R9 cập nhật tệp. Đọc lại bản mới xác nhận hai hàng `MISMATCH`. `sha256sum -c SHA256SUMS` trong thư mục R9 đạt 4/4 mục. [Log kiểm bản R9 cuối](gate.final.log)
- Thời gian chạy test, replay và simulation của P1 là **0 CPU-s và 0 s tường** vì bước kiểm tra dừng trước thực nghiệm. Kiểm oracle độc lập đã chạy ở R9, với **4,34 CPU-s và 3,98 s tường** theo log R9. [Thời gian oracle R9](/home/vantai/papers/r2/p3tr/R9/raw/oracle.time)
- Đầu ra P1 gồm báo cáo, log, thời gian kiểm điều kiện dừng và manifest. P1 chưa tạo mã, cấu hình hoặc khóa `CHOICES.md`, CSV/JSON kết quả, biểu đồ hay log GCP. [SHA256SUMS](SHA256SUMS)

**Phép đo tiếp theo.** Trên cùng các ca đối chiếu R9, đo lại mức tối ưu của C khi miền quyết định cho phép frame trễ giữ epoch active và dùng vét cạn độc lập làm chuẩn. Đây là phép kiểm trực tiếp điều kiện cần để mở lại P1.

**Câu hỏi đọc lại.** Vì sao một frame đã chắc chắn trễ vẫn có thể làm tăng số frame đúng hạn trong replay này?
