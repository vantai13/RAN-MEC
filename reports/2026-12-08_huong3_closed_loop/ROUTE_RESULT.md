# Thời điểm đổi replica · tác động qua đường MEC
Doan Van Tai, 08/12/2026.

Chạy 54 cấu hình paired, 21 arm native, qTX/grant đo tại thời điểm quyết định. Hai replica cài đường propagation 0,4 và 0,9 ms. Giữ workload app, LTE scheduler, HARQ và kênh. Trong 19 arm shared-spare, 31/54 đạt SLA, 23/54 trượt, và từng nhãn nhất quán qua tất cả thời điểm thực hiện. So stock 28/54 tại cả hai mốc sớm và chờ 8 ms. Trong phạm vi bảy mốc cố định 336,337,338,339,340,342,344, hậu kiểm chọn thời điểm tốt nhất cho từng ca thêm 0 ca đạt. Cho toàn bộ workload, chuyển ngay theo RAN đã cải tiến có 3.651 miss so với 3.647 khi chờ cố định. Bảng phân rã theo tải và prefill ở dev_comparison.json. Các lần chờ có forced switch được ghi riêng. Ví dụ qTX ≤4.240 bytes duyệt 30/54 lượt tự nguyện, trong đó 28 đạt và 2 trượt, còn 24 bị ép đổi lúc hết cửa sổ. Không kết luận gate là certificate an toàn.

Hệ quả đối với system. Mốc đổi đường là một actuator chạy được và có thể kiểm tra qua protocol, nhưng dịch mốc trong cửa sổ ngắn này không đủ để đổi kết quả 12-ms SLA ở panel. Khi hai replica cùng xuống một bearer, RLC backlog và lượng service chi phối phần lớn khả năng phục hồi. Đây là lý do thử thêm điều phối tài nguyên RAN theo backlog và plan, với kiểm per-packet ở UE cạnh tranh. Lệch dải deadline, core route hoặc phân bố tải trong triển khai khác vẫn có thể thay đổi điểm này.

Raw: dev/manifest.json và dev/scored.jsonl. So paired: dev_comparison.json. Audit 1.134/1.134 arm-episodes, 6.560 quan sát, route_audit.json.
