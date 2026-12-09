Đã hoàn tất L_FIX và kiểm tra lại pipeline trên GCP. Ở **ba cell CarMap chính**, pilot v2 cho best published **300/441 frame đạt hạn** và copy-based oracle **310/441**, cùng mức với v1. Gap là **10 frame trên 6 handover**, tức **1,67 frame/handover**. [REPORT_FIX.md](/home/vantai/brainstorm_idea/r2/reports/2026-12-09_p3_restart/ladder/REPORT_FIX.md)

### Hiệu chuẩn EdgeWarp

| Tập dữ liệu | Nguồn → mô hình ở từng hàng | Trong ±10% |
|---|---|---:|
| CarMap, Table 4, fit | Cold 82,4/134,2/158,9 → 82,60/132,70/160,26 ms. EdgeWarp 6,8/45,5/62,8 → 6,81/44,55/63,99 ms | 6/6 ô |
| EMP, Table 5, fit riêng | Cold 77/89/145 → 72,55/101,13/128,57 ms. EdgeWarp 0,04/28/59 → 21,62/33,33/44,53 ms | 1/6 ô |
| SimApp, Fig. 13, giữ ngoài fit | Tỷ số cold/EdgeWarp ở 20%, 60%, 100% dynamic lần lượt là 2,9×/≈2,31×/1,7× → 4,18×/1,41×/0,84× | 0/3 tỷ số |

EMP và SimApp được đưa vào sensitivity. Với EMP 0,46 MB, riêng thời gian truyền residual của mô hình một lượt đã khoảng 3,65 ms, cao hơn 0,04 ms ở Table 5. Fig. 13 được giữ ngoài fit. [CALIBRATION.md](/home/vantai/brainstorm_idea/r2/reports/2026-12-09_p3_restart/ladder/CALIBRATION.md) · [EdgeWarp §6.4.1–6.4.2 và §6.5.2](https://doi.org/10.1145/3769102.3770610)

### Pilot W200 theo giai đoạn

Mỗi ô ghi **frame đạt hạn / frame offered**, với gap tới copy-based oracle tính bằng **frame/handover** trong ngoặc. Hai cột đầu dùng cùng năm cell v1, gồm EMP và SimApp.

| Giai đoạn và arm | v1, 10 HO | v2, 10 HO | v2 CarMap chính, 6 HO |
|---|---:|---:|---:|
| 1 · L0 No migration | 346/709 (18,20) | 346/709 (17,90) | 283/441 (4,50) |
| 1 · L1 Reactive cold | 458/709 (7,00) | 453/709 (7,20) | 261/441 (8,17) |
| 1 · L2 Reactive pre-copy | 472/709 (5,60) | 464/709 (6,10) | 284/441 (4,33) |
| 2 · L3 MOSE | 469/709 (5,90) | 466/709 (5,90) | 274/441 (6,00) |
| 3 · L4 EdgeWarp | 508/709 (2,00) | 499/709 (2,60) | 296/441 (2,33) |
| REF | 475/709 (5,30) | 462/709 (6,30) | 281/441 (4,83) |
| Best published | 510/709 (1,80) | 503/709 (2,20) | 300/441 (1,67) |
| Copy-based oracle | 528/709 (0) | 525/709 (0) | 310/441 (0) |

Trong **18 frame gap của v1**, phép đối chiếu các plan quy **8/18** cho đổi cơ chế tại cùng mốc radio và **10/18** cho đổi mốc radio. Hint đúng ở **14/14** episode. Quy tắc dùng thứ tự hint và A3, chọn cấu hình trên train, đóng ròng **3/18** frame ở v1 và **1/10** frame trong CarMap chính v2. Hai seed pilot chưa xác lập mức có thể thu hồi khi dùng thêm radio quan sát được và tiến độ copy. [HEADROOM_SOURCES.md](/home/vantai/brainstorm_idea/r2/reports/2026-12-09_p3_restart/ladder/HEADROOM_SOURCES.md) · [Tổng hợp CSV](/home/vantai/brainstorm_idea/r2/reports/2026-12-09_p3_restart/ladder/pilot_v2/aggregate.csv)

### Kiểm chứng và bàn giao

- `bash gcp/pipeline_ladder.sh` chạy ở chế độ pilot với **7 worker**, hoàn tất **7/7 cell**, exit 0. `pytest` đạt **97/97**. Copy-based oracle bao phủ **112 cấu hình** cộng menu hold/commit và đạt **3.136/3.136** phép kiểm trội trên pilot v2. Hai lượt v2 khớp **18.956/18.956** dòng raw ngoài trường timing. [Pipeline](/home/vantai/brainstorm_idea/r2/reports/2026-12-09_p3_restart/ladder/gcp/pipeline_ladder.sh) · [Log GCP](/home/vantai/brainstorm_idea/r2/reports/2026-12-09_p3_restart/ladder/pilot_v2/pipeline_verify.log) · [Raw và summary](/home/vantai/brainstorm_idea/r2/reports/2026-12-09_p3_restart/ladder/pilot_v2/replay)
- Decision panel giữ **785/791 cell**, đủ 7 profile, UMa/UMi và ba tốc độ. Sáu điểm cắt là lớp driving ngoài lead 100 ms vì cả ba lớp cho cùng hint trên **12/12 seed** đã xem. Chi phí dự phóng cho **7.850 train + 15.700 test episode** là **175.924 CPU-s**, tương ứng **4,52 giờ trên 12 vCPU** hoặc **1,70 giờ trên 32 vCPU** ở hiệu suất giả định 90%. Cell radio stress đo được **169,80 CPU-s/12 episode**. [GRID.md](/home/vantai/brainstorm_idea/r2/reports/2026-12-09_p3_restart/ladder/GRID.md) · [RUN_PLAN.md](/home/vantai/brainstorm_idea/r2/reports/2026-12-09_p3_restart/ladder/RUN_PLAN.md)

VM dùng Python **3.14.5** tại đường dẫn venv trong brief. Python 3.10 đã kiểm cú pháp **63/63** file. Giữa v1 local và v2 GCP, metadata khớp **84/84** episode và điểm L0 khớp **1.344/1.344** bộ số, nhưng hash mảng radio khớp **0/84**. Audit bằng script đã hoàn tất. Phản biện riêng bằng agent bị lỗi khởi tạo. `REPORT_PILOT.md` giữ nguyên byte, VM vẫn chạy và decision run với seed **88000–88019** chờ Claude khởi chạy. [Audit](/home/vantai/brainstorm_idea/r2/reports/2026-12-09_p3_restart/ladder/pilot_v2/audit.log)