# Paper 3 · Tổng hợp G0 cho H-AMP

**Ngày 10/12/2026. Người phụ trách Doan Van Tai.** Claude soạn kế hoạch và chạy G0-P ban đầu. Codex tiếp quản phần phối hợp theo ủy quyền, giao ba phiên riêng kiểm G0-P, G0-E và G0-L, rồi đối chiếu kết quả. Phần tổng hợp và phép kiểm lối thoát là phân tích AI.

## Kết luận G0

**HOLD.** H-AMP còn được giữ theo luật sàng Domino đã khóa. Điều kiện của [kế hoạch tìm lại bài toán](../PLAN.md) để mở thực nghiệm khám phá yêu cầu có bằng chứng rằng lối thoát đơn giản không đủ trong vùng tham số có nguồn. Dữ liệu hiện có chưa cho thấy điều đó. Hồ sơ G0 giữ ứng viên ở mức hiện tượng cần kiểm, chưa chốt RQ hay xây phương pháp.

## Tiền đề trên dữ liệu

| Cell T-Mobile | Đợt có OWD dùng được | Trung vị tỉ số theo luật | Vế dung lượng |
|---|---:|---:|---|
| FDD 15 MHz | 58 ở 4 phiên | 24,9745 | Proxy DCI 71,40% thời gian, còn 48,95% khi nhân dung lượng 0,5 |
| TDD 100 MHz | 7 ở 1 phiên (0423) | 0,367 | Chưa tính được |

Tỉ số là `T_app / max(T_net, 1 s)`. Trong biến thể chính, sàn 1 s tác động tới 48/58 đợt của cell 15 MHz và 7/7 của cell 100 MHz. Chỉ 32/58 và 1/7 đợt tương ứng có OWD trượt ở trên ngưỡng ngay tại điểm lưới đầu tiên. Do đó 24,97 là thống kê theo cách định nghĩa đã khóa, không định lượng trực tiếp một gián đoạn vô tuyến. Bỏ từng phiên 15 MHz cho khoảng trung vị 19,42–36,54, nhưng bỏ gộp đợt cho 2,12 và dùng trendline với tập phiên rộng hơn cho 0,76. Hai thay đổi cuối khác giả định hoặc quần thể, không dùng để chấm lại luật khóa.

Cell 100 MHz có hai phiên căn được OWD. Đợt duy nhất của 0419 nằm ngoài miền OWD và không góp vào trung vị. Cột chi tiết của báo cáo lịch sử đếm thừa một đợt UL ở mỗi cell. Rà mã và dữ liệu cũng thấy ghi chú “DL không overuse” không khớp với các đợt có trigger overuse trong CSV phần 15 MHz DL. Dùng [audit độc lập](P_premise/audit/REPORT.md) để đọc các đính chính, giữ nguyên báo cáo và output lịch sử.

Nguồn Lithuania bổ sung **40 phiên, 2.444 dòng theo giây**. Phép sàng hậu kiểm theo PCC HARQ thấy **90** đợt proxy. Trong **43** đợt về lại vùng HARQ yên, **5** đợt có VMAF giảm. Ba đợt hồi VMAF trong cửa sổ 5 s, một trong ba hồi sau khi HARQ yên. Hai đợt còn lại vẫn giảm ở giây 5. Với throughput, **2/43** đợt giảm theo ngưỡng của phép sàng. Nguồn này đo HARQ, throughput và VMAF ở nhịp 1 s, thiếu GCC target, OWD và dung lượng khả dụng. Xác nhận độc lập đúng đại lượng H-AMP vẫn chưa đánh giá được. Domino cho thấy tải PRB của RNTI khác thấp ở các phiên đã xem, còn phân loại theo retransmission, grant và đường WAN chưa xác nhận. [JSON audit](P_premise/audit/audit.json) · [CSV proxy Lithuania](P_premise/audit/lithuania_proxy_events.csv)

## Lối thoát và mức tải

Với cùng video trong vùng FDD 15 MHz đã đo, mốc cố định là **2,9 Mbps DL** và **5,7 Mbps UL**. Sau khi giảm 50% proxy dung lượng DCI, số giây proxy còn đủ là **2.862/2.887 (99,13%) DL** và **2.693/2.897 (92,96%) UL**. GCC target quan sát đạt cùng mốc trong **1.404/2.874 (48,85%)** và **2.001/2.822 (70,91%)** giây có dữ liệu target. Các phép đếm dùng mẫu số riêng, giữ các giây thiếu dữ liệu trong bảng. Đây là phép tính trên lưu lượng quan sát. Đổi bitrate có thể đổi grant, MCS, hàng đợi và QoE. Hệ số 50% chỉ để kiểm độ nhạy.

Probe hồi nhanh đã tồn tại trong libwebrtc. Phép tính cũ cho **2.439,507/4.266,657 s (57,18%)** được gắn cờ theo proxy cuối đợt. Kiểm lại khóa ghép không đổi số này. Mã native dùng bước giảm của loss-based estimate, tín hiệu hồi từ overuse và trạng thái probe, khác điều kiện proxy. Chưa đo QoE hoặc số giây thực sự cứu được khi bật probe. [Kiểm tính tay, mã và log](decision_support/ESCAPE_CHECK.md)

Hồ sơ G0-E lưu tham số AIMD, probe, ALR, pushback, tần suất và bitrate có nguồn. Trạng thái trial theo cuộc gọi, tail capacity tương đương giữa các băng và khả năng tiếp cận ANBR của app thường chưa xác nhận. [G0-E](E_params/REPORT.md) · [Tham số](E_params/PARAMS.md) · [Nhật ký nguồn](E_params/SEARCH_LOG.md)

## Ranh giới với công trình trước

- Domino §6.2 đã đo và mô tả GCC hồi chậm sau bất thường trên 5G. Mô tả hiện tượng chung không đủ làm đóng góp của Paper 3. Phép tính độc lập trên cho thấy các đợt hồi lâu trong một nhóm phiên, với định nghĩa đợt và hồi khác detector của bài. [Domino, PDF tr. 12](https://olivermichel.github.io/doc/domino-imc25.pdf#page=12)
- Pudica có bước hồi bitrate sau khi hàng đợi rút và kiểm cơ chế trong thí nghiệm điều kiện mạng biến đổi. Vidaptive xử lý phản hồi chậm bằng cách tách nhịp gửi khỏi nhịp mã hóa, kiểm QoE trên trace cellular phát lại. Cả hai là đối chứng gần cho câu hỏi ở đầu cuối. [Pudica §4.3 và §5.4](https://www.usenix.org/system/files/nsdi24-wang-shibo.pdf#page=8) · [Vidaptive §5](https://drops.dagstuhl.de/storage/01oasics/oasics-vol139-nines2026/OASIcs.NINeS.2026.9/OASIcs.NINeS.2026.9.pdf#page=13)
- Aether dùng tín hiệu driver ở thiết bị gửi cho bộ điều khiển TCP. Thí nghiệm thương mại đo hồi tới 90% throughput sau khi trở lại vùng sóng tốt, **1,77 s** với bộ dò nút thắt và **2,23 s** khi bỏ bộ dò. Kết quả thuộc TCP throughput. Mustang sát WebRTC hơn, vì đã đo GCC và triển khai xử lý jitter trên WebRTC, với đánh giá cả emulation lẫn cellular thật theo abstract. [Aether §6.4 Hình 14a](https://doi.org/10.1145/3789240.3829143) · [Mustang](https://researchportal.hkust.edu.hk/en/publications/mustang-improving-qoe-for-real-time-video-in-cellular-networks-by/)
- QCON đã đo suy giảm khi lái xe và xử lý qua điều phối trong RAN có hai leg NR/LTE. Cần giữ riêng miền đó khi nói về WebRTC một đường trong Domino. [Hồ sơ QCON, §3 và §5](../L2_qcon/REPORT.md)

Phép đối chiếu hẹp cần hội đủ WebRTC, tín hiệu đầu cuối, đo theo từng lần hồi và 5G thương mại. Chưa xác nhận đủ bốn điều kiện đồng thời từ các nguồn đã kiểm. Mustang cần toàn văn để phân định metric và điều kiện cell. Bảng G0-L giữ 45 công trình và 5 record chuẩn/mã. [Hồ sơ G0-L](L_prior/REPORT.md) · [Bảng đối chiếu](L_prior/TABLE.csv) · [Nhật ký sàng lọc](L_prior/SEARCH_LOG.md)

## Kiểm đã chạy

- Tái chạy `code/analyze_amp.py` vào thư mục riêng. PASS, **3/3 file khớp byte**, 50,80 s wall, 51,19 CPU-s. Script `audit/audit_gate0_p.py` đọc lại GCC và OWD từ trace cho **65/65** đợt đủ dữ liệu, dùng onset và offset đã lưu. Bước phát hiện đợt và căn lại đồng hồ thuộc lần chạy nguyên mã. Hai lệnh và đường dẫn môi trường nằm ở [báo cáo audit](P_premise/audit/REPORT.md).
- `python3 -I G0/decision_support/check_escape_envelope.py` chạy hai lần trên bốn phiên cùng đầu vào. PASS fixture và replay byte-match của 16 dòng kết quả. [Mã](decision_support/check_escape_envelope.py) · [CSV](decision_support/escape_envelope.csv) · [Log thời gian](decision_support/escape_envelope.log)
- `sha256sum -c` xác nhận forecast, lựa chọn phân tích, mã `analyze_amp.py` và 165 file đầu vào. Hai file nguồn libwebrtc lưu cục bộ khớp bản upstream theo SHA. Xem [nhật ký kiểm nguồn](decision_support/ESCAPE_CHECK.md).
- Dùng `python3 -I` đọc lại hai CSV G0-L và CSV G0-E, đối chiếu ID, schema, đường dẫn PDF nội bộ, liên kết trong báo cáo và tính tay AIMD. PASS với phiên bản đã ghi vào tổng hợp.

## Điều kiện mở lại

Cần một nguồn đo có cùng phiên và đồng hồ cho sự cố radio, thông lượng/dung lượng sau sự cố, trạng thái GCC và QoE. Phép kiểm có tính quyết định là chạy cùng nội dung và vùng tải với GCC mặc định, GCC bật probe hồi nhanh và bitrate cố định. Cần báo đồng thời thời gian hồi bitrate và đuôi trễ/QoE, vì giữ bitrate khi dung lượng thật giảm có thể chuyển tác hại sang hàng đợi. Với trace đã lưu, không quan sát được phản thực sau khi đổi bộ điều khiển. G0 chưa tạo kết quả thực nghiệm này. Handoff giữ H-AMP để kiểm thêm nếu có phép đo phù hợp.
