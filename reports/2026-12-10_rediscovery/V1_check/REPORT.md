# V1. Kiểm độc lập và kiểm kê dataset QoE và RAN

Người phụ trách Doan Van Tai. Ngày 10/12/2026. Đối chiếu có hỗ trợ AI theo BRIEF_COMMON và BRIEF_V1.

## A. Kiểm số liệu

Đã mở sáu bài PDF gốc và đối chiếu mười khẳng định theo mục, bảng và hình. **7 KHỚP, 3 KHỚP MỘT PHẦN, 0 SAI.** Ba mục cần ghi rõ phạm vi là Domino về khoảng 105 ms từ lần truyền ban đầu thất bại, Teleop5G về MJPEG và hai loại delay, và Shin về mức tăng riêng PE/VLM-S. QCON cho LTE downlink 0,1–0,4 Mbps khi multi-connectivity và 22–24 Mbps khi LTE-only theo Hình 5. arXiv 2611.37337v1 có đúng tiêu đề và tác giả. PDF chính thức tải vào bộ nhớ có SHA-256 trùng bản cục bộ. [Đối chiếu từng câu và trang](CHECK_NUMBERS.md) · [Danh mục nguồn](SOURCES.csv)

Domino Hình 21 cho ví dụ network delay giảm ở khoảng 2,8 s và WebRTC về 30 FPS ở 4,6 s. V1 tính **1,8 s** giữa hai mốc này. §5.3, Hình 20 trình bày đoạn RRC khoảng 300 ms. Hai hình không cung cấp một cặp mốc RRC kết thúc và FPS hồi cho cùng sự kiện. [CHECK_NUMBERS mục 7](CHECK_NUMBERS.md#7-domino-rrc-và-ví-dụ-hồi-phục-video-khớp)

## B. Kiểm kê dataset

Đã kiểm bốn dataset bắt buộc và tìm thêm hai dataset đáp ứng yêu cầu ứng dụng tương tác và telemetry trên mạng thật. Với câu (c), mức chứng cứ cao nhất trong lượt kiểm là mẫu **Wheels IMC’23**. Năm cặp AR H.264 T-Mobile liên tiếp, **312.676 B**, có 5 cặp mốc handover, 3 cặp có frame ở hai phía, qua 2 run. Các cặp lân cận trong cùng run có thể liên quan nhau. Sample xác nhận dữ liệu có thể ghép được, chưa ước lượng phân bố hồi phục. [DATASETS mục 5](DATASETS.md#5-performance-of-cellular-networks-on-the-wheels-imc23)

**Domino** và **IMC22 Remote Piloting** có schema cho (c) theo tài liệu, tương ứng với các sự kiện có log WebRTC/RAN đồng phiên và LTE handover có log video cùng phiên. Mẫu DOI còn thiếu vì Princeton chưa trả được manifest, còn TUM chưa truy cập được DB release. TUM công bố 73 GB toàn bộ. Kích thước tập con cần thiết của hai nguồn chưa xác nhận. Mẫu Uplink Lithuania có 2.444 interval theo giây qua 40 bản ghi, đủ để đối chiếu VMAF và KPI radio tổng hợp. Các mẫu đã kiểm của ULR-MC5G, CellReplay và Uplink Lithuania thiếu mốc để tính (c) ở cấp sự kiện. [Bảng câu (a–c)](DATASETS.md) · [Nhật ký nguồn](SEARCH_LOG.md)

## C. Kiểm chứng và lưu kết quả

- Lệnh chạy `python3 -I V1_check/verify_v1.py`. Kiểm chuỗi trích xuất PDF bằng `pdftotext -f PAGE -l PAGE -raw`, kiểm CRC ZIP, đọc CSV/SQLite và đếm mốc UTC trùng phiên. Chép log cuối vào `VERIFY.log`. [Mã kiểm](verify_v1.py) · [Log kiểm](VERIFY.log)
- Kích thước từng mẫu, SHA-256, các tên file nguồn công khai và metadata đã chuẩn hóa nằm trong `DATASET_MANIFEST.json`. Mẫu nằm ở `~/papers/r2/rediscovery/datasets/`. [Manifest](DATASET_MANIFEST.json)
- Phạm vi V1 kết thúc ở kiểm nội dung và khả năng quan sát. Chưa có phân bố thời gian hồi phục thực nghiệm, mô phỏng, biểu đồ mới hoặc cấu hình thí nghiệm.

## Câu hỏi để đọc lại bằng chứng

1. Trong Domino Hình 21, mốc 2,8 s lấy từ tín hiệu nào?
2. Điểm kết thúc trong Wheels và IMC22 là mốc báo hiệu hay mốc ứng dụng?
3. Vì sao bộ đếm HARQ một giây trong mẫu Lithuania chưa xác định được biên một sự kiện?
