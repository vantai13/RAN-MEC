# Thiết kế vòng hai cho hướng 3

Người phụ trách **Doan Van Tai**. Codex soạn ngày 07/12/2026 theo yêu cầu mở rộng thành long paper. Pilot trước ghi nhận chia mốc thích nghi duyệt hơn chia pha cố định 34/728 ca an toàn tại 64 byte. [Pilot vòng một](../2026-12-07_huong3_feasibility/RESULTS.md)

## Câu hỏi và phương pháp

Với cùng byte ứng dụng mỗi lần kiểm và cùng mức duyệt sai, việc giữ ràng buộc burst qua các khoảng thời gian và thay đổi cách ghép cận có giúp duyệt thêm phương án cutover đạt SLO so với mô tả theo thời gian và token bucket tiêu chuẩn không?

Giữ bài toán kiểm trước chuyển phiên mới giữa hai replica, một hàng đợi FIFO chiều xuống và service floor lệch mốc trong dải công bố. Kết hợp đỉnh đến cục bộ với một đường xô token toàn cửa sổ. Tính cận backlog kèm cohort vừa đến qua mọi khoảng có thể làm hàng đợi chưa rỗng. Trừ mức phục vụ đến hạn để chặn số gói trễ của cohort. Tiếp đó, mỗi đoạn dùng min giữa tổng cận cohort và cận tổng arrival, rồi quy hoạch động chọn phân hoạch cho tổng nhỏ nhất. Duyệt theo dịch mốc bất lợi nhất và cận dưới tổng số gói. Đối chứng cùng decoder, thực hiện ước lượng bằng peak theo mốc thích nghi, bộ có tổng theo đoạn, và đường bao nhiều xô token. Tham chiếu không nén dùng phép đóng theo các phân hoạch của đường bao gốc. Lịch realization chỉ dùng nhãn đối chiếu.

Đóng góp ứng viên là liên hệ nội dung thông tin được truyền với quyết định đạt SLO và lượng hóa đánh đổi theo byte. Token bucket và mô hình cận backlog là các công cụ đã có. [RFC 9320](https://www.rfc-editor.org/rfc/rfc9320) · [Sách Network Calculus, kho EPFL](https://infoscience.epfl.ch/record/282/files/netCalBook.pdf)

## Đánh giá

1. Vét cạn arrival ở các mô hình bốn slot và dùng FIFO từng gói kiểm cận. Kiểm bao hàm cận đã giải mã trên các ca chính.
2. Khám phá 324 ca. Thử codec slot, segment, bucket và hybrid. Thử tắt siết phân hoạch hoặc tắt cận tích lũy ở cùng thông điệp. So 64, 80, 96 byte và deadline 4, 8, 12 ms. Chọn đối chứng từ dữ liệu khám phá, ghi dự báo và khóa trước đánh giá.
3. Đánh giá 648 ca seed mới với mốc pha ngẫu nhiên, độ sâu bộ điều tiết và nhiễu service floor khác. Phân theo bốn họ workload và ba dải lệch thời gian. Báo duyệt đúng trên ca an toàn, duyệt sai trên ca vi phạm, byte mỗi quyết định và ca chưa đủ căn cứ. Điểm chính là 64 byte, deadline 8 ms, SLO trễ tối đa 5%. Giữ toàn bộ nhóm khi đọc kết quả. Một slot 1 ms với 48 slot arrival và 60 slot service. Các tham số được chọn để khảo sát cơ chế, chưa hiệu chuẩn bằng dữ liệu RF.
4. Replay một tập tọa độ được chọn theo ID trước khi xem outcome trên TCP loopback nếu môi trường có socket. Kiểm định tuyến request giữa hai replica ở mức ứng dụng và kiểm sequence ID. Sử dụng lịch phục vụ phần mềm để kiểm cơ chế. Lượt replay không thay thế xác nhận RAN thực.

## Sàng prior bổ sung

Đã tra metadata và snippet theo ba query về cận số gói trễ, FIFO với cumulative arrivals và độ chặt của token-bucket curves. RFC 9320 xác nhận traffic contract leaky bucket trong DetNet. Nguồn *Beyond Virtual Delay* (arXiv:2606.13631) thảo luận chênh giữa max packet delay và max virtual delay, giữ ở mức ứng viên đối chiếu, không đưa vào claim bài. Không mở thêm toàn văn. [Khảo sát đã có](../2026-12-07_huong3_prior_survey/SEARCH_LOG.md)
