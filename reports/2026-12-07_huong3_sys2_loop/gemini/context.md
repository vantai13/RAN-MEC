---
title: "SYS2 · Điều kiện chứng nhận deadline tại biên RAN–MEC"
author: "Doan Van Tai"
date: "07/12/2026"
---

**Kết luận NARROW.** Ở deadline 12 ms, cả hai quy tắc joint đã đăng ký không duyệt được ca nào trên panel nominal. Hiệu chỉnh chọn sàn 0 SDU/ms để chịu được các cơ hội thiếu whole-SDU submission. Replay hậu kiểm từ lịch submit thực có thể chứng nhận 121/129 ca compliant. Khoảng cách giữa hai kết quả đặt trọng tâm vào contract dự báo được khoảng thiếu phục vụ trước cutover. [Thiết kế](SYS2_DESIGN.md) · [Mô hình](model/MODEL.md) · [Tái lập](REPRO.md)

## Mô hình và phạm vi

Runner đổi replica phát lưu lượng mới ở 336 ms, với cả hai replica đã sẵn sàng. Native ns-3.47 mô phỏng LTE, scheduler round robin (RR), SDU 530 byte và UDP payload 500 byte. Cohort gồm các gói ingress vào Radio Link Control (RLC) trong [320,368) ms. Một ca compliant nếu không quá 5% cohort trễ. Deadline chính 12 ms, với 8 và 20 ms dùng cho kiểm độ nhạy.

Tầng đầu đếm SDU khi byte cuối qua giao diện RLC→MAC. Tầng sau đo từ sự kiện này đến reassembly RLC→PDCP ở UE. Snapshot ở 320 ms tách số SDU còn byte TX, kể cả SDU đã gửi một phần, và số SDU đã submit nhưng còn in-flight. Hai nhóm ảnh hưởng các điều kiện khác nhau của cận. Trong đối chứng Reserved50 không lỗi, ba cấu hình prefill tạo các cặp (qTX,qIF) bằng (0,3), (0,11) và (29,6) ở từng ca. Trong held-out, 76 ca có qTX dương và cả 240 ca có in-flight. [Native config](native/config.json) · [Native summary](native/summary_e2.json) · [Held-out metrics](frontier/eval01/report.json)

Với hàng đợi FIFO và sàn whole-SDU (k), trong mỗi opportunity thực tế phải submit ít nhất (min(k,q)) SDU, trong đó (q) là backlog sẵn sàng. Quy nạp số submit lũy kế cho cận hàng đợi bảo thủ. Nếu tail sau submit bị chặn bởi (L), verifier dùng hạn tầng đầu (D-L) theo right edge của bucket ingress. Khi snapshot, lịch arrival, thứ tự, không drop và tail đều hợp lệ, số trễ E2E không vượt số trễ tại cutoff submit, và số này không vượt cận verifier. Completion thiếu chỉ tính là trễ khi capture đã qua hạn. Trường hợp capture kết thúc sớm được giữ ở trạng thái chưa xác minh. [Chứng minh và ca phản ví dụ](model/MODEL.md)

## E1. Tách các điều kiện gây vi phạm

Mỗi dòng gồm 48 ca ghép theo khoảng cách, tải, prefill, nền và RNG run. Cột sàn và tail ghi số vi phạm trên số cơ hội hoặc số SDU được kiểm, với (k=2) và (L=3) ms.

| Fading EPA / lỗi PHY / HARQ | Thiếu sàn | Tail vượt 3 ms | Ca contract hợp lệ | Compliant tại 12 ms |
|---|---:|---:|---:|---:|
| Tắt / tắt / tắt | 0/2.762 | 0/9.768 | 48/48 | 24/48 |
| Bật / tắt / tắt | 0/2.768 | 0/9.758 | 48/48 | 23/48 |
| Tắt / bật / tắt | 0/2.762 | 0/9.768 | 48/48 | 24/48 |
| Tắt / bật / bật | 0/2.762 | 0/9.768 | 48/48 | 24/48 |
| Bật / bật / bật | 28/2.773 | 122/9.730 | 43/48 | 23/48 |

Cả 28 opportunity thiếu sàn đều có DCI cấp phát chỉ cho retransmission ở UE mục tiêu. Toàn bộ vi phạm tập trung ở 650 m, với 5/24 ca. Một ca đổi nhãn compliance khi chỉ bật fading dù contract tiếp tục hợp lệ. Cấu hình không fading chưa kích hoạt vi phạm khi bật lỗi PHY hoặc HARQ trên grid này. Ma trận không gồm mọi tương tác của ba flag. Ghép RNG run giữ cấu hình và ID ngẫu nhiên, còn số lần gọi RNG có thể thay đổi giữa treatment. [E1 raw index](native/e1/manifest.json) · [E1 metrics](native/summary_e1.json)

## E2. So sánh cùng tổng tài nguyên

Mỗi cấu hình có 72 ca. Goodput là UDP payload nhận được tại ứng dụng trong cửa sổ 68 ms, tính theo Mb/s. Tỷ lệ cấp phát là DL PRB-times theo bitmap DCI, gồm truyền mới và phát lại.

| Radio | Bố trí | Compliant | Duyệt đúng / duyệt sai | Goodput protected | Goodput nền | PRB-times cấp phát |
|---|---|---:|---:|---:|---:|---:|
| Control | Shared25 | 16/72 | 16 / 0 | 7,118 | 8,033 | 96,00% |
| Control | Shared50 | 40/72 | 16 / 0 | 11,673 | 11,882 | 96,00% |
| Control | Reserved50 | 40/72 | 16 / 0 | 11,673 | 11,087 | 88,80% |
| EPA/lỗi/HARQ | Shared25 | 13/72 | 13 / 3 | 7,029 | 8,026 | 96,00% |
| EPA/lỗi/HARQ | Shared50 | 34/72 | 14 / 2 | 11,449 | 11,769 | 95,99% |
| EPA/lỗi/HARQ | Reserved50 | 38/72 | 16 / 0 | 11,567 | 11,089 | 89,18% |

Các quyết định trong bảng dùng cùng contract SYS1. Ở chế độ EPA/lỗi/HARQ, tăng từ Shared25 lên Shared50 làm 21 cặp đổi sang compliant và không có cặp chuyển chiều ngược lại. Chuyển từ Shared50 sang Reserved50 có thêm bốn cặp đổi sang compliant và cũng không có cặp chuyển chiều ngược lại, đồng thời giảm 0,680 Mb/s goodput của nền và 6,81 điểm phần trăm cấp phát. Reserved50 để trống carrier bảo vệ ở 696/4.896 tick. Shared50 dùng một cell, Reserved50 dùng hai cell riêng với cùng công suất mỗi eNB. Kết quả so hai cách bố trí bằng tổng PRB cấu hình, còn topology, phân nhóm PRB và tổng công suất có thể khác nhau. [E2 raw index](native/e2/manifest.json) · [E2 metrics](native/summary_e2.json)

## E3/E4. Validity, coverage và khoảng trống thông tin

Một điểm split-conformal trên cấp episode kiểm đồng thời sàn, tail và tính hợp lệ của state. Calibration có 240 ca EPA/RR với lỗi PHY và HARQ, khoảng cách từ 120 đến 650 m. Hạng 229 chọn (k,L) = (0,11 ms) cho toàn mẫu. Nhánh đã đăng ký ≤360 m chọn cùng cặp ở hạng 160/167. Có 38/240 ca calibration không giữ được ngay cả sàn một SDU trên mọi opportunity có backlog. Số ca tương ứng ở nhánh ≤360 m là 13/167. Kéo dài riêng tail không khôi phục sàn dương trong các ca này. [Calibration receipt](frontier/cal01/calibrators.json) · [Khóa trước held-out](TRUTH_RELEASE.md)

| Quy tắc tại 12 ms | Valid/issued nominal | Duyệt đúng/129 | Duyệt sai/111 | Valid/issued shift | Duyệt đúng/43 | Duyệt sai/53 |
|---|---:|---:|---:|---:|---:|---:|
| SYS1, (2,3) | 205/240 | 57 | 0 | 17/96 | 24 | 0 |
| Guard RR/25 PRB, (2,5) | 205/240 | 28 | 0 | 17/96 | 8 | 0 |
| Tĩnh, (3,3) | 205/240 | 83 | 2 | 17/96 | 35 | 3 |
| Joint đã khóa, (0,11) | 240/240 | 0 | 0 | 96/96 | 0 | 0 |
| Cặp hợp lệ chọn bằng hậu kiểm | 209/209 | 76 | 0 | 21/21 | 4 | 0 |
| Replay submit và tail thực | 240/240 | 121 | 0 | 96/96 | 26 | 0 |

Hợp đồng thỏa premise trên 53/57 approval đúng nhãn của SYS1 ở nominal và 4/24 ở shift. Các approval còn lại đúng nhãn đo được nhưng dùng contract có vi phạm. Cả năm false approvals của cặp tĩnh (3,3) tại 12 ms đều có thiếu sàn và tail trễ. Nhánh ≤360 m duyệt 0/98 ca compliant trong miền đã đăng ký. Tỷ lệ validity nominal của joint là 100% với khoảng tin cậy Clopper–Pearson 95% từ 98,5% đến 100%. Coverage 0/129 có đầu trên của khoảng Clopper–Pearson hai phía 95% là 2,82%. Nhãn compliant tại 8, 12, 20 ms lần lượt là 77, 129, 159 trên nominal và 7, 43, 61 trên shift. Bảng đầy đủ chứa kết quả mọi cặp và mọi deadline. [Bảng frontier](frontier/eval01/frontier.csv) · [Khoảng tin cậy và số đo](frontier/eval01/report.json)

![Độ hợp lệ và độ bao phủ tại 12 ms. Các điểm hậu kiểm sử dụng thông tin tương lai và cho biết phần dư của verifier.](frontier/frontier_12ms.png)

Trong law nominal, giả thiết exchangeability hỗ trợ cận marginal 5% cho sự kiện đồng thời phát contract và contract sai. Khi chứng minh có điều kiện đúng, sự kiện vừa duyệt vừa noncompliant nằm trong đó. Conditional risk trên các approval có mẫu số bằng 0 cho rule joint. Panel shift đổi đồng thời sang EVA 60 km/h và khoảng cách 650–1.120 m, nên kết quả chỉ mô tả transfer của rule đã khóa. Các guard RR/25 PRB giữ điều kiện cấu hình, còn scheduler gốc không cam kết số SDU submit hoặc ngăn HARQ làm gián đoạn. Dạng compact của service đồng nhất lưu đúng hai tham số (k,L) cho lịch cơ hội đã biết, nên giữ nguyên quyết định khi giải mã. Chi phí serialization, telemetry và giao tiếp thực chưa đo. Replay dùng actual submissions và tail quan sát để chẩn đoán, chưa định danh counterfactual service availability.

## Giải thích kết quả và phép thử bổ sung

Trong nominal held-out, 31/240 ca có ít nhất một opportunity backlog mà floor một SDU cũng không giữ được. Ở 120, 360, 650 m lần lượt là 1/81, 8/83 và 22/76. Cả 31 ca đều có tail vượt 3 ms. Shift có 75/96 ca mất sàn dương. Khoảng cách và profile fading thay đổi cùng nhau giữa nominal và shift, nên các số shift không tách riêng hiệu ứng của từng biến.

Phép hậu kiểm deadline-scoped rút ngắn khoảng audit sàn tới cutoff submit cuối cùng cần cho chứng minh 12 ms. Tail xét các gói được chứng minh submit kịp và giữ kiểm qIF ban đầu. Với (k,L) = (2,3), validity nominal tăng từ 205 lên 207 ca, còn số duyệt có premise đúng giữ 53. Khi chọn cặp hợp lệ tốt nhất trên grid đã biết ở từng ca, số duyệt nominal giữ 76/129. Replay trên lịch submit quan sát giữ 121/129. Shift thêm đúng một ca trong mỗi đối chứng hindsight này. Kết quả hậu kiểm thu hẹp nguyên nhân xuống lỗ hổng phục vụ nằm trong cửa sổ hữu ích và tail gắn kèm. [Exploration script](audit/diagnose.py) · [Số đo exploration](audit/diagnostic.json)

## Xác nhận bổ sung trong miền lab 120 m

Sau khi tìm thấy tập trung vi phạm theo khoảng cách, chọn một miền lab cố định ở 120 m với cùng RR, Reserved50, EPA, lỗi PHY và HARQ. Dùng 160 ca calibration mới và 160 ca truth mới, độc lập với bảng chính. Calibration hạng 153 chọn sàn 3 SDU/ms và tail 3 ms. Ở 12 ms, contract hợp lệ trên **159/160** ca, duyệt đúng **56/95** ca compliant, duyệt sai **0/65** và không duyệt ca duy nhất vi phạm contract. Coverage là 58,9%, với khoảng tin cậy Clopper–Pearson 95% từ 48,4% đến 68,9%. Tỷ lệ ca contract sai là 0,625%, với khoảng từ 0,016% đến 3,43%. Trên cùng 160 ca, contract SYS1 duyệt đúng 38/95, kém 18 ca trên đối chứng ghép, cả hai có 0 duyệt sai. Đây là bằng chứng cho phạm vi mô phỏng 120 m đã cố định. Muốn mở rộng phạm vi, cần một điều kiện quan sát được xác định trước cutover và được xác nhận ngoài khoảng cách cấu hình của lab. [Thiết kế bổ sung](guard120/DESIGN.md) · [Kết quả](guard120/evaluation.json) · [Đối chứng ghép](guard120/comparison.json)

## Kiểm chứng và kết luận

Năm panel chính chạy đủ 1.248 episode native. Hai panel 120 m bổ sung chạy thêm 320 ca. Sau lỗi cú pháp tham số fading ở lần đầu của development, chỉ các process chưa vào mô phỏng được chạy lại. Các manifest giữ provenance và hash. Hai panel test mở sau khi khóa calibration. Dữ liệu sinh trên local, với từng split hoàn tất trong tối đa 38 giây ở lượt hợp lệ. [Log và lệnh chạy](REPRO.md)

Kiểm toán mô hình độc lập qua 373.248 bất đẳng thức trên 31.104 timeline toy. Scorer độc lập từ raw khớp 23.184 dòng nhãn, 21.660 kiểm validity và 21.660 cận FIFO trên nominal/shift. Trong đó 1.008 cận ở các arm trọng tâm khớp thêm công thức interval/partition từ v05. Đối với tất cả quyết định có premise hợp lệ đã kiểm, không ghi nhận vi phạm bất đẳng thức chứng nhận. [Log kiểm mô hình](model/TEST_RESULTS.json) · [Audit từ raw](audit/replay_result.json)

SYS2 giữ **NARROW** ở mức hướng nghiên cứu. Quy tắc pooled và rule ≤360 m có coverage 0 tại 12 ms, dưới ngưỡng 25% đã khóa. Hướng hợp đồng sàn dương theo từng opportunity dừng trong law pooled đã thử. Phép xác nhận bổ sung vượt cả ngưỡng validity và coverage ở phạm vi lab 120 m. Cần giữ phạm vi này trong diễn giải và xem xét riêng điều kiện guard trên RAN thực. Bằng chứng hiện tại đặt công việc ở giai đoạn kiểm feasibility của contract. [Bảng đối chiếu claim và dữ liệu](CLAIMS.md)

## Phản biện Claude và hai phép hậu kiểm

Claude Sonnet đã phản biện qua VS Code WSL. Cặp (0,11) đã chọn là một cặp hữu hạn trong ladder. Nó vẫn kiểm tail, arrival và state. Sàn 0 khiến số gói được chứng nhận bằng 0 với cohort không rỗng. Khoảng tin cậy validity của cặp này cần đọc cùng coverage 0. Miền 120 m được chọn sau bước khám phá và được xác nhận trên hai tập mới. So sánh topology ở 50 PRB giữ nguyên cách diễn giải theo thiết kế thử. [Phản biện](reviews/claude/CLAUDE_REVIEW.md) · [Đối chiếu nhận xét](reviews/claude/DECISIONS.md)

Theo đề xuất của Claude, từ 38 ca calibration thiếu sàn một SDU trên toàn horizon, vẫn còn 30–32 ca thiếu sàn sau khi chỉ kiểm tới cutoff hữu ích của deadline 12 ms. Hạng 229 chỉ cho phép tối đa 11 ca như vậy nếu muốn chọn sàn dương. Phép thứ hai thử ba thông tin có trước cutover là qTX, qIF và tỷ phần PRB phát lại trong 40 ms trước quyết định. Không có ngưỡng một phía nào giữ được ít nhất 24/240 ca calibration mà đạt mức invalid tối đa 5% cho cặp (3,3). Hai kết quả exploration giữ nguyên NARROW. [Số đo](reviews/claude/trace_followup.json)

Gemini đã tra lại nhóm nguồn kỹ thuật. Phần MEC migration của Khaldi đọc từ bản tác giả công khai, và Falk từ kho Stuttgart. [Kiểm nguồn](reviews/gemini/verified_sources.md)
