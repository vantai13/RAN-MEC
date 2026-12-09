# Paper 3 · Đóng vòng RAN–MEC và kiểm chi phí của cấp phát tạm thời
Doan Van Tai, 08/12/2026.

## Xây vòng điều khiển
Cài bộ điều phối chạy vào 336 ms, đọc qTX và grant đã quan sát và chọn thực sự socket của replica cho traffic mới. Có quyết định chờ từng slot, commit, và hết hạn chờ buộc chuyển. Hai ca TCP loopback gửi tổng cộng 48 yêu cầu tới đúng hai replica, xử lý một snapshot cũ và một lần forced switch. Test C++ cho mười mệnh đề của controller cơ bản qua đủ. Luồng HTTP/TCP gói điều khiển dùng local, còn outcome 12 ms đến từ LTE native ns-3. Trước cutover giữ nguyên deadline, ID và release, kể cả gói bị từ chối.

## Giả thuyết đổi mốc route
21 arm × 54 ca = 1.134 lượt. Trong 19 arm có cùng RAN, cả bảy mốc cố định, queue gate và dự báo đều 31/54 với cùng nhãn. Stock 28/54 ở hai mốc kiểm. Cố định chờ 8 ms giảm đúng bốn miss trong một ca, 53/54 ca có số miss y hệt. Oracle chọn mốc tốt nhất trong bảy mốc không thêm ca đạt SLA. Gate q4240 tự nguyện chuyển 30 ca, 28 đạt và 2 trượt. Mọi forced switch tách khỏi số duyệt. Đây là bằng chứng về cửa sổ và topology đã thử.

## Chẩn đoán, Claude và các thay đổi được kiểm
Sau kết quả route, Claude yêu cầu tách tác dụng của có thêm PRB, thời điểm cấp và chi phí chuyển từ UE nền. Nhánh loan kiểm một/hai full RBG, các cửa sổ cố định, các tín hiệu riêng của MEC/RAN, tín hiệu ghép và cấu hình giảm MCS để cap TBS. Trên cùng 54 ca dev mới, radio-only 30/54; mượn hai RBG suốt cửa sổ 34/54 nhưng +136 competing misses, 129 gói cạnh tranh đúng hạn sang trễ ở scope mốc từ 332 ms, và 27/54 đạt SLA đồng thời không làm hại gói cũ và UE nền. Oracle trên tập arm đã thử chỉ thêm bốn case về SLA, hai case khi giữ per-packet protection. Cap TBS làm giảm SLA và gây hại gói cũ. Gating plan-only hoặc joint theo burst trong cửa sổ ngắn không cải thiện số episode.

Bản sửa theo yêu cầu phục vụ của UE nền dùng TBS còn lại và queue bytes mà scheduler nhìn thấy cộng 16 byte overhead. Kéo dài hai RBG có điều kiện đạt 32/54, 3.161 miss target so với 3.699 của radio-only, và zero competing reversals. Cho thêm copy thử max ba RBG, bắt đầu 324 hoặc 332, cố định hoặc theo qTX. Bản queue trigger max ba từ 324 đạt 33/54 và 2.996 miss, cùng số ca đạt với fit cố định, 653 slot được controller cấp quyền so với 792 của fixed. Chi phí thực phải đọc từ lịch PRB vì quyền mượn không luôn được dùng. Matched pre-320 và pre-336 old reversal bằng 0. Các kết quả trên là development.

Claude nhắc không đồng nhất control-path wiring, thêm tài nguyên RAN, và giá trị thông tin MEC. Evidence hiện chỉ cho thấy gain do RAN; kế hoạch MEC có sẵn trong simulator và chưa chứng minh đóng góp riêng của kết hợp thông tin. TBS đủ phục vụ báo cáo backlog vẫn là ước tính; số byte cập nhật qua RLC SAP có độ trễ và HARQ có thể làm biến động completions. Thiết kế xác nhận khóa SHA, dùng pha EPA và chuyển sang EVA riêng. Đồng thời hậu kiểm toàn bộ competing releases để phát hiện ảnh hưởng trước/sau cửa sổ chính.

## Tài liệu và mã
- [Cài đặt và scope](INTEGRATION.md), [thí nghiệm route](ROUTE_RESULT.md), [chọn policy và ngưỡng khóa](CONFIRM.md).
- [Review Opus sau route](review/CLAUDE.md) và [review sau vòng loan](review/FOLLOWUP.md).
- [Lệnh và manifest](REPRO.md), [kết quả route](dev_comparison.json), [kết quả loan dev](loan_dev_comparison.json), [fit dev](fit_dev_comparison.json), [fit2 dev](fit2_comparison.json).

## Hai lần xác nhận độc lập
Deadline chính 12 ms và 5% miss inclusive of refusals. n=108 mỗi panel, 36 phiên kích hoạt theo backlog. So với radio3_now cùng trace.

| Freeze | EPA đạt SLA so với baseline | EVA đạt SLA so với baseline | Điều kiện theo từng gói |
|:--|--:|--:|:--|
| Mở từ 324 ms | 69 so với 61 | 57 so với 49 | EPA 11 cạnh tranh reversals. EVA 5 cạnh tranh và 27 old pre-336 reversals. Joint FAIL cả hai. |
| Mở từ 332 ms | 61 so với 56 | 56 so với 49 | EPA 0 old và 0 cạnh tranh, joint PASS. EVA 0 cạnh tranh và 17 old pre-336, joint FAIL. |

Mốc 332 ms, EPA +5/108 giữ nguyên nhãn 103 ca còn lại, +13,89 pp trên 36 ca kích hoạt, paired exact one-sided p=.03125. Miss giảm 8.245→7.229, UE cạnh tranh giảm 11.537→11.535, thêm chín deliveries. So cùng grant tối đa và fit, fixed 332 và queue 332 đạt y hệt 61/108. Số PRB-slot bổ sung ở target giảm 5.429→4.637 khi dùng qTX trigger, giảm 14,59%. Đây là lợi ích sử dụng tài nguyên so với fixed fit, nghĩa là vẫn cấp tài nguyên lớn hơn radio-only. Không quan sát thêm deadline miss của UE cạnh tranh trên toàn cửa sổ. EVA báo riêng. Ở mốc 332, +7/108, +19,44 pp trên 36 active, exact p=.0078125, cạnh tranh 0 reversals và 10 recovered; 17 old pre-336 reversals là điều kiện khóa khiến phương án fail.

Mốc 332 bảo vệ theo thời gian cho cohort có app release trước 320 ms, vì deadline cuối của nó là 331,22 ms. Các gói nguồn được phát trong [320,336) có SLA tới 347,22 ms. Suy bảo vệ từ mốc 332 cho cohort thật của switch là sai. Chẩn đoán witness EPA id107 cho biết ở 334–338 ms arm t324 cấp cho UE nền 15 PRB/1.383 byte thay vì 24 PRB/2.196 byte. Các decode của UE nền trong cửa sổ đó thành công theo log dù tám gói cạnh tranh đã đổi nhãn deadline sau đó. PHY log này cho thấy capacity và timing cũng phải đưa vào phân tích, ngoài câu chuyện lỗi giải mã grant. Ba trace đối chứng đều byte-identical trong replay. Xác định RNTI nền từ sự kiện bg_rx, vì gán theo số mặc định của run khác dễ đọc nhầm.

[Truth mở sớm EPA](truth_epa_summary.json) · [Truth mở sớm EVA](truth_eva_summary.json) · [Khóa mở muộn](LATE_CONFIRM.md) · [Truth mở muộn EPA](late_epa_summary.json) · [Truth mở muộn EVA](late_eva_summary.json) · [Chẩn đoán competing](competing_diagnosis_epa.json) · [PHY UE cạnh tranh đúng RNTI](phy_competing_verified.json)

## Đối chứng theo phản biện cuối của Claude
Panel EPA có cạnh tranh burst, 108 ca mới. Cùng mốc 332 và ngân sách lệnh chừng 45–46 group-slots mỗi ca được mở, hai lịch không nhìn backlog cạnh tranh (2 nhóm × 23 slot và 3 × 15) thêm đúng một ca đạt SLA so với 58/108 của radio-only. Chúng làm 482 và 718 gói UE cạnh tranh mới trễ; p95 delay cạnh tranh tăng 36,89→37,89 ms. Fit giữ 58/108, không có reversal hay thay đổi p95. Fit thật sự chỉ thêm 45 PRB-slot trong panel stress so với 4.632 và 4.432 của hai lịch blind. Vì tài nguyên thực không match, không dùng so sánh này để quy lợi ích tại cùng mức phân bổ. Kết quả chỉ ra fit gần như abstain khi không có headroom ở UE cạnh tranh. Đây là giới hạn phạm vi bổ sung cho mức gain trong panel EPA hỗn hợp.

[Phản biện vòng cuối](review/CLOSEOUT.md) · [Thiết kế đối chứng](BLIND_CHECK.md) · [Kết quả blind](blind_summary.json) · [Độ trễ UE cạnh tranh](blind_competing_latency.json)

## Chờ hết deadline của toàn bộ cohort cũ
Hậu kiểm EVA với ba cấu hình mới trên 108 ca đã mở. Radio-only 49/108. Chờ tới 340 ms đạt 52/108, 344 ms 50/108, 348 ms 50/108. Tại cả ba mốc không có gói cũ hay cạnh tranh trở thành trễ so với radio-only. Mốc 348 qua 347,22 ms, deadline muộn nhất của cohort phát trước mốc đổi 336. Phần gain lớn hơn ở 332 ms mất đi phần lớn khi ưu tiên bảo vệ hết cohort. Ba gain ở 340 chỉ tương đương 8,33 pp trên 36 ca kích hoạt, p một phía .125. Đọc ở mức chẩn đoán và giữ verdict EVA trên panel khóa.

Mức đánh giá là **TỐT trong scope EPA hỗn hợp**, với RAN-side gain được xác nhận và wiring end-to-end đã kiểm, **giới hạn ở EVA và khi UE cạnh tranh không có headroom**. Vẫn đi hướng system. Khẳng định thêm giá trị của thông tin kế hoạch MEC, khả năng bảo đảm SLA hoặc deployment thật sẽ cần bằng chứng riêng. Tổng 7.236 arm-episodes qua các batch, thêm smoke và ba PHY replay. Không thay PDF v06, giữ memo hệ thống riêng.

[Khảo sát thời điểm đợi](EXPIRY_CHECK.md) · [Kết quả mốc đợi](expiry_summary.json) · [Audit batch đợi](expiry_audit.json) · [Tài liệu tái lập](REPRO.md)
