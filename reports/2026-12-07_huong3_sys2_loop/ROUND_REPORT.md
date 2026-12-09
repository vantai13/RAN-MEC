---
title: "SYS2 · Kiểm tiếp guard RAN và rủi ro duyệt trước cutover"
author: "Doan Van Tai"
date: "07/12/2026"
---

## Câu hỏi và tiêu chí

Thử cải thiện coverage ở deadline 12 ms sau khi SYS2 v02 kết luận NARROW. Giữ SLO tối đa 5% gói trễ trong một episode. Qua hai lượt tư vấn, Claude đề nghị kiểm hợp đồng lũy kế chịu được service hole, guard từ lịch sử DCI và phép kết hợp. Gemini kiểm những trường RAN quan sát được trước quyết định. Câu hỏi riêng, sau khi các contract trên không còn ứng viên, là xác suất một episode được duyệt nhưng thực tế không đạt SLO. Với câu hỏi này, khóa trước mục tiêu cận trên một phía 95% không quá 5% cho rủi ro điều kiện trên các quyết định duyệt. [Thiết kế](DESIGN.md) · [Claude vòng 1](claude/response.md) · [Claude vòng 2](claude/round2_response.md) · [Kiểm nguồn](gemini/VERIFICATION.md)

## Hợp đồng chịu gián đoạn và tín hiệu DCI

| Phương án | Số cấu hình thử | Kết quả |
|---|---:|---|
| Guard bằng MCS/TBS lịch sử | 828 cho mỗi cặp (2,3), (3,3) | 0 cấu hình đạt cả ≥24 ca issued và ≤5% invalid/issued trên calibration cũ |
| Hụt submit lũy kế theo số SDU hoặc thời gian, với budget tail | 60 | 26 có rank hữu hạn, cả 60 duyệt đúng 0/129 trên nominal đã mở |
| Hợp đồng lũy kế cộng guard DCI | 1.140 | Không có ứng viên ở calibration cũ |
| Hụt lũy kế biết trước từ replay | Đối chứng hậu kiểm | 78/129 ca đúng, so với 76/129 của cặp tĩnh hợp lệ và 121/129 của replay đầy đủ |

MCS trong DCI là chỉ số scheduler đã chọn. Mean MCS trước cutover đạt AUC 0,54 trên calibration với cặp (3,3). Khoảng 78,2% cặp so sánh nominal bị hòa, phù hợp với hiện tượng chỉ số dồn ở mức cao nhất. Ngưỡng ít vi phạm nhất trong tập đủ support vẫn có 16/134 ca vi phạm. Hợp đồng lũy kế cho phép actual submit đuổi kịp lịch tham chiếu, song calibration tail ngắn tại 3 ms chỉ có điểm hữu hạn trên 216/240 ca nếu không chấp nhận ngoại lệ tail. Cho phép đến 5% ngoại lệ vẫn chỉ có 221/240. Hạng yêu cầu là 229. Khi dùng tail 10 hoặc 11 ms, phần thời gian submit chỉ còn 2 hoặc 1 ms. [Guard DCI](telemetry/REPORT.md) · [Chứng minh và kết quả lũy kế](debt/REPORT.md)

Claude đề xuất cộng một lần số SDU hụt lớn nhất vào số trễ của lịch tham chiếu. Codex phát hiện trường hợp sai khi các nhóm gói có cutoff khác nhau. Với một gói đến mỗi slot, cutoff sau một slot và submit trễ đều một slot, độ hụt lũy kế tối đa bằng một, trong khi cả ba gói đều trễ. Cận dùng trong thí nghiệm kiểm thứ hạng gói tại cutoff riêng, rồi cộng phần tail vượt ngân sách trên những gói có chứng nhận submit. Claude xác nhận cách sửa ở lượt phản biện sau. Có 39.366 kiểm tra FIFO toy, cùng kiểm cận trên raw của các ca premise đúng. [Mô hình và kiểm tra](debt/REPORT.md) · [Phản biện sau sửa](claude/round2_response.md)

## Kiểm soát rủi ro trên quyết định duyệt

Quy tắc chọn trên tập phát triển nhận input là lịch arrival đã lập và qTX ở 320 ms. FIFO danh nghĩa làm score cho tải và backlog. Cách đọc mới là giới hạn rủi ro thống kê trên một tập quyết định được duyệt, khác với cận số gói trễ cho từng episode từ hợp đồng radio.

| Dữ liệu tại 12 ms | Duyệt đúng / compliant | Duyệt sai / đã duyệt | Cận trên một phía 95% của rủi ro |
|---|---:|---:|---:|
| Development EPA cũ | 67/117 | 0/67 | 4,37% |
| Nominal cũ đã mở | 83/129 | 2/85 | 7,22% |
| Calibration EPA mới | 64/115 | 1/65 | 7,09% |

Tập EPA mới dùng 240 episode với seeds rời các vòng trước. Quy tắc chọn trùng với đối chứng tĩnh (3,3), và trên panel mới trùng từng quyết định với baseline duyệt khi offered rate bằng 1 gói/ms. Ca duyệt sai có qTX=29, qIF=6 và 8/71 gói trễ. Mô hình danh nghĩa chỉ tính 2/71 gói vượt cutoff. Tail lớn nhất gần 10 ms và có bảy slot thiếu sàn hai SDU. Cơ chế này cho thấy low offered rate vẫn có thể đi cùng backlog và radio tail nghiêm trọng. Điều kiện risk ở calibration mới không đạt, nên đóng nhánh mà chưa mở confirmation/shift đã dành. [Thiết kế risk](risk/DESIGN.md) · [Calibration](risk/calibration.json) · [Kiểm raw độc lập](risk/audit_calibration.json)

## Đo RSRP phía thu và kiểm lại guard cố định

Để kiểm xem MCS bão hòa có làm mất thông tin hữu ích, Codex thêm một sink thụ động cho RSRP/SINR ở UE. Replay 240 ca calibration và 240 ca nominal đã mở trước đó. Mỗi ca có 80 mẫu cách nhau 1 ms, trong đó 20 mẫu dùng cho guard. Mẫu mới nhất ở 309,214285 ms, cách decision 320 ms hơn 10 ms. Raw stdout của cả 480 ca khớp SHA-256 từng byte với bản gốc. Phép thử dùng dữ liệu từ phía thu với độ trễ báo cáo giả định. [Nguồn và cấu hình](telemetry/ue_ceiling/DESIGN.md) · [Replay nominal](telemetry/ue_ceiling/heldout_capture.log)

Guard chọn trên calibration là min RSRP trong [290,310] ms ≥−88 dBm, đủ tối thiểu bốn mẫu. Nếu guard giữ episode, dùng cặp sàn 3 SDU mỗi opportunity và tail 3 ms. Trên calibration, AUC nhận diện contract hợp lệ là 0,774 với khoảng bootstrap 95% từ 0,702 đến 0,841, so với 0,539 của mean MCS. Khi xáo nhãn, ước lượng trung bình quay về 0,501. Trên nominal cũ, AUC của cùng đặc trưng là 0,731. AUC đo tín hiệu phân biệt, không xác lập tính hợp lệ ở một ngưỡng cụ thể. [AUC và đối chứng](telemetry/ue_ceiling/comparison.json) · [Rule đã khóa](telemetry/ue_ceiling/TRANSFER.md)

| Arm trên nominal cũ | Contract sai / issued | Duyệt đúng và contract hợp lệ / compliant | Duyệt sai |
|---|---:|---:|---:|
| Guard RSRP, cặp (3,3) | 10/141 | 48/129 | 1 |
| Guard RSRP, SYS1 (2,3) | 10/141 | 33/129 | 0 |
| Cặp (3,3), mọi episode | 35/240 | 76/129 | 2 |
| SYS1 (2,3), mọi episode | 35/240 | 53/129 | 0 |

Calibration cũ có 7/143 contract sai, gần sát ngưỡng 5%. Trên nominal đã mở, validity của guard giảm xuống 131/141. Tỷ lệ contract sai là 7,09%, với khoảng Clopper–Pearson hai phía 95% từ 3,45% đến 12,66%. Coverage có premise đúng là 37,21%, với khoảng từ 28,86% đến 46,16%. Một ca duyệt sai xảy ra khi premise sai. Trên 141 ca guard chấp nhận, 81 ca ở 120 m có một vi phạm, 47 ca ở 360 m có sáu vi phạm, và 13 ca ở 650 m có ba vi phạm. Cả 10 ca issued sai contract đều có tail vượt 3 ms và chín ca cũng thiếu sàn. Ca duyệt sai có min RSRP −84,87 dBm, cao hơn ngưỡng khoảng 3,13 dB, và có 27 SDU tail trễ. Điều này định vị một failure ngay cả khi RSRP vượt ngưỡng với dư địa. Khoảng tin cậy của tỷ lệ 10/141 bao gồm 5%, nên quyết định dừng phản ánh tiêu chí thực nghiệm đã đặt. Những số này mô tả guard đã khóa trên một panel đã mở. [Nominal chi tiết](telemetry/ue_ceiling/heldout_results.json) · [Kiểm độc lập](ue_nominal_audit.json)

## Kết luận

**Giữ NARROW và dừng dò tham số trên các trace hiện có.** Kết quả đã xác nhận bằng seed mới vẫn là miền lab 120 m của SYS2 v02, với 159/160 contract hợp lệ và 56/95 ca compliant được duyệt đúng. Vòng này tìm được một tín hiệu mạnh hơn MCS, nhưng guard RSRP vượt ngưỡng contract sai khi mở rộng phạm vi. Cận lũy kế và quy tắc risk cũng không đạt tiêu chí. Dữ liệu hiện hỗ trợ câu hỏi hệ thống về khoảng cách giữa khả năng chứng nhận có điều kiện và thông tin vô tuyến biết được trước cutover. Nó chưa hỗ trợ một contract triển khai cho toàn miền EPA đã thử. Thay đổi có khả năng tạo bằng chứng mới cần một kênh báo cáo UE có thể kiểm chứng với tuổi dữ liệu rõ ràng, thông tin HARQ có sẵn ở eNB, hoặc một cơ chế scheduler trực tiếp thay đổi service. Các can thiệp đó cần một thiết kế thực nghiệm riêng. Claude rà lại kết quả ở vòng ba và đồng ý không mở thêm seed xác nhận cho các rule đã thử. [Rà soát cuối vòng](claude/round3_response.md) [Bản xác nhận 120 m](../2026-12-07_huong3_sys2/guard120/evaluation.json)

## Tái lập

240 ca native mới cho nhánh risk chạy local trong 24,17 s. Hai replay thêm sidecar phía thu dùng 480 ca cũ, mỗi panel chạy khoảng 17 s. Check đáng kể gồm 39.366 timeline toy, độc lập tái lập 65 quyết định duyệt và cận 7,09% của bài risk, độc lập tái lập 141 episode issued cho guard UE, và đối chiếu SHA raw trước/sau instrumentation. Full confirmation/shift đã dành giữ chưa mở, do pre-check không đạt. [Lệnh và manifest](REPRO.md)
