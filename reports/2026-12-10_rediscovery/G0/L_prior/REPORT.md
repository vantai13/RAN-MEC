# G0-L · Công trình gần nhất với H-AMP

Doan Van Tai phụ trách Paper 3. Codex tiếp quản lane ngày 10/12/2026 theo phân công. Các mức đọc dưới đây thuộc AI.

## 1. Kết luận

Trong các tài liệu đã kiểm, **chưa xác nhận đủ đồng thời** giải pháp chỉ dùng thông tin đầu cuối cho WebRTC, có đo độ hồi sau từng sự cố và được kiểm trên 5G thương mại. Từng phần của câu hỏi đã có công trình rất gần. Domino đã mô tả GCC hồi chậm và quan sát pha tăng kéo dài hơn 30 s. Mustang đã chỉnh WebRTC ở đầu cuối để xử lý jitter và công bố đánh giá trên mạng cellular thật. Abstract của Mustang chưa xác nhận phân tích độ hồi sau sự cố riêng trên 5G thương mại. Pudica đã có cơ chế hồi một bước sau khi hàng đợi rút. Vidaptive đã xử lý phản ứng chậm của GCC bằng điều khiển gửi độc lập với nhịp codec. Aether đã đo hồi throughput ngoài mạng thương mại với thông tin driver của thiết bị gửi. libwebrtc đã có cơ chế probe sau khi estimate sụt đủ mạnh. Vì vậy cần chọn đối chứng gần và kiểm phần tác hại còn lại sau những cơ chế này trước khi chốt RQ. [Domino §6.2](https://olivermichel.github.io/doc/domino-imc25.pdf#page=12) · [Mustang](https://researchportal.hkust.edu.hk/en/publications/mustang-improving-qoe-for-real-time-video-in-cellular-networks-by/) · [Pudica](https://www.usenix.org/system/files/nsdi24-wang-shibo.pdf#page=8) · [Vidaptive](https://doi.org/10.4230/OASIcs.NINeS.2026.9) · [Aether](https://doi.org/10.1145/3789240.3829143)

## 2. Bảng tiêu chí

| Công trình | Vị trí can thiệp | Môi trường và bằng chứng về hồi |
|---|---|---|
| Domino | Đo và chẩn đoán chéo 5G–WebRTC | 5G thương mại và riêng. §6.2 PDF tr. 11–12 mô tả pha tăng chậm, quan sát hơn 30 s và một số hồi nhanh cỡ 2 s. |
| Aether | Tín hiệu driver ở máy gửi, TCP | §6.1 PDF tr. 8 có ba mạng 5G thương mại. §6.4 Hình 14a PDF tr. 11 đo hồi tới 90% throughput cũ, 1,77 s với bộ dò và 2,23 s khi bỏ bộ dò. |
| Mustang | WebRTC hai đầu, feedback FDT và tốc độ nhận | Abstract xác nhận emulation và cellular thật. Chưa kiểm được tách riêng số đo hồi theo từng sự cố trên 5G thương mại. |
| Pudica | Hai đầu cloud gaming, đo mức sử dụng đường nghẽn và rút hàng đợi | §4.3 PDF tr. 8 nêu hồi một bước. §5.4 Hình 12 tr. 11 là thí nghiệm Mahimahi. |
| Vidaptive | WebRTC đầu cuối, tách congestion control khỏi nhịp mã hóa | VoR §5.1–5.2 tr. 13–14 dùng trace cellular qua Mahimahi, đo VMAF, chất lượng video và đuôi latency. |
| QCON | Scheduler RAN và hai leg LTE/NR | Quan sát bitrate/FPS mạng thật, can thiệp đánh giá trên nguyên mẫu/testbed và emulation. |
| WebRTC native | Đầu gửi, probe dựa trên trạng thái GCC và ALR/field trial | Điều kiện trong mã nguồn. Chưa xác minh field trial của phiên Domino hay delta QoE trên mạng thương mại. |

Chi tiết theo từng nguồn ở [bảng CSV](TABLE.csv).
Bộ sàng gồm 45 công trình duy nhất và 5 đặc tả hoặc nguồn mã. Hai bản cùng công trình của Vidaptive và Teleop5G đã gộp. Mức sàng và độ sâu bằng chứng ghi từng dòng, xem [nguồn](SOURCES.csv) và [nhật ký](SEARCH_LOG.md).

## 3. So ba công trình gần nhất

### Mustang

Bài đặt vấn đề GCC phản ứng với jitter trên cellular và thay feedback bằng FDT và tốc độ nhận. Abstract của hồ sơ trường tác giả cho biết nguyên mẫu WebRTC được đánh giá trên mạng mô phỏng và cellular thật, tăng tốc độ gửi 72,1% và chỉ số QoE khoảng 30% so với GCC trong điều kiện bài dùng. Đây là ứng viên đối chứng gần do cùng ứng dụng, cùng lớp triển khai và có đo thực tế. Số đã công bố là so sánh tổng hợp. Cần full text để kiểm điều kiện cell, nhà mạng, có chọn riêng các sự cố RAN và có số thời gian hồi hay không. [Hồ sơ HKUST](https://researchportal.hkust.edu.hk/en/publications/mustang-improving-qoe-for-real-time-video-in-cellular-networks-by/)

### Pudica

§4.3 dùng quan sát độ trễ và bandwidth usage ratio từ phía nhận. Khi nghi nghẽn, hệ thống giảm bitrate để hàng đợi rút, rồi khi thấy độ trễ trở lại bình thường mới hồi một bước. §5.4 Hình 12 cho thấy cơ chế với băng thông thay đổi có kiểm soát qua Mahimahi. §5.2 mô tả triển khai nền tảng cloud gaming. QoE và latency của video là mục tiêu trực tiếp, nhưng bằng chứng cơ chế trong Hình 12 dùng điều kiện emulation. Cần đo lại trong đúng miền WebRTC, sự cố radio ngắn và tải còn lại sau sự cố để đối chiếu. [Pudica §4.3 và §5.4](https://www.usenix.org/system/files/nsdi24-wang-shibo.pdf#page=8)

### Aether

Công trình dùng telemetry driver của thiết bị gửi để dò nút thắt cellular và điều khiển tốc độ TCP. §6.1 và Hình 7 có kết quả trên mạng thương mại. §6.4 Hình 14a theo dõi phục hồi sau khi từ vùng sóng yếu quay lại vùng sóng tốt. Bài báo cáo thời gian hồi **1,77 s** với Aether và **2,23 s** với biến thể bỏ bộ dò nút thắt. Đây là đối chứng trực tiếp nếu định nghĩa câu hỏi rộng là hồi rate sau thay đổi radio trên mạng thương mại. Telemetry driver cùng TCP và throughput là khác biệt triển khai và đại lượng so với ứng dụng WebRTC dùng tín hiệu transport thấy được. [Aether §6.1, §6.4](https://doi.org/10.1145/3789240.3829143)

## 4. Chỗ bằng chứng còn trống

Chưa xác nhận phép đối chiếu từng sự cố trên cùng workload và cell giữa GCC mặc định, GCC bật probe, bitrate cố định hợp lệ và đối chứng đầu cuối hiện đại. Khi đánh giá hiện tượng cần báo cả thời gian hồi bitrate lẫn QoE/đuôi trễ, vì mỗi cơ chế có thể giữ bitrate cao nhưng làm queue dài. Chưa suy ra khoảng trống novelty từ chỗ thiếu đối chiếu này.

## 5. Bài cần bản trường cấp quyền

Mustang 10.1145/3672399 cần full text để chốt môi trường và metric hồi. PAVE 10.1109/INFOCOM59046.2026.11571323 cần bản đầy đủ để kiểm định lượng hậu sự cố và phạm vi đánh giá. Hai mục này chỉ dùng mức abstract ở kết luận trên.
