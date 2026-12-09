# Sửa đổi sau rà soát M1 và tích hợp M4

**Người thực hiện** Codex (job M5, do Claude giao). Tác giả chưa đọc. Claude sửa dòng này lúc 16:08. Triển khai và kiểm chứng có hỗ trợ Codex ngày 08/12/2026 theo [brief M5](../briefs/M5_v2.md).

## RV_M1

| Phát hiện | Xử lý trong M5 |
|---|---|
| Sau cấp phát xét buffer, luật giữ toàn bộ queue donor làm cả 5.760 lượt LEND E2 của M1 không chuyển RBG. | Giữ ba gate lịch sử ở I0+C. Thêm biến thể ưu tiên dùng đúng gate, giữ ít nhất một RBG đầy và TBS đủ cho 50% của `min(queue donor, grant incumbent)` cộng 16 B. Mức 50% là quyết định mô hình của M5. Ghi `loan_groups` cho cả hai quy tắc và kiểm thử có grant thực sự đổi. [Policy](p3m/policies.py) |
| EDF/SMEC dùng một HOL cố định suốt slot. | Cập nhật HOL theo TBS tích lũy sau mỗi RBG, giữ thứ tự FIFO và tie-break rate ở EDF. Áp dụng luôn cho shedding, EDF-drop và MPC. [Policy](p3m/policies.py) |
| PF sau warm-up RR bắt đầu với throughput bằng 0. | Ghi phục vụ và rate quan sát trong warm-up. Chuyển EWMA qua t0 và khởi tạo lại từ lịch phục vụ chung nếu policy dùng cửa sổ khác. [Slot loop](p3m/sim.py) |
| MPC gộp byte theo UE và có thể cấp cho gói hết hạn hoặc gói khác với plan. | MILP/LP trả mục tiêu theo gói/PDU set và slot. Chiếu mục tiêu lên HOL FIFO hiện tại, cập nhật sau grant, dùng EDF trên dung lượng còn dư và áp dụng cùng EDF-drop ở arm có plan và đối chứng. Báo delay/size error và held/mean. I1 có frame ID của PDU set và ID gói vật lý, không nhận logical ID chung của bản sao trong MPC. [Oracle](p3m/oracle.py) · [Policy](p3m/policies.py) |
| Cận protected cũ suy từ oracle tổng cell. | Tối đa protected có ràng buộc competitor ≥ C, gồm mỗi C thực đạt và lưới sàn cố định. Trừ số byte phục vụ trước t0, chỉ thưởng đơn vị được chấm và chạy đối chứng ghép. [Frontier](p3m/frontier.py) |
| Counterexample V4 khi deadline đảo thứ tự hoặc cận TBS tuyến tính lỏng. | Giữ phản ví dụ, đổi phép kiểm dương sang một UE, HARQ tắt, capacity TBS solo chính xác, deadline không giảm theo arrival. [V4](tests/test_v4_edf.py) |
| HARQ chỉ retry thành công ở cơ hội có đủ payload và stock RR chỉ tái hiện một phần native. | Robustness dùng K1 + cơ hội ACK UL + processing, retry ưu tiên, cùng số PRB và giới hạn số lần. V5 giữ radio, clock, RBG và stock RR của phép tái hiện 50 PRB đã chốt. Phạm vi đối chiếu ns-3 vẫn định tính, theo cùng dấu hiệu grant và gate. [HARQ](p3m/sim.py) · [V5](tests/test_v5_reproduction.py) |
| G0 nhạy với clock làm tròn và dùng MCS/path cố định. | E1/E2 giữ cấu hình LTE và clock v1 để đối chiếu đúng phép chạy. E3 xuất cả release clock và PDB clock. G3 ghi riêng source expiry và arrival sau deadline, không đổi luật catch-up của M2. [Traffic](p3m/traffic.py) |
| HiGHS 16 được SciPy 1.18 báo dưới trạng thái 4. | Giữ trạng thái này là lần giải dừng ở giới hạn, dùng LP có nhãn cho cận ngoài và incumbent chỉ cho MPC nếu có. Thêm test ép trạng thái 16. [Test](tests/test_v2_features.py) |

Nguồn rà soát và số liệu đối chiếu gốc. [RV_M1](../RV_M1/codex_last.md) · [M1](../M1_model/REPORT.md)

## M4

| Đại lượng | Cách dùng trong M5 |
|---|---|
| G5 I/P | Dùng 2× danh định, các mốc 1,5× và 3× của TR 38.838, 1× đối chứng, 1,071× và 1,191× từ VR2-5. C3 tăng kích thước duy nhất frame đầu của replica mới. Không mô phỏng GOP tiếp theo hay phụ thuộc giải mã. Các tỷ lệ áp dụng cho reset khi đổi replica theo giả định. |
| G6 hold và flush | Dùng lưới **0/1/2/5/10/20 ms**, 5 ms danh định theo lựa chọn của M5, tính từ fresh PDU đầu tiên tại gate. Gate mở từ mốc muộn hơn giữa hết hold và drain path cũ. M4 chưa xác nhận thời gian hold đo được của cơ chế này. |
| M-LWDF, EXP-rule và PF | M-LWDF dùng `−log(δ)/T_i` với δ 0,001/0,01/0,05. EXP dùng Eq. (15) của Sadiq với `a_i·d_i` 5/6/10 và c=1, trung bình rate khả dụng causal. srsRAN PF dùng exponent 2 và 0,01 EWMA mỗi slot ở arm mặc định. |
| PDU set và PDCP | Chấm frame all-required, CG 15 ms và VR 10 ms. Timer danh định 10 ms lấy từ cấu hình srsRAN mẫu, thử thêm 4 ms và 30 ms trong lưới ba mức. Mô hình lấy PDCP ingress xấp xỉ RLC ingress và chỉ timer-discard SDU chưa bắt đầu phân đoạn. |
| Trễ và sai số thông báo | Lấy 0/2/20 ms từ lưới hypothetical one-way của M4 cho ba mức thí nghiệm chính. Sai số thời điểm và kích thước 0/10/25% là giả định M5, lấy ngẫu nhiên theo frame và seed. M4 chưa có số đo app-to-gNB trực tiếp. |

Giá trị sử dụng, nguồn, locator và SHA-256 của YAML có trong cấu hình sinh từ kết quả. [Báo cáo M4](../M4_mech/REPORT.md) · [mech.yaml](../M4_mech/mech.yaml) · [Ánh xạ đầu vào](p3m/mechanisms.py)

## Kiểm tra độc lập M5

| Phát hiện | Xử lý |
|---|---|
| Hai policy có thể vượt cùng một sàn nhưng đạt competitor share khác nhau. Trừ gap tại sàn thấp hơn có thể cộng phần chênh do điểm vận hành. | Giữ bảng ở sàn công bố như phân tích sensitivity. Số cutover-specific chính dùng đúng mức competitor share thực đạt bằng nhau ở cả hai arm, giải tại competitor count tương ứng của mỗi arm. Các seed thiếu điểm ghép và các điểm chỉ có LP hiển thị rõ, với khoảng từ lịch khả thi và cận oracle. [Runner](runs/e3.py) |
| Cận PRB liên tục có thể cao hơn lịch RBG thực hiện được ngay cả khi MILP đã tối ưu. | Đặt tên kết quả là headroom của model oracle. Lưu khoảng vật lý từ lịch witness và cận trên cho sai phân hai arm, kể cả ở điểm MILP. [Runner](runs/e3.py) |
| Nếu mọi CQI đều outage, retry trước đây nhảy qua slot DL tiếp theo. | Xác định PRB của retry theo DL symbols vật lý. Retry ở slot outage vẫn chiếm PRB và tính vào giới hạn số lần. [Slot loop](p3m/sim.py) |
| Tổng dung lượng solo trong hợp của các cửa sổ segment có thể đưa lỗi kênh sang nhãn queue. | Thử EDF solo lạc quan theo release và deadline từng logical segment khi gán nguyên nhân frame miss. Ghi thêm score ingress thực của cùng execution cho edge arm và số frame vượt cuối cửa sổ. [Metrics](p3m/metrics.py) |
| Suppress bản sao G2 làm thay đổi ID vật lý của competitor, kể cả các gói đã có trong warm-up. | Khởi tạo warm-up từ trace của arm edge rồi dùng chung state đó cho các policy của arm. Kiểm lại số liệu dedup với lượt chạy độc lập. [Runner](runs/e3.py) · [Test](tests/test_v2_features.py) |
