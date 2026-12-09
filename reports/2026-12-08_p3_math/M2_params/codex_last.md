Đã hoàn thành M2. Bộ tham số E3 có **110 mục**, gồm **71 mục có nguồn hoặc tính từ nguồn** và **39 giả định có phạm vi sensitivity**. Đã sàng lọc 47 nguồn và giữ 32. [Báo cáo M2](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_math/M2_params/REPORT.md)

| Cấu hình E3 | Radio và workload | Cutover nominal |
|---|---|---|
| G1 · Cloud gaming UMi | 40 MHz, 106 PRB, 30 Mbit/s, deadline 15 ms | Đường cũ 6 ms, đường mới 3 ms. Cặp trễ là giả định |
| G3 · VR UMa | 100 MHz, 273 PRB, 45 Mbit/s, deadline 10 ms | Ngắt 7 ms, làm tròn từ 6,8 ms blocking migration đo được của CarMap. Tốc độ phát bù 120 frame/s là giả định |
| G2/G4 · Sensitivity theo timing SMEC | 80 MHz, 217 PRB, 6D/1S/3U | G2 overlap 5 ms. G4 giữ output 20 ms, cap 2 frame. Các giá trị cutover là giả định |

**Kiểm chứng PASS.** Đã chạy `PYTHONDONTWRITEBYTECODE=1 /usr/bin/python3 M2_params/verify_params.py`. Kết quả khớp **15/15** giá trị PRB, **4/4** hàng RBG, **57/57** hàng MCS và **15/15** ngưỡng CQI. Kiểm tra chỉ đọc xác nhận M1 nạp **44/44** khóa được ánh xạ và khởi tạo **4/4** generator trên profile 80 MHz dùng chung. `sha256sum -c logs/briefs.sha256` cũng qua toàn bộ 6 tệp. [Mã kiểm](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_math/M2_params/verify_params.py) · [Log kiểm](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_math/M2_params/VALIDATION.log)

**Phạm vi kết quả.** P3 tính deadline từ lúc release, còn PDB của profile XR 3GPP bắt đầu khi frame đến gNB. Chưa xác nhận được trễ một chiều của hai replica tới cùng gNB, cửa sổ phát trùng DL hoặc độ sâu hàng đợi kết quả đã hoàn thành tại cutover. Zenodo trả HTTP 403 khi tải dữ liệu PRB thô, nên phần tải dùng hình công bố và phép đo đã mở được. M2 chưa chạy E3, vì vậy chưa có tỷ lệ đúng hạn, oracle headroom, CSV/JSON kết quả hay biểu đồ mô phỏng.

[Cấu hình YAML](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_math/M2_params/params.yaml) · [Bảng nguồn](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_math/M2_params/SOURCES.md) · [Nhật ký tra cứu](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_math/M2_params/SEARCH_LOG.md) · [Kho tài liệu tải về](/home/vantai/papers/r2/p3math/M2)