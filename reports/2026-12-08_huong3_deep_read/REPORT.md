# Đọc sâu Paper 3 RAN-MEC · 08/12/2026

Người phụ trách **Doan Van Tai**. Claude đọc và phân tích theo yêu cầu "hiểu thật sâu paper hiện tại, mục tiêu vẫn là tìm RQ có kết quả thật". Lượt này chỉ đọc file, không chạy thí nghiệm mới. Mọi số đều lấy từ các báo cáo được dẫn. Phần nguyên nhân ở mục 3 là phân tích của Claude, kèm phép tính riêng được ghi rõ.

Nhãn hướng đi là **TỆ cho claim hiệu quả của v07**. Luật receiver không hơn baseline đơn giản. Fixed expiry cho cùng nhãn SLA trên từng ca, còn MAC-drain bằng hoặc hơn. Phần lý thuyết và phần bảo đảm tính đúng vẫn có giá trị nhưng chưa tạo ra lợi ích đo được.

## 1. Bản v07 nói gì

Bản thảo hiện hành là [v07](/home/vantai/brainstorm_idea-h3-paper/long_system_v07/RAN_MEC_Long_Paper_System_v07.pdf), tên "Deadline Protection During RAN-MEC Cutovers". Hai replica MEC đã sẵn sàng cùng gửi vào một bearer downlink. Khi đổi replica cho request mới, gói cũ từ site nguồn vẫn nằm trong hàng đợi radio. Nếu mượn RBG từ UE cạnh tranh, gói mới được phục vụ nhanh hơn nhưng gói cũ có thể bị trễ.

Bài có ba đóng góp.
1. Controller chờ receiver báo rằng mọi gói cũ đã reassemble hoặc đã quá hạn, rồi mới cho mượn RBG. Property 1 bảo đảm nhãn đúng hạn hay trễ của gói cũ không đổi so với incumbent.
2. Certificate FIFO trên cửa sổ hữu hạn theo kiểu network calculus, có tham chiếu robust chính xác và các codec gọn trong ngân sách byte.
3. Đánh giá trên ns-3 LTE gồm EPA và EVA, mỗi kênh 162 ca ghép cặp.

Bảng dưới lấy từ [bảng receiver](/home/vantai/brainstorm_idea-h3-paper/long_system_v07/ledger/receiver_rows.tex).

| Chính sách | Đạt SLA, EPA | Đạt SLA, EVA | Gói cũ bị đảo |
|---|---:|---:|---:|
| Radio incumbent | 87 | 72 | 0 |
| Cố định 332 ms | 92 | 80 | 4 ở EVA |
| Cố định 348 ms | 86 | 73 | 0 |
| Receiver 1 ms | 86 | 73 | 0 |

Luật receiver giữ được 0 gói cũ bị đảo nhưng không thêm ca đạt SLA. Chính abstract cũng ghi luật receiver và fixed expiry cho cùng quyết định trên hai kênh.

## 2. Hướng 3 đã đi qua những gì

Từ 07/12 13:53 đến 08/12 09:00 có khoảng 20 thư mục báo cáo. Codex dẫn các vòng, tác giả chưa duyệt bản nào. Mỗi lần trượt lại mở một câu hỏi con mới.

| Vòng | Câu hỏi | Kết quả |
|---|---|---|
| [Pilot khả thi](../2026-12-07_huong3_feasibility/RESULTS.md) | Codec theo pha so với chia mốc thích nghi, 64 B | −4,67 điểm phần trăm, dưới ngưỡng |
| [Long paper](../2026-12-07_huong3_long_paper/REPORT.md) | Hybrid so với nhiều token bucket | 322 so với 309/550, +2,36 điểm, dưới ngưỡng 5 |
| [RAN validation](../2026-12-07_huong3_ran_validation/REPORT.md) | Profile theo pha so với probe phẳng trên LTE | 103/103 cả hai, +0 điểm |
| [P1](../2026-12-07_huong3_p1/P1_Memo_v01.md) | Độ chặt của certificate | Full-input trùng exact 520/540, mã hóa còn 450/540 |
| [P4](../2026-12-07_huong3_p4/P4_Memo_v01.md) | Phân đoạn tối ưu | Tăng tối đa 1,85 điểm, STOP |
| [P5](../2026-12-07_huong3_p5/REPORT.md) | Service theo block | Block total duyệt 0 ca ở 64 B |
| [P6](../2026-12-07_huong3_p6/REPORT.md) | Áp certificate vào LTE native | BOUNDARY, không có service floor độc lập với tải |
| [P7](../2026-12-07_huong3_p7_generalization/REPORT.md) | Đảo chiều Edge/RAN trên panel mới | 0/384 nhóm |
| [SYS1](../2026-12-07_huong3_sys1/SYS1_REPORT.md), [SYS2](../2026-12-07_huong3_sys2/SYS2_REPORT_v02.md) | Hợp đồng service của radio | 8/16 ở cấu hình hẹp, 0 ca duyệt ở nominal 12 ms |
| [SYS2 xhigh](../2026-12-07_huong3_sys2_xhigh/REPORT.md) | Hạ MCS theo backlog | Hợp đồng sai 6/74, vẫn trên 5% |
| [cutover_sched](../2026-12-07_huong3_cutover_sched/REPORT.md) | Nhóm RBG dư cùng bỏ gói | 140 so với 97/180, nhưng 8 gói cũ trễ thêm |
| [system_recovery](../2026-12-07_huong3_system_recovery/REPORT.md) | Bật trễ 3 ms | 123 so với 81/180, stress 69 so với 0/160 |
| [closed_loop](../2026-12-08_huong3_closed_loop/REPORT.md) | Chọn mốc route | 54/54 ca cùng nhãn ở mọi mốc |
| [ack_cutover](../2026-12-08_huong3_ack_cutover/REPORT.md) | Receiver retirement, nguồn của v07 | 0 gói đảo, không thêm ca so với chờ hết hạn |
| [SYS4](../2026-12-08_huong3_sys4/SYS4_REPORT.md) | Giá trị của receiver feedback | +1/36 ca, p = 0,5. MAC-drain bằng hoặc hơn |
| [SYS5](../2026-12-08_huong3_sys5/SYS5_REPORT.md) | Chọn mốc cutover bắt buộc | 0/72 ca đổi nhãn, oracle bằng baseline 30/72. Long System tạm dừng |

## 3. Vì sao chưa ra kết quả

### 3.1 Tài nguyên khan hiếm trong RQ gốc thực ra không khan hiếm

RQ gốc hỏi giá trị của thông tin theo pha ở cùng 60 đến 96 byte. Rà soát P7 không tìm thấy nguồn nào đòi ngân sách cỡ đó cho một phiên cutover. Ở 256 B certificate đã duyệt 476/550, gần mức full-input 488/550 ([P7](../2026-12-07_huong3_p7/REPORT.md) mục 4). Chỉ cần gửi thêm byte là gần hết khoảng cách biến mất. Hai codec mạnh nhất ở 64 B cũng chỉ cách nhau 2,36 điểm.

### 3.2 Certificate cần một service floor mà LTE không hứa được

Cả 28 cơ hội thiếu sàn trong E1 D của SYS2 đều do DCI chỉ cấp cho retransmission. Ở nominal 12 ms không ca nào được duyệt. Muốn có ca duyệt phải chỉnh guard theo khoảng cách, mà guard chỉ là tham số mô phỏng. Vì vậy phần lý thuyết và phần hệ thống của v07 không nối với nhau. Bản thân v07 cũng ghi rằng queue report và grant trong LTE không cung cấp service contract mà certificate giả định.

### 3.3 Các hành động hệ thống không có đòn bẩy vật lý

Hai đường vào cùng một bearer chỉ chênh 0,5 ms (0,4 so với 0,9 ms) trong deadline 12 ms, và nút thắt là hàng đợi radio chung. Đổi mốc route vì thế không thể đổi nhãn (54/54). Receiver feedback chỉ cho mượn sớm khoảng 3 ms ở trung vị, lúc phần lớn burst đã phát. Trong SYS4 có 18/36 ca có request nhưng không có lần mượn nào. Chọn một trong ba mốc trong 8 ms cũng cho 0/72. Mượn RBG lại là trò chơi tổng bằng không với UE cạnh tranh. Các kết quả 0 này đoán được bằng tính toán trên giấy trước khi mô phỏng.

### 3.4 Mức tăng lớn duy nhất là hiện vật của ns-3 cộng một kỹ thuật đã biết

Mức tăng từ +23 đến +43 điểm đến từ nhóm RBG cuối gồm 2 PRB, nhóm mà scheduler RR gốc của ns-3 bỏ phí (chỉ 48/50 PRB addressable, [SHARED_DESIGN](../2026-12-07_huong3_cutover_sched/SHARED_DESIGN.md)), cộng ngân sách bỏ tối đa 7 gói của burst. Trên panel 180 cặp của cutover_sched, riêng nhóm RBG cuối thêm 5 ca (97 so với 92), còn gộp với bỏ gói thêm 48 ca (140). Trên panel 180 cặp của system_recovery, riêng bỏ gói thêm 0 ca (81 so với 81), còn gộp với nhóm RBG cuối thêm 43 ca (124). Chuẩn LTE Type-0 cho phép nhóm cuối nhỏ hơn, và v07 có trích 36.213 cho điểm này, nên một scheduler đầy đủ vốn đã có phần dung lượng ấy. v07 đã đưa phần này vào incumbent. Phần đóng góp còn lại của bài thêm gần 0.

### 3.5 Benchmark nằm sát ngưỡng dung lượng

Phép tính của Claude như sau. Ở 4 gói/ms, tải là 4 × 530 B = 2.120 B/ms. TBS lớn nhất của UE bảo vệ ở MCS 28 là 2.196 B mỗi TTI với 24 PRB và 2.385 B với 26 PRB. Hệ số tải khoảng 0,97 so với 0,89. Ở 5 gói/ms tải vượt dung lượng. Ở khoảng cách xa MCS thấp hơn nên càng quá tải. Trong vùng này thêm 8,6% dung lượng đổi kết quả rất mạnh, còn các thủ thuật về thời điểm hầu như không đổi gì. Đa số ca hoặc luôn đạt hoặc luôn trượt, nên các chính sách hòa nhau.

### 3.6 Hiện tượng chưa có dữ liệu thật

Deadline 12 ms, cửa sổ 320 đến 368 ms và tốc độ phát đều là tham số mô hình. Ứng dụng thật gần nhất là AR trong SMEC, dùng SLO 100 ms. Riêng inference ở đó đã mất 15 đến 44 ms, cả 28.784/28.784 mẫu vượt 12 ms ([SYS5 literature](../2026-12-08_huong3_sys5/LITERATURE.md)). Chưa có phép đo nào cho thấy cutover bảo trì làm hỏng deadline ngoài mô hình. Kiểm tiền đề trên dữ liệu thật không được làm ở đầu hướng 3. Trần oracle trên tập hành động chỉ được đo ở vòng cuối SYS5.

## 4. Phần còn giá trị

- **Certificate FIFO.** Trên panel kiểm soát, certificate với full input trùng tham chiếu exact (520/540). Cận service theo block chặt theo từng khoảng truy vấn. Ví dụ quét offset rồi lấy max cho thấy lấy min theo từng slot có thể sai quyết định. Novelty chưa xác nhận so với Falk 2019, Sun 2026 và DetNet.
- **Property 1.** Đúng, có audit 0/173.568 đối chiếu. Chưa đối chiếu với quiescence, ack-based draining hay barrier.
- **Quan sát cơ chế.** Cho mượn trước khi gói cũ settle làm 8 gói cũ thành trễ. Thêm PRB làm TB lớn hơn ở MCS 28, TBLER lên 27% và decode fail, nên cấp thêm tài nguyên có thể gây hại. Đây là quan sát, chưa phải phương pháp.
- **Hạ tầng dùng lại được.** ns-3 LTE có instrument theo ID gói, scorer, audit độc lập, và 48 raw log SMEC đã tải về `~/papers/r2/sys5/smec`.

## 5. Điều kiện cho một RQ có kết quả thật trong vùng RAN-MEC

1. **Đòn bẩy cùng thang với deadline.** Hành động phải đổi tài nguyên nút thắt một lượng lớn. Ví dụ trong SMEC, GPU contention làm inference p95 tăng từ 15,7 lên 43,6 ms và E2E p95 từ 91 lên 239 ms so với SLO 100 ms. Chênh 0,5 ms đường truyền hay vài ms thời điểm không đủ.
2. **Đo trần oracle trước khi xây controller,** trên tập hành động rộng và hợp lý. Oracle phải thắng mọi chính sách đơn giản. Trần dưới khoảng 20% so với baseline mạnh nhất thì dừng ngay.
3. **Hiện tượng đo trên ít nhất hai bộ dữ liệu thật,** tham số có nguồn.
4. **Quét tải trên một dải,** không đặt benchmark ở mép dung lượng.
5. **Baseline đầy đủ như hệ thật,** không so với scheduler stock bỏ phí PRB.
6. **Đối chiếu sớm prior gần nhất** gồm SMEC (NSDI 2026), Tutti, ARMA và EdgeWarp.

## 6. Việc tiếp theo đề xuất, chưa chạy

1. Kiểm đòn bẩy trên dữ liệu thật đang có. Từ 48 log SMEC, tách E2E thành phần mạng và phần xử lý theo từng mức contention. Đếm phần miss SLO 100 ms do compute và do mạng. Đo trần oracle cho các hành động RAN-MEC (chọn replica theo contention, ưu tiên uplink, bỏ frame sớm) so với chính sách đơn giản. Ghép mẫu từ các lượt chạy khác nhau là một giả định và phải ghi rõ. Chạy local dưới 20 phút, Codex làm, Claude chấm lại. Ngưỡng dừng đặt trước là không hành động nào có trần từ +10 điểm tỷ lệ frame đạt SLO trở lên so với chính sách đơn giản tốt nhất.
2. Song song, tìm bộ dữ liệu thật thứ hai có log RAN và edge cùng clock, và lọc bảng 218 bài của r2 cho vùng RAN-MEC, bổ sung bài 2024 đến 2026.
3. Chỉ khi có đòn bẩy thật mới viết RQ một câu, rồi thiết kế.

### Quyết định cần tác giả

Giữ vùng RAN-MEC và làm bước 1 (khuyến nghị), hoặc cứu v07 thành bài lý thuyết về certificate (rủi ro là không có utility và novelty chưa xác nhận). v07 giữ nguyên làm mốc lưu trong cả hai trường hợp.

## 7. Bài học

- Trước khi mô phỏng, tính trên giấy xem hành động có đổi được tài nguyên nút thắt hay không. Route timing 54/54 và SYS5 0/72 đoán trước được.
- Đo trần oracle ngay vòng đầu. Ở hướng 3 việc này đến ở vòng thứ khoảng 20.
- Một mức tăng lớn so với "stock" cần kiểm xem stock có bỏ phí tài nguyên mà hệ thật vốn dùng hay không.
- Khi một tài nguyên khan hiếm là giả định (60 đến 96 byte), kiểm có nguồn thật nào đòi giới hạn đó trước khi xây cả bài quanh nó.

## 8. Đọc lại nhanh

Paper 3 v07 ở `~/brainstorm_idea-h3-paper/long_system_v07`. Hệ thống chạy đúng, có bảo đảm gói cũ, nhưng không có lợi ích SLA. Mức tăng lớn từng thấy đến từ hiện vật scheduler ns-3. Long System tạm dừng từ SYS5. Bước tiếp theo là kiểm đòn bẩy trên dữ liệu SMEC thật trước mọi thiết kế mới. Mở [SYS5](../2026-12-08_huong3_sys5/SYS5_REPORT.md) và [SYS4](../2026-12-08_huong3_sys4/SYS4_REPORT.md) trước.
