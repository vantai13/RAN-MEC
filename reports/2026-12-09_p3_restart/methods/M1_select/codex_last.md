**M1_SELECT đã hoàn tất trên 7 cell và 224 handover. Kết luận cho CarMap chính: TỆ đối với mục tiêu tăng số frame đến hạn bằng chọn cơ chế theo từng handover.** Dư địa vẫn còn khi cố định radio, nhưng các selector đã thử đạt cùng điểm với baseline `T` trên cả 60 HO explore.

### Kết quả W200

Các số dưới đây là frame đến hạn có trọng số Fig. 9 trên mỗi HO. `E_r` chọn cấu hình bằng hindsight trong cùng cặp radio với `T`. `O` là điểm khả thi của oracle mở rộng trên pilot.

| CarMap chính | HO | `T` | Luật median | `E_r` | `E_r − T` | `O` |
|---|---:|---:|---:|---:|---:|---:|
| Train CV, 18000–18009 | 30 | 57,083 | 57,083 | 57,877 | +0,795 | |
| Pilot, 88100–88101 | 6 | 49,721 | 49,721 | 50,941 | +1,220 | 51,631 |
| Explore, 58000–58019 | 60 | 49,696 | 49,696 | 50,385 | +0,689 | |

Trên pilot CarMap chính, luật còn cách `O` **1,910 frame/HO**. Trên explore, khoảng tin cậy 95% theo 20 block seed của `E_r − T` là **[0,305; 1,074] frame/HO**. [Điểm theo cell, vùng, cửa sổ và nhánh](/home/vantai/brainstorm_idea/r2/reports/2026-12-09_p3_restart/methods/M1_select/artifacts/results/scores.csv)

| Selector trong cell | Δ so với `T`, train CV 70 HO | Pilot 14 HO | Explore 140 HO |
|---|---:|---:|---:|
| Luật median | +0,0233 | +0,0254 | +0,0178 |
| kNN | −0,3823 | +0,0254 | +0,0178 |
| Ridge | −0,2023 | +0,0254 | +0,0162 |
| Guard | +0,0233 | +0,0254 | +0,0178 |

Luật median chọn đúng cấu hình tĩnh `S_r` ở **224/224 HO**. Toàn bộ mức tăng của luật trên explore đến từ EMP, nơi `L1-ew` cứu **35 frame trên 20 HO nhánh sai** và giữ nguyên điểm nhánh đúng. Tính trên cả 140 HO explore, inter-edge giảm từ **4,688 xuống 4,623 MB/HO** và blocking giảm từ **39,590 xuống 39,073 ms/HO**. Dấu dự đoán của SINR tại hint không lặp lại. Trên train CV, một lần kNN chọn L0 thay L4 ở CarMap 4,3 MB làm mất **28,392 frame kỳ vọng**. [Điểm và chi phí từng HO](/home/vantai/brainstorm_idea/r2/reports/2026-12-09_p3_restart/methods/M1_select/artifacts/results/episodes.csv)

### Chuyển giao và freeze

Trên LOCO explore CarMap, cả năm biến thể chuyển giao, global tĩnh và nearest-cell đều đạt **+0,132 frame/HO** so với `T` trên 60 HO, với khoảng 95% **[−0,217; +0,481]**. Trên toàn bộ 140 HO, global tĩnh đạt **−0,089**. Các biến thể prior tĩnh, kNN, trộn prior, ghép hạ tầng và đồng thuận lần lượt đạt **−1,682; −1,623; −1,669; −1,669; −0,334 frame/HO**. Kết quả hiện tại chưa xác lập được mức ngang `T` khi bỏ tuning theo cell. [LOG biến thể, gồm LOCO và LORO](/home/vantai/brainstorm_idea/r2/reports/2026-12-09_p3_restart/methods/M1_select/LOG.md)

Tôi đề xuất **freeze luật median A3 margin, support tối thiểu 2 seed mỗi phía**, để tái lập và đo tiếp trên panel 324 cell. Cả hai phía median chọn cùng arm ở cả bảy cell hiện tại. Panel 324 cell và confirmation chưa được chấm trong job này. [Định nghĩa và lệnh freeze](/home/vantai/brainstorm_idea/r2/reports/2026-12-09_p3_restart/methods/M1_select/FREEZE.md)

### Đã chạy và kiểm chứng

- `code/explore.py --workers 4` hoàn tất **140/140 HO** trên `dt4n-gcp2`. Cả **70/70 tệp raw** khớp SHA-256. Lượt đầu lỗi truyền baseline của hai cửa sổ và đã được sửa trước khi chạy lại. [Log replay](/home/vantai/brainstorm_idea/r2/reports/2026-12-09_p3_restart/methods/M1_select/logs/explore_v2.log)
- `code/m1_run.py` chấm **27.216 dòng nhánh/cửa sổ**. `tests/audit_scores.py` đối chiếu **163.296 trường điểm và chi phí** với raw. `pytest` đạt **8/8**. Audit dùng script riêng do cùng phiên thực hiện. [Bộ chấm](/home/vantai/brainstorm_idea/r2/reports/2026-12-09_p3_restart/methods/M1_select/code/m1_run.py) · [Log audit](/home/vantai/brainstorm_idea/r2/reports/2026-12-09_p3_restart/methods/M1_select/logs/audit_all.log) · [Log test](/home/vantai/brainstorm_idea/r2/reports/2026-12-09_p3_restart/methods/M1_select/logs/pytest_final.log)

[Báo cáo đầy đủ và lệnh tái lập](/home/vantai/brainstorm_idea/r2/reports/2026-12-09_p3_restart/methods/M1_select/REPORT.md) · [Manifest 7 cell](/home/vantai/brainstorm_idea/r2/reports/2026-12-09_p3_restart/methods/M1_select/artifacts/pilot_grid.csv) · [CSV chênh lệch và khoảng tin cậy](/home/vantai/brainstorm_idea/r2/reports/2026-12-09_p3_restart/methods/M1_select/artifacts/results/differences.csv)