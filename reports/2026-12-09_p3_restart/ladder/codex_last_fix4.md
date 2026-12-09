Đã hoàn tất **L_FIX4** trên `dt4n-gcp` với 7 cell pilot, 23 cell đo thời gian và hai seed đánh giá 88100, 88101. **160/160 test đạt.** Hai oracle giữ nguyên điểm khả thi của pilot v4, còn số chứng chỉ exact sau khi tính lại giảm từ **44/56 xuống 32/56** cho mỗi oracle. Decision seeds 88000 đến 88019 chưa chạy. [Báo cáo L_FIX4](/home/vantai/brainstorm_idea/r2/reports/2026-12-09_p3_restart/ladder/REPORT_FIX4.md)

## Các phát hiện đã xử lý

| Mục | Thay đổi và kiểm chứng |
|---|---|
| C01 | Cận solo và `latest_ingress` tính cả slot deadline. Ca 100 byte đạt 1/1 ở slot scorer, solo, cận và `score`. Cận bao phủ mọi lịch được replay trong 24 episode ngẫu nhiên nhỏ. [Scorer](/home/vantai/brainstorm_idea/r2/reports/2026-12-09_p3_restart/ladder/code/p3m/coupling.py:99) · [Oracle](/home/vantai/brainstorm_idea/r2/reports/2026-12-09_p3_restart/ladder/code/p3m/ladder_oracle.py:19) |
| M02 | Định tuyến theo site phục vụ lúc payload rời edge. Payload đến site cũ sau HO được chuyển tiếp qua cùng link và trả thêm X. Trên toàn lưới W200, **14/1.043 frame** đổi ingress hoặc số lượt qua link, trong đó **2/1.043** đổi số lượt. Replay routing trên cùng lịch giữ điểm ở **1.288/1.288** đối chiếu. [Link](/home/vantai/brainstorm_idea/r2/reports/2026-12-09_p3_restart/ladder/code/p3m/ladder_link.py:54) · [Số liệu routing](/home/vantai/brainstorm_idea/r2/reports/2026-12-09_p3_restart/ladder/pilot_v5/route_menu_frames.csv) |
| M03 | L2, L3, REF và generic copy trả overhead Cold mỗi vòng. EdgeWarp giữ mô hình theo key. L5 dùng khoảng **180 ms checkpoint và 170 ms restore** từ các cột Deepface của ReSync, giữ replay 1,5×, 3× và 10×, đồng thời báo riêng 3×. Giá trị pha được ngoại suy từ workload Deepface sang ladder. [Chi phí vòng](/home/vantai/brainstorm_idea/r2/reports/2026-12-09_p3_restart/ladder/code/p3m/ladder.py:142) · [Pha ReSync](/home/vantai/brainstorm_idea/r2/reports/2026-12-09_p3_restart/ladder/code/p3m/resync_slot.py:14) |
| M01 | Hint bám mốc A3/TTT trước khi áp RLF. RLF đến trước hint đưa arm về đường phản ứng tại HO. Có ít nhất một cấu hình bị RLF ép HO ở **2/70 episode train** và **1/14 episode pilot**. Radio tham chiếu là 0/70 và 0/14. [Hint](/home/vantai/brainstorm_idea/r2/reports/2026-12-09_p3_restart/ladder/code/p3m/ladder.py:137) · [Số đếm RLF](/home/vantai/brainstorm_idea/r2/reports/2026-12-09_p3_restart/ladder/pilot_v5/rlf_forced.csv) |
| M04 | Thay TTT 64 ms bằng 100 ms. Hai timer REF trước đây trùng nhau dùng 40 ms và 60 ms. Số lịch hữu hiệu mỗi cell là 11 đến 22/24 cho L0, L1, L1-ew và L4, 21 đến 24/24 cho L2 và L5, 7 đến 16/24 cho L3, 21 đến 23/24 cho REF, và 7 đến 21/24 cho L5-coord. [Lưới](/home/vantai/brainstorm_idea/r2/reports/2026-12-09_p3_restart/ladder/code/p3m/ladder.py:28) · [Độ phủ train](/home/vantai/brainstorm_idea/r2/reports/2026-12-09_p3_restart/ladder/pilot_v5/train_coverage.csv) |
| N01, N02 | Oracle mở rộng bao phủ 24 cấu hình L5 bổ sung. Baseline chính chọn cả arm và cấu hình trên train W200 rồi dùng chung cho hai cửa sổ. Các dòng chọn trên tập đánh giá dùng tiền tố `hindsight_`. [Miền oracle](/home/vantai/brainstorm_idea/r2/reports/2026-12-09_p3_restart/ladder/code/p3m/ladder_oracle.py:140) · [Tuning](/home/vantai/brainstorm_idea/r2/reports/2026-12-09_p3_restart/ladder/code/runs/ladder.py:353) |
| N03, N04 | Tách archive khỏi replay input. Rescorer đối chiếu manifest với raw và từ chối cả bốn ca giả lập thiếu cell, seed, nhánh hoặc cửa sổ. [Metric](/home/vantai/brainstorm_idea/r2/reports/2026-12-09_p3_restart/ladder/code/runs/ladder.py:94) · [Rescorer](/home/vantai/brainstorm_idea/r2/reports/2026-12-09_p3_restart/ladder/code/runs/ladder_rescore.py:59) |
| Đặc trưng | Raw ghi RSRP, SINR, A3 margin, tuổi A3, lead, tốc độ, state, dirty rate và byte chờ tại hai mốc quan sát. Dấu RLF và lead thực được lưu làm nhãn hồi cứu. [Ghi đặc trưng](/home/vantai/brainstorm_idea/r2/reports/2026-12-09_p3_restart/ladder/code/runs/ladder.py:151) |

## Pilot v5 và chênh lệch so với v4

Điểm trong bảng là **frame đúng hạn kỳ vọng theo trọng số Fig. 9**. Mẫu số W100 và W200 lần lượt là **392 và 441 frame trên 6 HO** ở CarMap chính, **535 và 602 frame trên 8 HO** ở sensitivity. Hai cột Δ là v5 trừ v4 ở W200. [Bảng đủ hai nhánh và trọng số](/home/vantai/brainstorm_idea/r2/reports/2026-12-09_p3_restart/ladder/REPORT_FIX4.md:31) · [Diff từng lượt](/home/vantai/brainstorm_idea/r2/reports/2026-12-09_p3_restart/ladder/pilot_v5/diff_v4_v5_detail.csv)

| Arm | CarMap W100 / W200 | Δ CarMap | Sensitivity W100 / W200 | Δ sensitivity |
|---|---:|---:|---:|---:|
| **Best published chọn trên train** | **267,328 / 298,328** | 0 | **430,728 / 482,728** | −18,875 |
| L0 | 249 / 275 | 0 | 191 / 209 | 0 |
| L1 | 233 / 264 | 0 | 401 / 453 | 0 |
| L2 | 249 / 280 | 0 | 366 / 418 | −11 |
| L3 | 230 / 261 | 0 | 401 / 453 | 0 |
| L4 | 267,328 / 298,328 | 0 | 427,956 / 479,956 | 0 |
| L5 | 146,188 / 177,188 | −113,865 | 253,713 / 305,713 | −188,387 |
| L5 cố định 3× | 136,913 / 167,913 | −115,718 | 241,641 / 293,641 | −186,549 |
| L1-ew | 216 / 247 | 0 | 383 / 435 | 0 |
| L1 cùng radio L4 | 233 / 264 | 0 | 401 / 453 | 0 |
| L1-ew cùng radio L4 | 216 / 247 | 0 | 380 / 432 | 0 |
| REF và REF-A3 | 238,701 / 269,701 | −7,858 | 388,441 / 440,441 | +3,422 |
| REF-timer | 250,711 / 281,711 | −2,706 | 339,799 / 391,799 | −26,142 |
| L5-coord | 234 / 265 | 0 | 401 / 453 | 0 |
| `hindsight_best_published_on_pilot` | 270,432 / 301,012 | −1,071 | 437,296 / 487,296 | −16,088 |
| Oracle copy khả thi | 278,787 / 309,787 | 0 | 463,716 / 515,716 | 0 |
| Cận copy | 281,858 / 312,858 | +3 | 477,929 / 535,929 | +5,929 |
| Oracle mở rộng khả thi | 278,787 / 309,787 | 0 | 463,716 / 515,716 | 0 |
| Cận mở rộng | 281,858 / 312,858 | +3 | 477,929 / 535,929 | +5,929 |

Overhead vòng giải thích mức giảm của L2 trên sensitivity. Thời lượng checkpoint và restore đo từ ReSync chi phối mức giảm của L5, đồng thời làm baseline chọn trên train ở SimApp đổi từ L5 sang L1. REF chịu đồng thời chi phí snapshot, clock hint và wait timer. Sau khi sửa clock deadline và chạy lại lưới, cận của hai oracle tăng trong khi điểm khả thi giữ nguyên. [Phân rã chênh lệch](/home/vantai/brainstorm_idea/r2/reports/2026-12-09_p3_restart/ladder/REPORT_FIX4.md:100) · [Chứng chỉ từng seed, nhánh và cửa sổ](/home/vantai/brainstorm_idea/r2/reports/2026-12-09_p3_restart/ladder/pilot_v5/certificates_v4_v5.csv)

Khoảng cách từ baseline đến điểm khả thi và cận của mỗi oracle ở W200 là **11,459/6 và 14,530/6 frame/HO** tại CarMap chính, **32,988/8 và 53,201/8 frame/HO** tại sensitivity. Ở W100, các khoảng cách tương ứng là **11,459/6 và 14,530/6**, **32,988/8 và 47,201/8**.

## H_SPLIT, recount và dự phóng

H_SPLIT gốc thoát mã 1 vì schema v5 có thêm hai dòng tuned. Bản tương thích kiểm khớp **91/91 lựa chọn train** và **588/588 dòng summary**. T là baseline chọn trên train, S chọn tĩnh theo pilot, E chọn theo episode, B chọn theo nhánh, O là oracle mở rộng khả thi. [Log gốc](/home/vantai/brainstorm_idea/r2/reports/2026-12-09_p3_restart/ladder/pilot_v5/h_split_original.log) · [Bản tương thích](/home/vantai/brainstorm_idea/r2/reports/2026-12-09_p3_restart/ladder/tools/split_v5.py) · [Phân rã đầy đủ](/home/vantai/brainstorm_idea/r2/reports/2026-12-09_p3_restart/ladder/pilot_v5/h_split/decomposition.csv)

| W200 có trọng số | S−T | E−S | B−E | O−B |
|---|---:|---:|---:|---:|
| CarMap chính | 4,755/6 | 5,710/6 | 0,497/6 | 0,497/6 |
| Sensitivity | 9,568/8 | 10,645/8 | 0,284/8 | 12,491/8 |

Recount kiểm **72.576/72.576 dòng ứng viên**, **9.408/9.408** đối chiếu dominance copy và **10.752/10.752** đối chiếu dominance mở rộng. Rescore từ manifest và raw khớp **2.352/2.352 dòng**. Lượt đối chiếu độc lập tái lập điểm baseline và hai oracle W200 từ raw. [Recount](/home/vantai/brainstorm_idea/r2/reports/2026-12-09_p3_restart/ladder/pilot_v5/recount.log) · [Rescore](/home/vantai/brainstorm_idea/r2/reports/2026-12-09_p3_restart/ladder/pilot_v5/rescore_verify.log)

Lệnh `LADDER_MODE=pilot LADDER_WORKERS=30 LADDER_TIMING_30=1 LADDER_RUN_ID=pilot_v5_fix4_measured bash gcp/pipeline_ladder.sh` hoàn tất 30/30 cell trong **641,371 s wall**. Cả 30 workers chạy đồng thời trong **238,347 s**. Dự phóng với hiệu suất 90% là **3,624 giờ cho 324 cell** `main_carmap` và **5,509 giờ cho 461 cell** `sensitivity`. [Log VM](/home/vantai/brainstorm_idea/r2/reports/2026-12-09_p3_restart/ladder/pilot_v5/pipeline.log) · [CPU-s từng cell](/home/vantai/brainstorm_idea/r2/reports/2026-12-09_p3_restart/ladder/pilot_v5/episode_cost.csv) · [RUN_PLAN](/home/vantai/brainstorm_idea/r2/reports/2026-12-09_p3_restart/ladder/RUN_PLAN.md)

Pilot xác nhận các sửa đổi và lượng hóa headroom trên hai seed đã chạy. Hiệu quả trên decision seeds và độ phù hợp của chi phí pha ReSync với workload nhỏ của ladder vẫn chưa được xác nhận.