# Ba hướng mở rộng RQ chuyển đường sang digital twin 6G và edge computing

Người phụ trách **Doan Van Tai**. Đề xuất có AI hỗ trợ (Codex, 07/12/2026), theo yêu cầu phát triển ba hướng từ RQ kiểm SLO khi chuyển đường WAN có phản hồi TCP. **Ưu tiên hướng 1 để kiểm tiền đề**. Quyết định chọn đề tài thuộc về tác giả. [RQ gốc](../2026-12-07_single_rq/REPORT.md)

## Phạm vi chung

Kịch bản IMT-2030 phù hợp là immersive communication hoặc dịch vụ di động nhạy trễ có xử lý tại edge. Dùng 5G NR và MEC để kiểm cơ chế có thể đo hiện nay. Edge phải tạo ra quyết định về replica, phiên hoặc trạng thái ứng dụng. RAN phải có vai trò trong phân bổ tài nguyên, gián đoạn phục vụ hoặc giới hạn thông tin giữa các miền. Network digital twin (NDT) nhận trạng thái quan sát được rồi thử một hành động ứng viên trước khi áp dụng. NDT cung cấp quyết định cùng phạm vi hiệu lực của căn cứ. [Khung IMT-2030](https://www.itu.int/en/ITU-R/study-groups/rsg5/rwp5d/IMT-2030/Pages/default.aspx) · [Kiến trúc NDT 6G](https://doi.org/10.1109/OJCOMS.2026.3668035)

## 1. Kiểm chuyển phiên giữa hai site edge có phản hồi TCP và RAN

> Với cùng các phương án chuyển phiên mới giữa hai site MEC trong một mạng 5G dùng chung cell, NDT chọn lọc phản hồi TCP và RAN có thể giảm bao nhiêu CPU-giây đánh giá, ở cùng tỷ lệ duyệt sai và tỷ lệ duyệt đúng các phương án an toàn, so với tái hiện vòng kín toàn bộ?

**Cơ chế.** Chuyển một nhóm phiên mới đến replica có RTT hoặc thời gian xử lý khác có thể đổi nhịp trả dữ liệu và tập hàng đợi đang có gói ở trạm gốc. Bộ lập lịch vô tuyến phân phối lại tài nguyên khi tập hoạt động đổi. Dịch vụ nhạy trễ của một nhóm thiết bị khác có thể đổi p99 dù giữ nguyên replica và cấu hình. Bản đầu dùng hai replica đã làm nóng, để phiên hiện có tiếp tục ở site cũ, và giữ nguyên cấu hình scheduler. Cách này loại khâu di chuyển trạng thái TCP khỏi phép thử. Cân bằng tốc độ xử lý hai site ở bước phân lập cơ chế, rồi kiểm liệu hiệu ứng có còn khi thời gian xử lý khác nhau.

**Lõi phương pháp.** NDT dùng trạng thái hàng đợi, nhóm phiên, cùng thông tin RTT và cấp phát vô tuyến để xác định nhóm có thể ảnh hưởng đến dịch vụ được bảo vệ. Trước hết dùng mô hình rẻ theo tải. Khi ảnh hưởng còn đủ lớn để đổi kết luận SLO, tái hiện vòng kín các nhóm cần thiết và tính lại. Tính cả thời gian mô phỏng lẫn chi phí đọc telemetry nếu đo được. Một phần kết quả khả dụng sẽ là quy tắc xác định ca nào được phép bỏ qua phản hồi, dưới giả định có thể kiểm, và tỷ lệ ca quy tắc đó áp dụng được.

**Đối chứng và prior.** CellReplay đã nội suy đáp ứng vô tuyến theo workload. NeuralEmu đã mô hình hoá scheduler nhiều thiết bị từ trạng thái kênh và buffer. SMEC đã đo tranh chấp đồng thời tại RAN và edge, còn Zipper đã xét admission và bảo đảm ở mức ứng dụng trên RAN. Vì vậy phần cần bảo vệ là dùng độ trung thực chọn lọc **để quyết định duyệt một lần đổi site**, và kiểm cùng mức SLO, rủi ro và tỷ lệ duyệt đúng. So với mô hình tải phản hồi kiểu CellReplay nếu tái lập được, với quy tắc đơn giản chọn nhóm lưu lượng lớn hoặc cả cell, và với vòng kín đầy đủ. [CellReplay](https://www.usenix.org/conference/nsdi25/presentation/sentosa) · [NeuralEmu, arXiv 2604.26080](https://arxiv.org/abs/2604.26080) · [SMEC](https://www.usenix.org/conference/nsdi26/presentation/zhang-xiao) · [Zipper](https://www.usenix.org/conference/nsdi24/presentation/balasingam)

**Phép thử tiền đề.** Dùng một cell, hai site và hai nhóm thiết bị. Ghép cặp kịch bản với cùng điều kiện kênh đầu vào, lượt gửi từ ứng dụng, lịch chuyển phiên và seed phù hợp. Đối chiếu replay cố định, mô hình radio phản hồi theo tải và chạy đầy đủ với TCP cùng scheduler. Đếm đảo kết luận SLO hai chiều và kiểm vai trò của hàng đợi, cấp phát vô tuyến và RTT. Thêm đối chứng âm là nhóm dịch vụ có tài nguyên vô tuyến đủ cách ly để xem hiệu ứng có giảm. Dừng nếu baseline phản hồi theo tải đã giữ được kết luận trên các kịch bản đã chốt, hoặc mô phỏng chọn lọc cần mở gần toàn bộ mới cho cùng chất lượng. Khởi đầu bằng 5G-LENA với scheduler sẵn có. Nếu có tín hiệu, kiểm chéo ca cơ chế trên lab 5G có telemetry tương ứng. [Tài liệu scheduler 5G-LENA](https://cttc-lena.gitlab.io/nr/html/classns3_1_1_nr_mac_scheduler_ns3.html)

**Đánh giá.** Phù hợp nhất để phát triển RQ gốc. Rủi ro chính là traffic shaping, dự phòng tài nguyên và baseline load-aware có thể thu hẹp rất nhiều vùng cần mô phỏng vòng kín.

## 2. Chọn thời điểm mở lưu lượng sau di trú ứng dụng edge khi có retry

> Khi một dịch vụ MEC có trạng thái chuyển sang site đích, NDT dùng thời điểm phục hồi đường vô tuyến và phân bố timeout của client để chọn nhịp mở lưu lượng có thể giảm bao nhiêu yêu cầu trễ hạn của dịch vụ dùng chung, ở cùng hạn hoàn tất di trú và giới hạn gián đoạn, so với một lịch mở cố định có retry budget và jitter?

**Cơ chế.** Có hai thời điểm khác nhau là lúc client gửi được trở lại sau gián đoạn vô tuyến và lúc replica đích sẵn sàng nhận yêu cầu. Khi chúng trùng pha timeout, nhiều client có thể gửi lại gần nhau. Burst lặp có thể chiếm cả uplink và worker edge, làm chậm yêu cầu mới từ khách khác. Một lần di trú có downtime thấp vẫn có thể có giai đoạn phục hồi kéo dài. Đo downtime riêng, và đo thời gian trở về dải hiệu năng trước cutover cùng tỷ lệ request gốc trễ hạn.

**Lõi phương pháp và đối chứng.** Giữ thuật toán đồng bộ trạng thái, lượng byte di trú và site đích cố định. NDT dự báo số lần thử lại theo nhóm timeout và thời điểm sẵn sàng, rồi thử mở gateway theo vài lịch đã cho. Bản đầu chỉ dùng yêu cầu đọc hoặc có khóa idempotency, đếm lần thử riêng với số request logic. So tốc độ mở cố định, jitter cộng retry budget, và queue-aware admission nhận cùng dữ liệu đo tức thời. Giữ cùng giới hạn downtime, thời điểm hoàn tất và lượng công việc phải phục vụ. Tính timeout và từ chối trong mẫu số để tránh cải thiện giả do trì hoãn hoặc bỏ yêu cầu.

**Ranh giới với prior.** ReSync và EdgeWarp đã phối hợp di trú với mobility. SMEC báo trường hợp uplink grants phục hồi tạo một burst phía edge. OSDI đã ghi nhận retry có thể duy trì overload, còn TopFull đã xử lý overload theo goodput. Phần cần chứng minh là **lịch mở sau di trú** dựa trên tương tác giữa sóng retry với lúc radio và replica sẵn sàng. [ReSync, abstract IEEE](https://doi.org/10.1109/TMC.2026.3716750) · [EdgeWarp, abstract](https://arxiv.org/abs/2412.10927) · [SMEC PDF tr. 12](https://www.usenix.org/system/files/nsdi26-zhang-xiao.pdf#page=12) · [Metastable Failures in the Wild](https://www.usenix.org/conference/osdi22/presentation/huang-lexiang) · [TopFull](https://doi.org/10.1145/3651890.3672253)

**Phép thử tiền đề.** Tách can thiệp theo hai chiều là có hay không gián đoạn RAN và có hay không retry. Giữ lịch request gốc, thời điểm sẵn sàng của replica và workload nền. Quét một số quan hệ đã chọn trước giữa lúc RAN phục hồi và lúc replica sẵn sàng. Lượt đầu có thể mô phỏng gián đoạn bằng Linux. Muốn khẳng định vai trò vô tuyến cần đối chiếu với sự kiện hoặc trace 5G có căn cứ. Dừng nếu retry budget, jitter hoặc admission theo hàng đợi đã giải quyết phần chênh ở cùng các ràng buộc.

**Đánh giá.** Dễ dựng PoC nhất và phù hợp nếu thầy muốn đề tài nghiêng về dịch vụ edge. Bài sẽ yếu nếu hiệu ứng giữ nguyên khi bỏ thời điểm phục hồi vô tuyến hoặc khi dùng đối chứng admission mạnh.

## 3. Ghép NDT RAN và edge bằng điều kiện kiểm SLO theo từng pha cutover

> Khi miền RAN và miền transport hoặc edge chỉ được trao đổi mô tả ở biên, các giới hạn tải và phục vụ theo pha cutover có giúp xác nhận đúng nhiều lần chuyển site an toàn hơn so với giới hạn cố định cả cửa sổ, ở cùng mức duyệt sai và cùng ngân sách dữ liệu trao đổi?

**Cơ chế.** RAN có thể thấy hàng đợi và lịch phục vụ theo thiết bị. Edge có thể thấy lịch mở phiên và lượng dữ liệu ứng dụng còn phải gửi. Dữ liệu chi tiết có thể nằm trong các miền quản trị khác nhau. Giá trị bình quân hoặc p99 riêng từng miền làm mất thứ tự tương đối giữa burst sau cutover và lúc radio giảm phục vụ. Hai ca cùng có một burst và một khoảng phục vụ thấp có thể có hàng đợi rất khác khi đổi quan hệ thời gian giữa chúng.

**Lõi phương pháp.** Thử giao diện chỉ trao đổi giới hạn lượng đến và mức phục vụ theo lớp dịch vụ, chiều truyền, pha cutover và sai lệch đồng hồ được phép. NDT từng miền chỉ đưa ra giới hạn cho miền đầu vào đã khai báo. Bộ ghép kiểm các giới hạn tương thích quanh vòng TCP trước khi kết luận SLO. Phạm vi đầu có thể giới hạn ở hai miền, một lớp dịch vụ và các giới hạn xác định trên một cửa sổ hữu hạn. Nếu dùng cận thống kê, cần xác định sự kiện đồng thời, mẫu số và ngân sách xác suất trước. Chỉ báo chưa đủ căn cứ khi giới hạn bảo thủ cắt SLO hoặc điều kiện biên không được xác nhận.

**Ranh giới với prior và đối chứng.** Đây là thu hẹp ứng viên A3 có sẵn trong repo. Odin phân rã SLA bằng feedback, Ding và cộng sự ghép các twin con để dự báo trễ, còn IET Communications đã đưa network calculus vào tính cận qua TSN và 5G. Phép ghép miền và cận trễ tự chúng đã có tiền lệ. Phần cần chứng minh là thông tin theo pha của **một cutover có vòng phản hồi** giúp duyệt đúng thêm bao nhiêu ca tại cùng rủi ro và chi phí trao đổi. Đối chứng là giới hạn bảo thủ cố định trong cả cửa sổ, phương án cấp tài nguyên sẵn, và tham chiếu toàn thông tin. [Ứng viên A3 trong kho](../../prior/A_dt/PRIOR.md) · [Odin](https://arxiv.org/abs/2509.13511) · [Ding và cộng sự](https://arxiv.org/abs/2609.18704) · [Cận trễ TSN và 5G](https://doi.org/10.1049/cmu2.70182)

**Phép thử tiền đề.** Dựng hai hàng đợi nối tiếp và một lần chuyển nguồn ứng dụng, có tham chiếu toàn thông tin. Đầu tiên đối chiếu hai ca dùng cùng lượng burst và cùng phân bố tốc độ phục vụ, đổi pha giữa chúng. Sau đó đo tỷ lệ xác nhận an toàn trên dải tải và sai lệch đồng hồ đã chọn trước, với số byte tóm tắt và tỷ lệ chưa đủ căn cứ. Dừng nếu cận theo pha vẫn gần như luôn phải từ chối quyết định, hoặc baseline cận cố định có cùng chất lượng và lượng thông tin.

**Đánh giá.** Hướng giàu lý thuyết nhất trong ba phương án. Rủi ro là giả định ít thông tin khiến cận quá lỏng, hoặc yêu cầu thông tin chung về pha khiến giao diện khó triển khai. Chỉ bảo vệ claim về lượng dữ liệu tiết lộ nếu có phép đo. Giao diện tóm tắt tự nó chưa đưa ra bảo đảm riêng tư.

## Quyết định đề xuất

Đưa **hướng 1** ra trao đổi nếu muốn giữ bản sắc networking của RQ gốc, bổ sung MEC bằng một hành động vận hành và dùng RAN để sinh một tác động đo được lên ứng dụng khác. Giữ hướng 2 nếu phạm vi cần nghiêng về hệ thống ứng dụng edge. Hướng 3 cần một cận dựa trên giả định kiểm được trước khi đầu tư kiến trúc.

Đã đối chiếu hồ sơ vòng 2, đọc chọn mục trong SMEC có sẵn, và sàng 129 mục web cùng 20 mục OpenAlex ở mức tiêu đề hoặc snippet, có cả bản trùng và nguồn ngoài phạm vi. Chưa chạy pilot, xác nhận hiệu ứng, chốt ngưỡng hoặc kết luận novelty. [Nhật ký sàng lọc](SEARCH_LOG.md)
