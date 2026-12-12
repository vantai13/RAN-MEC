# Quy tắc sàng lọc K2

Doan Van Tai · 11/12/2026 · Theo briefs/COMMON.md và briefs/K2_landscape.md. Quy tắc ghi trước khi trích xuất kết quả K2.

Câu hỏi: công trình 2021–2026 đã dùng tín hiệu và quyết định nào để xử lý biến động ngắn hạn trên 4G/5G cho video tương tác hoặc edge offloading, với bằng chứng nào về đường lên, handover, hàng đợi edge và tranh chấp nhiều UE?

- Đọc lại danh mục K1 và G1 trước khi tìm bên ngoài. Sàng lọc theo hiện tượng và đường truyền, sau đó đọc phương pháp và đánh giá. Giữ công trình có quyết định trực tiếp và đánh giá ít nhất một biến động cellular, kể cả trace cellular phát lại. Giữ một số đối chứng lân cận sát nhất hoặc bộ đo gốc có ích cho tổ hợp, ghi rõ trạng thái và điều kiện còn thiếu. Bài trước 2021 chỉ dùng như nguồn gốc trực tiếp.
- Xác định hướng của luồng mang video hoặc tác vụ. Edge compute = yes khi quyết định hoặc mô hình đồng thời xét radio và tài nguyên/thời gian xử lý edge. Users = yes khi có UE/luồng cạnh tranh được mô hình hoặc thực nghiệm đưa vào, kèm chú thích đơn vị và loại tranh chấp. Ghép điều kiện để tìm ô trống chỉ khi cùng kịch bản được kiểm, giữ riêng nominal interval, thời gian phát hiện và thời gian phục hồi.
- Một DOI hoặc cặp preprint–bản xuất bản đại diện một công trình. Đọc PDF OA và ghi phiên bản, locator cho từng hàng. Với số liệu thiếu dùng `not reported`. Ghi nguồn không có full text ở mức đọc đạt được. Không loại hệ thống vì kết quả âm hoặc vì thiếu metric thuận lợi.
- Dataset phải có artifact công khai và trường UL được xác nhận. Ghi riêng mẫu thông lượng tải bão hòa, grant, RTP goodput, RTT, hàng đợi hoặc kết quả QoE. Xác minh giấy phép ở artifact hoặc hồ sơ công bố. Nếu chưa thấy thì ghi `not reported`. Giữ cả bộ không đủ để suy ra service capacity hay đánh giá joint radio–edge.
- Tìm 4 nhánh (RTC; offload/mobility; RAN/cell dynamics; dữ liệu). Dừng sau hai truy vấn hợp lệ với 20 kết quả liên tiếp không thêm nguồn, hoặc hết ngân sách 4 nhánh × hai lượt discovery và lookup xác minh theo ứng viên. Lưu truy vấn và giới hạn trả về thực tế.
- Báo cáo số đếm trên tập đã kiểm; corpus lựa chọn theo mục đích nên không có bootstrap CI cho tỷ lệ trong bảng. Không tái tính kết quả thực nghiệm, không đặt bitrate/FPS/deadline mới. Giữ nguyên mốc số có nguồn và ngữ cảnh.
