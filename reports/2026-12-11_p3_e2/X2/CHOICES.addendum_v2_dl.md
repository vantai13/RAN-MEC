# X2 · Bổ sung xử lý mẫu số theo schema XR DL của X1

Doan Van Tai phụ trách. Codex ghi sau lỗi schema ở lượt đọc v2 đầu tiên, trước khi chấm lại. Lượt đó chưa xuất bảng kết quả. Hai khóa trước giữ nguyên.

Trong scope DL, `offered` đếm frame đã đến gNB. Một số session-arm có thể có `offered=0` dù arm có mẫu số dương trên cả cohort. Giữ các session này trong bootstrap theo session. Khôi phục đúng quy tắc xuất CI của X1 `score_v2.py:xr_interval` khi có ít nhất một session-arm như vậy. Cận dưới dùng miss sau khi trừ unresolved, cận trên tính unresolved là miss. Phân vị lấy trên các draw có mẫu số dương. Nếu draw của arm có mẫu số 0, nới cận đã xuất của arm thành [0, 1] như X1. Trong thống kê SLO theo draw, draw thiếu tỷ lệ của một tier không đủ bằng chứng rằng tier đó đạt q. Dữ liệu v1 và các checkpoint có mẫu số dương ở mọi session-arm vẫn dùng nhánh CI khóa ban đầu.
