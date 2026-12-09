# Cố vấn SYS2: hai thí nghiệm cho khoảng thiếu phục vụ ở 12 ms

## Khuyến nghị

Chỉ chạy **hai thí nghiệm re-score raw đã lưu**. Mỗi thí nghiệm ước tính dưới 1 phút CPU, chưa cần native run mới. Hợp đồng hai tầng **A∧B** (A xử lý lỗ hổng phục vụ, B là guard đầu vào trước cutover) được khai báo trước làm arm chính. A và B chạy riêng để cô lập nguyên nhân.

## Dữ liệu sẵn có

| Nhóm | Trạng thái |
|---|---|
| Raw cal 240 (EPA/RR/PHY/HARQ), held-out nominal 240, shift 96, 120 m (160+160) | **Có** |
| Lịch submit thực, tail, qTX/qIF ở 320 ms, bitmap DCI, tỷ phần PRB retransmission 40 ms trước, JSONL từng ca | **Có** (theo báo cáo) |
| CQI báo cáo và MCS trong DCI trước 320 ms; cỡ cohort N từng ca | **Chưa xác nhận.** Agent grep manifest/trace trước khi làm gì khác |
| Held-out nominal/shift | **Đã bị đọc** bởi `audit/diagnose.py` (hindsight) nên không còn sạch |

- Nếu thiếu CQI/MCS thì B bị chặn.
- Cách gỡ duy nhất là chạy lại **cùng seed, cùng cấu hình**, chỉ thêm trace sink, rồi kiểm hash nhãn trùng. Mỗi split khoảng 38 s.
- Kết quả trên held-out chỉ là "tái đánh giá panel đã dùng". Muốn promote, cần một panel nominal seed mới (khoảng 40 s), chỉ chạy nếu cal vượt gate.

## Thí nghiệm A: thiếu hụt submit lũy kế có trần + ngân sách tail chung

**Hợp đồng (k, m, L, τ).** Với mọi t đến cutoff c = b_j + ⌊(D−L)/Δ⌋Δ:
- S(t) ≥ R_k(t) − m, trong đó R_k là lịch submit tham chiếu FIFO với sàn k (quy nạp min(k,q) như hiện tại, tính trên backlog **tham chiếu**).
- Số SDU đã submit kịp mà tail > L không quá τ.

**Mệnh đề.** Số gói trễ ≤ n_ref + m + τ.

**Chứng minh.**
- FIFO nên tập gói chưa submit tại c là hậu tố theo chỉ số.
- S(c) ≥ R_k(c) − m nên chỉ thêm tối đa m gói so với tham chiếu.
- Gói đã submit mà vẫn trễ phải có tail > L, tối đa τ gói.
- Hợp của hai tập chặn số gói trễ.

Duyệt khi n_ref + m + τ ≤ ⌊0,05·N⌋. Đây đúng là ngân sách miss 5% trong episode.

**Phản ví dụ phải kiểm.**
1. Tính deficit trên backlog thực thay vì tham chiếu thì m không cộng được, vì backlog lớn làm min(k,q) lệch.
2. SDU gửi một phần (qTX) chỉ tính là submit khi byte cuối qua RLC→MAC.
3. Hole do HARQ retransmission-only kéo theo tail > L dồn cụm, nên τ có thể bùng cùng lúc với m.
4. N nhỏ làm ngân sách bằng 0 và rule abstain mọi ca.

**Cơ chế có thể sai.** Thiếu sàn là chuỗi ngắn (28 opportunity trong 5 ca ở E1), nên deficit mỗi ca nhỏ so với 0,05·N.

**Falsifier chỉ dùng cal, chạy trước khi mở truth.**
- Với grid khai báo sẵn k∈{2,3}, L∈{3,5}, m và τ nguyên không âm, chọn **fixed-sequence** theo thứ tự cố định, dừng ở cấu hình đầu tiên đạt rank 229/240 như cũ.
- Tỷ lệ ca cal compliant thỏa n_ref+m+τ ≤ ⌊0,05N⌋ phải ≥ 25%. Nếu không, A chết ngay mà không cần mở truth.
- m và τ là hằng số hợp đồng chọn từ cal. **Không** được chọn theo từng ca từ submit quan sát, vì đó là hindsight.

## Thí nghiệm B: guard CQI/MCS trước cutover

**Guard.** Một đặc trưng vô hướng, một phía, ngưỡng θ. Ứng viên theo thứ tự khai báo:
1. CQI wideband trung bình của UE mục tiêu trong [280, 320) ms.
2. Nếu không có CQI, dùng MCS DCI trung bình của truyền mới trong cùng cửa sổ.

Abstain khi đặc trưng nằm phía xấu của θ. θ là giá trị nới lỏng nhất mà cal còn giữ invalid-issued ≤ 5% cho (2,3) và (3,3).

**Cơ chế.** Hole và tail đến từ BLER cao, mà BLER cao có dấu vết ở CQI/MCS trước cutover.

**Falsifier trên cal.**
- AUC(đặc trưng, chỉ báo "mất sàn hoặc tail vượt") ≥ 0,75.
- Tỷ lệ invalid giảm đơn điệu khi θ chặt hơn.
- Guard giữ ≥ 33 ca compliant được duyệt đúng trên cal tương đương (tỷ lệ 25%).

**Phản ví dụ.**
- qTX, qIF và tỷ phần PRB retransmission **đã thất bại**. CQI có thể chỉ là proxy khoảng cách (mất sàn 1/81 ở 120 m, 22/76 ở 650 m). Khi đó chỉ được ghi là proxy, không phải cơ chế tổng quát.
- HARQ retransmission-only trong cửa sổ 48 ms có thể là biến cố ngẫu nhiên mà CQI trước 320 ms không dự báo được.
- Ở shift (EVA 60 km/h), CQI trễ nhanh mất tương quan. Kỳ vọng là abstain gần hết, và điều cần kiểm là 0 false approval.

## So sánh và gate

**Arm chạy:**
- (2,3) giữ nguyên.
- (3,3) tĩnh.
- A.
- B+(2,3).
- A∧B.

**Tham chiếu chẩn đoán, chỉ để so, không bao giờ promote:**
- Replay submit/tail thực (121/129): **hindsight**.
- Cặp hợp lệ chọn bằng hậu kiểm (76/129): **hindsight**.
- (2,3) có audit deadline-scoped (validity 207/240, duyệt đúng có premise 53): đọc submit thực để audit, nên **không prospective**.

**Gate giữ nguyên, đo trên truth nominal:**
- Duyệt đúng ≥ 33/129 (25%).
- Invalid-issued ≤ 5% với issued ≥ 30.
- **0** false approval dưới premise hợp lệ, trên quần thể có ≥ 30 ca noncompliant (nominal có 111).
- Cả hai lớp nhãn xuất hiện trong quần thể đánh giá.
- Shift chỉ báo cáo transfer, không dùng để thắng.

**Kiểm định.**
- McNemar chính xác trên quyết định ghép đôi so với (2,3).
- Clopper–Pearson 95% cho coverage, invalid và false approval.
- Điểm ước lượng ≥ 25% mà CI hạ cận thấp hơn thì ghi "chưa kết luận", không ghi "đạt".

## Nếu kết quả thất bại

- **A qua pre-check cal nhưng truth fail:** hợp đồng union bound quá lỏng. Không chỉnh tham số trên truth. Kết luận là cận xấu nhất không đủ chặt.
- **B fail AUC trên cal:** loại. Đừng thêm đặc trưng thứ ba.
- **Chỉ một cái qua:** giữ cái đó, tiếp tục xác nhận trên panel seed mới.
- **Cả hai fail: dừng.**
  - Không thử cơ chế thứ ba.
  - Cải tổ duy nhất chấp nhận được là đổi câu hỏi: từ chứng nhận xấu nhất sang kiểm soát rủi ro conformal cho tổn thất bị chặn 1[tỷ lệ miss > 5%], theo biến quan sát được. Cách này chỉ có bảo đảm marginal dưới exchangeability, không chứng minh từng ca, nên là một đăng ký mới chứ không phải phần của vòng này.
  - Kết luận SYS2: giữ NARROW như hiện tại, với kết quả 120 m là bằng chứng cho **phạm vi lab cố định**.

## Phạm vi

120 m chỉ xác nhận phạm vi lab cố định, không phải tổng quát hóa theo khoảng cách. Không tích hợp giao thức hoặc hệ thống đầy đủ, không viết lại manuscript, và không dùng ML/RL.
