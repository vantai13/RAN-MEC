Hoàn tất review độc lập với **1 CRITICAL, 4 MAJOR và 4 MINOR**. Đã đối chiếu cả 12 phát hiện của review trước.

- **CRITICAL:** Cận solo bỏ slot deadline mà bộ chấm M10 vẫn tính. Ca 100 byte đạt **1/1 frame** trong slot engine, nhưng cận trả **0/1** và `score` ném assertion. Lỗi có thể dừng cell hoặc khiến oracle tỉa nhầm lịch và báo `exact`.
- **Oracle:** Trong ca tổng hợp, L5 đạt **2/2 frame**, vượt cận copy **1/2**. Oracle mở rộng bao phủ L5 và đạt **2/2**. Các chứng chỉ của decision run vẫn cần tính lại theo đúng clock deadline.
- **Các vấn đề lớn còn lại:** Hint được đặt từ HO đã biết trước, site nhận payload có thể đổi sau serialization, chi phí checkpoint và năng lực replay chưa đối sánh, và 24 mục cấu hình cho độ phủ hữu hiệu khác nhau giữa các arm.

**Kiểm chứng cục bộ:** 12/12 test chọn lọc đạt. Tính lại từ raw pilot khớp 77/77 lựa chọn train. Đã xác minh 71/71 mục checksum mã và 18/18 artifact pilot. Chưa kiểm trạng thái VM hoặc kết quả seed decision.

Có thể giữ điểm của các plan đã chấm thành công. Trước khi dùng headroom để chốt hướng B, cần tính lại cận và replay các lịch generic còn khả năng vượt điểm tốt nhất đã lưu.

[Bảng phát hiện và cách xử lý raw](/home/vantai/brainstorm_idea/r2/reports/2026-12-09_p3_restart/V_merge/FINDINGS.md) · [Báo cáo, lệnh kiểm chứng và đường dẫn dữ liệu](/home/vantai/brainstorm_idea/r2/reports/2026-12-09_p3_restart/V_merge/REPORT.md)