# SYS4 · Receiver feedback có đáng dùng khi cutover RAN–MEC?

**Doan Van Tai · 08/12/2026.** Báo cáo nghiên cứu nội bộ do Codex soạn từ đề xuất đánh giá v07. Kiểm toán Property 1 và đối chiếu độc lập do agent Codex riêng thực hiện.

## Câu hỏi và cách kiểm

Câu hỏi là liệu tín hiệu receiver có đem lại lợi ích SLA đủ lớn khi RAN đã có cách chờ deadline hết hạn với cùng lending policy. RAN chuyển replica tại 336 ms. Mọi phương án giữ 50 PRB/cell. Các phương án lending giữ trần bốn RBG và 44 lần bật, kiểm backlog protected 2.120 B và reserve 16 B cho hàng đợi cạnh tranh. Chỉ đổi thời điểm được phép áp dụng lending. Incumbent giữ tài nguyên partial RBG và admission guard trong v07. Fixed expiry cho phép từ slot 348. Local expiry dùng hạn cuối của các gói cũ đã admission ở sender. Hai đối chứng expiry không cần thông báo receiver.

Mỗi packet protected đạt deadline nếu reassembly trong 12 ms từ release. Một ca đạt SLA nếu tối đa 5% gói trong cửa sổ release 320–368 ms trễ, gồm gói bị từ chối admission. Phân loại old giữ riêng gói release trước 336 ms. Phân loại competing giữ cửa sổ 320–388 ms. Cổng RAN đánh giá backlog tại 320 ms trước khi có can thiệp. Giảm packet misses và tăng số ca đạt SLA là hai kết quả đo riêng.

Ngưỡng đã khóa trước khi đọc hai panel mới. Receiver lý tưởng và RTT 1 ms phải có hiệu ứng paired dương, tăng ít nhất 10 điểm phần trăm trong tập gate-open, exact sign test một phía (p<.05), đồng thời giữ an toàn quan sát được trên hai cohort. Thiết kế không dùng kết quả loss, latency khác hoặc một ô sensitivity để thay thước đo chính. [Thiết kế](SYS4_DESIGN.md) · [Quy tắc và panel](CONFIRM.md) · [SHA-256](lock.sha256)

## Tái chấm v07

Từ **2.268 raw trace** của 324 ca v07, ra lại số trong nhận xét. Incumbent, fixed expiry và receiver 1 ms cùng có 159/324 ca đạt SLA trên tổng hai kênh. Cặp fixed expiry và receiver giữ nguyên nhãn SLA trên từng ca, cùng phân loại old và competing. Số protected misses lần lượt là **23.398, 21.978 và 21.969**. Bước dùng lending giảm 1.420 misses. Bước chọn thời điểm bằng receiver giảm thêm 9 misses, tương ứng 0,041% so với fixed expiry. Median request ở ca gate-open có yêu cầu là 345 ms ở RTT 1 ms và 348 ms ở expiry. Incumbent và fixed expiry bằng số ca tổng nhưng có một ca đổi nhãn theo mỗi chiều. Cho loan theo mốc 332 hoặc 340 ms đạt 172 và 170 ca, đi kèm lần lượt 4 và 7 gói cũ thành trễ ở EVA. Mốc 332 còn làm một gói cạnh tranh thành trễ. [Log](reproduction.log) · [EPA](truth_epa_v07_rescore.json) · [EVA](truth_eva_v07_rescore.json)

## Panel mới · lattice gốc

Mỗi arm có 108 ca, chia đều EPA và EVA. Có 36 ca mở cổng. Số cặp SLA thắng/thua so với fixed expiry ghi ở bảng. Cột cấp sớm đếm ca có **borrowed full RBG xuất hiện trong scheduler DCI trước 348 ms**. Cột cơ hội đếm số ca có cấp sớm trùng với ít nhất một gói lỡ hạn dưới fixed expiry, đã phát và còn byte chưa xuống MAC tại slot xét.

| Điều kiện | Đạt SLA | Thắng/thua | Misses | Cấp sớm | Có cơ hội |
|---|---:|---:|---:|---:|---:|
| Incumbent | 52 | 0/1 | 8.180 | 0 | 0 |
| Fixed expiry | 53 | 0/0 | 7.493 | 0 | 0 |
| Local expiry | 53 | 0/0 | 7.478 | 2 | 1 |
| Receiver lý tưởng | 54 | 1/0 | 7.471 | 10 | 2 |
| Polling RTT 0 ms | 54 | 1/0 | 7.471 | 10 | 2 |
| RTT 0,5 ms | 54 | 1/0 | 7.471 | 10 | 2 |
| RTT 1 ms | 54 | 1/0 | 7.471 | 10 | 2 |
| RTT 2 ms | 54 | 1/0 | 7.471 | 9 | 2 |
| RTT 4 ms | 54 | 1/0 | 7.472 | 9 | 2 |
| RTT 8 ms | 53 | 0/0 | 7.478 | 6 | 1 |
| Mất reply, dùng expiry | 53 | 0/0 | 7.478 | 2 | 1 |
| MAC-drain, chờ 0 ms | 54 | 1/0 | 7.367 | 16 | 7 |
| MAC-drain, chờ 2 ms | 54 | 1/0 | 7.460 | 13 | 4 |

Ideal và RTT 1 ms cùng tăng **1/36 ca mở cổng, 2,78 điểm phần trăm, (p=0,5)** so với cả hai expiry. Cả hai giảm 22/7.493 misses, hay 0,29%, so với fixed và 7/7.478, hay 0,094%, so với local. Hai receiver arm có cùng tập ID miss và cùng lịch grant trong cả 108 cặp. Ca SLA thắng nằm ở EPA, 29 lên 30/54. EVA giữ 24/54 và 3.816 misses. Trong ca đóng cổng, toàn bộ arm có cùng tập ID trễ. Mọi arm ở panel này có 0 gói cũ và 0 gói cạnh tranh từ đúng thành trễ so với incumbent. [Fixed](mixed_expiry_summary.json) · [Local](mixed_local_expiry_summary.json) · [Hình timing](sys4_timing.pdf)

![Số ca được cấp RBG sớm, có cửa sổ cơ hội, và đổi trạng thái SLA trong panel mixed.](sys4_timing.pdf){width=95%}

### Cơ hội theo thời điểm cấp thực

Ở 36 ca mở cổng, median thời điểm chốt nhãn gói cũ là 346 ms. RTT 1 ms nhận reply sau mốc đó khoảng 0,50 ms theo median. Trong các ca có request, request median xấp xỉ 347 ms. Trong các ca thực cấp, median DCI đầu là 347 ms với ideal và RTT 1 ms, và 348 ms với hai expiry. Trong 36 ca, **18 ca có request nhưng chẳng có full RBG loan nào**, ở cả ideal, RTT 1 ms và fixed expiry. So với local expiry trong các cặp đều có grant, ideal và RTT 1 ms đều có 9 ca cấp sớm hơn. So với mốc 348 ms, hai arm này có 10 ca cấp sớm với tổng 372 PRB-slot chuyển nhóm đầy đủ, và chỉ 2/10 ca trùng proxy. Cả hai ca vẫn có witness khi yêu cầu chừa 3 ms tới deadline. Bảy trong mười ca có cấp sớm đã đạt SLA ở fixed expiry.

Cách tính proxy dùng các gói miss ở fixed expiry. Tính theo mỗi slot từ 336 đến dưới 348 ms, chưa qua deadline và còn byte chưa được nộp cho MAC. Tách các ID phát sau switch vẫn giữ 2 ca trùng proxy. Bảy ID trùng proxy đổi sang đúng hạn trong paired comparison. Trong số đó, không có ID nào quan sát thấy nộp mảnh RLC ngay trong slot được cấp sớm. Chuỗi này phù hợp với việc đổi thứ tự phục vụ hàng đợi, nhưng phép đo không định danh được một slot PHY riêng cứu một gói riêng. Grant là quyết định của scheduler. Thời gian reassembly đến sau đó và dùng để chấm SLA.

Một ca đủ chi tiết để nhìn thấy hiệu ứng là **EPA 950043**, 650 m, rival steady, prefill nặng và 4 packet/ms. Fixed và local cấp lần đầu ở 348 ms, trễ 14/216 gói (6,48%). Nhãn gói cũ đã chốt ở 344 ms, reply RTT 1 ms tới 344,50 ms và burst phát lần cuối 344,22 ms. Ideal và RTT 1 ms cấp bốn RBG tại mỗi slot 345–347, chuyển sớm 36 PRB-slot. Cả hai trễ 7/216 (3,24%) và qua SLA. Bảy gói hồi phục đều phát sau cutover. MAC0 và MAC2 cũng cứu đúng bảy gói đó. RTT 8 ms cấp lần đầu 348 ms và giữ 14 misses. Witness chỉ ra có trường hợp cần can thiệp kịp thời. Cùng witness cho thấy tín hiệu receiver không có lợi thế ứng dụng riêng so với MAC heuristic ở ca này. [Fixed trace](mixed/0043_expiry.csv) · [RTT 1 ms trace](mixed/0043_rtt1000.csv) · [MAC trace](mixed/0043_mac0.csv) · [Hậu kiểm thời điểm](timing_posthoc.json)

### Chi phí control và tài nguyên đã cấp

Ở các ca mở cổng trong panel mixed, RTT 1 ms gửi **296–512 B** nội dung control logic cho request và reply, median **416 B/ca**. Tính trên cả 108 ca có 2.805 lần scan, 99.890 lần kiểm ID, và median của thời gian trung bình mỗi scan trong từng ca là **3,39 µs** trên host đang mô phỏng. Thước đo chỉ gồm vòng kiểm ID. Chi phí transport, headers, airtime, tác động cross traffic và thời gian CPU trên UE thật nằm ngoài phép đo. Local expiry và MAC-drain tạo 0 byte control bổ sung qua receiver trong mô phỏng. Arm mất reply gồm cả bytes đã gửi của reply rơi, áp dụng local fallback và khớp chính xác lịch grant lẫn ID miss với local expiry.

Cộng mọi transmission và retransmission trong trace mixed, fixed expiry cấp 411.932/548.054 PRB-slot cho protected/competing, local expiry 411.916/548.070, và ideal hoặc RTT 1 ms 412.168/547.818. Quy định 50 PRB mỗi TTI và cùng cap cho mọi arm được kiểm trên raw. Thời điểm đổi cấp làm mức sử dụng thực của từng bearer thay đổi. Không dùng tổng PRB-slot cấp để suy số packet nhận thành công.

## Sensitivity · tuổi backlog, khối lượng và pha burst

Thử chín kịch bản, mỗi kịch bản 36 ca ghép cặp gồm 18 EPA và 18 EVA. Mỗi biến thể giữ cohort prefill nặng trong lattice. Tuổi chỉ dịch đợt gói prefill ở phía sender, từ 319 ms về 317 hoặc 315 ms. Khối lượng bổ sung giảm từ 32 còn 24 hay 16 gói. Burst ứng dụng luôn có tám slot tăng tải, dịch bốn hoặc tám slot ở hai phía. Dịch qua mốc 336 ms có thể đổi thành phần cohort cũ hoặc admission trong cùng một run ID. Do đó biến thể pha đo tác động của workload quanh cutover. Đối chứng tại mỗi điểm có cùng releases và cùng admission; khác điểm vẫn có thể khác tuổi, membership và việc cổng backlog mở.

| Điều kiện | Đạt SLA / 324 | Thắng/thua với fixed | Protected misses |
|---|---:|---:|---:|
| Incumbent | 130 | 0/4 | 28.165 |
| Fixed expiry | 134 | 0/0 | 23.680 |
| Local expiry | 134 | 0/0 | 23.628 |
| Receiver lý tưởng | 137 | 3/0 | 23.497 |
| RTT 1 ms | 137 | 3/0 | 23.497 |
| RTT 8 ms | 134 | 0/0 | 23.640 |
| MAC-drain 0 ms | 144 | 10/0 | 22.612 |

Receiver lý tưởng và RTT 1 ms trùng lịch cấp grant và tập ID miss trên toàn bộ 324 cặp. Mức tăng cộng gộp là **3/255 ca mở cổng**. Tổng số ca tăng chỉ mang tính mô tả vì các biến thể pha, tuổi và khối lượng tái dùng 36 run ID. Có 79 ca thực cấp grant sớm hơn 348 ms với ideal và RTT 1 ms. Trong số đó, 17 ca trùng cửa sổ cơ hội của gói mới, kể cả với margin 3 ms. Có 78 ca có grant đầu sớm hơn local expiry trong cặp hai bên đều có grant. Số gói cũ và cạnh tranh từ đúng thành trễ là 0 khi so từng phương án với incumbent. [So fixed và từng ô EPA/EVA](sensitivity_expiry_summary.json) · [So local](sensitivity_local_expiry_summary.json)

| Kịch bản | Cổng mở | Incumbent | Fixed/local | Ideal/RTT 1 | RTT 8 | MAC0 | Chênh misses |
|--------------------------------|---------:|----------:|-----------:|-----------:|------:|-----:|--------------:|
| Mốc gốc | 36 | 17 | 17/17 | 17/17 | 17 | 17 | -7 |
| Prefill sớm 2 slot | 36 | 18 | 18/18 | 18/18 | 18 | 22 | -64 |
| Prefill sớm 4 slot | 3 | 8 | 8/8 | 8/8 | 8 | 8 | -19 |
| Burst sớm 8 slot | 36 | 8 | 8/8 | 8/8 | 8 | 8 | +0 |
| Burst sớm 4 slot | 36 | 9 | 13/13 | 13/13 | 13 | 14 | +0 |
| Burst muộn 4 slot | 36 | 17 | 17/17 | 17/17 | 17 | 17 | +12 |
| Burst muộn 8 slot | 36 | 17 | 17/17 | 17/17 | 17 | 17 | +3 |
| Prefill thêm 16 gói | 0 | 18 | 18/18 | 18/18 | 18 | 18 | +0 |
| Prefill thêm 24 gói | 36 | 18 | 18/18 | 21/21 | 18 | 23 | -108 |

Mỗi hàng có 36 ca. Cột cuối là số misses của ideal trừ fixed expiry. Cả ba ca SLA thắng nằm trong prefill bổ sung 24 gói, rival steady, rate 5 packet/ms. Cấu hình đó chuyển từ **18/36** ở hai expiry lên **21/36** với ideal hoặc RTT 1 ms và **23/36** với MAC0. Ba ca đều có 264 gói offered. Misses giảm 37 xuống 11, 24 xuống 13 và 37 xuống 11. MAC0 cũng thắng cả ba ca. Tín hiệu này đáng ghi nhận ở workload trung gian. Mức tăng 8,33 điểm phần trăm và 3 cặp thắng, 0 thua còn dưới tiêu chí đã đặt cho utility. Đối chiếu pha và khối lượng có tính sensitivity.

Ở volume 16, cổng đóng cả 36 ca. Dịch prefill sớm bốn slot để lại ba ca mở cổng, cho thấy tuổi burst còn đổi miền áp dụng của cơ chế. Với burst muộn 4 và 8 slot, receiver cấp sớm trong 11 và 9 ca nhưng protected misses tăng thêm 12 và 3 so fixed. Hai chênh lệch đều ở một run ID EVA 981042, với 43 lên 55 và 32 lên 35 misses, grant đầu từ 348 xuống 345 ms, giữ nguyên nhãn SLA. Ở ca +4 slot, grant protected tại 345 ms đổi từ 26 lên 38 PRB và kích thước TB từ 2.385 lên 3.542 B ở cùng MCS 28. Trace xác nhận lịch PHY có thay đổi. Dữ liệu này chưa quy riêng mức tăng misses cho TB size, HARQ hay thứ tự phục vụ. Zero RTT vì thế là tham chiếu timing trong cùng policy và có thể đi kèm kết quả packet kém hơn expiry. [Ca +4 expiry](sensitivity/0210_expiry.csv) · [Ca +4 RTT 1](sensitivity/0210_rtt1000.csv)


## Property 1

Bảo đảm áp dụng cho nhãn đúng hạn hoặc trễ của các gói kế thừa đã admission, với tập ID đầy đủ, quyết định retirement hợp lệ hoặc expiry nghiêm ngặt, và lịch sử có ảnh hưởng tới gói giống incumbent đến lúc đổi chính sách. Nhận lúc đúng deadline được tính là đúng hạn. Kiểm tra clock lệch cần một biên sai số an toàn. Kiểm tra năm phản ví dụ cho thấy chỉ bỏ một trong các điều kiện về clock, stale reply, completeness, prefix hoặc equality cũng có thể làm sai kết luận. Implementation LTE hiện tại dùng một epoch và clock mô phỏng chung. Kiểm stale, duplicate, danh sách thiếu và clock lệch chạy trên mô hình sự kiện hữu hạn. Phân loại gói competing được đối chiếu thực nghiệm riêng.

Audit v07 thấy **0/173.568 đối chiếu đổi phân loại cũ** ở cả hai chiều. Mô hình hữu hạn có 0 vi phạm qua 26.647 trường hợp báo retirement hợp lệ, 5.774 trường hợp expiry và 15.360 bước kiểm gate. [Property 1 và phản ví dụ](PROPERTY1.md) · [JSON](property_audit.json)

## Quyết định

**NARROW cho hướng System. STOP tối ưu độ trễ feedback trong controller và miền vừa kiểm.** Phần bảo đảm outcome của gói cũ có ý nghĩa thiết kế. Phần gain SLA của receiver chưa đủ mạnh để làm đóng góp chính của long paper. Trong 432 ca đánh giá mới, RTT 1 ms và lý tưởng trùng cả lịch grant và tập packet miss. Rút RTT về 0 không mở thêm một ca SLA nào trong cấu hình này. Thời điểm cấp tài nguyên có thể giúp ở một số ca. Lợi ích riêng so với local expiry nhỏ, còn MAC-drain tái lập các ca thắng và thêm ca thắng khác ở sensitivity. MAC0 cấp grant đầu trước mốc chốt outcome cũ của ca ghép fixed expiry trong 15/18 ca cấp được grant ở mixed và 101/128 ở sensitivity. Các cặp ideal/RTT 1 ms tương ứng đều có số lần cấp trước mốc đó bằng 0. Bảo đảm của MAC-drain cần tiền đề khác vì gói đã xuống MAC vẫn có thể chờ HARQ/reassembly.

**Đánh giá thực nghiệm.** Giả thuyết receiver feedback mang thêm utility SLA đáng kể chưa đạt tiêu chí. Bằng chứng thực nghiệm về correctness và các trường hợp timing có ích đủ để giữ câu hỏi System ở phạm vi hẹp. Cần dữ liệu workload ngoài mô hình, nhiều competing UE, chênh đường tới replica và phép đo chi phí control thật để đánh giá khả năng chuyển kết quả ra hệ thống vận hành. Property 1 chưa qua đối chiếu novelty với quiescence, ack-based draining hay barrier. FIFO certificate vẫn dùng service contract riêng, trong khi native LTE thử receiver retirement. Quyết định có làm bản mới, cùng vị trí phần FIFO trong bản đó, chờ tác giả duyệt kết quả SYS4.

## Tái lập và phạm vi review

Hai panel chạy trên máy local, gồm **3.672 lượt mô phỏng mới**. Mixed capture 279,3 giây và sensitivity capture 425,5 giây khi chạy đồng thời. Chấm và kiểm SHA-256 hoàn tất cho cả hai. Một scorer pilot có lỗi gán slot trước khi khóa, lưu nguyên log và sửa trước hai panel chính. Đối chiếu độc lập kiểm **6.480 raw traces**, gồm hai panel mới, 2.268 v07 và 540 validation. Hai bộ chấm khớp nhãn và ID gói. Với trace SYS4, kiểm grant dùng cả nhãn chuyển RBG từ scheduler và số PRB ghi ở DCI. Trace v07 có timestamp request.

- [Lệnh tái lập](REPRO.md) · [Log mixed](mixed.log) · [Log sensitivity](sensitivity.log)
- [Raw manifest mixed](mixed/manifest.json) · [Raw manifest sensitivity](sensitivity/manifest.json)
- [Mã đo trực tiếp LTE](native/rr-ff-mac-scheduler.cc) · [Mã controller](native/native.cc) · [Scorer](score.py)
- [Mã kiểm độc lập](independent_sys4.py) · [Kết quả kiểm](independent_sys4.json)

Claude Opus 5.5 XHigh đọc kết quả, đồng ý NARROW/STOP trong miền được kiểm và nhắc phân biệt thiếu bằng chứng với tương đương. Báo cáo giữ kết luận theo dữ liệu paired. Ca thắng chung với MAC cho thấy chưa xác lập lợi thế riêng của tín hiệu receiver ở ca đó. Không suy rộng về giá trị của mọi hình thức điều phối RAN–MEC, và chỉ ghi chi phí control theo bytes đã đo. Lượt phản biện dài hết thời gian, lượt brief gọn hoàn tất. Gemini Neon XHigh yêu cầu đăng nhập lại, không có nhận xét để sử dụng. [Phản biện Opus](review/FINAL.md)
