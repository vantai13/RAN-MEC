# Phản biện SYS5 · Claude Opus 5.5 XHigh

08/12/2026. Phản hồi nguyên văn từ brief kết quả SYS5.

**Diễn giải mạnh nhất:** Với tập hành động cố định này, headroom quyết định gần như bằng 0. Oracle hậu nghiệm, giới hạn trong cùng tập hành động, chỉ giảm 33/5897 miss (~0,56%) và vẫn tạo 2 old-miss mới. Mọi chính sách đều có 0 thắng/0 thua SLA cặp so với context-fixed tốt nhất. Vì vậy ngưỡng +10 pp không thể đạt về mặt cấu trúc, dù dùng bộ dự báo nào. STOP hợp lệ *trong phạm vi benchmark tổng hợp này*, còn chờ kết quả audit eval thô. Không nên suy rộng: SMEC đo suy luận GPU >12 ms với SLO 100 ms, và 3GPP không đưa ra ngân sách ms.

**Sai lầm cần tránh:** Đọc joint causal (5921, +24 miss, 3 old-miss mới) thành "mô hình nhân quả vô ích hoặc có hại". Oracle là trần *chọn lựa* có thông tin kết quả, không phải phép can thiệp nhân quả. Khi trần gần 0 và không có thua cặp, chênh lệch giữa các bộ dự báo không phân định được. Kết luận đúng là tập hành động và kịch bản này không có gì để khai thác, chứ không phải nhân quả thất bại.

**Park Long System:** Hợp lý. Chỉ mở lại khi có workload thực có timestamp đồng bộ với maintenance cùng RAN.
