# Phiếu bài toán: Paper 3, sau vòng khám phá (mô hình độ trễ thường dùng có quyết định đúng không?)

**Trạng thái: UNCONFIRMED.** Đây là bản nháp do Claude soạn theo ủy quyền, không phải lời tác giả.
- Ủy quyền nguyên văn ngày 11/12/2026: "oke tôi giao cho bạn toàn quuyêfn, tiếp tục thực hiện đi".
- Luật 16 của skill yêu cầu tác giả tự viết. Mục "Câu tự kiểm" để trống cho tác giả; AI không điền thay.

- Phiên bản và ngày: v0, 11/12/2026, Claude
- Thay đổi so với lần trước: phiếu mới cho hướng xuất phát từ vòng khám phá. Phiếu cũ (hướng A, `2026-12-10_gate0/PROBLEM_CARD.md`) đã đóng ở cổng 0.
- Trạng thái: đang khám phá (E1 xong, E2 đang chạy)
- RQ trước và lý do đổi: hướng A đóng vì lối thoát đủ. Vòng khám phá 11/12 chuyển từ "phương pháp nào thắng" sang "hệ thống hiện có sai ở đâu".

## 0. Câu hỏi làm việc
**Câu hỏi:** các mô hình độ trễ trung bình dùng trong bài RAN–MEC (bytes chia tốc độ trung bình cộng hàng đợi GPU M/M/1) có chọn sai mức chất lượng hoặc site cho AR, gaming và XR không? Nếu có thì ở vùng tải nào, và vì sao?

**Lần chạy tới phân biệt:** hiện tượng của hệ thống với artifact của bộ mô phỏng tham chiếu (luật HARQ, GPU FIFO) và artifact của thước đo regret ([PLAN.md](PLAN.md)).

## 1. Người dùng và yêu cầu
- AR 30 FPS, deadline 100 ms đầu cuối (SMEC); gaming; XR có PDB 10 ms trên đoạn gNB→UE (TR 38.838).
- Chưa biết: SLO dạng tỷ lệ frame đúng hạn cho AR và gaming có nguồn. K1 đang tìm.

## 2. Hôm nay cái gì hỏng
- **Mô phỏng:** gate trung bình chọn 8 Mbps khi UL gần tải; mất tới 21,14 frame/s đúng hạn (D3c). Đây là trên tham chiếu đang bị nghi.
- **Dữ liệu thật:** SMEC Dallas có 8.861/9.012 frame quá 100 ms (1 phiên); GPU stress +40,8 pp.
- Chưa đo: hệ thống thật nào dùng gate trung bình để chọn bitrate hoặc site.

## 3. Quan sát và các giải thích
- **M1:** giải thích chính là mô hình thiếu hàng đợi radio. Giải thích cạnh tranh:
  - luật bỏ TB của R-slot;
  - thước đo không cho chất lượng có giá trị.
- **M2:**
  - giải thích chính: mất gói UL làm giảm tải GPU;
  - giải thích cạnh tranh: luật HARQ của R-slot, GPU FIFO không bỏ job quá hạn.
- Phép phân biệt: X1 (bật tắt từng luật) và X2 (đổi thước đo) trong [PLAN.md](PLAN.md).

## 4. Lối thoát
- Mô hình hàng đợi sách giáo khoa (M/M/1 hoặc Kingman cho radio, kiểm P95). X2 đang chấm.
- "Luôn chọn mức thấp" theo thước đo cũ.

## 5. Dư địa
Chưa biết. Phụ thuộc kết quả X1 và X2.

## 6. Bài gần nhất và giả định gỡ bỏ
Chưa biết. K1 đang kiểm, gồm các bài chọn cấu hình video kết hợp tài nguyên edge.

## 7. Dạng đóng góp
Chưa chọn. Nếu hiện tượng đứng được, có thể là:
- một phép đo hoặc insight (mô hình trung bình chọn sai ở vùng nào);
- hoặc một kết quả âm có giới hạn rõ.

## 8. Bước kiểm tới
Xem [CLAUDE_FORECAST.md](CLAUDE_FORECAST.md): E2-F1 đến E2-F10, khóa sha trước khi giao lane.

## 9. Điều kiện thu hẹp hoặc đóng
- Sau khi sửa tham chiếu và thước đo, không còn ứng viên nào vừa đứng được vừa không tầm thường.
- Hoặc K1 thấy cả M1 và M2 đã được báo cáo.

Khi đó chuyển sang đổi nguồn bằng chứng, không quét thêm cùng nguồn.

## Câu tự kiểm (tác giả trả lời, không có AI giúp)
1. Giải thích bài toán cho thầy trong ba câu.
2. Baseline đơn giản mạnh nhất là gì, vì sao có thể nó đã đủ?
3. Một phép đo nào mà nếu ra khác thì bài toán chết?

## Nhận xét của AI
- **Bằng chứng:**
  - [báo cáo khám phá](../2026-12-11_p3_discovery/REPORT.md);
  - luật phát lại ở `~/papers/r2/p3disc/D3c/slot.cc`, `Direction::slot` và `Buffer::fail`;
  - định nghĩa regret ở `D3/CHOICES.md` dòng 33.
- **Câu hỏi cho tác giả:** bạn có muốn giữ hướng "đánh giá mô hình độ trễ thường dùng" làm câu hỏi chính của Paper 3 không?
- **Trạng thái:** UNCONFIRMED, bản nháp theo ủy quyền (trích ở đầu phiếu).
