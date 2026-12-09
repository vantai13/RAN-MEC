Đã ghép **L5 ReSync-slot vào ladder FIX3** và hoàn tất pilot v4 trên GCP. Ở W200 CarMap chính, thêm L5 nâng **Best published từ 301,012 lên 302,083 trên 441 frame**, tương đương thêm 1,071 frame trên 6 handover. [REPORT_MERGE.md](/home/vantai/brainstorm_idea/r2/reports/2026-12-09_p3_restart/ladder/REPORT_MERGE.md)

### Triển khai và kiểm chứng

L5 dùng 24 cấu hình từ 8 cặp radio và 3 mức μ/λ. Hai nhánh dùng trọng số Fig. 9 và cùng lịch trước handover. Hint ở miền chính đến 100 ms trước handover thực của từng cấu hình radio. Khi handover tiết lộ đích, nhánh đúng chờ replay hết input đã nhận ở nguồn, còn nhánh sai dừng gửi và chuyển sang Cold L1. Scorer tính cả freeze checkpoint và break cuối. [Plan L5](/home/vantai/brainstorm_idea/r2/reports/2026-12-09_p3_restart/ladder/code/p3m/resync_slot.py:191)

Link dùng chung phục vụ theo thứ tự **state gồm archive → FIFO input ReSync → FIFO handover RLC → payload remote**. FIFO input đi ngay sau archive để thời điểm nhận đủ byte và bắt đầu replay khớp với lịch dùng link. `L5-coord` được báo như một arm sensitivity ngoài xếp hạng. [Shared link](/home/vantai/brainstorm_idea/r2/reports/2026-12-09_p3_restart/ladder/code/p3m/ladder_link.py:48) · [ARMS.md](/home/vantai/brainstorm_idea/r2/reports/2026-12-09_p3_restart/ladder/ARMS.md:29)

- **VM PASS 153/153 test** qua `pytest` trên `tests` và `code/screen`. Pipeline pilot hoàn tất 7/7 cell với 7 workers trong 450,292 giây wall. [Log pipeline](/home/vantai/brainstorm_idea/r2/reports/2026-12-09_p3_restart/ladder/pilot_v4/pipeline.log) · [Log screen](/home/vantai/brainstorm_idea/r2/reports/2026-12-09_p3_restart/ladder/pilot_v4/pytest_screen.log)
- **Bit-identity PASS** cho 9.408/9.408 dòng ứng viên legacy trên hai seed pilot, 56.448/56.448 dòng tính cả train và 56/56 kết quả oracle copy gồm cả cận. [Đối chiếu snapshot](/home/vantai/brainstorm_idea/r2/reports/2026-12-09_p3_restart/ladder/pilot_v4/bit_identity.json)
- **Recount PASS** cho 10.752/10.752 đối chiếu dominance của oracle mở rộng, gồm 1.344/1.344 đối chiếu L5. Hai oracle cùng exact ở 44/56 lượt và có cận trên ở 56/56 lượt. Rescore khớp 2.114/2.114 dòng khi đối chiếu giá trị, với 37 trường MB sai khác tối đa 10⁻¹⁵ MB. [Recount](/home/vantai/brainstorm_idea/r2/reports/2026-12-09_p3_restart/ladder/pilot_v4/recount.log) · [Rescore](/home/vantai/brainstorm_idea/r2/reports/2026-12-09_p3_restart/ladder/pilot_v4/rescore_verify.log)

### Pilot v4

Mỗi ô ghi số frame đạt theo thứ tự **có trọng số · hint đúng · hint sai**. Mẫu số frame offered nằm trên tiêu đề cột. CarMap chính có 6 handover, sensitivity có 8.

| Giai đoạn và arm | CarMap W100 / 392 | CarMap W200 / 441 | Sensitivity W100 / 535 | Sensitivity W200 / 602 |
|---|---:|---:|---:|---:|
| 1 · L0 | 249 · 249 · 249 | 275 · 275 · 275 | 191 · 191 · 191 | 209 · 209 · 209 |
| 1 · L1 | 233 · 233 · 233 | 264 · 264 · 264 | 401 · 401 · 401 | 453 · 453 · 453 |
| 1 · L2 | 249 · 249 · 249 | 280 · 280 · 280 | 377 · 377 · 377 | 429 · 429 · 429 |
| 2 · L3 | 230 · 230 · 230 | 261 · 261 · 261 | 401 · 401 · 401 | 453 · 453 · 453 |
| 3 · L4 | 267,328 · 270 · 233 | 298,328 · 301 · 264 | 427,956 · 430 · 401 | 479,956 · 482 · 453 |
| 3 · L1-ew | 216 · 216 · 216 | 247 · 247 · 247 | 383 · 383 · 383 | 435 · 435 · 435 |
| 4 · L5 | 260,053 · 262 · 235 | 291,053 · 293 · 266 | 442,100 · 445 · 405 | 494,100 · 497 · 457 |
| REF | 246,559 · 247 · 241 | 277,559 · 278 · 272 | 385,019 · 388 · 347 | 437,019 · 440 · 399 |
| REF-A3 | 246,559 · 247 · 241 | 277,559 · 278 · 272 | 385,019 · 388 · 347 | 437,019 · 440 · 399 |
| REF-timer | 253,417 · 254 · 246 | 284,417 · 285 · 277 | 365,941 · 368 · 339 | 417,941 · 420 · 391 |
| L5-coord | 234 · 234 · 234 | 265 · 265 · 265 | 401 · 401 · 401 | 453 · 453 · 453 |
| **Best published L0 đến L5** | **271,503 · 272 · 265** | **302,083 · 304 · 277** | **453,384 · 456 · 420** | **503,384 · 506 · 470** |
| Oracle copy khả thi | 278,787 · 279 · 276 | 309,787 · 310 · 307 | 463,716 · 464 · 460 | 515,716 · 516 · 512 |
| Oracle mở rộng khả thi | 278,787 · 279 · 276 | 309,787 · 310 · 307 | 463,716 · 464 · 460 | 515,716 · 516 · 512 |
| Cận trên của cả hai oracle | 278,858 · 279 · 277 | 309,858 · 310 · 308 | 473 · 473 · 473 | 530 · 530 · 530 |

Ở W200 có trọng số, L5 tại CarMap chính dùng **65,533 ms blocking**, **25 ms freeze sớm**, **4,675 MB inter-edge** và **0,211 MB lãng phí** mỗi handover trên 6/6 lượt. Best published của sensitivity tăng 16,088 frame trên 8 handover, toàn bộ đến từ cell SimApp 100% có mô hình chưa đạt kiểm hiệu chuẩn. Hai seed pilot chỉ hỗ trợ kết luận mô tả. [Điểm và chi phí từng arm](/home/vantai/brainstorm_idea/r2/reports/2026-12-09_p3_restart/ladder/pilot_v4/aggregate.csv) · [Blocking từng episode](/home/vantai/brainstorm_idea/r2/reports/2026-12-09_p3_restart/ladder/pilot_v4/replay/episode_blocking.csv)

### Decision run

| Thứ tự | Panel | Cell | CPU-s dự phóng | Wall time trên 32 vCPU |
|---:|---|---:|---:|---:|
| 1 | `main_carmap` | 324 | 235.688,06 | 2,27 giờ |
| 2 | `sensitivity` | 461 | 368.734,19 | 3,56 giờ |

Dự phóng dùng hiệu suất giả định 90%. Cell radio stress nặng nhất thuộc sensitivity, đo **32,423 CPU-s/train episode** trên 10 lượt và **62,614 CPU-s/pilot episode** trên 2 lượt, với lượt pilot nặng nhất **83,459 CPU-s**. Pipeline đã chuẩn bị run ID, log, checksum và sharding riêng cho từng panel, với `LADDER_NO_POWEROFF=1`. Dải seed 88000 đến 88019 chưa chạy và dành cho lượt Claude khởi động. [RUN_PLAN.md](/home/vantai/brainstorm_idea/r2/reports/2026-12-09_p3_restart/ladder/RUN_PLAN.md) · [Pipeline](/home/vantai/brainstorm_idea/r2/reports/2026-12-09_p3_restart/ladder/gcp/pipeline_ladder.sh:25) · [Dự phóng CSV](/home/vantai/brainstorm_idea/r2/reports/2026-12-09_p3_restart/ladder/pilot_v4/decision_projection.csv) · [Raw pilot](/home/vantai/brainstorm_idea/r2/reports/2026-12-09_p3_restart/ladder/pilot_v4/replay/raw/)