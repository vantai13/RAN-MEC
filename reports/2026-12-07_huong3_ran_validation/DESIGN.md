# LTE packet-level validation và đo cận phục vụ

Người phụ trách **Doan Van Tai**. Codex thiết kế và thực hiện ngày 07/12/2026 theo yêu cầu kiểm khả năng đo service và hoàn thiện long paper. Phần này bổ sung bằng chứng mô phỏng gói vô tuyến cho [bản mô hình FIFO](../2026-12-07_huong3_long_paper/REPORT.md). Nhánh đánh giá dùng ns-3.47 LTE/EPC và macrocell mô phỏng có fade trace EPA. Nhánh chuyển môi trường giữ rule đã đóng khi đổi sang EVA và khoảng cách mới. Cả hai chạy trên cùng ns-3 build, chưa đại diện hai mạng triển khai độc lập.

## Kịch bản và ngưỡng

Hai máy chủ UDP mô phỏng kết nối PGW của một cell LTE 25 PRB, một UE mục tiêu và một UE tạo tải cạnh tranh. Link về replica nguồn có 0,4 ms và link về replica đích 0,9 ms. Sau thời điểm 336 ms, sender của thử nghiệm đổi sang replica thứ hai. UE mục tiêu giữ bearer và địa chỉ, vì vậy đây là chuyển site phát các lượt mới, với hàng đợi đang có dữ liệu, và không có handover UE. Mỗi gói mang sequence ID. Giữ thời điểm phát, thời điểm nhận, địa chỉ site logic, grant LTE MAC theo RNTI, và fail/drop nếu không thấy gói đến. Delay chính đo từ UDP gửi ở replica đến UDP nhận tại UE.

Vòng đầu dùng deadline 8 ms kế thừa FIFO pilot. Cả 96 ca discovery đều vượt SLO trễ 5%, nghĩa là task phân loại an toàn bị suy biến. So trên chính tập discovery các hạn 5, 8, 10, 12, 15, 20, 25, 35, 50 ms cho 0, 0, 0, 19, 24, 44, 48, 48, 72 ca đạt. Chọn 20 ms làm chính trước khi sinh calibration/test vì nhóm lớp có đủ ca ở cả hai phía. Giữ 8, 12 và 25 ms ở bảng độ nhạy trong tập mới. 20 ms là ngưỡng mô phỏng chân trời đo UDP đầu-cuối, chưa phải KPI nhà mạng. Cách chọn scope này không đổi kết luận của bài FIFO 8 ms.

## Tiền đề service và phương pháp

Lưu grant TBS và số gói thực nhận riêng, bởi grant có overhead, retransmission và phần phục vụ chưa thành công. Dùng thử nghiệm riêng với đích liên tục bão hòa 30 gói 500 byte mỗi slot để ước lượng đường bao hoàn thành tải hữu ích. Đối với mỗi độ rộng block 1, 4, 8, 12 ms, dùng probe discovery khớp scheduler, tải nền và khoảng cách để tạo profile trung bình. Dùng một tập probe calibration độc lập để lấy phân vị conformal 90% của sai số dương lớn nhất trong mọi khối của một lần chuyển. Trừ một margin đó khỏi mọi khối và làm tròn xuống. Chấm cả tỷ lệ vi phạm ít nhất một khối và tỷ lệ lượng phục vụ giữ được. Phép đo này là proxy UDP dưới bão hòa, không thay trực tiếp strict min-plus service curve của bearer mục tiêu. Trong mô hình, bão hòa được tạo bằng nguồn phát 120 Mbit/s và buffer RLC UM 262.144 byte. Kiểm độc lập mức tích lũy gói gần mốc chuyển trong probe.

Để đánh giá quyết định thực dụng, so dự báo dựa trên goodput trước cutover, MAC grant, trung bình probe phẳng, hai kNN, profile 4 ms, profile 12 ms và profile 4 ms hiệu chỉnh bằng grant đã quan sát. Cả tám thử cùng plan, nhãn và giao thức đánh giá. Các profile số dùng recursion FIFO để tính *điểm rủi ro*, chưa áp cận tất định trên eNB. Discovery đã chọn `shadow_phase4` và `shadow_flat` làm cặp chính, mỗi bên duyệt 44/44 ca đạt trong chỉ số nội bộ discovery. Kết quả phân hạng rất gần, vì vậy không dự báo trước lợi thế lớn.

Sử dụng tập calibration độc lập và chỉ lấy score các episode thực sự không đạt. Với score nhỏ cho episode trông an toàn hơn, p-value phía unsafe là (1 + số score unsafe calibration nhỏ hơn hoặc bằng score mới) chia (n unsafe calibration + 1). Duyệt nếu p ≤ 0,10, với tie inclusive. Với rule fit trước, score có exchangeability giữa những ca unsafe calibration và unsafe mới trong EPA, đây là kiểm soát xác suất duyệt sai **điều kiện trên unsafe**, theo marginal qua tập calibration ngẫu nhiên. Không suy ra tỷ lệ ca vi phạm trong các ca đã duyệt, hoặc cam kết sai tối đa 10% trên mọi panel hữu hạn. EVA và khoảng cách mới là stress ngoại miền. Chấm kết quả nếu vẫn áp rule, và chính sách thực thi abstain khi metadata chế độ radio nằm ngoài phạm vi calibration.

## Split, tiêu chí, dự báo

- 72 probe + 96 ca UDP discovery đã thấy. Sau khi khóa mã dùng 96 probe calibration và 192 ca UDP calibration. Khóa receipt của calibration trước khi tạo test. EPA test gồm 96 probe và 240 ca UDP. EVA stress có 60 probe và 96 ca UDP. Case manifest, seed và grid nằm trong `capture.py`.
- Điểm chính là 20 ms, SLO 5% packet misses, α=10%. Tín hiệu cho phase-aware nếu tăng tối thiểu 5 điểm phần trăm về duyệt đúng trong các ca an toàn so với `shadow_flat`, false approval quan sát không vượt baseline và không vượt 10%. Báo mọi phương pháp và giữ cách đọc này dù kết quả ra sao. Khi thiếu một lớp outcome thì ghi không đánh giá được.
- Dự báo trước khi chạy là phase-aware chưa chắc cải thiện 5 điểm vì discovery hai rule bằng nhau. Cận 1 ms có thể gần như rỗng, còn cận khối dài giữ được nhiều payload hơn. Kiểm ở cả EPA và EVA. Mode calibration không có quyền sửa tham số deadline, mô hình, nhóm probe hoặc mức α.
- Thời gian khám phá đo được khoảng 23 giây local với bốn worker. Các lượt còn lại dự kiến khoảng dưới vài phút. Bật GCP chỉ khi cỡ chạy vượt ngưỡng local trong handoff. Đã đọc `gcp-runs`; lượt này không cần thay trạng thái VM.

Ghi raw trước phân tích, xác minh sha. Cập nhật long paper với cả độ phủ, rủi ro quan sát, service utilization, và giới hạn mô phỏng. Bản trước giữ riêng.
