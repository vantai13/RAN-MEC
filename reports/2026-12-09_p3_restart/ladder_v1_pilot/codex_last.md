Đã tiếp tục từ artifact của lượt trước và hoàn tất **7/7 cell pilot**, gồm 5 cell chính và 2 cell sensitivity. Toàn lưới 791 cell đã có pipeline GCP. [Báo cáo pilot](/home/vantai/brainstorm_idea/r2/reports/2026-12-09_p3_restart/ladder/REPORT_PILOT.md)

### Hiệu chuẩn

Cả **3/3 hàng CarMap** đều nằm trong dung sai ±10%. CSV chạy lại khớp từng byte với lượt trước. [Hiệu chuẩn và CSV](/home/vantai/brainstorm_idea/r2/reports/2026-12-09_p3_restart/ladder/CALIBRATION.md)

| Profile | Cold gốc → mô hình, ms | EdgeWarp gốc → mô hình, ms |
|---|---:|---:|
| CarMap 2,3 MB | 82,40 → 82,60 | 6,80 → 6,81 |
| CarMap 4,3 MB | 134,20 → 132,70 | 45,50 → 44,02 |
| CarMap 5,4 MB | 158,90 → 160,26 | 62,80 → 64,61 |

### Kết quả pilot

Miền chính dùng link **1 Gb/s**, 10 seed train mỗi cell và hai seed chấm **88100–88101**. W200 có **709 frame trên 10 handover**.

| Arm | Frame đạt hạn | Frame đạt hạn mỗi handover |
|---|---:|---:|
| L0 giữ edge nguồn | 346/709 | 34,6 |
| L1 reactive cold | 458/709 | 45,8 |
| L2 reactive pre-copy | 472/709 | 47,2 |
| L3 MOSE-MD | 469/709 | 46,9 |
| L4 EdgeWarp hai pha | 508/709 | 50,8 |
| REF static | 475/709 | 47,5 |
| Best published theo từng cell | 510/709 | 51,0 |
| Oracle | 528/709 | 52,8 |

Khoảng cách W200 từ best published tới oracle là **18/709 frame**, tương đương **1,8 frame mỗi handover**. Chọn lại cấu hình tĩnh bằng hindsight thu được 7/18 frame, chọn riêng theo seed thu thêm 11/18, menu hold và commit thu thêm 0/18. Ở W100, best published đạt **462/630** và oracle đạt **478/630**. [CSV từng cell](/home/vantai/brainstorm_idea/r2/reports/2026-12-09_p3_restart/ladder/pilot/rescored/summary_main.csv) · [Headroom](/home/vantai/brainstorm_idea/r2/reports/2026-12-09_p3_restart/ladder/pilot/rescored/headroom_main.csv)

**Nguồn và used-by.** L0 có đối chứng no migration trong ShareOn và Li et al. EdgeWarp và MOSE dùng Cold cho L1. L2 theo định nghĩa của Clark, được dùng trong MOSE và ReSync. CORMO-RAN triển khai MOSE cho L3. Với L4, HAPS có tái sử dụng code EdgeWarp, còn việc dùng EdgeWarp làm đối chứng độc lập chưa được xác nhận. REF là ablation nội bộ. [Nguồn, mục đối chiếu và vị trí code từng arm](/home/vantai/brainstorm_idea/r2/reports/2026-12-09_p3_restart/ladder/ARMS.md)

**Kiểm chứng.** Chạy `pytest` đạt **86/86**. Kiểm độc lập khớp **18.816 dòng raw** và xác nhận oracle ≥ mọi ứng viên trong **3.136/3.136** phép so sánh. Đã sửa tiêu chí phụ từ điểm phần trăm sang số frame rival mất rồi chấm lại từ raw. **0/42** lựa chọn train thay đổi và **4/4** CSV khớp từng byte. [Log test](/home/vantai/brainstorm_idea/r2/reports/2026-12-09_p3_restart/ladder/pilot/tests_delivery.log) · [Log kiểm độc lập](/home/vantai/brainstorm_idea/r2/reports/2026-12-09_p3_restart/ladder/pilot/rescore_independent.log)

**Phần còn lại.** Pilot mất **362,9 giây** theo đồng hồ runner. Toàn lưới dự kiến **411.559 CPU-s**, khoảng **10,6 giờ trên 12 vCPU** với hiệu suất giả định 90%, nên dành cho GCP. Kế hoạch cũ từng ghi dải **88000–88009**. Audit chưa thấy bản ghi thực thi dải này, và lượt hiện tại chưa chạy seed test. L5 ReSync vẫn `NOT_RUN` theo brief dù PDF đã có. Pilot có **14/14 lượt hint đúng từ hai seed dùng chung**, nên hiệu ứng hint sai mới được kiểm bằng test. Với EMP, biến thể static-only chưa tái lập mức blocking **0,04 ms** của prototype. [Kế hoạch GCP](/home/vantai/brainstorm_idea/r2/reports/2026-12-09_p3_restart/ladder/RUN_PLAN.md) · [Pipeline](/home/vantai/brainstorm_idea/r2/reports/2026-12-09_p3_restart/ladder/gcp/pipeline_ladder.sh) · [Audit seed](/home/vantai/brainstorm_idea/r2/reports/2026-12-09_p3_restart/ladder/SEARCH_LOG.md) · [Phần cần đọc cho ReSync](/home/vantai/brainstorm_idea/r2/reports/2026-12-09_p3_restart/ladder/PAYWALLED.md)