---
title: "SYS2 · Can thiệp link adaptation và xác nhận trên seed mới"
author: "Doan Van Tai"
date: "07/12/2026"
---

## Phạm vi và kết quả chính

Vòng này tiếp tục SYS2 với đánh giá từ Claude Opus 5.5 XHigh và Gemini 4 Neon XHigh. Kết luận **NARROW**. Hạ MCS có thể giảm lỗi contract rõ rệt, nhưng nếu hạ cố định thì dung lượng truyền giảm và nhiều ca chuyển sang trễ. Dùng backlog ở eNB để quyết định lúc hạ CQI giảm số hợp đồng sai từ **13 xuống 6 trong 74 ca issued** trên EPA mới và giữ nguyên số ca đạt SLO. Mức 6/74 vẫn trên ngưỡng 5%. [Thiết kế pilot](DESIGN.md) · [Khóa exploration](ADAPTIVE_EXPLORATION.md) · [Khóa validation](ADAPTIVE_RELEASE.md)

Giữ deadline 12 ms và yêu cầu tối đa 5% SDU trễ trong episode. Mô hình LTE ns-3.47 chạy Round Robin, carrier protected 25 DL PRB trong tổng 50, với lỗi transmission và HARQ. Trạng thái tải, prefill, cell, công suất và PRB được giữ giữa các arm ghép. Nhánh lỗi có thể dùng RNG khác thứ tự khi các can thiệp làm đổi lịch. Toàn bộ thử nghiệm giữ đúng điểm đo whole SDU qua RLC→MAC và successful reassembly ở UE. [Mốc SYS2 v03](../2026-12-07_huong3_sys2_loop/ROUND_REPORT.md)

## Feedback đến eNB và pilot cap tĩnh

Observer trên SAP scheduler ghi P10 CQI và ACK/NACK/DTX đã đến eNB. Ở nhánh quan sát, cap 15 giữ nguyên CQI hợp lệ, còn các event ghi vào sidecar. Replay calibration cũ **240/240 khớp SHA từng byte**. Trước 320 ms, CQI cuối bằng 15 trong 234/240 episode. Min CQI trong 40 ms cũng đạt 15 trong 216/240 episode, ACK share bằng một trong 217/240. Thử 232 guard cho mỗi cặp cũ (2,3) và (3,3), gồm tuổi CQI, min/mean CQI và ACK share. Không guard nào giữ ≥24 ca và ≤5% sai contract. Mức thấp nhất trong các rule đủ support là 1/7. Đây là kết quả cho các đặc trưng được thử ở law này. [Thiết kế feedback](FEEDBACK_DESIGN.md) · [Kết quả](native/feedback_results.json)

Ở pilot chủ động, thay CQI mà scheduler RR nhận thành số nhỏ hơn giữa CQI báo về và giá trị cap. Cách này thực hiện trước tính MCS/TBS và cấp phát phát mới. MCS dùng cho các lần phát lại theo logic HARQ có sẵn. Chỉ số feedback đo tại SAP, gồm cả nhiều lần báo về trên cùng HARQ process. Thử bốn arm trên cùng 36 điều kiện. Bảng TBS lấy trực tiếp từ LteAmc cho 24 PRB được RR dùng khi tính transport block. [Mã SAP](native/radio_sap.h) · [TBS](native/tbs.csv) · [Pilot](native/pilot_results.json)

| CQI tối đa | MCS tối đa | TBS tối đa, byte | Ca đạt SLO | Contract sai | NACK | SDU vượt tail | Goodput protected, Mb/s |
|---|---:|---:|---:|---:|---:|---:|---:|
| 15, stock | 28 | 2.196 | 17/36 | 7/36 | 25 | 157 | 11,650 |
| 14 | 26 | 1.836 | 12/36 | 3/36 | 6 | 37 | 10,645 |
| 13 | 24 | 1.620 | 11/36 | 1/36 | 3 | 14 | 9,667 |
| 12 | 22 | 1.383 | 6/36 | 0/36 | 0 | 0 | 8,529 |

Cap 14 làm giảm năm ca compliant trong tổng 36, vượt mức suy giảm tối đa 10 điểm phần trăm đã đăng ký. Cap 13 và 12 giảm thêm compliance. Cả sáu ca stock đạt SLO tại offered rate 4 SDU/ms đều thành noncompliant trong mỗi arm cap. Cả bốn arm không có ca compliant ở rate 7. Khi giữ nguyên actual submit của stock và giả sử mọi SDU đã submit đều hoàn tất muộn nhất sau 3 ms, không có ca nào trong 24 ca rate 4/7 được cứu thành compliant. Chẩn đoán này chỉ loại phần trễ sau submit, còn khả năng tăng cơ hội submit bằng đổi scheduler là can thiệp khác. Không suy trội đường mẫu từ việc tắt lỗi PHY. [Chẩn đoán cutoff](native/oracle_headroom.json) · [Ý kiến Opus](opus/REVIEW.md)

## Exploration và fine-tuning scheduler

Quét 22 arm trên 36 kịch bản ghép, tổng 792 lượt native. Nhánh chủ động thay đổi CQI cap 12/13/14 khi latest RLC báo backlog không quá hai hoặc tám SDU, hoặc trong 4/8/12/20 ms sau NACK đã báo tới eNB. Có thêm nhánh giới hạn theo tải đã biết. Tính cả issuance toàn panel và issuance khi offered rate bằng 1 SDU/ms tạo 44 cấu hình chấm. Không có cấu hình toàn panel vượt mọi điều kiện. Tập development chọn c14_q2. Cap 14 kích hoạt khi latest RLC TX report ≤1.060 byte. Phát contract (3 SDU/opportunity, 3 ms) ở offered rate 1. Scope này dùng tải biết được trước cutover. Chọn xong đóng băng cặp và ngưỡng trước chạy EPA và EVA seed mới. [Kết quả vòng quét](adaptive/explore_results.json) · [Receipt](adaptive/truth.sha256)

| Panel seed mới | Arm cùng scope | Ca đạt SLO toàn panel | Contract sai / issued | Duyệt đúng có premise / compliant | Duyệt sai |
|---|---|---:|---:|---:|---:|
| EPA, 240 kịch bản | Stock | 126/240 | 13/74 | 61/126 | 0 |
| EPA, 240 kịch bản | Adaptive c14_q2 | 126/240 | 6/74 | 68/126 | 0 |
| EVA, 120 kịch bản | Stock | 68/120 | 8/39 | 31/68 | 0 |
| EVA, 120 kịch bản | Adaptive c14_q2 | 68/120 | 1/39 | 38/68 | 0 |

Trên EPA, nhánh adaptive giảm 41 NACK và 55 SDU vượt tail trên toàn panel. Goodput protected giữ gần 11,79 Mb/s và goodput nền giữ khoảng 10,85 Mb/s. Trên cả hai panel, không ca nào đổi nhãn SLO theo hai chiều. Trong scope issue, bảy ca từng sai contract chuyển sang đúng ở mỗi panel, không có chiều ngược lại. Cả 74 ca EPA và 39 ca EVA được issue đều compliant ở hai arm. Hai arm duyệt đúng nhãn cùng số ca. Khác biệt nằm ở số approval thực hiện khi premise được thỏa. [EPA](adaptive/truth_results.json) · [EVA](adaptive/shift_results.json) · [Kiểm thô độc lập](adaptive/independent.json)

EPA còn 6/74 hợp đồng sai, bằng 8,11%, khoảng Clopper–Pearson hai phía 95% từ 3,03% đến 16,82%. Cả sáu ca có tail xấp xỉ 10 ms và có thiếu sàn, gồm năm ca 650 m. EVA có 1/39 sai, bằng 2,56%, khoảng từ 0,06% đến 13,48%. EVA dùng profile fading khác với cùng law khoảng cách và tải. Kết quả này cho thấy điểm ước lượng có thể tốt ở một stress panel và vẫn chưa đủ để chốt độ tin cậy ngoài phạm vi EPA. Gate định trước ở EPA chưa đạt, còn EVA chỉ chấm transfer.

## Cận khả thi và kiểm lý tưởng ở tải cao

Theo đề xuất cuối của Opus, dựng oracle nhận SDU theo cửa sổ release–deadline. Bài toán prefix với giới hạn bytes cho nghiệm nguyên và lịch EDF theo byte, kiểm trên 2.916 ca toy bằng vét cạn độc lập. Oracle được biết trước arrival, cho phép bỏ gói tùy ý, bỏ qTX cũ, dùng toàn TBS peak đều từng opportunity và bỏ lỗi. Đây là phép phân tích năng lực theo giả định rõ ràng. [Thiết kế oracle](oracle/ORACLE_DESIGN.md) · [Số đo](oracle/results.json) · [Rà soát cuối Opus](opus/FINAL_REVIEW.md)

| Offered rate, SDU/ms | Stock đạt SLO | Bypass lỗi data | Bypass cả lỗi data và control | Oracle 24 PRB, tail 3 ms | Oracle 25 PRB, tail 0 ms |
|---|---:|---:|---:|---:|---:|
| 4 | 6/12 | 6/12 | 6/12 | 12/12 | 12/12 |
| 7 | 0/12 | 0/12 | 0/12 | 0/12 | 0/12 |

Oracle 25 PRB cấp đủ 2.292 byte mỗi opportunity và dùng clock nới lỏng. Rate 7 vẫn vượt năng lực theo mô hình SISO/TBS đã thử. Với rate 4, oracle cho được lịch trong kịch bản lý tưởng. Tuy nhiên, bỏ lỗi data hoặc cả hai loại lỗi trong native RR không tăng số ca compliant và cặp (3,3) vẫn không duyệt có premise hợp lệ ca nào ở hai rate này. Bỏ lỗi cũng thay đổi lịch và draws, nên đây là đối chứng cơ chế, không tạo cận trên theo đường mẫu. Hai kết quả chỉ ra hai phạm vi cần xử lý khác nhau. Thiết kế ở rate 4 phải tác động vào thời điểm/khối lượng submit hoặc giới hạn admission, còn rate 7 yêu cầu thay điều kiện tài nguyên hoặc tải. [Can thiệp lý tưởng](oracle/genie/results.json) · [Manifest](oracle/genie/manifest.json)

## Phạm vi có thể dùng cho Paper 3

Bằng chứng mạnh nhất của vòng mới là thay đổi cơ chế phục vụ đã cải thiện validity ở cùng một tập ca được duyệt và không làm giảm compliance trên cặp panel thử. Cải thiện đó chưa mở rộng tập ca đạt SLO thực tế. Cần so rõ với baseline chỉ xét tải khi dùng kết quả trong paper. Cap tĩnh và cơ chế OLLA đã có prior work. Kết quả riêng của nhánh hiện tại nằm ở phép đo và chứng minh liên hệ giữa whole-SDU floor, tail và số ca chứng nhận tại cutover theo cấu hình đã khai báo. [Kiểm nguồn](LITERATURE.md)

Kết quả dương đã được xác nhận trước đây vẫn là miền lab 120 m. Giữ verdict NARROW và đóng họ cap đã khám phá. Thử tiếp ở offered rate cao cần sửa một điều kiện vật lý có thể kiểm, ví dụ phân phối lại cơ hội truyền mới khi retransmission chiếm TTI, rồi đối chiếu với chính sách lập lịch mạnh trên cùng PRB và công suất. Kết quả cắt tail khi giữ nguyên lịch submit và đối chứng bypass lỗi cho thấy chỉ đổi tail hoặc hiệu chỉnh thêm ngưỡng chưa đủ bằng chứng cho bước đó. [Phản biện Neon](neon/focused_real_response.md) · [Phản biện Opus trên kết quả EPA/EVA](opus/FINAL_REVIEW.md) 
