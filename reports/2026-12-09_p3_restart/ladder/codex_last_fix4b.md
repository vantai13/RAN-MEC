Đã hoàn tất **L_FIX4B** và chạy pilot v5b trên `dt4n-gcp`. L5 chính và `L5-fixed-3x` dùng overhead Cold theo họ ứng dụng, chia thành checkpoint và restore, cùng đường truyền archive tính theo MB. `L5-deepface-phase` giữ 180/170 ms và được tune riêng, ngoài xếp hạng chính và cả hai oracle. `L5-coord` giữ chi phí pha v5 theo phạm vi brief. [ARMS.md](/home/vantai/brainstorm_idea/r2/reports/2026-12-09_p3_restart/ladder/ARMS.md#L35) · [REPORT_FIX4B.md](/home/vantai/brainstorm_idea/r2/reports/2026-12-09_p3_restart/ladder/REPORT_FIX4B.md)

### Pilot v5b

Mỗi ô ghi số frame đến hạn theo thứ tự **kỳ vọng có trọng số / hint đúng / hint sai**. Mẫu số frame offered nằm ở đầu cột. Pilot dùng seed 88100 và 88101 trên 7 cell. Mỗi cell chọn cấu hình trên 10 seed train từ 18000 đến 18009.

| Arm | CarMap chính W100 / 392 | W200 / 441 | CarMap sensitivity W100 / 297 | W200 / 334 | Sensitivity toàn bộ W100 / 535 | W200 / 602 |
|---|---:|---:|---:|---:|---:|---:|
| Best published chọn trên train | 267,328 / 270 / 233 | 298,328 / 301 / 264 | 262,444 / 265 / 229 | 294,444 / 297 / 261 | 457,025 / 461 / 406 | 509,025 / 513 / 458 |
| L0 | 249 / 249 / 249 | 275 / 275 / 275 | 145 / 145 / 145 | 162 / 162 / 162 | 191 / 191 / 191 | 209 / 209 / 209 |
| L1 | 233 / 233 / 233 | 264 / 264 / 264 | 229 / 229 / 229 | 261 / 261 / 261 | 401 / 401 / 401 | 453 / 453 / 453 |
| L2 | 249 / 249 / 249 | 280 / 280 / 280 | 218 / 218 / 218 | 250 / 250 / 250 | 366 / 366 / 366 | 418 / 418 / 418 |
| L3 | 230 / 230 / 230 | 261 / 261 / 261 | 229 / 229 / 229 | 261 / 261 / 261 | 401 / 401 / 401 | 453 / 453 / 453 |
| L4 | 267,328 / 270 / 233 | 298,328 / 301 / 264 | 254,083 / 256 / 229 | 286,083 / 288 / 261 | 427,956 / 430 / 401 | 479,956 / 482 / 453 |
| **L5** | **260,617 / 263 / 230** | **291,617 / 294 / 261** | **259,657 / 262 / 229** | **291,657 / 294 / 261** | **453,309 / 457 / 406** | **505,309 / 509 / 458** |
| L5-fixed-3x | 255,053 / 257 / 230 | 286,053 / 288 / 261 | 251,296 / 253 / 229 | 283,296 / 285 / 261 | 442,176 / 445 / 406 | 494,176 / 497 / 458 |
| L5-deepface-phase | 146,188 / 142 / 200 | 177,188 / 173 / 231 | 139,976 / 136 / 192 | 171,976 / 168 / 224 | 253,713 / 247 / 340 | 305,713 / 299 / 392 |
| L5-coord | 234 / 234 / 234 | 265 / 265 / 265 | 229 / 229 / 229 | 261 / 261 / 261 | 401 / 401 / 401 | 453 / 453 / 453 |
| L1-ew | 216 / 216 / 216 | 247 / 247 / 247 | 206 / 206 / 206 | 238 / 238 / 238 | 383 / 383 / 383 | 435 / 435 / 435 |
| REF | 238,701 / 239 / 235 | 269,701 / 270 / 266 | 229,083 / 231 / 204 | 261,083 / 263 / 236 | 388,441 / 392 / 343 | 440,441 / 444 / 395 |
| Oracle copy khả thi | 278,787 / 279 / 276 | 309,787 / 310 / 307 | 262,716 / 263 / 259 | 294,716 / 295 / 291 | 463,716 / 464 / 460 | 515,716 / 516 / 512 |
| Cận oracle copy | 281,858 / 282 / 280 | 312,858 / 313 / 311 | 271,929 / 272 / 271 | 308,929 / 309 / 308 | 477,929 / 478 / 477 | 535,929 / 536 / 535 |
| Oracle mở rộng khả thi | 278,787 / 279 / 276 | 309,787 / 310 / 307 | 265,503 / 266 / 259 | 297,503 / 298 / 291 | 467,427 / 468 / 460 | 519,427 / 520 / 512 |
| Cận oracle mở rộng | 281,858 / 282 / 280 | 312,858 / 313 / 311 | 274,716 / 275 / 271 | 311,716 / 312 / 308 | 480,716 / 481 / 477 | 538,716 / 539 / 535 |

### Chênh lệch v5 → v5b

Các mức tăng dưới đây là **frame kỳ vọng**, giống nhau ở W100 và W200.

| Dòng | CarMap chính · 6 HO | CarMap sensitivity · 4 HO | Sensitivity toàn bộ · 8 HO |
|---|---:|---:|---:|
| L5 | +114,429 | +119,681 | +199,596 |
| L5-fixed-3x | +118,140 | +119,681 | +200,535 |
| Best published chọn trên train | 0 | +8,361 | +26,297 |
| Oracle mở rộng khả thi | 0 | +2,787 | +3,711 |
| Cận oracle mở rộng | 0 | +2,787 | +2,787 |

L4 vẫn được chọn trên train ở 3/3 cell CarMap chính. Baseline chuyển sang L5 ở cell CarMap link 10 Gb/s và cell SimApp 100%. Các arm đối chứng giữ điểm v5. Deepface tái lập **8.064/8.064** dòng L5 v5. Oracle copy và cận khớp **56/56** lượt. Oracle mở rộng vượt copy ở **4/56** lượt. Số chứng chỉ exact là **32/56** cho copy và **33/56** cho oracle mở rộng. [Diff từng arm và nhánh](/home/vantai/brainstorm_idea/r2/reports/2026-12-09_p3_restart/ladder/pilot_v5b/diff_v5_v5b.csv) · [Chứng chỉ](/home/vantai/brainstorm_idea/r2/reports/2026-12-09_p3_restart/ladder/pilot_v5b/certificates_v5_v5b.csv)

### H_SPLIT và kiểm chứng

T là baseline chọn trên train, S là cấu hình tĩnh chọn trên pilot, E chọn theo episode, B chọn theo nhánh và O là oracle mở rộng khả thi. Bảng ghi số frame kỳ vọng.

| Miền | Cửa sổ | T → S → E → B → O | E−S, frame/HO | O−T, frame/HO |
|---|---|---|---:|---:|
| CarMap chính | W200 | 298,328 → 303,083 → 308,793 → 309,290 → 309,787 | 5,710/6 | 11,459/6 |
| CarMap chính | W100 | 267,328 → 272,432 → 277,793 → 278,290 → 278,787 | 5,361/6 | 11,459/6 |
| CarMap sensitivity | W200 | 294,444 → 294,444 → 296,083 → 296,367 → 297,503 | 1,639/4 | 3,059/4 |
| CarMap sensitivity | W100 | 262,444 → 262,444 → 264,083 → 264,367 → 265,503 | 1,639/4 | 3,059/4 |
| Sensitivity toàn bộ | W200 | 509,025 → 509,025 → 514,892 → 515,252 → 519,427 | 5,867/8 | 10,402/8 |
| Sensitivity toàn bộ | W100 | 457,025 → 457,025 → 462,892 → 463,252 → 467,427 | 5,867/8 | 10,402/8 |

- **VM PASS** ở 131/131 test chính và 35/35 test bổ sung. Pipeline hoàn tất 7 cell pilot và 23 cell timing trong 787,154 s wall. [Pipeline và lệnh thực thi](/home/vantai/brainstorm_idea/r2/reports/2026-12-09_p3_restart/ladder/REPORT_FIX4B.md#L179) · [Log VM](/home/vantai/brainstorm_idea/r2/reports/2026-12-09_p3_restart/ladder/pilot_v5b/pipeline.log)
- **H_SPLIT PASS** ở 98/98 cấu hình tune, 630/630 đối chiếu runner và 120 nhóm phân rã. **Recount PASS** ở 80.640/80.640 dòng ứng viên và 924/924 dòng summary. **Rescore PASS** ở 2.450/2.450 dòng và 70.924/70.924 trường, đồng thời từ chối cả 5 ca thiếu dữ liệu giả lập. Kiểm tra độc lập trên VM tái lập kết quả. Lượt rà cuối qua Claude CLI hết thời gian sau hai lần thử. [H_SPLIT](/home/vantai/brainstorm_idea/r2/reports/2026-12-09_p3_restart/ladder/pilot_v5b/h_split/decomposition.csv) · [Recount JSON](/home/vantai/brainstorm_idea/r2/reports/2026-12-09_p3_restart/ladder/pilot_v5b/recount_counts.json) · [Rescore](/home/vantai/brainstorm_idea/r2/reports/2026-12-09_p3_restart/ladder/pilot_v5b/rescore_verify.log) · [Audit độc lập](/home/vantai/brainstorm_idea/r2/reports/2026-12-09_p3_restart/ladder/pilot_v5b/independent_replay.log)
- CPU-s/cell tăng từ **431,945 lên 528,817**, tương đương **22,43%** trên cùng 30 cell. Dự phóng với 30 workers cập nhật từ **3,624 lên 4,697 giờ** cho 324 cell CarMap chính và từ **5,509 lên 6,544 giờ** cho 461 cell sensitivity. [RUN_PLAN.md](/home/vantai/brainstorm_idea/r2/reports/2026-12-09_p3_restart/ladder/RUN_PLAN.md) · [CSV dự phóng](/home/vantai/brainstorm_idea/r2/reports/2026-12-09_p3_restart/ladder/pilot_v5b/decision_projection.csv)

Kết quả xác nhận thay đổi chi phí và điểm số trên pilot. H_SPLIT là phân rã hồi cứu, còn decision run thuộc lượt kiểm chứng riêng. [Mã tính pha](/home/vantai/brainstorm_idea/r2/reports/2026-12-09_p3_restart/ladder/code/p3m/resync_slot.py#L104) · [Raw pilot](/home/vantai/brainstorm_idea/r2/reports/2026-12-09_p3_restart/ladder/pilot_v5b/replay/raw/) · [Cấu hình pilot](/home/vantai/brainstorm_idea/r2/reports/2026-12-09_p3_restart/ladder/pilot_v5b/replay/grid.csv)

**SHA-256 của manifest cho decision run** `83c2b608e89dec2d2bd78e9fe25e1a9d445cd08255f22aa585440fcfa065aeee`. Đã đối chiếu trên máy cục bộ và VM. [gcp/code.sha256](/home/vantai/brainstorm_idea/r2/reports/2026-12-09_p3_restart/ladder/gcp/code.sha256)