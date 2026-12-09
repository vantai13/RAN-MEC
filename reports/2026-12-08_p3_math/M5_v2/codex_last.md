Đã hoàn thành M5 v2 trong `M5_v2/`. Tôi đã tích hợp rà soát RV_M1 và các tham số M4, triển khai oracle theo frontier, đối chứng ghép cặp, chấm deadline theo frame XR và runner E3 có checkpoint. Hai lựa chọn mô hình được ghi trong [FIXES.md](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_math/M5_v2/FIXES.md) gồm hold G6 danh định **5 ms** theo lưới giả định của M4 và sàn dịch vụ donor **50%** cho biến thể lending ưu tiên.

**Kiểm chứng.** `pytest` đạt **28/28**, test NR R2 đạt **3/3**. E1 hoàn tất **120/120** kịch bản và E2 hoàn tất **320/320**, với **0/151.680** lượt policy vượt cận oracle. Bước sinh bảng E2 ban đầu lỗi trùng trường `family`. Tôi đã sửa và tái tổng hợp từ JSONL gốc, giữ nguyên kết quả mô phỏng. [Log kiểm thử](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_math/M5_v2/results/delivery/pytest_postprocess.log) · [Log khôi phục E2](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_math/M5_v2/results/delivery/E2_resume.log)

| Phép đo | Kết quả |
|---|---|
| **E1**, LTE 5 gói/ms, competitor ổn định | Khớp v1. Stock RR đạt **2.427/5.940** gói protected đúng hạn. Fixed 332 và RR đã sửa hai artifact cùng đạt **5.940/5.940**. |
| **E2**, tải LTE 1,2 | Cell met share của I0 tăng từ **67,91% lên 89,28%**. I1 tăng từ **91,05% lên 93,41%**, đồng thời competitor met share của I1 giảm từ **96,01% xuống 74,70%**. I2 bằng I1 theo chỉ tiêu cell ở **8/8** mức tải. |
| **Pilot E3** | **4/4** kịch bản, **0/4.380** lượt vượt cận và **4/4** checkpoint được nhận khi chạy lại. Thời gian **68,43–309,79 CPU-giây/kịch bản**, gồm một train seed và một test seed có đối chứng. |

Full E3 có **12.132 kịch bản**. Ngoại suy từ pilot là **44,85 triệu CPU-giây**, khoảng **433 giờ** trên VM 32 vCPU ở hiệu suất giả định 90%. Full E3 và ngưỡng headroom **10 điểm phần trăm** còn chờ kiểm chứng. [Kế hoạch chạy và chia shard](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_math/M5_v2/RUNPLAN.md)

[Báo cáo đầy đủ và lệnh đã chạy](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_math/M5_v2/REPORT.md) · [Mã runner E3](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_math/M5_v2/runs/e3.py) · [CSV E1](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_math/M5_v2/results/delivery/E1_summary.csv) · [CSV E2](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_math/M5_v2/results/delivery/E2_summary.csv) · [JSON đối chứng E2](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_math/M5_v2/results/delivery/E2_matched.json) · [Cấu hình và dấu vân tay đầu vào](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_math/M5_v2/results/delivery/configuration.json)

Tái lập từ thư mục `M5_v2` bằng `bash regenerate.sh results/regenerated`.