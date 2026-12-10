# G0-E · Tham số cho các lối thoát của H-AMP

Doan Van Tai phụ trách. Codex tiếp quản và đối chiếu theo brief Claude ngày 10/12/2026. Các dòng “mã” là hành vi ở commit được chỉ rõ. Các dòng “đo” chỉ áp dụng với cấu hình của nguồn.

## GCC và probe hồi nhanh

| Tham số | Giá trị và điều kiện | Căn cứ |
|---|---|---|
| BWE khi overuse | Mặc định beta 0,85 nhân throughput ước lượng. Nếu kết quả vượt 5 kbps thì trừ 5 kbps. Có nhánh dùng estimate dung lượng gần nhất. Điều kiện kẹp và field trial có thể đổi kết quả | Mã W1, dòng 34–35, 70–80, 271–294 |
| Tăng estimate | Nếu có estimate dung lượng thì additive. Khi chưa có, nhân tối đa 1,08 cho mỗi cập nhật đủ 1 s, với phần tăng tối thiểu 1 kbps trước các giới hạn khác. Additive dùng `max(4.000, 8·L/(2·(RTT+0,100))) bps/s` với L là kích thước gói trung bình suy từ 30 frame/s, tối đa 1.200 byte | Mã W1, dòng 191–204, 240–269, 342–361 |
| Estimate dung lượng | Smoothing alpha 0,05 khi nhận acknowledged rate ở overuse và 0,5 cho probe rate. Proxy phương sai chuẩn hóa kẹp [0,4; 2,5]. Cận dùng estimate ± 3 độ lệch chuẩn nội bộ, với cận dưới không âm. Đây là nội suy của controller | Mã W2, dòng 18–77 |
| Ngưỡng overuse | Smoothing 0,9, gain 4, ngưỡng ban đầu 12,5. Adaptation dùng 0,0087 khi ở ngoài và 0,039 khi trong ngưỡng, kẹp [6; 600]. Hệ số thuộc điểm trend nội bộ, không dùng trực tiếp như SLO trễ | Mã W3, dòng 37–38, 160–178, 267–324 |
| Probe sau giảm | Bước giảm dưới 0,66 lần loss-based estimate trước, rồi nhận tín hiệu hồi từ overuse khi ALR/ALR vừa kết thúc dưới 3 s hoặc field trial bật. Probe ở 0,85 lần estimate cũ nếu điều kiện state, trần estimate và khoảng cách thời gian cho phép. Hạn từ lần giảm dưới 5 s và khoảng từ probe trước hơn 5 s | Mã W4, dòng 45–68, 328–335, 387–419. W5, dòng 505–537, 630–655 |
| ALR và pushback | Ba mức mặc định của ALR là tỉ lệ cấp budget 0,65, ngưỡng vào 0,80 và ngưỡng ra 0,50, có field trial. Congestion-window pushback thay đổi target encoder theo lượng byte đang chờ so với data window. Mức tối thiểu pushback mặc định 30.000 bps nếu nguồn cao hơn mức này | Mã W6, dòng 60–62. W7, hàm `UpdateTargetBitrate`. W8, dòng 28–30, 93–110 |
| Bật trong sản phẩm | Danh mục upstream có tên trial và hạn khai báo, còn mã vẫn truy vấn trạng thái trial. Bản probe cache từ Chrome Linux stable `159.0.8154.58`, pin `e4a7ca72...`, có cùng byte với upstream đang đọc. Tên này không có trong snapshot testing config của Chrome đã kiểm. Chưa xác nhận cấu hình Variations trên từng thiết bị, cuộc gọi Meet hoặc phiên Domino | W4, W9, log Gitiles và cache Chrome của lane |

Ví dụ tính tay ở nhánh additive. Với RTT giả định 40 ms và gói trung bình không quá 1.200 B, phần tăng không quá 34,29 kbit/s mỗi giây. Thiếu 1 Mbps thì mất ít nhất khoảng 29,17 s nếu nhánh này chạy suốt và không có probe hoặc cập nhật estimator khác. Ví dụ minh họa thang thời gian của mã, không dự báo cuộc gọi đã đo.

## Thang bitrate và dung lượng

| Tham số | Giá trị và điều kiện | Căn cứ |
|---|---|---|
| Video Domino ở cell ít giới hạn | Gửi thực tế khoảng 2,7–2,9 Mbps DL và 5,6–5,7 Mbps UL cho cùng video. Mốc 2,9 và 5,7 dùng trong phép thử bitrate tĩnh hậu kiểm | Đo qua trace G0-P §3, `qoe_sessions.csv` |
| Domino FDD 15 MHz | Proxy DCI cho trung vị dung lượng DL khoảng 25–45 Mbps trong bốn phiên đã chọn. RNTI khác dùng khoảng 3–12% PRB, P90 theo giây 10–32%. Giả định UE có thể dùng PRB dư với MCS gần nhất | Proxy G0-P §3 và §7. Không dùng làm phân vị dung lượng đầu cuối |
| Domino TDD 100 MHz | Trung vị target quan sát khoảng 12–13 Mbps. Chưa có proxy DCI đã chấm cho TDD 100 MHz. Target của app và dung lượng đường truyền là hai đại lượng khác nhau | Đo target G0-P §3 |
| QCON, tải thương mại khi lái | 16,3 Mbps trung bình và P01 1 FPS với WebRTC một đường. 23,5 Mbps, P01 51 FPS khi cộng thông lượng hai đường trong emulation cùng tuyến. Tải thử tối đa 25 Mbps, cấu hình 1080p/60 FPS | Đo và emulation riêng, Q1 §3.1–3.2, Hình 3 |
| Meet và Zoom | Meet 1080p tới 3,6 Mbps mỗi chiều. Zoom Web App 1080p khuyến nghị 3,8 Mbps UL và 3,0 Mbps DL. Đây là yêu cầu kết nối công bố | Tài liệu chính thức M1 và M2 |
| GeForce NOW và Xbox | GeForce NOW PC 15 Mbps 720p60, 25 Mbps 1080p60. Xbox 10 Mbps thiết bị di động và 20 Mbps console/PC/tablet theo trang dịch vụ. Đây là yêu cầu hoặc khuyến nghị kết nối | Tài liệu chính thức M3 và M4 |
| Video điều khiển từ xa | Repo Remote Piloting dùng H.264 1080p30, các arm GCC, SCReAM hoặc bitrate cố định. Không đưa một mức min/max chung cho điều khiển từ xa | Dữ liệu và paper R1 §3.1–3.3, PDF tr. 4–6 |

Chưa có phân bố dung lượng khả dụng sau sự cố được đo theo cùng thước cho FDD hẹp, TDD mid-band và mmWave. QCON và Domino cho các bối cảnh đo cụ thể, còn con số sản phẩm là mục tiêu hoặc khuyến nghị kết nối.

## Tần suất và tín hiệu triển khai

| Tham số | Giá trị và điều kiện | Căn cứ |
|---|---|---|
| Bất thường QoE của Domino | Khoảng 5 bất thường chất lượng/phút ở dữ liệu thương mại theo detector của bài. Gán 28% cho cross traffic, 42% cho retransmissions, 12% cho poor channel. Bài cũng báo RRC transition tới 3–4 lần/phút ở điều kiện đã đo | Đo D1 §1, §4 và §5, PDF tr. 2, 7, 11. Đơn vị và detector khác đợt G0-P |
| Đợt theo định nghĩa G0-P | 58 đợt đủ OWD trên 97,05 phút-hướng ở FDD 15 MHz, khoảng 0,60/phút-hướng. Không gán tần suất này riêng cho HARQ, RLC hay RRC | Tính lại từ trace, audit G0-P. TDD chỉ có một phiên đóng góp 7 đợt |
| Grant và retransmission RLC | QCON đưa ví dụ OpX timer 80 ms, status prohibit 35 ms, chờ grant tối đa 15 ms trong đường xử lý đã nêu. Cộng 130 ms là mốc trường hợp xấu trong ví dụ, không phải phân vị tần suất | Q1 §5.4, Hình 11, PDF tr. 9 |
| T-Mobile L4S | Công bố Q3/2025 nói L4S triển khai trên toàn bộ site 5G của nhà mạng. Đây là công bố operator, không xác nhận ECN/L4S hoạt động ở từng phiên Domino tháng 4–5/2025 | T1, tr. 4. L4S của FaceTime đo được ở ISP broadband trong P1, §2–5 |
| ANBR và ANBRQ | NR MAC có bản tin recommended bitrate theo logical channel và chiều, cùng thủ tục query. MTSI mô tả ANBR/ANBRQ. Hai tiêu chuẩn xác nhận giao diện, chưa xác nhận sẵn cho WebRTC thông thường trên mạng thương mại | S1 §5.18.10 và §6.1.3.20. S2 §10.7 |
| Android và iOS | Android có getLinkUpstreamBandwidthKbps và getLinkDownstreamBandwidthKbps, ước lượng hop đầu. iOS NWPath công bố interface, trạng thái và linkQuality. Chưa có bằng chứng trong hai API rằng app lấy được capacity NR còn trống với timestamp theo đợt | API A1 và A2 |

Sản phẩm và thuật toán phải đọc riêng. Chrome pin libwebrtc, nhưng tài liệu Meet/Zoom ở trên xác nhận bandwidth requirements. P1 xác nhận L4S cho FaceTime trong môi trường họ đo. Pudica §5.1–5.2 mô tả triển khai trên Tencent START. Các trang Microsoft và NVIDIA xác nhận yêu cầu kết nối. Chưa xác nhận cấu hình GCC/CCA hiện hành và việc bật RapidRecovery trên Meet, Zoom, Teams, Discord, FaceTime, GeForce NOW hay Xbox từ các nguồn đã kiểm.

[Danh mục nguồn có đường dẫn](SOURCES.csv) · [Nhật ký tra cứu](SEARCH_LOG.md) · [So sánh bitrate cố định và probe](../decision_support/ESCAPE_CHECK.md)
