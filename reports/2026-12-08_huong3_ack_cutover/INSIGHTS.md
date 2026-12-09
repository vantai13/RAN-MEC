# INSIGHTS · Paper 3, Doan Van Tai, 08/12/2026

- [L] Bằng chứng về an toàn không tự sinh bằng chứng về gain. Receiver retirement bảo vệ cohort trước mốc route so với incumbent qua common prefix và deadline đã settled. Trên hai tập mới có zero old/competing reversals nhưng không thêm episode so với chờ hết hạn.
- [L] Phản hồi sớm 3 ms ở trung vị chỉ giúp cơ hội ra lệnh. Đa số lần đầu yêu cầu sau burst, vì cần đợi old reassembly. Giữ total packet misses và binary 5% SLA riêng.
- [L] MAC-drain nhẹ hơn về signaling, giảm protected miss trong panel EVA bổ sung dù binary label đồng nhất. Sau MAC submission có thể còn HARQ/reassembly. Đối chứng phản ánh đúng phạm vi thực nghiệm.
- [?] RF testbed còn cần đo biến động chậm ACK, sai khác clock và chi phí báo cáo. Cần đo BSR già và reordering khi thay grant, nếu muốn áp dụng deadline protection đối với UE ngoài cohort cũ.
