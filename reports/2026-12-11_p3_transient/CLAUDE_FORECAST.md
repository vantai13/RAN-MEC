**Dự báo của Claude cho vòng P3-TR, 11/12/2026.**
- Viết trước khi giao T0, T1, K2, G3; sha256 ở `CLAUDE_FORECAST.sha256`.
- Claude chưa xem số liệu nào của các trace CellReplay theo chế độ. Đã thấy D1/D2 (Domino ổn định; G0 ngày 10/12: tốc độ cố định vừa với 99,13% giây DL và 92,96% giây UL ở cell 15 MHz).
- Đây là dự báo của AI, không phải của tác giả.

| ID | Dự báo | Xác suất |
|---|---|---|
| TR-F1 | Ở CellReplay stationary-good (cả hai nhà mạng), phần thời gian dung lượng UL (cửa sổ 200 ms) dưới 8 Mbps nhỏ hơn 2% | 65% |
| TR-F2 | Ở ít nhất một trace driving, walking, crowded hoặc weak-signal, phần thời gian đó ≥ 10% | 70% |
| TR-F3 | Trong các trace không ổn định, trung vị độ dài đợt sụt nằm trong 100–500 ms, và ≥ 5% số đợt dài hơn 2 s | 50% |
| TR-F4 | Nguồn cố định 8 Mbps, deadline 100 ms, không bỏ frame: ít nhất một chế độ không ổn định có ≥ 5% frame trễ, còn stationary-good < 1% | 60% |
| TR-F5 | Nguồn oracle (biết trước dung lượng, chọn tốc độ để không trễ) giảm số frame trễ ≥ 50% so với tốc độ cố định ở chế độ có ≥ 5% trễ. Một luật đơn giản bỏ frame cũ ở UE giảm được ≥ 30% | 55% |
| TR-F6 | Công cụ bám trace tái tạo OWD đo thật của Domino: p50 sai ≤ 20%, p95 sai ≤ 30% | 55% |
| TR-F7 | K2 thấy ≥ 5 hệ thống 2021–2026 điều khiển tốc độ video tương tác qua di động có xét biến động ngắn. Hướng "chỉ điều khiển tốc độ" đã đông | 85% |
| TR-F8 | Cuối vòng có ít nhất một chế độ có ảnh hưởng thật (≥ 5% frame trễ) mà mọi chính sách đơn giản hiện có còn để lại ≥ 30% khoảng cách tới oracle | 30% |

**Lý do:**
- Trace đứng yên tín hiệu tốt thường có dung lượng UL dư nhiều.
- Lái xe và tín hiệu yếu có sụt dung lượng do handover và fading, nhưng phần lớn ngắn.
- Điều khiển tốc độ cho video tương tác là vùng đông (Salsify, Pudica, Vidaptive, Mustang, Aether, SCReAM, GCC), nên khoảng trống, nếu có, nhiều khả năng nằm ở chỗ ghép RAN với tính toán ở edge, không ở điều khiển tốc độ đơn thuần.
