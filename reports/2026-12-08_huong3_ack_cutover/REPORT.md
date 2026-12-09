# Paper 3 · bảo vệ deadline gói cũ bằng phản hồi từ UE
Doan Van Tai, 08/12/2026.

## Phương án thực hiện
Giữ hướng system với cùng site switch, lịch release, 50 PRB và SLA app-to-RLC 12 ms/5% inclusive of refusals. Lỗi ở mốc 332 không phải lỗi của 17 gói trước snapshot 320 ms, mà của cohort rộng hơn, phát trước lúc đổi replica 336 ms. Bộ điều phối mới lấy danh sách ID gói cũ đã gửi và deadline gốc. UE xác nhận sau khi mọi gói này hoặc đã reassemble hoặc hết hạn. Bộ điều phối có thể mượn PRB sau khi nhận xác nhận hoặc khi deadline cuối theo sổ local qua. Điều kiện fit của UE cạnh tranh dùng buffer báo cáo và TBS còn lại. Kiểm từng deadline của UE cạnh tranh riêng. Gói bị từ chối vẫn tính miss và ID của chúng được giữ trong trace.

Định lý bảo vệ gói cũ cần cùng prefix hành vi dữ liệu tới lần can thiệp đầu. Phân loại đúng/trễ của mỗi gói cũ lúc đó đã được xác định bởi một lần reassembly hoặc bởi deadline đã qua. Đường điều khiển mô phỏng trễ truyền hai chiều, không tác động RNG/data-plane LTE. Kiểm UDP loopback gồm gửi/nhận đúng request-reply và mất reply thì dùng expiry. Đây là kiểm mã hóa và nhánh điều khiển, chưa có đo overhead điều khiển trên RAN thật.

## Khám phá và lựa chọn
Hai panel development 54 ca mỗi kênh. Quét 28 arm với 0/0,5/1/2/4 ms, mất thông báo, fixed time, queue và reserve cạnh tranh. Tôi giữ lần input-validation thất bại ở hai thư mục partial. Một arm dùng 1.076 B vượt giới hạn cũ 1.024, sau khi tăng giới hạn chương trình mới chạy panel đủ. Trong 1.188 đối chiếu phản hồi trên EPA development, tất cả trace dữ liệu giống baseline trước lần mượn đầu. Fallback mất reply byte-match mốc cố định ở 50/54 ca. Bốn ca còn lại hết deadline gói admitted trước mốc cố định do đợt gói cuối đã bị từ chối.

Thử tiếp chín arm với cap 4/5 nhóm đầy đủ trên cùng seed development. EPA 1 ms, cap 4 giảm 3.693 xuống 3.522 miss so với cap 3 và cùng 30/54 ca đạt. EVA giảm 3.843 xuống 3.656 miss và cùng 26/54. Cap 5 cho cùng kết quả. Reserve 546 B mất phần lớn lợi ích, nên chọn cap 4 và reserve 16 B. So với chờ 348 ms cùng cap, development 30 so với 29/54 trên EPA và 26 so với 26/54 trên EVA. Đo độ trễ/tính an toàn độc lập trên seed mới.

[Thiết kế](DESIGN.md) · [Khóa xác nhận](CONFIRM.md) · [Mã và lệnh](REPRO.md) · [Phản biện trước khi kiểm](review/DESIGN.md)

## Kết quả trên seed mới
Cùng baseline RAN radio3, hai profile 162 ca. Cả ba arm có phản hồi 1 ms, 4 ms hoặc mất phản hồi đều có 0 đảo nhãn gói cũ và UE cạnh tranh, so incumbent. Prefix dữ liệu trước lần mượn khớp 972/972, với trace packet và grant quan sát được. Số ca đạt SLA giống fixed expiry từng nhãn, 86/162 trên EPA và 73/162 trên EVA. RAN incumbent lần lượt 87 và 72. Trong một ca EPA mất compliance so incumbent, 10→19 trên 216, 12 gói mới trễ và 3 gói phục hồi sau cutover. Một ca EVA cải thiện 28→7 trên 216. Không thay tiêu chí khi nhận kết quả. Lợi ích thêm từ hồi đáp là mốc yêu cầu trung vị t345 thay t348, 4/5 protected miss ít hơn so với fixed expiry. Ở 1 ms, yêu cầu mượn đến trước phát gói burst cuối chỉ trong 11/54 EPA và 8/54 EVA ca mở gate. Request active 280–496 B, reply 16 B. Còn khi dùng t340 cố định cùng cap và demand fit, EPA đạt 92/162 nhưng EVA tạo 7 gói cũ trễ mới và đạt 78/162. Mốc t332 tạo 4 old + 1 competing mới trễ trên EVA.

Thử quan sát RAN rằng đã gửi hết byte cũ trong bốn cấu hình đệm 0–3 ms trên dev. Trên 108 ca EVA mới, radio incumbent 53 đạt SLA, mọi arm ACK/zero/2-ms MAC-drain cùng 56 với đúng từng nhãn, 0 gói cũ và cạnh tranh trễ mới. Tổng protected miss 6.888 (ACK), 6.740 (MAC zero), 6.865 (MAC+2). Các count diễn giải trong profile và số lần kiểm đã làm. MAC-drain có thể còn packet in-flight, nên quan sát này không thay điều kiện bảo vệ của phản hồi ứng dụng.

Tổng 7.452 native arm-episodes đủ manifest (3.024 dev feedback, 972 thử cap 4 và 5, 2.268 truth, 756 dev MAC và 432 truth MAC); ngoài ra có các lần smoke và hai batch dev partial. Độc lập chấm đủ 2.700 lần held-out và 1.512 lượt EVA development bổ sung. V07 là long paper theo hướng system, đã áp dụng các đề xuất của Claude về clock bound, một ca EPA trượt thêm, phân biệt thời điểm loan request và hiệu quả SLA, và đối chứng MAC. v06 cố định theo SHA. Phần lời văn chỉ nhận observed zero competitor reversals, không suy thành bảo đảm cho mọi UE. Bản draft dùng để GVHD review.

[Truth EPA](truth_epa.json) · [Truth EVA](truth_eva.json) · [Phân tích thời điểm](phases.json) · [Đối chứng MAC](mac_confirm.json) · [Phản biện bản v07](review/FINAL.md) · [Nhận xét đối chứng MAC](review/TRANSMITTER.md)
