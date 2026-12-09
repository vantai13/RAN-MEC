# Xử lý phản biện Claude · Paper 3 system
Doan Van Tai, 08/12/2026.

| Phản biện | Thay đổi thực tế |
|---|---|
| Oracle để biết lịch mượn có dư địa trước khi tinh chỉnh | Tính best observed action trên cùng episode. Kết quả ghi riêng SLA và SLA có bảo vệ per-packet. Hạn chế tới các arm đã chạy, không suy một cận cho tất cả scheduler. |
| Đối chứng fixed, plan, backlog và joint đồng ngân sách | Đã chạy theo các mốc và ngân sách 8/16, hai mức nhóm. Thêm no-loan sử dụng nhóm partial dư sẵn, vì trong ca tranh chấp không có đủ số PRB rỗi để tạo đối chứng miễn phí cùng kích thước với một/two full groups. |
| Kích thước TB lớn có thể làm HARQ xấu | Chạy variant giữ TBS 2.385 byte bằng hạ MCS. Mất lợi ích, có old regressions. Đây là một phép kiểm và kết quả scope hẹp, chưa chứng minh BLER chỉ do size. Phân tích thêm PHY ở witness. |
| Tách chi phí cạnh tranh theo gói và episode | Cả cửa sổ 320–388 và diagnostic trên toàn bộ cạnh tranh. Chấm ID on-time→late, recovered, alpha, paired compliances, raw PRB deltas và thời gian bắt buộc chuyển. |
| Chú ý BSR quan sát được | Ở đây là cập nhật DL qua RLC SAP và cache RR, không tự diễn giải như UL BSR quantization. Queue estimate/TBS ở thời điểm quyết định có thể khác service thật do arrivals, grant và lỗi. Chạy transfer EVA độc lập. Loopback test một stale message, chưa thay mô hình graph báo muộn BSR ở radio. |
| Nếu joint plan + telemetry không thắng fit | Thu hẹp claim tới RAN-side demand-aware lending trong vòng cutover đã nối. Cả nỗ lực orchestration có ích về tính hiện thực, chưa chứng minh phối hợp plan làm tăng SLA. |

Review cập nhật sau dữ liệu truth nằm trong CLOSEOUT.md nếu model trả đủ.
