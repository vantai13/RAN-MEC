---
title: "Paper 3 · Vòng điều phối RAN–MEC"
subtitle: "Kết quả hệ thống và giới hạn của việc cấp phát tạm thời"
author: "Doan Van Tai"
date: "08/12/2026"
---

## Kết quả chính

Đã nối tín hiệu RAN với quyết định đổi replica trong native ns-3. Kiểm TCP loopback với hai replica và endpoint RAN xác nhận routing, snapshot cũ và đường chuyển bắt buộc. Trên 54 ca development, chọn thời điểm tốt nhất trong bảy mốc đổi replica thêm **0 ca** đạt SLA. Kiểm hiệu năng và độ an toàn giữ deadline 12 ms tính từ app release, gồm cả gói bị từ chối trong ngưỡng miss 5%.

| Xác nhận | RAN baseline | RAN mượn tạm | Gói cũ mới trễ | Gói cạnh tranh mới trễ |
|:--|--:|--:|--:|--:|
| Từ 324 ms, EPA | 61/108 | 69/108 | 0 | 11 |
| Từ 324 ms, EVA | 49/108 | 57/108 | 27 | 5 |
| Từ 332 ms, EPA mới | 56/108 | **61/108** | **0** | **0** |
| Từ 332 ms, EVA mới | 49/108 | 56/108 | 17 | 0 |

Cấu hình 332 ms vượt toàn bộ tiêu chí khóa trên EPA. Có năm ca được phục hồi, không mất ca nào. Tỷ lệ thành công tăng 13,89 điểm phần trăm trên 36 ca đã kích hoạt. Khi dùng backlog để chọn slot, kết quả ứng dụng bằng cấp phát theo cửa sổ cố định cùng giới hạn, với 14,59% ít PRB-slot bổ sung hơn. EVA còn vi phạm deadline cohort phát trước đổi replica.

## Từ phản biện tới cải tiến

Cấp phát thêm sớm đạt SLA tốt hơn nhưng làm tăng trễ ở từng gói UE nền, dù tổng miss giảm. Đọc trace của ca lỗi cho thấy grant của UE nền giảm từ 2.196 xuống 1.383 byte ở những slot quan trọng. Khoản TBS còn lại đủ cho ước tính backlog chỉ là kiểm ở biên scheduler. Nó không kiểm được timing của mọi gói hoặc service sau HARQ. Vì vậy chuyển thời điểm mở trễ hơn rồi xác nhận độc lập.

Theo phản biện của Claude Opus 5.5 XHigh, so tiếp với hai lịch mượn không đọc backlog cạnh tranh, cùng mốc bắt đầu và ngân sách lệnh gần nhau. Ở 108 ca stress EPA có tải cạnh tranh burst, fit giữ 58/108 và hầu như không vay tài nguyên. Hai đối chứng đạt 59/108, kèm 482 và 718 gói cạnh tranh mới trễ. PRB thực nhận khác đáng kể, nên đây là bằng chứng cho cơ chế tự ngừng cấp phát khi thiếu headroom và giới hạn hiệu quả trong miền này.

Hướng system vẫn khả thi trong EPA đã kiểm. Đóng góp được đo là điều phối tài nguyên RAN có tính đến UE cạnh tranh trong một vòng cutover đã nối. Giá trị tăng thêm của điều phối thời điểm hoặc dự báo dịch vụ liên miền cần bằng chứng riêng. Toàn bộ kết quả đến từ ns-3 và TCP loopback, chưa qua RAN/MEC vật lý.

Ở EPA có tăng hiệu quả đã xác nhận. Trên EVA, khi giữ FIFO/RBG cũ đến 348 ms để chờ qua deadline của toàn bộ cohort phát trước mốc đổi replica, hậu kiểm chỉ cải thiện từ 49 lên 50/108, với 0 gói cũ và 0 gói cạnh tranh mới trễ. Cấu hình 340 ms cho 52/108 trong cùng hậu kiểm. Hai mốc này dùng ca đã thấy và không thay verdict EVA của xác nhận chính.
