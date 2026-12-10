# Kiểm độc lập 10 khẳng định

Người phụ trách Doan Van Tai. Ngày kiểm 10/12/2026. Đối chiếu có hỗ trợ AI theo BRIEF_V1. Số trang đếm từ trang đầu của PDF, kể cả khi trang in của kỷ yếu khác. Các số trong trích đoạn là số tác giả công bố. Dấu […] chỉ phần lược bỏ trong trích dẫn nguyên văn. Các nhãn đánh giá cả giá trị lẫn đối tượng, điều kiện và mốc đo.

## 1. SMEC, smart stadium lúc 2 giờ sáng (KHỚP)

SMEC bản NSDI, PDF tr. 3, §2.3, Hình 1, trang in 1760.

> Specifically, 7%, 20% and 47% of requests exceed their SLO requirements in Dallas, Nanjing, and Seoul, respectively, during low network activity periods (measured at 2am).

Đây là kết quả trên workload smart stadium ở MEC thương mại trong thời đoạn ít hoạt động mạng và không có tranh chấp compute ở edge theo đoạn Results.

## 2. SMEC, augmented reality ở tải thấp và Dallas-Busy (KHỚP)

SMEC bản NSDI, PDF tr. 18, Phụ lục A.1, Hình 22.

> Since AR requires lower uplink throughput than smart stadium, only about 5 % of requests miss their SLO across all three cities. However, under high network activity (Dallas-Busy), wireless resource contention causes over 98 % of requests to violate their SLO.

Giữ từ “khoảng” cho tỷ lệ ở ba thành phố. Dallas-Busy là điều kiện tải mạng cao trong thí nghiệm.

## 3. QCON, WebRTC thương mại (KHỚP)

QCON bản NSDI, PDF tr. 4–5, §3.2, Hình 3(a), câu ở tr. 5, trang in 1724. Bản prepublication đặt câu ở PDF tr. 4.

> Under commercial service, WebRTC achieves an average of just 16.3 Mbps and drops to 1 FPS at the P01, while the ideal scenario maintains 23.5 Mbps and 51 FPS.

16,3 Mbps là bitrate trung bình. P01 áp dụng cho FPS. Vế so sánh dùng mô phỏng đa kết nối dựa trên trace đo, theo §3.2.

## 4. QCON, thông lượng LTE (KHỚP)

QCON bản NSDI, PDF tr. 5, §3.3, Hình 5. Bản prepublication đặt hình ở PDF tr. 4.

> Using the same 4G BS connection, results show the 4G link under multi-connectivity utilizes only 0.1∼0.4 Mbps while standalone capacity is enough to serve more than 20 Mbps in downlink.

Các nhãn cột downlink “4G only” của Hình 5 lần lượt là 23, 22 và 24 Mbps ở OpX, OpY và OpZ. Các cột LTE khi bật multi-connectivity lần lượt là 0,1, 0,1 và 0,4 Mbps. Nhãn KHỚP áp dụng cho downlink.

## 5. Domino, tần suất và quy nguyên nhân (KHỚP)

Domino bản IMC, PDF tr. 2, §1, ngay sau Bảng 1.

> In our commercial 5G dataset, Domino identifies an average of approximately five video quality degradation events per video session per minute, attributing these degradations primarily to cross-traffic (28%), retransmissions (42%), and poor-quality channels (12%).

Đơn vị là sự kiện suy giảm chất lượng video trên mỗi phiên mỗi phút. Ba tỷ lệ là các nguyên nhân chính mà Domino quy cho tập thương mại. Tập private được báo cáo riêng ngay sau câu trích.

## 6. Domino, chờ grant và lần truyền lại RLC (KHỚP MỘT PHẦN)

Domino bản IMC, PDF tr. 9, §5.2.1 và tr. 10, §5.2.3. Hình 19 nằm trên tr. 11.

> In our measurements across the four 5G cells, this delay ranged from approximately 5 ms to 25 ms.

> The subsequent four HARQ retransmissions (denoted as purple bars) also failed.

> The packet was finally delivered successfully via an RLC-retransmitted TB (denoted as green bar) that arrived approximately 105 ms after the initial failed transmission attempt […]

5–25 ms là thời gian từ BSR đến nhận hoặc sử dụng grant trên bốn cell. Trong ví dụ Hình 19 có lần truyền ban đầu thất bại, tiếp theo là bốn lần HARQ retransmission cũng thất bại. Mốc khoảng 105 ms tính từ lần truyền ban đầu đến lúc TB do RLC truyền lại đến thành công. Bài không đo riêng một khoảng cộng thêm 105 ms kể từ lần HARQ cuối.

## 7. Domino, RRC và ví dụ hồi phục video (KHỚP)

Domino bản IMC, PDF tr. 10–11, §5.3, Hình 20, và PDF tr. 11, §6.1, Hình 21.

> […] an interruption period of approximately 300 ms during which the UE could neither send nor receive data.

> […] these transitions occurred frequently, up to 3-4 times per minute.

> The situation begins to improve at time ≈2.8 s (indicated by the gray vertical line), when the packet delay sharply decreases to ≈20 ms.

> Full recovery to the target frame rate of 30 fps (subplot 4) was achieved at time 4.6 s.

Các số đều khớp khi đọc như hai quan sát. §5.3 ghi tần suất lúc cao điểm ở cell T-Mobile 15 MHz FDD và dùng thay đổi RNTI để suy ra chuyển trạng thái. §6.1 mô tả trace ở Hình 21 từ cùng cell, với mốc giảm one-way packet delay. Chưa tìm thấy trong các nguồn đã kiểm bằng chứng Hình 21 dùng mốc kết thúc RRC của Hình 20. V1 tính lại 4,6 − 2,8 = 1,8 s cho ví dụ Hình 21, từ mốc giảm packet delay đến hồi đủ FPS.

## 8. ARMA, deadline 150 ms ở Wavelength (KHỚP)

ARMA, PDF tr. 3, §2.3.1–2.3.2, Hình 2(a), Bảng 1.

> For instance, the SLO satisfaction rates for train and indoor environments drop to 26% and 8%, respectively, with 95th-percentile latencies exceeding 600 ms.

Câu đứng sau mô tả ngưỡng 150 ms. §2.3.1 đặt edge server tại AWS Wavelength Zone nối với nhà mạng 5G ở Hàn Quốc. Đây là latency end-to-end của workload video analytics.

## 9. Teleop5G, ba tỷ lệ vượt deadline (KHỚP MỘT PHẦN)

Teleop5G, PDF tr. 6–7, §5.1, Hình 6–7 và Bảng 1 về hai loại deadline.

> We stream the raw MJPEG camera feed using RTSP.

> […] 29.2% of frames surpassing the 100 ms deadline […]

> […] with H.265 and RTSP, only 0.487% of the frames experience a Per-Frame Total Delay greater than 100 ms, and 17% of the frames experience a Per-Frame Network Delay exceeding 45 ms […]

Ba tỷ lệ khớp. Cấu hình gốc ở mốc 29,2% truyền feed MJPEG của camera qua RTSP. “Chưa nén” chỉ phù hợp nếu hiểu là chưa áp dụng các codec so sánh ở Case 2, vì MJPEG đã mã hóa từng frame. Với H.265 qua RTSP, 0,487% là total delay còn 17% là network delay, cùng theo frame.

## 10. Shin và cộng sự, reconnect sau idle (KHỚP MỘT PHẦN)

Shin và cộng sự, bản arXiv v1, PDF tr. 3–4, §III-C, Hình 2(b), và §V-B về suy luận trạng thái.

> Reconnections were rare for idle gaps up to 10s (1 of 180) but occurred in about 60% of cases (62 of 105) at 11-20s, adding about 330ms for PE and 300ms for VLM-S (Fig. 2(b)).

> The modem does not report its RRC state […]

62/105 khớp. Khoảng 330 ms áp dụng cho PE (pose estimation), còn VLM-S khoảng 300 ms. RRC inactive là cách giải thích từ độ trễ, do modem không báo trạng thái RRC. Định danh 2611.37337 tồn tại, trùng tiêu đề và tác giả trên trang tóm tắt và PDF cục bộ. Phiên bản v1 nộp ngày 27/11/2026. [arXiv](https://arxiv.org/abs/2611.37337v1)

## Tổng

7 KHỚP, 3 KHỚP MỘT PHẦN, 0 SAI. Các mục khớp một phần là 6, 9 và 10. Mức đọc và PDF gốc được ghi trong [SOURCES.csv](SOURCES.csv).
