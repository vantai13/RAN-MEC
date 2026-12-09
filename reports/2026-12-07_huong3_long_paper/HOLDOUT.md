# Đăng ký đánh giá tổng hợp vòng hai

Người phụ trách **Doan Van Tai**. Codex chốt ngày 07/12/2026 sau hai lượt khám phá và kiểm bổ sung phân bổ byte. Hồ sơ đã thấy gồm pilot tuyệt đối trước, 324 ca khám phá seed 71620261, thử phép đóng và tổng theo đoạn trên cùng tập, và 15 tổ hợp phương pháp/phân bổ. Chưa sinh tập đánh giá khi viết file này.

## So sánh và cách đọc

- 648 ca đánh giá, seed 71620262, 4 họ × 3 tải × 3 mức dư × 3 độ lệch × 6 lặp. Đổi mốc, độ sâu xô và nhiễu service floor so với khám phá. Không loại ca sau kết quả. Phép kiểm định trong mô hình tổng hợp, chưa thể đánh giá lấy mẫu RAN thực.
- So chính tại 64 byte và 8 ms. Mỗi phương pháp chọn phân bổ record edge/RAN theo số duyệt đúng cao nhất trên tập khám phá, trong các split 2/4, 3/3, 4/2. Hòa thì ưu tiên ít record edge hơn. Đối chứng mạnh nhất đã định là `bucket`, đạt 228/290 trên discovery. Phương pháp ứng viên là `hybrid`, đạt 233/290 và ngang `hybrid_segment`. Chọn hybrid vì ít trường phần trị hơn. Hai cấu hình chính tại 2 record edge và 4 record RAN.
- Nếu hybrid duyệt đúng hơn ít nhất 5 điểm phần trăm trong số ca an toàn, cả hai không duyệt nhầm, và kiểm đúng kỹ thuật, ghi tín hiệu hiệu quả trên panel. Nếu ít hơn, ghi dưới ngưỡng. Có duyệt nhầm hoặc sai cận trong điều kiện mô phỏng thì lỗi kỹ thuật. Thiếu một trong hai lớp nhãn thì không đọc tỷ lệ chính. Ngưỡng 5 điểm phần trăm được giữ từ pilot để đọc quy mô hiệu ứng, không phải định nghĩa mới về thành công của paper.
- Dự báo trước holdout của Codex là hybrid có thể hơn nhẹ ở 64 byte nhưng không tới 5 điểm phần trăm. Dự báo zero false theo luật sinh ca, và interval aggregation giảm độ rộng cận nhưng có thể không đổi quyết định ở 5%. Phần độ nhạy gồm toàn bộ deadlines 4/8/12 ms và ngân sách 64/80/96 byte chia đều, với các ablation và full reference. Báo mọi họ workload. Không tuning sau khi thấy holdout.
- TCP loopback riêng ở các case ID 6, 60, 114, 168, 222, 276, 330, 384, 438, 492, 546, 600. Đây là kiểm đường dữ liệu ứng dụng dùng lịch logic. File kiểm hash nguồn, ID và thứ tự gói. Zero lỗi replay không chứng minh tính thực tế của service profile.

## Hai lần sửa trước khóa

Lượt exploration đầu vấp assert bao hàm vì full reference chưa dùng phép đóng theo phân hoạch, nên tổng có thể thông tin hơn full thô. Lần sửa thêm phép đóng cho full, giữ artifact thất bại. Lượt khám phá tiếp theo dùng cùng phép đóng cho tất cả phương pháp và thêm hybrid có tổng đoạn. So trên cùng các ca discovery, chênh hybrid/segment hybrid không xuất hiện ở điểm chính. Điều chỉnh tiếp bằng phân bổ byte riêng cho từng miền, áp dụng như nhau cho mọi codec. Không đổi tiêu chí 5 điểm hoặc SLO 5% sau khi mở holdout.
