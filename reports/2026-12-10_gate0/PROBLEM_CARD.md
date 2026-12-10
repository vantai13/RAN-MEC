# Phiếu bài toán: Paper 3, hướng A (handover theo nhóm, nhiều người dùng tranh link giữa site và GPU đích)

**Trạng thái: UNCONFIRMED.** Đây là bản nháp do Claude soạn theo ủy quyền, không phải lời tác giả. Ủy quyền nguyên văn ngày 10/12/2026: "bạn hãy chạy thiết kế theo ý bạn đi vì tôi giao mọi quyền cho bạn". Luật 16 của skill yêu cầu tác giả tự viết. Mục "Câu tự kiểm" để trống cho tác giả, AI không điền thay.

- Phiên bản và ngày: v0, 10/12/2026, Claude
- Thay đổi so với lần trước: bản đầu

## 1. Người dùng và yêu cầu
- Lớp ứng dụng chính là ứng dụng edge tương tác có ngân sách mạng chặt. CarMap có tổng ngân sách 100 ms, trong đó xử lý khoảng 80 ms và truyền thông mạng khoảng 20 ms (EdgeWarp, arXiv 2412.10927, chú thích 6, tr. 3). Game nhiều người chơi dưới 17 ms (cùng bài, §1).
- Lớp thứ hai để đối chiếu là AR có SLO 100 ms đầu cuối, suy luận 15–44 ms (SMEC, NSDI 2026, theo `2026-12-08_huong3_deep_read/REPORT.md`). Lớp này dự kiến là vùng mà lối thoát đủ.
- Chưa biết: ngân sách mạng của CarMap tính cho cả hai chiều hay một chiều, và tính từ đâu. Cần đọc nguồn [15] của EdgeWarp.

## 2. Hôm nay cái gì hỏng
- Chưa đo cho trường hợp nhiều người. Với một người, EdgeWarp báo CarMap trễ deadline 23–42% khi không có hint và giảm về 0% khi có hint sớm cộng đồng bộ trước (Bảng 6).
- Với nhiều người cùng chuyển, chưa có số đo nào trong thư viện. Đây là chỗ trống lớn nhất của phiếu.

## 3. Vì sao hỏng
Luồng hệ thống: UE gửi frame lên gNB → UPF → app ở site edge nguồn. Khi UE sang cell của site khác, có ba lựa chọn. Thứ nhất, giữ app ở site nguồn và đi đường vòng. Thứ hai, chuyển state sang site đích. Thứ ba, chọn site khác. Khi K người chuyển gần như cùng lúc, state của họ tranh nhau link giữa hai site trong khoảng báo trước, và tải của họ dồn vào GPU đích. Giả thuyết là tranh chấp này làm trễ cả người mới tới lẫn người đang được phục vụ ở site đích. Chưa có số đo xác nhận.

## 4. Lối thoát (cổng 0)
- Lối thoát rẻ nhất là ở lại site nguồn và đi đường vòng. Nó đủ khi độ trễ đường vòng thêm vào nhỏ hơn ngân sách còn lại, tức ngân sách mạng trừ độ trễ mạng cơ sở.
- Lối thoát trì hoãn là ở lại trước rồi chuyển dần từng người, nên đợt dồn được trải theo thời gian.
- Lối thoát cấp phát dư là sao chép state liên tục sang các site lân cận, hoặc tăng link.
- Phép tính tay nằm ở `GATE0.md` (Claude) và được kiểm độc lập.

## 5. Nguồn khó
Tranh chấp giữa nhiều người trên link giữa hai site và GPU đích. Luật tĩnh không theo kịp nếu số người cùng chuyển và tải đích thay đổi giữa các đợt. Điều này chỉ đúng khi lối thoát ở mục 4 không đủ.

## 6. Bài gần nhất và giả định gỡ bỏ
- EdgeWarp, MOSE (TNSM 2025) và ReSync (TMC 2026) chuyển từng người một. MOSE để việc lập lịch nhiều lượt di trú ngoài phạm vi (§IV-C).
- Giả định gỡ bỏ là chỉ có một người di trú tại một thời điểm.
- Bài lân cận đã gỡ giả định này trong bối cảnh khác: ctHO, Pallas, ImpactHO, He et al. (TMC), PAEO, cùng Guo và Peng (IoT J 2023). Phải kiểm kỹ trước khi nhận khoảng trống.

## 7. Loại bài và hệ quả
- Chọn theo ủy quyền: **chính sách hoặc thuật toán** (bộ điều phối quyết định từng người di trú ngay, trì hoãn, ở lại hay chọn site khác, trên cơ chế chuyển state có sẵn).
- Baseline mạnh nhất gồm lối thoát đã tune, luật ngưỡng tĩnh đã tune, và các heuristic của cấu trúc này (EDF, SRPT, tham lam theo giá trị trên mỗi byte).
- Hệ thống thực nghiệm là mô hình mức sự kiện có tham số nguồn, cộng phía edge chạy thật để neo tham số.

## 8. Dự đoán trước bước tiếp theo
- Dự đoán là cổng 0 đóng hướng A với xác suất khoảng 60–70%.
- Lý do là ở mạng đô thị, đường vòng giữa hai site thêm vài ms. Link giữa các site thường từ 10 Gb/s trở lên, nên một khoảng báo trước 100 ms chở được hàng chục người có state cỡ 2–3 MB.
- Dự đoán chi tiết nằm ở `CLAUDE_FORECAST.md`, có hash trước khi đọc kết quả tra cứu.

## 9. Kết quả nào thì bỏ
- Lối thoát (ở lại, hoặc ở lại rồi chuyển dần) đủ trên toàn vùng tham số có nguồn.
- Hoặc tỉ lệ tải trên dung lượng dưới 1 trên toàn vùng có nguồn.
- Hoặc không tìm được nguồn cho thấy nhiều người dùng ứng dụng loại này cùng chuyển site trong vài trăm ms.

## Câu tự kiểm (tác giả trả lời, không có AI giúp)
1. Giải thích bài toán cho thầy trong ba câu.
2. Baseline đơn giản mạnh nhất là gì, vì sao có thể nó đã đủ?
3. Một phép đo nào mà nếu ra khác thì bài toán chết?

## Nhận xét của AI
- Bằng chứng đã có: `2026-12-09_p3_restart/FACTS.md`, `E_premise/REPORT.md` (ở lại đạt SLO 21.600/21.600 trong kịch bản LLM KV-cache), `2026-12-09_sys_rules/DIRECTION_A.md`.
- Câu hỏi cho tác giả: có đồng ý chọn loại chính sách hoặc thuật toán, và lớp ứng dụng CarMap làm lớp chính không?
- Trạng thái: UNCONFIRMED (bản nháp theo ủy quyền, trích ở đầu phiếu).
