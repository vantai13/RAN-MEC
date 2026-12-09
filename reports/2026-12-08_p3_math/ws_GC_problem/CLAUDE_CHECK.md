# Claude kiểm phản biện Gemini (CRITIQUE.md), 08/12/2026 15:30

Gemini 4 Neon viết theo `BRIEF.md` trung lập. Bảng dưới ghi điểm nào nhận, điểm nào bác, căn cứ.

| Điểm của Gemini | Kiểm | Kết luận |
|---|---|---|
| Oracle tối đa tổng số gói đúng hạn, nên một policy có thể hơn oracle ở riêng tỷ lệ gói bảo vệ | Đúng theo định nghĩa §5 (w_k = 1 cho mọi lớp) | Nhận. V3 phải so cùng mục tiêu. Oracle cần dạng ε-constraint (tối đa gói bảo vệ với ràng buộc gói cạnh tranh ≥ C) để có biên Pareto |
| Gói đã phục vụ một phần trước t0, gói có deadline sau t1 | Đúng, §5 chưa nói | Nhận. Dùng byte còn lại, chỉ chấm gói có deadline < t1 |
| Pacing A3 làm đổi thời điểm đến, oracle với a_k cố định không còn là cận trên | Đúng. Pacing chỉ làm trễ thời điểm đến, nên oracle dùng thời điểm đến sớm nhất (không pacing) vẫn là cận trên | Nhận |
| G2 gói trùng phải tính một lần | Đúng | Nhận |
| V4 sai khi dùng ρ_u(t) lấy max theo n | Đúng. Oracle có dung lượng nhỉnh hơn thực tế, nên có thể đạt gói mà EDF không đạt | Nhận. V4 chỉ kiểm với dung lượng khớp đúng |
| Oracle gộp lợi thế biết trước kênh với lợi thế biết trước cutover | Đúng và quan trọng. Headroom nên tách phần do cutover bằng một lượt đối chứng không cutover cùng kênh, cùng tải | Nhận, đây là thay đổi lớn nhất |
| LEND-fixed/receiver/expiry dùng thông tin cutover nên không thuộc I0 | Đúng | Nhận, xếp lại thành I0 cộng tín hiệu cutover |
| Thiếu baseline gNB chuẩn dùng thời gian chờ đầu hàng (M-LWDF, EXP-rule) và PDCP discardTimer | Hợp lý. gNB biết thời điểm gói tới mà không cần thông tin ứng dụng | Nhận, thêm vào I0 |
| Công thức SMEC lỗi chia 0 tại b = 0 và luật quá hạn hỏng | Sai. Code `priority_manager.py:284–303` dùng 1/((b/1000)^2 + 1e-8), không chia 0. Tại b = 0 điểm là 1e8, request quá hạn có 1e8 − b > 1e8, nhất quán | Bác |
| Với XR phải chấm theo frame (PDU set) và cho phép bỏ cả frame | Đúng với cách 3GPP định nghĩa PDB và PER theo frame (M2 cũng ghi TR 38.838 §5.1.1.3–.4) | Nhận cho chế độ XR, giữ chấm theo gói ở chế độ bài cũ |
| Thiếu cơ chế burst thật: keyframe khi encoder mới bắt đầu, End Marker GTP-U giữ rồi xả | Có lý về mặt cơ chế, Gemini không đưa nguồn | Nhận để tra nguồn (job mới), chưa dùng số nào |
| Cần baseline chỉ sửa ở edge (pacing, dedup) không đụng gNB | Đúng, nếu không thì lợi ích có thể bị gán nhầm cho điều khiển xuyên tầng | Nhận |
| I2 phải có trễ báo hiệu và sai số dự báo | Đúng | Nhận như phép thử độ nhạy |
| PLAN-MPC giữ kênh tức thời cố định là bất lợi cho nó | Có lý, dùng kênh trung bình hoặc AR(1) cho các slot sau | Nhận như một biến thể |
| HARQ trong TDD cần đặc tả lại | Đúng, M2 cũng để HARQ tắt mặc định | Giữ HARQ tắt cho phép đo chính, bật ở phép thử độ nhạy với đặc tả đầy đủ |
