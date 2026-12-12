# Thiết kế lại dữ liệu và kịch bản cho Paper 3: tập trung vào nghẽn và sự cố (11/12/2026)

Claude soạn ngày 11/12/2026, theo yêu cầu của tác giả "hãy thiết kế dữ liệu lại xem". Đầu vào: audit [REPORT.md](REPORT.md) (A1, K3, G5, R12, R13) và vòng P3-TR ([../2026-12-11_p3_transient/REPORT.md](../2026-12-11_p3_transient/REPORT.md) §8, P1 + R11). Đây là đề xuất; tác giả duyệt hướng đo thật.

> **Cập nhật 18:20 sau P2 + R14:** S2 đã được kiểm trên dữ liệu công khai. Hại chéo có thật trong phát lại (không phải artifact của epoch), nhưng cơ chế là GPU vẫn phục vụ frame đã quá hạn, và **một luật đơn giản** (bỏ frame quá tuổi ở UE, hoặc bỏ job quá hạn/EDF/ưu tiên/chia lượt ở server) gỡ 89–93%, còn +0,18 tới +0,30 pp. Xem [P3-TR §8b](../2026-12-11_p3_transient/REPORT.md). Dòng S2 bên dưới giữ nguyên để thấy lập luận lúc viết.

## 1. Vì sao phải thiết kế lại
- **Các vòng trước chọn kịch bản theo tải trung bình hoặc theo sự kiện** (handover, cutover). Phần lớn kịch bản sự cố không có đòn bẩy (52/73 dưới ngưỡng), và nhiều hiệu ứng lớn hóa ra là artifact (8/14 họ lớp A có hiệu ứng).
- **Tác động thật chỉ có khi nhu cầu vượt dung lượng ở đúng thang deadline.** Ví dụ trace tín hiệu yếu: tải trung bình 0,86, nhưng 14,7% cửa sổ 100 ms thiếu dung lượng.
- **Ở đó, lối thoát đơn giản thường đủ nếu chỉ đếm frame trễ.** Hạ bitrate và bỏ frame quá tuổi lấy lại 12/14. Thứ còn lại là **chất lượng** (oracle giữ 7,6 Mbps với 0,57% trễ, lối thoát phải xuống 2 Mbps) và **ảnh hưởng chéo giữa các UE** dùng chung GPU (+0,67 tới +3,56 pp vượt phần do tải, P1 + R11).
- **Không có dữ liệu công khai đồng bộ** uplink + hàng đợi GPU nhiều UE ở độ phân giải đủ cho D = 100 ms (K3, R12).

## 2. Sáu nguyên tắc cho mọi kịch bản mới
1. **Trục chính là tỷ lệ cửa sổ thang-deadline có nhu cầu > dung lượng** (ví dụ 100 ms), cho từng tài nguyên: uplink, GPU, downlink. Báo kèm tải trung bình, nhưng không chọn kịch bản theo tải trung bình.
2. **Mỗi ô kịch bản có đối chứng ổn định** (cùng ứng dụng, cùng deadline, tài nguyên dư) để thấy hiệu ứng bằng 0 ở đó.
3. **Bộ lối thoát cố định, chạy trước mọi phương pháp:**
   - hạ bitrate tĩnh (2/4/8 Mbps);
   - bỏ frame quá tuổi;
   - chỉ giữ frame mới nhất;
   - EDF + bỏ job hết hạn ở GPU;
   - chia GPU tĩnh hoặc ưu tiên tĩnh.

   Chỉ giữ ô nào mà **cả bộ lối thoát còn để lại ≥ 1 pp frame trễ ở cùng chất lượng** (hoặc ≥ 30% khoảng cách tới oracle ở cùng chất lượng).
4. **So ở cùng chất lượng.** Mọi bảng kết quả có mặt phẳng (frame trễ, chất lượng), có các mức tĩnh và oracle. Không báo "phần trăm lấp khoảng cách" chỉ theo số frame trễ.
5. **Kiểm bộ giả lập trước khi đọc kết quả.** Chạy ít nhất hai mô hình phục vụ:
   - CellReplay gốc so với bản không giữ base delay theo epoch;
   - engine slot có HARQ/BLER so với bản đơn giản.

   Kết luận chỉ giữ khi đứng ở cả hai.
6. **Mỗi tham số có nguồn, mỗi ô có tần suất.** Tham số vượt dải đã có nguồn thì gắn cờ. Tần suất xuất hiện của ô lấy từ dữ liệu thật, hoặc ghi "chưa biết".

## 3. Các họ kịch bản và mức ưu tiên
| Họ | Lớp | Cơ chế có thể | Lối thoát đã biết | Hệ đã có | Dữ liệu hiện có | Ưu tiên |
|---|---|---|---|---|---|---|
| **S2. Burst sau khi uplink hồi đổ vào GPU dùng chung** | H+F × GPU 0,7–0,9 | UE di động mất sóng rồi hồi, xả nhiều frame cũ vào GPU cùng lúc, làm trễ UE khác | EDF kiểu SMEC lấy ~3/4, còn 0,7–0,95 pp | SMEC (một phần) | CellReplay lái xe + log GPU SMEC (P1 Part B) | **Cao: kiểm ngay trên dữ liệu công khai** |
| S1. Uplink sát dung lượng, dao động, một UE | H | Ước lượng dung lượng chậm so với dip | Hạ bitrate tĩnh lấy hết số trễ nhưng mất chất lượng | GBR-CC (SIGCOMM '26), Salsify, SCReAM | Một bản ghi CellReplay tín hiệu yếu | Thấp: vùng đông, kết quả phụ thuộc epoch của bộ phát lại |
| S3. Nghẽn uplink toàn cell (đám đông) | O | Nhiều UE tranh UL; scheduler PF không biết deadline | Hạ bitrate, admission | SMEC (lập lịch RAN theo deadline) | Notre Dame (mẫu nhỏ, không raw) | Trung bình: cần testbed hoặc đo thật |
| S4. Sự cố (HO, lỗi SCG, RLF) | F | Gián đoạn vài chục ms tới > 30 s | Chờ, bitrate tĩnh | Nhiều | SCGFailure (thời lượng), CoNEXT HO, Remote Piloting | Chỉ dùng làm **nguồn gây burst cho S2**, không đứng riêng (52/73 không có đòn bẩy) |
| S5. Trễ uplink ở tải thấp do thời điểm cấp grant | N? | PF không biết deadline, ít slot UL | — | SMEC đã giải (AR 91,2% so với 60,4%) | SMEC §2–3 | Loại |

## 4. Ba tầng dữ liệu
| Tầng | Cái gì | Đo được gì | Không đo được gì | Chi phí |
|---|---|---|---|---|
| **D1. Công khai (ngay)** | CellReplay (một bản ghi mỗi chế độ), log GPU SMEC, mẫu SCGFailure, EdgeBOL | Dung lượng UL theo ms, service GPU thật, thời lượng sự cố | Ghép đồng bộ nhiều UE + GPU; nhiều phiên; chất lượng người dùng | Laptop, vài giờ |
| **D2. Testbed** | srsRAN/OAI 5G SA (ZMQ hoặc USRP), nhiều UE, GPU cùng máy hoặc máy cạnh; suy hao có điều khiển để tạo fade/HO; UE nền đẩy UL để tạo nghẽn | Grant/BSR từ log MAC, timestamp từng frame, GPU enqueue/start/end, đều cùng đồng hồ | Hành vi scheduler thương mại; tần suất thực địa | Cần máy và thời gian dựng (SMEC dùng srsRAN) |
| **D3. Thực địa** | Điện thoại trên 5G thương mại + server GPU của lab; đi bộ/lái xe; nhiều máy cùng lúc; timestamp đồng bộ; MobileInsight/NR-Scope nếu được | Tần suất và độ lớn thật | Kiểm soát điều kiện | Cần thiết bị, tuyến đo, công sức |

R8, R9, R11 và P1 cùng đề xuất phép đo D3: một UE di động và một UE sóng tốt dùng chung GPU, ghi đồng bộ grant/BSR, frame, mốc HO/fade và GPU, ghép cặp theo tải.

## 5. Bước kế tiếp đề xuất (D1, rẻ, laptop): P2 "burst có thật không?"
**Câu hỏi.** Phần ảnh hưởng chéo vượt tải trong P1 Part B (+0,67 tới +3,56 pp) có còn khi bỏ cơ chế giữ base delay theo epoch của CellReplay, và burst đến từ mất sóng thật hay từ epoch?

**Thiết kế.**
- Giữ nguyên 16 đoạn lái xe, log GPU SMEC, D = 100 ms E2E, tải GPU 0,7/0,8/0,9.
- Hai mô hình phục vụ uplink: CellReplay gốc; bản không giữ base delay theo epoch (base theo chuỗi thời gian của trace).
- Ba đối chứng tải:
  - thêm một UE sóng tốt lệch pha (như R11);
  - UE di động với frame giữ nguyên nhưng burst bị làm phẳng (đến đều, cùng số frame, cùng tải);
  - UE di động bỏ hết các frame đến trong burst.
- Gắn nhãn nguồn gốc mỗi burst: sau khoảng không có PDO (mất sóng), sau base delay lớn của epoch, hay khác.
- Lối thoát ở server: FIFO, bỏ job hết hạn, EDF kiểu SMEC, chia GPU tĩnh/ưu tiên tĩnh cho frame còn kịp.

**Đọc kết quả.** Nếu phần vượt tải biến mất ở bản không giữ epoch, S2 là artifact của bộ giả lập → chuyển sang D2/D3. Nếu còn và burst chủ yếu đến từ mất sóng thật, S2 là ứng viên cơ chế → kiểm bằng dự đoán mới (tải GPU, độ dài mất sóng) và tra công trình đã có về chặn đầu hàng ở GPU edge.

## 6. Câu hỏi cho tác giả
1. Lab có máy cho D2 không (USRP hoặc chạy srsRAN/OAI bằng ZMQ, GPU), hay có điện thoại + server GPU cho D3?
2. Bạn muốn ưu tiên S2 (nhiều UE dùng chung GPU) hay S3 (nghẽn uplink toàn cell)?
3. Nếu P2 cho thấy burst là artifact, bạn có chấp nhận dừng dữ liệu công khai và chuyển hẳn sang tự đo?
