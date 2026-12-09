# INSIGHTS · Paper 3 system recovery
Doan Van Tai, 07/12/2026.

- [L] Dùng app clock và ngưỡng riêng cho gói cũ. Bỏ biến app clock có thể biến 0/66 thành 46/66 và che sai cơ chế.
- [L] Bật thêm PRB có thể tăng bytes trong TB và model TBLER của một grant. Đọc per-packet mac stage rồi kiểm PHY. Chỉ nhìn TBS hoặc tổng throughput dễ bỏ sót một nhóm SDU trễ do một TB lỗi.
- [L] Delay3 sửa đúng witness 25 gói mà vẫn giữ gain ở development. Hai held-out panel lặp gain so với stock + admission, zero reversal so với stock. Immediate cũng zero và nhỉnh hơn về compliance. Giữ cả hai như hệ thống ứng viên.
- [?] Cần telemetry đã quan sát để quyết định online khi nào vùng fading biên cần hoãn. Fixed 3 ms không cung cấp chứng cứ về một hằng số tổng quát. Cohort hiện hành vẫn là 320-ms snapshot, còn latency từ app đến RLC reassembly.
