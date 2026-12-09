Đã hoàn tất L_FIX3 trên GCP. **106/106 test đạt, pilot_v3 hoàn tất 7/7 cell và bản đếm độc lập khớp 630/630 dòng tổng hợp.** Decision seed 88000 đến 88019 chưa chạy. [Báo cáo đầy đủ](/home/vantai/brainstorm_idea/r2/reports/2026-12-09_p3_restart/ladder/REPORT_FIX3.md)

## Các phát hiện đã xử lý

| Mục | Thay đổi đã kiểm chứng |
|---|---|
| C01 | Oracle xét 168 cấu hình arm và lưới hold/commit 0,5 ms. Sau ngân sách replay, báo cả lịch khả thi tốt nhất và cận solo. Phản ví dụ SimApp 100%, seed 88100, commit sớm 60 ms đạt **72/80** W200. Oracle mới đạt **75/80**, bằng cận trên ở cả hai nhánh. [ladder_oracle.py:47](/home/vantai/brainstorm_idea/r2/reports/2026-12-09_p3_restart/ladder/code/p3m/ladder_oracle.py:47) · [test_ladder.py:160](/home/vantai/brainstorm_idea/r2/reports/2026-12-09_p3_restart/ladder/tests/test_ladder.py:160) |
| M01 | Mỗi arm có 24 cấu hình. L0, L1 và L4 dùng lưới 3 offset × 8 TTT, giữ 8/8 cặp cũ. L2 và L3 giữ 8 cặp × 3 knob. REF giữ `ready` 0 ms và `first` 80 ms, từng thắng lần lượt 4/7 và 3/7 cell FIX2, rồi thêm timer. Hai cấu hình timer có TTT 40 ms trùng hành vi vì timer bỏ qua A3 offset. [ladder.py:28](/home/vantai/brainstorm_idea/r2/reports/2026-12-09_p3_restart/ladder/code/p3m/ladder.py:28) |
| M02 | Giữ hiệu chuẩn L4 và thêm L1-ew reactive trên BlockingSync. Với cùng radio của L4, CarMap đạt **264/441** với Cold, **247/441** với BlockingSync reactive và **301/441** với L4 khi hint đúng. Background mang lại 54 frame trên 6 HO so với reactive cùng path và radio. [ladder.py:132](/home/vantai/brainstorm_idea/r2/reports/2026-12-09_p3_restart/ladder/code/p3m/ladder.py:132) · [runner:218](/home/vantai/brainstorm_idea/r2/reports/2026-12-09_p3_restart/ladder/code/runs/ladder.py:218) |
| M03 | Trên FIX2, từ link tách sang link chung, L2 giảm 283 xuống 280, L3 giảm 272 xuống 269 và REF giảm 281 xuống 277 trên 441 frame. Trong 18.944 slot state đang truyền, payload remote có peak 111.652 byte và mean 1.009,02 byte/slot. FIFO có peak 99.185 byte và mean 78,81 byte/slot. Hai mean chiếm 0,6564% và 0,0513% tổng dung lượng tương ứng. Đã bật hàng đợi theo thứ tự state, FIFO, payload, gồm cả payload phát trước HO nhưng đến sau HO. [ladder_link.py:24](/home/vantai/brainstorm_idea/r2/reports/2026-12-09_p3_restart/ladder/code/p3m/ladder_link.py:24) · [Link audit CSV](/home/vantai/brainstorm_idea/r2/reports/2026-12-09_p3_restart/ladder/pilot_v3/link_audit.csv) |
| M04 | Mỗi episode có hai nhánh dùng chung radio và traffic. Tuning và số chính dùng trọng số Fig. 9 là 924, 929 hoặc 977 trên 1.000. Theo thiết kế hai nhánh, toàn bộ phần bù được tính là sai đích, gồm cả các ca nguồn mô tả là đúng nhưng đến trễ. [runner:98](/home/vantai/brainstorm_idea/r2/reports/2026-12-09_p3_restart/ladder/code/runs/ladder.py:98) · [EdgeWarp Fig. 9](https://doi.org/10.1145/3769102.3770610) |
| M05 | Hint lấy từ HO thực của từng plan trừ lead. Pilot dùng 100 ms. Probe kiểm 1.344/1.344 plan trên lưới Fig. 12. Với lead 500 ms, copy có thể bắt đầu trước crop và mô hình giả định link chưa có lưu lượng cạnh tranh. [ladder.py:121](/home/vantai/brainstorm_idea/r2/reports/2026-12-09_p3_restart/ladder/code/p3m/ladder.py:121) · [Probe lead](/home/vantai/brainstorm_idea/r2/reports/2026-12-09_p3_restart/ladder/pilot_v3/grid_probe.log) |
| M06 | Thêm REF theo timer tính từ anchor và báo riêng REF-A3, REF-timer. Khi hint sớm sai, REF chỉ bắt đầu copy đúng đích tại HO, thời điểm arm được biết đích. [ladder.py:188](/home/vantai/brainstorm_idea/r2/reports/2026-12-09_p3_restart/ladder/code/p3m/ladder.py:188) |
| M07 | Đối chiếu MOSE Fig. 5 và tính chi phí tạo cùng cài image mỗi predump bằng cold fixed overhead của họ ứng dụng. Đây là giả định vì Tables I và II đo các bước Stop&Copy. Cờ đạt target dùng thời lượng thực của plan. L3 đã tune chọn Cold ở 14/14 HO pilot. [ladder.py:169](/home/vantai/brainstorm_idea/r2/reports/2026-12-09_p3_restart/ladder/code/p3m/ladder.py:169) · [MOSE Fig. 5 và Tables I, II](https://doi.org/10.1109/TNSM.2025.3579051) |
| N01–N04 | Ghi phạm vi reactive pre-copy của L2, sửa locator Cold và MOSE, xuất blocking từng episode và từ chối cell sai schema panel. [ARMS.md:12](/home/vantai/brainstorm_idea/r2/reports/2026-12-09_p3_restart/ladder/ARMS.md:12) · [runner:254](/home/vantai/brainstorm_idea/r2/reports/2026-12-09_p3_restart/ladder/code/runs/ladder.py:254) · [ladder.py:73](/home/vantai/brainstorm_idea/r2/reports/2026-12-09_p3_restart/ladder/code/p3m/ladder.py:73) |

`Plan` chỉ thêm trường mặc định ở cuối. Hàm `edge_departures` giữ nguyên để ghép L5 sau. [MERGE_NOTES.md:5](/home/vantai/brainstorm_idea/r2/reports/2026-12-09_p3_restart/ladder/MERGE_NOTES.md:5)

## Pilot v3 · W200

Mỗi ô ghi **kỳ vọng có trọng số · hint đúng · hint sai**. Gap là khoảng từ menu oracle tới cận trên, tính trên số HO của từng nhóm.

| Giai đoạn và arm | CarMap chính, trên 441 frame | Gap, frame trên 6 HO | Sensitivity, trên 602 frame | Gap, frame trên 8 HO |
|---|---:|---:|---:|---:|
| 1 · L0 | 275 · 275 · 275 | 34,787 đến 34,858 | 209 · 209 · 209 | 306,716 đến 321 |
| 1 · L1 | 264 · 264 · 264 | 45,787 đến 45,858 | 453 · 453 · 453 | 62,716 đến 77 |
| 1 · L2 | 280 · 280 · 280 | 29,787 đến 29,858 | 429 · 429 · 429 | 86,716 đến 101 |
| 1 · Best | 295 · 295 · 295 | 14,787 đến 14,858 | 465 · 465 · 465 | 50,716 đến 65 |
| 2 · L3 | 261 · 261 · 261 | 48,787 đến 48,858 | 453 · 453 · 453 | 62,716 đến 77 |
| 2 · Best | 295 · 295 · 295 | 14,787 đến 14,858 | 465 · 465 · 465 | 50,716 đến 65 |
| 3 · L1-ew | 247 · 247 · 247 | 62,787 đến 62,858 | 435 · 435 · 435 | 80,716 đến 95 |
| 3 · L4 | 298,328 · 301 · 264 | 11,459 đến 11,530 | 479,956 · 482 · 453 | 35,760 đến 50,044 |
| REF | 277,559 · 278 · 272 | 32,228 đến 32,299 | 437,019 · 440 · 399 | 78,697 đến 92,981 |
| REF-timer | 284,417 · 285 · 277 | 25,370 đến 25,441 | 417,941 · 420 · 391 | 97,775 đến 112,059 |
| **Best published** | **301,012 · 303 · 275** | **8,775 đến 8,846** | **487,296 · 489 · 465** | **28,420 đến 42,704** |
| Menu oracle | 309,787 · 310 · 307 | 0 đến 0,071 | 515,716 · 516 · 512 | 0 đến 14,284 |
| Cận trên | 309,858 · 310 · 308 | | 530 · 530 · 530 | |

Headroom W200 so với best published là **1,463 đến 1,474 frame/HO** ở CarMap chính và **3,553 đến 5,338 frame/HO** ở sensitivity. Đây là số mô tả từ hai seed. Oracle đạt cận trên ở **22/28** lượt W200 theo nhánh và **44/56** lượt khi gộp W100. [Bảng W100 và kết quả từng cell](/home/vantai/brainstorm_idea/r2/reports/2026-12-09_p3_restart/ladder/REPORT_FIX3.md:110)

## Kiểm chứng, chi phí và bàn giao

- Chạy `LADDER_MODE=pilot LADDER_WORKERS=7 LADDER_RUN_ID=lfix3_pilot_v3_final bash gcp/pipeline_ladder.sh` trên `dt4n-gcp`. Runner mất **348,62 giây wall** và **1.474,32 CPU-s trên 7 cell**, thoát mã 0. Checksum dữ liệu tải về khớp. [Log VM](/home/vantai/brainstorm_idea/r2/reports/2026-12-09_p3_restart/ladder/pilot_v3/pipeline.log) · [Checksum](/home/vantai/brainstorm_idea/r2/reports/2026-12-09_p3_restart/ladder/pilot_v3/retrieve_verify.log)
- Recount độc lập khớp **56.448/56.448** dòng ứng viên, **63/63** lựa chọn train và **9.408/9.408** kiểm tra dominance. Rescore khớp **1.680/1.680** dòng khi so số, với 28 sai khác biểu diễn số thực và độ lệch lớn nhất **8,88 × 10⁻¹⁶**. [Recount](/home/vantai/brainstorm_idea/r2/reports/2026-12-09_p3_restart/ladder/pilot_v3/recount.log) · [Rescore](/home/vantai/brainstorm_idea/r2/reports/2026-12-09_p3_restart/ladder/pilot_v3/rescore_verify.log)
- Decision run dự phóng **476.817 CPU-s cho 785 cell**, gấp **2,71 lần** FIX2. Ước lượng **4,60 giờ trên 32 vCPU** hoặc **12,26 giờ với giới hạn 12 workers**, ở hiệu suất giả định 90%. Chi phí train đo được tăng từ 7,79 lên 15,76 CPU-s mỗi episode trên 70 episode và gồm toàn bộ sửa đổi FIX3. [RUN_PLAN.md](/home/vantai/brainstorm_idea/r2/reports/2026-12-09_p3_restart/ladder/RUN_PLAN.md) · [CSV dự phóng](/home/vantai/brainstorm_idea/r2/reports/2026-12-09_p3_restart/ladder/pilot_v3/decision_projection.csv) · [Pipeline](/home/vantai/brainstorm_idea/r2/reports/2026-12-09_p3_restart/ladder/gcp/pipeline_ladder.sh)
- Kết quả lưu dưới dạng [raw JSONL gzip](/home/vantai/brainstorm_idea/r2/reports/2026-12-09_p3_restart/ladder/pilot_v3/replay/raw), [CSV tổng hợp](/home/vantai/brainstorm_idea/r2/reports/2026-12-09_p3_restart/ladder/pilot_v3/aggregate.csv), [blocking từng episode](/home/vantai/brainstorm_idea/r2/reports/2026-12-09_p3_restart/ladder/pilot_v3/replay/episode_blocking.csv) và [manifest pilot](/home/vantai/brainstorm_idea/r2/reports/2026-12-09_p3_restart/ladder/pilot_v3/replay/grid.csv). Lượt này không tạo biểu đồ.