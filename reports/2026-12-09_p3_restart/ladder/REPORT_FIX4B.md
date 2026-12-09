**Người thực hiện** Codex (job L_FIX4B, theo brief do Claude soạn). Tác giả chưa đọc.

# L_FIX4B · Hiệu chỉnh chi phí checkpoint và restore của L5

Doan Van Tai phụ trách nghiên cứu. Pilot v5b dùng 7 cell, mỗi cell có 10 seed train từ 18000 đến 18009 và hai seed pilot 88100, 88101. HO là handover. W100 và W200 là hai cửa sổ chấm 100 và 200 ms. Mỗi cell chọn cấu hình từng arm và danh tính baseline chính trên train W200. Kết quả kỳ vọng dùng trọng số đúng theo lớp driving 929/1.000 và miscellaneous 924/1.000. Hai nhánh dùng cùng radio, release, deadline và cohort của mỗi episode. [Brief](../briefs/L_FIX4B.md) · [Manifest pilot](pilot_v5b/replay/grid.csv) · [Lưới và luật tune](code/runs/ladder.py#L353)

## Triển khai

| Thành phần | Cách tính và kiểm tra |
|---|---|
| L5 chính và `L5-fixed-3x` | Làm tròn overhead cố định Cold lên slot 0,5 ms. Checkpoint dùng nửa đầu lấy phần nguyên và restore dùng phần còn lại. CarMap và SimApp trả 12,5 ms mỗi pha, còn EMP trả 10 ms mỗi pha. Archive dùng chi phí Cold theo MB của cùng họ và tốc độ link của cell. Dòng cố định chọn radio trên train với replay 3×. [Chi phí](code/p3m/resync_slot.py#L104) · [Cold theo họ](code/p3m/ladder_calibration.py#L94) · [Lịch snapshot](code/p3m/ladder_link.py#L136) · [Test](tests/test_resync_slot.py#L90) |
| `L5-deepface-phase` | Giữ 180/170 ms và tune riêng đủ 24 cấu hình. Chỉ L5 chính đi vào xếp hạng và oracle mở rộng. Oracle copy xét 168 cấu hình cùng lưới hold/commit. Oracle mở rộng lấy cực đại giữa điểm copy và 24 cấu hình L5 chính trong từng episode, nhánh và cửa sổ. Cận mở rộng lấy cực đại giữa cận copy và cực đại L5 chính. L5-coord giữ chi phí pha v5 và tiếp tục là dòng sensitivity. [Menu](code/p3m/ladder.py#L49) · [Dispatch](code/p3m/ladder.py#L229) · [Hai oracle](code/runs/ladder.py#L226) |
| Nguồn và tính tương đương | Giữ Deepface làm sensitivity vì archive trung bình 190 MB lớn hơn miền 0,46 đến 5,4 MB của ladder. Đồ thị giữa Fig. 11, trang 21054, ghi Checkpoint và Restore. Fig. 13 ghi Checkpoint và Handover. [ARMS](ARMS.md#L35) · [ReSync §V.B](https://doi.org/10.1109/TMC.2026.3716750) |
| Raw và bộ chấm lại | Schema 6 ghi thêm 24 cấu hình sensitivity, tổng 240 cấu hình mỗi nhánh. Rescore và H_SPLIT đọc được cả schema 5 và 6. H_SPLIT kiểm lựa chọn của dòng Deepface trong summary, còn các phân rã giữ miền 144 và 192 cấu hình. [Header](code/runs/ladder.py#L333) · [Rescore](code/runs/ladder_rescore.py#L59) · [H_SPLIT](tools/split_v5.py#L111) · [Recount](pilot_v5b/recount.py#L119) |

## Pilot v5b

Mỗi ô ghi số frame đến hạn theo thứ tự kỳ vọng, hint đúng và hint sai. Mẫu số frame offered đặt ở đầu cột. CarMap chính có 6 HO. CarMap sensitivity có 4 HO từ cell link 10 Gb/s và radio stress. Toàn bộ sensitivity thêm hai cell EMP và SimApp, tổng 8 HO. Hai cửa sổ dùng cùng cấu hình chọn trên train. Các dòng hồi cứu chọn trên pilot. [Aggregate](pilot_v5b/aggregate.csv) · [Cấu hình từng cell](pilot_v5b/train_choices_v5_v5b.csv) · [Freeze và byte từng HO](pilot_v5b/replay/episode_blocking.csv)

### CarMap chính

| Arm | W100 trên 392 frame | W200 trên 441 frame |
|---|---|---|
| Best published chọn trên train | 267,328 / 270 / 233 | 298,328 / 301 / 264 |
| L0 | 249 / 249 / 249 | 275 / 275 / 275 |
| L1 | 233 / 233 / 233 | 264 / 264 / 264 |
| L2 | 249 / 249 / 249 | 280 / 280 / 280 |
| L3 | 230 / 230 / 230 | 261 / 261 / 261 |
| L4 | 267,328 / 270 / 233 | 298,328 / 301 / 264 |
| L5 | 260,617 / 263 / 230 | 291,617 / 294 / 261 |
| L5-fixed-3x | 255,053 / 257 / 230 | 286,053 / 288 / 261 |
| L5-deepface-phase | 146,188 / 142 / 200 | 177,188 / 173 / 231 |
| L1-ew | 216 / 216 / 216 | 247 / 247 / 247 |
| L1@L4-radio | 233 / 233 / 233 | 264 / 264 / 264 |
| L1-ew@L4-radio | 216 / 216 / 216 | 247 / 247 / 247 |
| REF | 238,701 / 239 / 235 | 269,701 / 270 / 266 |
| REF-A3 | 238,701 / 239 / 235 | 269,701 / 270 / 266 |
| REF-timer | 250,711 / 251 / 247 | 281,711 / 282 / 278 |
| L5-coord | 234 / 234 / 234 | 265 / 265 / 265 |
| Hồi cứu giai đoạn 1 | 266 / 266 / 266 | 294 / 294 / 294 |
| Hồi cứu giai đoạn 2 | 266 / 266 / 266 | 294 / 294 / 294 |
| Hồi cứu giai đoạn 3 | 270,432 / 271 / 263 | 301,012 / 303 / 275 |
| Best published hồi cứu | 270,432 / 271 / 263 | 301,012 / 303 / 275 |
| Oracle copy khả thi | 278,787 / 279 / 276 | 309,787 / 310 / 307 |
| Cận oracle copy | 281,858 / 282 / 280 | 312,858 / 313 / 311 |
| Oracle mở rộng khả thi | 278,787 / 279 / 276 | 309,787 / 310 / 307 |
| Cận oracle mở rộng | 281,858 / 282 / 280 | 312,858 / 313 / 311 |

### CarMap sensitivity

| Arm | W100 trên 297 frame | W200 trên 334 frame |
|---|---|---|
| Best published chọn trên train | 262,444 / 265 / 229 | 294,444 / 297 / 261 |
| L0 | 145 / 145 / 145 | 162 / 162 / 162 |
| L1 | 229 / 229 / 229 | 261 / 261 / 261 |
| L2 | 218 / 218 / 218 | 250 / 250 / 250 |
| L3 | 229 / 229 / 229 | 261 / 261 / 261 |
| L4 | 254,083 / 256 / 229 | 286,083 / 288 / 261 |
| L5 | 259,657 / 262 / 229 | 291,657 / 294 / 261 |
| L5-fixed-3x | 251,296 / 253 / 229 | 283,296 / 285 / 261 |
| L5-deepface-phase | 139,976 / 136 / 192 | 171,976 / 168 / 224 |
| L1-ew | 206 / 206 / 206 | 238 / 238 / 238 |
| L1@L4-radio | 229 / 229 / 229 | 261 / 261 / 261 |
| L1-ew@L4-radio | 206 / 206 / 206 | 238 / 238 / 238 |
| REF | 229,083 / 231 / 204 | 261,083 / 263 / 236 |
| REF-A3 | 229,083 / 231 / 204 | 261,083 / 263 / 236 |
| REF-timer | 197,509 / 199 / 178 | 229,509 / 231 / 210 |
| L5-coord | 229 / 229 / 229 | 261 / 261 / 261 |
| Hồi cứu giai đoạn 1 | 243 / 243 / 243 | 273 / 273 / 273 |
| Hồi cứu giai đoạn 2 | 243 / 243 / 243 | 273 / 273 / 273 |
| Hồi cứu giai đoạn 3 | 260,651 / 262 / 243 | 290,651 / 292 / 273 |
| Best published hồi cứu | 262,444 / 265 / 229 | 294,444 / 297 / 261 |
| Oracle copy khả thi | 262,716 / 263 / 259 | 294,716 / 295 / 291 |
| Cận oracle copy | 271,929 / 272 / 271 | 308,929 / 309 / 308 |
| Oracle mở rộng khả thi | 265,503 / 266 / 259 | 297,503 / 298 / 291 |
| Cận oracle mở rộng | 274,716 / 275 / 271 | 311,716 / 312 / 308 |

### Sensitivity toàn bộ

| Arm | W100 trên 535 frame | W200 trên 602 frame |
|---|---|---|
| Best published chọn trên train | 457,025 / 461 / 406 | 509,025 / 513 / 458 |
| L0 | 191 / 191 / 191 | 209 / 209 / 209 |
| L1 | 401 / 401 / 401 | 453 / 453 / 453 |
| L2 | 366 / 366 / 366 | 418 / 418 / 418 |
| L3 | 401 / 401 / 401 | 453 / 453 / 453 |
| L4 | 427,956 / 430 / 401 | 479,956 / 482 / 453 |
| L5 | 453,309 / 457 / 406 | 505,309 / 509 / 458 |
| L5-fixed-3x | 442,176 / 445 / 406 | 494,176 / 497 / 458 |
| L5-deepface-phase | 253,713 / 247 / 340 | 305,713 / 299 / 392 |
| L1-ew | 383 / 383 / 383 | 435 / 435 / 435 |
| L1@L4-radio | 401 / 401 / 401 | 453 / 453 / 453 |
| L1-ew@L4-radio | 380 / 380 / 380 | 432 / 432 / 432 |
| REF | 388,441 / 392 / 343 | 440,441 / 444 / 395 |
| REF-A3 | 388,441 / 392 / 343 | 440,441 / 444 / 395 |
| REF-timer | 339,799 / 342 / 311 | 391,799 / 394 / 363 |
| L5-coord | 401 / 401 / 401 | 453 / 453 / 453 |
| Hồi cứu giai đoạn 1 | 415 / 415 / 415 | 465 / 465 / 465 |
| Hồi cứu giai đoạn 2 | 415 / 415 / 415 | 465 / 465 / 465 |
| Hồi cứu giai đoạn 3 | 437,296 / 439 / 415 | 487,296 / 489 / 465 |
| Best published hồi cứu | 457,025 / 461 / 406 | 509,025 / 513 / 458 |
| Oracle copy khả thi | 463,716 / 464 / 460 | 515,716 / 516 / 512 |
| Cận oracle copy | 477,929 / 478 / 477 | 535,929 / 536 / 535 |
| Oracle mở rộng khả thi | 467,427 / 468 / 460 | 519,427 / 520 / 512 |
| Cận oracle mở rộng | 480,716 / 481 / 477 | 538,716 / 539 / 535 |

## Chênh lệch v5b so với v5

Bảng ghi mức đổi của số frame đạt có trọng số. Ở CarMap chính, L4 vẫn được chọn ở 3/3 cell. Cấu hình riêng của L5 và L5-fixed-3x đổi ở cell CarMap 2,3 MB, từ TTT 0 lên 40 ms. L5 cũng đổi replay từ 10× xuống 3× tại cell này. L5 thay L4 ở cell CarMap link 10 Gb/s và thay L1 ở cell SimApp 100% trong baseline chọn trên train. Tổng baseline W200 tăng 26,297 frame trên 8 HO sensitivity. Dòng Deepface khớp lựa chọn train và điểm của L5 v5 ở cả hai nhánh. [Diff từng nhánh](pilot_v5b/diff_v5_v5b.csv) · [Cấu hình v5 và v5b](pilot_v5b/train_choices_v5_v5b.csv)

| Arm | CarMap chính W100 / W200 | CarMap sensitivity W100 / W200 | Sensitivity toàn bộ W100 / W200 |
|---|---|---|---|
| Best published chọn trên train | 0 / 0 | +8,361 / +8,361 | +26,297 / +26,297 |
| L0 | 0 / 0 | 0 / 0 | 0 / 0 |
| L1 | 0 / 0 | 0 / 0 | 0 / 0 |
| L2 | 0 / 0 | 0 / 0 | 0 / 0 |
| L3 | 0 / 0 | 0 / 0 | 0 / 0 |
| L4 | 0 / 0 | 0 / 0 | 0 / 0 |
| L5 | +114,429 / +114,429 | +119,681 / +119,681 | +199,596 / +199,596 |
| L5-fixed-3x | +118,14 / +118,14 | +119,681 / +119,681 | +200,535 / +200,535 |
| L5-deepface-phase | mới / mới | mới / mới | mới / mới |
| L1-ew | 0 / 0 | 0 / 0 | 0 / 0 |
| L1@L4-radio | 0 / 0 | 0 / 0 | 0 / 0 |
| L1-ew@L4-radio | 0 / 0 | 0 / 0 | 0 / 0 |
| REF | 0 / 0 | 0 / 0 | 0 / 0 |
| REF-A3 | 0 / 0 | 0 / 0 | 0 / 0 |
| REF-timer | 0 / 0 | 0 / 0 | 0 / 0 |
| L5-coord | 0 / 0 | 0 / 0 | 0 / 0 |
| Hồi cứu giai đoạn 1 | 0 / 0 | 0 / 0 | 0 / 0 |
| Hồi cứu giai đoạn 2 | 0 / 0 | 0 / 0 | 0 / 0 |
| Hồi cứu giai đoạn 3 | 0 / 0 | 0 / 0 | 0 / 0 |
| Best published hồi cứu | 0 / 0 | +1,793 / +3,793 | +19,729 / +21,729 |
| Oracle copy khả thi | 0 / 0 | 0 / 0 | 0 / 0 |
| Oracle mở rộng khả thi | 0 / 0 | +2,787 / +2,787 | +3,711 / +3,711 |

Oracle copy và cận copy khớp cả 56/56 bản ghi v5. Oracle mở rộng tăng điểm ở 4/56 lượt, gồm hai cửa sổ của nhánh đúng seed 88101 tại CarMap link 10 Gb/s và SimApp 100%. L5 tăng 3 frame tại cell CarMap và 1 frame tại SimApp trong mỗi cửa sổ. Cận mở rộng tăng 2,787 frame kỳ vọng trong mỗi cửa sổ ở CarMap sensitivity và ở toàn bộ sensitivity. Chứng chỉ exact của oracle copy đạt 32/56. Oracle mở rộng đạt 33/56, tăng một chứng chỉ W100 ở SimApp. [Chứng chỉ theo seed, nhánh và cửa sổ](pilot_v5b/certificates_v5_v5b.csv)

## Phân rã H_SPLIT

T dùng baseline chọn trên train. S chọn một cấu hình tĩnh trên pilot, E chọn một cấu hình cho từng episode dùng chung hai nhánh, B chọn riêng theo nhánh và O là điểm khả thi của oracle mở rộng. Bảng dùng 144 cấu hình published, kết quả kỳ vọng và tử số frame chia cho HO ở mỗi cột chênh lệch. CSV lưu thêm cả hai nhánh và phân rã trên 192 cấu hình runner. [Phân rã](pilot_v5b/h_split/decomposition.csv) · [Từng episode](pilot_v5b/h_split/episodes.csv) · [Đặc trưng tại hint và A3](pilot_v5b/h_split/e_features.csv)

| Miền | W | HO | T → S → E → B → O trên offered | S−T | E−S | B−E | O−B | Cận−O |
|---|---|---|---|---|---|---|---|---|
| CarMap chính | 200 | 6 | 298,328 → 303,083 → 308,793 → 309,29 → 309,787 trên 441 | 4,755/6 | 5,71/6 | 0,497/6 | 0,497/6 | 3,071/6 |
| CarMap chính | 100 | 6 | 267,328 → 272,432 → 277,793 → 278,29 → 278,787 trên 392 | 5,104/6 | 5,361/6 | 0,497/6 | 0,497/6 | 3,071/6 |
| CarMap sensitivity | 200 | 4 | 294,444 → 294,444 → 296,083 → 296,367 → 297,503 trên 334 | 0/4 | 1,639/4 | 0,284/4 | 1,136/4 | 14,213/4 |
| CarMap sensitivity | 100 | 4 | 262,444 → 262,444 → 264,083 → 264,367 → 265,503 trên 297 | 0/4 | 1,639/4 | 0,284/4 | 1,136/4 | 9,213/4 |
| Sensitivity toàn bộ | 200 | 8 | 509,025 → 509,025 → 514,892 → 515,252 → 519,427 trên 602 | 0/8 | 5,867/8 | 0,36/8 | 4,175/8 | 19,289/8 |
| Sensitivity toàn bộ | 100 | 8 | 457,025 → 457,025 → 462,892 → 463,252 → 467,427 trên 535 | 0/8 | 5,867/8 | 0,36/8 | 4,175/8 | 13,289/8 |

### Khoảng cách từ baseline chọn trên train

Mỗi ô ghi tử số frame kỳ vọng chia cho số HO. Miền copy có thể cho điểm thấp hơn một cấu hình L5 trong một nhánh riêng. Cận và chứng chỉ của oracle mở rộng áp dụng cho miền có L5 chính. [Headroom CarMap chính](pilot_v5b/replay/headroom_main.csv) · [Headroom sensitivity](pilot_v5b/replay/headroom_sensitivity.csv)

| Miền | W | Oracle copy | Cận copy | Oracle mở rộng | Cận mở rộng |
|---|---|---|---|---|---|
| CarMap chính | 200 | 11,459/6 | 14,53/6 | 11,459/6 | 14,53/6 |
| CarMap chính | 100 | 11,459/6 | 14,53/6 | 11,459/6 | 14,53/6 |
| CarMap sensitivity | 200 | 0,272/4 | 14,485/4 | 3,059/4 | 17,272/4 |
| CarMap sensitivity | 100 | 0,272/4 | 9,485/4 | 3,059/4 | 12,272/4 |
| Sensitivity toàn bộ | 200 | 6,691/8 | 26,904/8 | 10,402/8 | 29,691/8 |
| Sensitivity toàn bộ | 100 | 6,691/8 | 20,904/8 | 10,402/8 | 23,691/8 |

## Kiểm chứng và chi phí chạy

- Pytest trên VM PASS 131/131 trong 21,14 s. Suite `code/screen` PASS 35/35 trong 39,56 s. Runner hoàn tất 30/30 cell trong 787,154 s wall. Pipeline và kiểm chứng sau chạy đều thoát mã 0. SHA-256 khớp 48/48 tệp đầu ra gốc và 25/25 tệp kiểm chứng trên VM và bản tải về. [Log pipeline](pilot_v5b/pipeline.log) · [Log suite bổ sung](pilot_v5b/pytest_screen.log) · [Checksum gốc](pilot_v5b/results.sha256) · [Checksum kiểm chứng](pilot_v5b/derived.sha256)
- Recount PASS 84/84 dấu vân tay radio và input, 98/98 lựa chọn train, 80.640/80.640 dòng ứng viên, 112/112 probe input và 924/924 dòng summary. Có 64.512/64.512 dòng ứng viên đối chứng khớp v5 và 8.064/8.064 dòng Deepface khớp L5 v5. Kiểm 9.408/9.408 so sánh dominance copy và 10.752/10.752 so sánh dominance mở rộng. [Recount](pilot_v5b/recount.log) · [Số đếm JSON](pilot_v5b/recount_counts.json)
- Rescore PASS 2.450/2.450 dòng và 70.924/70.924 trường, dùng manifest và raw với ngưỡng tuyệt đối 10⁻¹² cho sai khác biểu diễn số. Năm ca giả lập thiếu dữ liệu đều bị từ chối, gồm cell, seed, nhánh, cửa sổ và cấu hình Deepface. Rescore và H_SPLIT cũng đọc lại thành công schema 5. [Rescore](pilot_v5b/rescore_verify.log) · [Tương thích v5](pilot_v5b/v5_compatibility.log)
- H_SPLIT PASS 98/98 lựa chọn tune, 630/630 đối chiếu dòng runner và xuất 120 nhóm. Reviewer độc lập dùng thư viện chuẩn, tính lại fit Cold, phase, hai oracle, 924 dòng summary, 294 dòng headroom, 1.232 dòng blocking và 120 dòng phân rã. [Log H_SPLIT](pilot_v5b/h_split.log) · [Log audit độc lập](pilot_v5b/independent_replay.log) · [Script audit](pilot_v5b/independent_replay.py)
- Bước rà cuối bằng Claude CLI hết thời gian ở cả hai lượt, mã thoát 124 sau 120 s và 45 s. Kết quả rà độc lập trên VM đã lưu ở mục trên.

Ba mươi workers cùng chạy trong 402,073 s và tiêu thụ tổng 15.864,501 CPU-s. Trên cùng 30 cell, bình quân tăng từ 431,945 lên 528,817 CPU-s/cell, tương đương 22,43%. Mức tăng ở từng panel cũng vượt ngưỡng 10%. Dự phóng dùng 10 train và 20 lượt chấm mỗi cell, với công suất hiệu dụng 30 × 90%. [Chi phí từng cell](pilot_v5b/episode_cost.csv) · [So sánh timing](pilot_v5b/timing_comparison.csv) · [Dự phóng](pilot_v5b/decision_projection.csv)

| Panel | Cell đo | CPU-s/cell v5 → v5b | Thay đổi | Cell decision | CPU-s dự phóng v5b | Giờ dự phóng v5 → v5b |
|---|---|---|---|---|---|---|
| CarMap chính | 10 | 416,842 → 508,328 | +21,95% | 324 | 456.586,780 | 3,624 → 4,697 |
| Sensitivity toàn bộ | 20 | 439,496 → 539,061 | +22,65% | 461 | 636.043,655 | 5,509 → 6,544 |


## Lệnh chạy và cấu hình

Lệnh pilot dùng `dt4n-gcp` với 32 vCPU và Python trong môi trường M10. Pipeline kiểm SHA-256 mã và tham số trước khi chạy pytest. Bảy cell pilot và 23 cell timing dùng chung một wave 30 workers.

```bash
sha256sum -c --quiet gcp/code.sha256
sha256sum gcp/code.sha256
bash -n gcp/pipeline_ladder.sh
rsync -az --relative --exclude=__pycache__ code tests gcp/code.sha256 gcp/m10_params.sha256 gcp/pipeline_ladder.sh dt4n-gcp:p3restart/ladder/
ssh -n -o BatchMode=yes dt4n-gcp 'cd ~/p3restart/ladder && sha256sum -c --quiet gcp/code.sha256 && test ! -e gcp/runs/pilot_v5b_fix4b_measured || exit 1; setsid env LADDER_MODE=pilot LADDER_WORKERS=30 LADDER_TIMING_30=1 LADDER_RUN_ID=pilot_v5b_fix4b_measured bash gcp/pipeline_ladder.sh > /dev/null 2>&1 < /dev/null & echo pipeline_pid=$!'
```

Các lệnh kiểm sau chạy từ `~/p3restart/ladder` trên VM. Thư mục `raw_only` chỉ chứa manifest và liên kết vào raw. Công cụ và CSV timing v5 được đồng bộ riêng.

```bash
export R1A_M10_INPUTS="$HOME/p3math" PYTHONPATH="$PWD/code"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
ladder_python="$R1A_M10_INPUTS/M10_v23/.venv/bin/python3"
run="$PWD/gcp/runs/pilot_v5b_fix4b_measured"
old="$PWD/gcp/runs/pilot_v5_fix4_measured"
verify="$run/verification"
out="$verify/results"
sha256sum -c "$run/results.sha256" "$old/results.sha256"
"$ladder_python" -B "$verify/tools/recount.py" "$run/data" --timing-extra "$run/timing_extra" \
    --baseline "$old/data" --baseline-timing "$verify/tools/episode_cost.csv" --output "$out"
"$ladder_python" -B "$verify/tools/split_v5.py" "$run/data/raw" --output "$out/h_split"
"$ladder_python" -B -m runs.ladder_rescore "$verify/raw_only" "$out/rescored"
"$ladder_python" -B "$verify/tools/check_rescore_v5.py" "$run/data" "$out/rescored"
"$ladder_python" -B -m runs.ladder_rescore "$old/data" "$verify/rescored_v5"
"$ladder_python" -B "$verify/tools/check_rescore_v5.py" "$old/data" "$verify/rescored_v5"
"$ladder_python" -B "$verify/tools/split_v5.py" "$old/data/raw" --verify-only
R1A_M10_INPUTS="$PWD/pytest_inputs/p3math" "$ladder_python" -B -m pytest -q -p no:cacheprovider \
    --basetemp "$verify/pytest_screen" code/screen
```

Nguồn mã cần cho decision run được khóa trong [gcp/code.sha256](gcp/code.sha256). SHA-256 của chính tệp manifest là `83c2b608e89dec2d2bd78e9fe25e1a9d445cd08255f22aa585440fcfa065aeee`. Cấu hình tham số đã kiểm nằm trong [gcp/m10_params.sha256](gcp/m10_params.sha256) và [lưới v5b](pilot_v5b/replay/grid.csv). Quy trình decision ở [RUN_PLAN.md](RUN_PLAN.md).

## Kết luận

L5 dùng Cold đạt điểm kỳ vọng cao hơn L5 v5 trên tổng 14 HO pilot. L4 vẫn là baseline chọn trên train của CarMap chính. Hai cell sensitivity chuyển sang L5, gồm một cell dùng profile SimApp ngoại suy. Những kết quả này mô tả hai seed pilot và các chi phí trong mô hình. Decision run thuộc lượt kiểm chứng riêng. Lượt này lưu bảng Markdown, CSV và raw JSONL nén. [Aggregate](pilot_v5b/aggregate.csv) · [Thư mục raw](pilot_v5b/replay/raw/) · [Phạm vi hiệu chuẩn](CALIBRATION.md)
