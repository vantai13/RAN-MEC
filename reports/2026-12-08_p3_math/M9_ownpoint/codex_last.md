Đã hoàn tất M9 trong `M9_v22`. Pilot chạy đủ **6/6 cell**, mỗi cell **10 cặp train và 10 cặp test**. **0/6 cell đạt cờ sàng lọc.** [Báo cáo M9](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_math/M9_v22/REPORT.md)

| G4 arrival | M8 I1, W=200 ms, theo sàn | M9 `H_switch` I1, W=200 ms | M9 `H_switch` I1, W=100 ms |
|---|---:|---:|---:|
| Tải 1,1 · 4 đối thủ | +12,50 pp trên 5/10 cặp | +2,50 pp trên 10/10 cặp | +4,00 pp trên 10/10 cặp |
| Tải 0,9 · 1 đối thủ | +11,61 pp trên 7/10 cặp | +3,75 pp trên 10/10 cặp | +6,00 pp trên 10/10 cặp |

Ở cả hai cell, cận dưới RBG của I1 không dương tại hai cửa sổ. Với cùng `shed-16@8`, `pace-always` tăng số frame `Other` đúng hạn ngay trong control từ **45/91 lên 73/91**, xác nhận pacing cũng tác động trong vận hành bình thường. [Kết quả theo mức](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_math/M9_v22/screen/pilot_m9/own_summary.csv) · [Đối chiếu M8](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_math/M9_v22/screen/pilot_m9/compare_m8.csv)

- **Đã chạy và kiểm chứng.** Full `pytest` đạt **64/64 PASS**. Lệnh `screen.py pilot --workers 6 --seeds 10` chạy **414,87 giây wall**. Rà soát độc lập xác nhận **144/144** lựa chọn train và **2.880** lượt tra oracle tại đúng C. [Log pytest](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_math/M9_v22/logs/pytest_final.log) · [Log pilot](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_math/M9_v22/screen/pilot_m9/pilot.log) · [Log đối soát](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_math/M9_v22/screen/pilot_m9/verification.log)
- **Lệnh cloud.** Giữ **448 cell, 6+6 seed** và tag ở cả hai cửa sổ. Dự toán **75,79 phút** trên `n2-highcpu-32`. Cú pháp Bash đã qua kiểm tra. [RUNPLAN](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_math/M9_v22/screen/RUNPLAN.md) · [Dự toán JSON](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_math/M9_v22/screen/pilot_m9/projection.json)

`H_switch` dùng cấu hình được chọn cho nhánh cutover từ `t0`. Hiệu quả chuyển cấu hình có giữ trạng thái tại `t_c`, full screening và stop rule của `PROBLEM_v2` vẫn chưa được kiểm chứng. [Mã nguồn và kiểm thử theo từng yêu cầu](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_math/M9_v22/FIXES.md)