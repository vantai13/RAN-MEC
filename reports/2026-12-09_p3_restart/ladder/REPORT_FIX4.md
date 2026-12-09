**Người thực hiện** Codex (job L_FIX4, theo brief do Claude soạn). Tác giả chưa đọc.

# L_FIX4 · Sửa ladder trước decision run hướng B

Doan Van Tai phụ trách nghiên cứu. Pilot gồm 7 cell, mỗi cell có 10 seed train 18000 đến 18009 và 2 seed pilot 88100, 88101. Hai nhánh dùng chung radio và frame của từng episode. HO là handover. Radio link failure (RLF) có thể ép HO trước mốc đo A3 và time to trigger (TTT). W100 và W200 là hai cửa sổ chấm 100 và 200 ms. Bộ mô phỏng chuyển dữ liệu radio link control (RLC) theo thứ tự first in, first out (FIFO). Trọng số Fig. 9 của driving, miscellaneous và train lần lượt là 929/1.000, 924/1.000 và 977/1.000. Decision run dùng dải seed riêng.

## Sửa theo từng phát hiện

| Mục | Thay đổi và cách kiểm |
|---|---|
| C01 | Prefix lấy biên loại trừ `min(deadline + 1, stop)` để tính toàn bộ slot deadline. Bộ đảo latest ingress, cận lưới copy và solo rival dùng cùng quy ước. Frame 100 byte có release 480 và deadline 482, ingress 482, HO 500, commit 530 đạt 1/1 ở slot scorer, solo, cận và bộ chấm cuối. Phép kiểm ngẫu nhiên chạy mọi lịch hold/commit hợp lệ ở 24 episode nhỏ. [Clock scorer](code/p3m/coupling.py#L87) · [Đảo prefix](code/p3m/ladder_oracle.py#L19) · [Ca hồi quy và property test](tests/test_ladder_fix4.py#L36) |
| M02 | Chọn site đích khi frame rời edge. Nếu frame tới site cũ tại hoặc sau HO, đưa frame trở lại cùng hàng đợi để chuyển tiếp sau state, input và RLC FIFO. Mỗi lượt qua link tính byte và X riêng. Cận bỏ serialization nhưng giữ lượt xuyên site tất yếu. Ca 40.000 byte của reviewer tới slot 9 theo v4, slot 14 theo v5 và slot 15 khi có state ưu tiên tại mốc chuyển tiếp. [Routing và serialization](code/p3m/ladder_link.py#L27) · [Cận](code/p3m/ladder_oracle.py#L64) · [Ca hồi quy](tests/test_ladder.py#L216) · [TS 38.300 §9.2.3.2.3](https://www.etsi.org/deliver/etsi_ts/138300_138399/138300/18.06.00_60/ts_138300v180600p.pdf#page=95) |
| M03 | L2, L3, REF và copy generic dùng overhead Cold mỗi vòng. Tạo snapshot ở nửa đầu, cài snapshot ở phần còn lại. EdgeWarp dùng mô hình theo key của Table 4. L5 và L5-coord dùng khoảng 180 ms checkpoint và 170 ms restore, đọc cặp cột Deepface có thời gian thấp hơn trong phép đo ReSync. Phép ngoại suy dùng số đo Deepface với archive khoảng 190 MB cho workload ladder. Replay giữ 1,5×, 3× và 10×, với dòng `L5-fixed-3x` tune radio trên train. [Snapshot](code/p3m/ladder.py#L142) · [Tính byte theo vòng](code/p3m/ladder_link.py#L136) · [Pha ReSync](code/p3m/resync_slot.py#L12) · [ReSync trang 21054, Fig. 11 và Fig. 13](https://doi.org/10.1109/TMC.2026.3716750) |
| M01 | L4, L5 và REF lấy hint từ mốc A3/TTT khi bỏ RLF. RLF đến trước hoặc đúng mốc hint kích hoạt đường phản ứng tại HO cho cả hai nhánh. RLF đến sau hint làm lead thực ngắn hơn. Oracle generic biết trước HO và nhánh theo đặc tả. [Phát hint](code/p3m/ladder.py#L137) · [REF và L4](code/p3m/ladder.py#L211) · [Ca RLF](tests/test_resync_slot.py#L97) |
| M04 | Thay tên TTT 64 ms bằng giá trị 100 ms của TS 38.331. Giữ 8 cặp radio chung cho các arm. REF-timer dùng 40 và 60 ms ở hai mục trước đây trùng. Báo số lịch hữu hiệu và số vector điểm W200 phân biệt trên 10 train seed và 2 nhánh mỗi cell. [Lưới](code/p3m/ladder.py#L28) · [REF](code/p3m/ladder.py#L230) · [TS 38.331 §6.3.2](https://www.etsi.org/deliver/etsi_ts/138300_138399/138331/18.01.00_60/ts_138331v180100p.pdf#page=1131) |
| N01 | Copy và mở rộng có miền tương ứng 168 và 192 cấu hình, cùng lưới hold/commit thuộc miền copy. Dùng cận mở rộng để so L5. L5-coord và các probe input là sensitivity. [Miền và phép mở rộng](code/p3m/ladder_oracle.py#L140) |
| N02 | Chốt danh tính arm L0 tới L5 và cấu hình trên train W200 ngay sau tuning. Cả hai cửa sổ và hai nhánh đọc cùng lựa chọn. Các dòng dùng điểm tập đánh giá có tiền tố `hindsight_`. [Tuning và các dòng kết quả](code/runs/ladder.py#L353) |
| N03 | `archive_mb` của L5 gồm archive hữu ích và archive gửi sai. `replay_input_mb` giữ phần input tương ứng. `state_mb` của L5 bằng archive. `wrong_mb` là lượng lãng phí đã nằm trong tổng. [Metric](code/runs/ladder.py#L94) |
| N04 | Đọc cell từ `grid.csv` và tập tên raw. Kiểm khóa trùng và thiếu theo split, seed, nhánh, cửa sổ, cấu hình, probe và oracle trước khi ghi CSV. [Rescorer](code/runs/ladder_rescore.py#L26) · [Ca thiếu dữ liệu](tools/check_rescore_v5.py#L41) |
| Đặc trưng | Raw từng episode chứa reference signal received power (RSRP), signal to interference plus noise ratio (SINR) chậm theo hai site, A3 margin, tuổi của lần vào A3 đang hiệu lực, lead cấu hình khi đã có hint, phân lớp tốc độ, state, dirty rate và byte chờ trên link tại hint và lần vào A3 đầu tiên quan sát được theo offset cấu hình. Mốc vắng được ghi null. Lead thực và dấu RLF là nhãn hồi cứu. [Đặc trưng](code/runs/ladder.py#L151) · [Ghi raw](code/runs/ladder.py#L271) |

Ba cụm test cũ cần cập nhật kỳ vọng. Ca chuyển site kiểm lượt link bắt đầu khi frame tới site cũ. Các ca giải tích ReSync chia hai nửa của overhead Cold cho mô hình chung, nên đổi mốc checkpoint, restore, byte đã gửi và tiến độ replay. Ca tích hợp ReSync kiểm thời lượng đo ở cả hai pha, và kéo lead của phép thử bỏ dở lên 500 ms để thực sự có archive cùng input gửi trước HO. Ca RLF cũ chuyển sang hai phép kiểm cho RLF trước và sau hint. Test common random numbers (CRN) giữ đối chiếu cùng mẫu radio, release, deadline và cohort. [Link](tests/test_ladder.py#L201) · [ReSync](tests/test_resync_slot.py#L24) · [CRN](tests/test_ladder.py#L89)

## Lệnh chạy

```bash
LADDER_MODE=pilot LADDER_WORKERS=30 LADDER_TIMING_30=1 LADDER_RUN_ID=pilot_v5_fix4_measured bash gcp/pipeline_ladder.sh
```

Máy ảo (VM) `dt4n-research-01` cung cấp 32 vCPU. Đợt pilot 7 cell chạy cùng 23 cell đo thời gian. Mọi cell trong wave dùng cùng dải train và hai seed pilot. [Pipeline](gcp/pipeline_ladder.sh#L25) · [Kế hoạch](RUN_PLAN.md)
## Điểm pilot v5

Mỗi ô lần lượt ghi điểm kỳ vọng, nhánh đúng và nhánh sai. Mỗi điểm là số frame đến hạn trên số frame offered của cửa sổ. [Bảng aggregate](pilot_v5/aggregate.csv)

### CarMap chính · 6 HO

| Arm | W100 kỳ vọng / đúng / sai | W200 kỳ vọng / đúng / sai |
| --- | --- | --- |
| train_selected_best_published | 267,328/392 · 270/392 · 233/392 | 298,328/441 · 301/441 · 264/441 |
| L0 | 249/392 · 249/392 · 249/392 | 275/441 · 275/441 · 275/441 |
| L1 | 233/392 · 233/392 · 233/392 | 264/441 · 264/441 · 264/441 |
| L2 | 249/392 · 249/392 · 249/392 | 280/441 · 280/441 · 280/441 |
| L3 | 230/392 · 230/392 · 230/392 | 261/441 · 261/441 · 261/441 |
| L4 | 267,328/392 · 270/392 · 233/392 | 298,328/441 · 301/441 · 264/441 |
| L5 | 146,188/392 · 142/392 · 200/392 | 177,188/441 · 173/441 · 231/441 |
| L5-fixed-3x | 136,913/392 · 132/392 · 200/392 | 167,913/441 · 163/441 · 231/441 |
| L1-ew | 216/392 · 216/392 · 216/392 | 247/441 · 247/441 · 247/441 |
| L1@L4-radio | 233/392 · 233/392 · 233/392 | 264/441 · 264/441 · 264/441 |
| L1-ew@L4-radio | 216/392 · 216/392 · 216/392 | 247/441 · 247/441 · 247/441 |
| REF | 238,701/392 · 239/392 · 235/392 | 269,701/441 · 270/441 · 266/441 |
| REF-A3 | 238,701/392 · 239/392 · 235/392 | 269,701/441 · 270/441 · 266/441 |
| REF-timer | 250,711/392 · 251/392 · 247/392 | 281,711/441 · 282/441 · 278/441 |
| L5-coord | 234/392 · 234/392 · 234/392 | 265/441 · 265/441 · 265/441 |
| hindsight_best_stage1 | 266/392 · 266/392 · 266/392 | 294/441 · 294/441 · 294/441 |
| hindsight_best_stage2 | 266/392 · 266/392 · 266/392 | 294/441 · 294/441 · 294/441 |
| hindsight_best_stage3 | 270,432/392 · 271/392 · 263/392 | 301,012/441 · 303/441 · 275/441 |
| hindsight_best_published_on_pilot | 270,432/392 · 271/392 · 263/392 | 301,012/441 · 303/441 · 275/441 |
| copy-based oracle | 278,787/392 · 279/392 · 276/392 | 309,787/441 · 310/441 · 307/441 |
| Cận copy | 281,858/392 · 282/392 · 280/392 | 312,858/441 · 313/441 · 311/441 |
| extended oracle | 278,787/392 · 279/392 · 276/392 | 309,787/441 · 310/441 · 307/441 |
| Cận mở rộng | 281,858/392 · 282/392 · 280/392 | 312,858/441 · 313/441 · 311/441 |

### Sensitivity · 8 HO

| Arm | W100 kỳ vọng / đúng / sai | W200 kỳ vọng / đúng / sai |
| --- | --- | --- |
| train_selected_best_published | 430,728/535 · 433/535 · 401/535 | 482,728/602 · 485/602 · 453/602 |
| L0 | 191/535 · 191/535 · 191/535 | 209/602 · 209/602 · 209/602 |
| L1 | 401/535 · 401/535 · 401/535 | 453/602 · 453/602 · 453/602 |
| L2 | 366/535 · 366/535 · 366/535 | 418/602 · 418/602 · 418/602 |
| L3 | 401/535 · 401/535 · 401/535 | 453/602 · 453/602 · 453/602 |
| L4 | 427,956/535 · 430/535 · 401/535 | 479,956/602 · 482/602 · 453/602 |
| L5 | 253,713/535 · 247/535 · 340/535 | 305,713/602 · 299/602 · 392/602 |
| L5-fixed-3x | 241,641/535 · 234/535 · 340/535 | 293,641/602 · 286/602 · 392/602 |
| L1-ew | 383/535 · 383/535 · 383/535 | 435/602 · 435/602 · 435/602 |
| L1@L4-radio | 401/535 · 401/535 · 401/535 | 453/602 · 453/602 · 453/602 |
| L1-ew@L4-radio | 380/535 · 380/535 · 380/535 | 432/602 · 432/602 · 432/602 |
| REF | 388,441/535 · 392/535 · 343/535 | 440,441/602 · 444/602 · 395/602 |
| REF-A3 | 388,441/535 · 392/535 · 343/535 | 440,441/602 · 444/602 · 395/602 |
| REF-timer | 339,799/535 · 342/535 · 311/535 | 391,799/602 · 394/602 · 363/602 |
| L5-coord | 401/535 · 401/535 · 401/535 | 453/602 · 453/602 · 453/602 |
| hindsight_best_stage1 | 415/535 · 415/535 · 415/535 | 465/602 · 465/602 · 465/602 |
| hindsight_best_stage2 | 415/535 · 415/535 · 415/535 | 465/602 · 465/602 · 465/602 |
| hindsight_best_stage3 | 437,296/535 · 439/535 · 415/535 | 487,296/602 · 489/602 · 465/602 |
| hindsight_best_published_on_pilot | 437,296/535 · 439/535 · 415/535 | 487,296/602 · 489/602 · 465/602 |
| copy-based oracle | 463,716/535 · 464/535 · 460/535 | 515,716/602 · 516/602 · 512/602 |
| Cận copy | 477,929/535 · 478/535 · 477/535 | 535,929/602 · 536/602 · 535/602 |
| extended oracle | 463,716/535 · 464/535 · 460/535 | 515,716/602 · 516/602 · 512/602 |
| Cận mở rộng | 477,929/535 · 478/535 · 477/535 | 535,929/602 · 536/602 · 535/602 |

Khoảng cách từ baseline chọn trên train tính theo frame/HO, có trọng số Fig. 9.

| Miền | W (ms) | Copy khả thi | Cận copy | Mở rộng khả thi | Cận mở rộng |
| --- | --- | --- | --- | --- | --- |
| CarMap chính | 100 | 11,459/6 = 1,91 | 14,53/6 = 2,422 | 11,459/6 = 1,91 | 14,53/6 = 2,422 |
| CarMap chính | 200 | 11,459/6 = 1,91 | 14,53/6 = 2,422 | 11,459/6 = 1,91 | 14,53/6 = 2,422 |
| Sensitivity | 100 | 32,988/8 = 4,123 | 47,201/8 = 5,9 | 32,988/8 = 4,123 | 47,201/8 = 5,9 |
| Sensitivity | 200 | 32,988/8 = 4,123 | 53,201/8 = 6,65 | 32,988/8 = 4,123 | 53,201/8 = 6,65 |

## Chênh lệch pilot v4 đến v5

L0, L1, L1-ew, L4 và hai đối chứng cùng radio giữ điểm W200. L3 đã trả overhead theo vòng từ v4, giữ điểm pilot. L2 giảm 11 frame trên 8 HO sensitivity ở phần lịch sau khi cộng overhead snapshot. L5 giảm chủ yếu khi dùng thời lượng hai pha ReSync từ nguồn. Điều này cũng làm SimApp chuyển baseline chọn trên train từ L5 sang L1. REF chịu đồng thời chi phí vòng, clock hint và thay đổi wait timer. Tách phần routing ở plan cố định cho hiệu số 0 frame trên các dòng tổng hợp. Điểm khả thi hai oracle giữ nguyên, còn cận tăng ở cả hai vùng. Sửa clock mở thêm các slot deadline có thể phục vụ. Lượt v5 cũng đổi chi phí và lưới nên mức tăng cận quan sát là kết quả của các sửa đổi cùng nhau.

Bảng cho W200 có trọng số. Bộ so sánh tái lập baseline v4 từ raw train dù v4 chưa có dòng này. Điểm plan v5 chạy với routing v4 giúp đo phần routing riêng. Phần lịch còn lại bao gồm chi phí vòng, hint và với oracle gồm cả thay đổi ứng viên và chứng nhận. Bộ CSV lưu W100, W200 và từng nhánh. [CSV tổng hợp](pilot_v5/diff_v4_v5.csv) · [CSV từng lượt](pilot_v5/diff_v4_v5_detail.csv) · [Mã đối chiếu](tools/pilot_v5_diff.py)

| Arm | CarMap chính · v4 → v5 · chọn / lịch / routing | Sensitivity · v4 → v5 · chọn / lịch / routing |
| --- | --- | --- |
| train_selected_best_published | 298,328/441 → 298,328/441 · 0 / 0 / 0 | 501,603/602 → 482,728/602 · -18,875 / 0 / 0 |
| L0 | 275/441 → 275/441 · 0 / 0 / 0 | 209/602 → 209/602 · 0 / 0 / 0 |
| L1 | 264/441 → 264/441 · 0 / 0 / 0 | 453/602 → 453/602 · 0 / 0 / 0 |
| L2 | 280/441 → 280/441 · 0 / 0 / 0 | 429/602 → 418/602 · 0 / -11 / 0 |
| L3 | 261/441 → 261/441 · 0 / 0 / 0 | 453/602 → 453/602 · 0 / 0 / 0 |
| L4 | 298,328/441 → 298,328/441 · 0 / 0 / 0 | 479,956/602 → 479,956/602 · 0 / 0 / 0 |
| L5 | 291,053/441 → 177,188/441 · 0 / -113,865 / 0 | 494,1/602 → 305,713/602 · 0 / -188,387 / 0 |
| L5-fixed-3x | 283,631/441 → 167,913/441 · 0 / -115,718 / 0 | 480,19/602 → 293,641/602 · 0 / -186,549 / 0 |
| L1-ew | 247/441 → 247/441 · 0 / 0 / 0 | 435/602 → 435/602 · 0 / 0 / 0 |
| L1@L4-radio | 264/441 → 264/441 · 0 / 0 / 0 | 453/602 → 453/602 · 0 / 0 / 0 |
| L1-ew@L4-radio | 247/441 → 247/441 · 0 / 0 / 0 | 432/602 → 432/602 · 0 / 0 / 0 |
| REF | 277,559/441 → 269,701/441 · -2,924 / -4,934 / 0 | 437,019/602 → 440,441/602 · -0,716 / 4,138 / 0 |
| REF-A3 | 277,559/441 → 269,701/441 · -2,924 / -4,934 / 0 | 437,019/602 → 440,441/602 · -0,716 / 4,138 / 0 |
| REF-timer | 284,417/441 → 281,711/441 · 0 / -2,706 / 0 | 417,941/602 → 391,799/602 · -6 / -20,142 / 0 |
| L5-coord | 265/441 → 265/441 · 0 / 0 / 0 | 453/602 → 453/602 · 0 / 0 / 0 |
| hindsight_best_stage1 | 295/441 → 294/441 · 0 / -1 / 0 | 465/602 → 465/602 · 0 / 0 / 0 |
| hindsight_best_stage2 | 295/441 → 294/441 · 0 / -1 / 0 | 465/602 → 465/602 · 0 / 0 / 0 |
| hindsight_best_stage3 | 301,012/441 → 301,012/441 · 0 / 0 / 0 | 487,296/602 → 487,296/602 · 0 / 0 / 0 |
| hindsight_best_published_on_pilot | 302,083/441 → 301,012/441 · -1,071 / 0 / 0 | 503,384/602 → 487,296/602 · -16,088 / 0 / 0 |
| copy-based oracle | 309,787/441 → 309,787/441 · NA / 0 / 0 | 515,716/602 → 515,716/602 · NA / 0 / 0 |
| Cận copy | 309,858/441 → 312,858/441 | 530/602 → 535,929/602 |
| extended oracle | 309,787/441 → 309,787/441 · NA / 0 / 0 | 515,716/602 → 515,716/602 · NA / 0 / 0 |
| Cận mở rộng | 309,858/441 → 312,858/441 | 530/602 → 535,929/602 |

### Chứng chỉ, routing và lưới train

Mỗi cửa sổ có bốn lượt chứng nhận trong một cell, từ hai seed nhân hai nhánh. Cả hai oracle có cùng số exact ở W100 và W200 theo từng cell. CarMap 2,30 MB đạt 4/4, CarMap 4,30 MB đạt 2/4, CarMap 5,40 MB đạt 3/4, link 10 Gb/s đạt 3/4, radio stress đạt 2/4, EMP đạt 0/4 và SimApp 100% đạt 2/4. Cận chọn giá trị lớn nhất của điểm đã replay và cận trên các lịch chưa replay. Bằng nhau thì lịch chưa replay không thể tăng protected score. [Chứng chỉ theo seed, nhánh và cửa sổ](pilot_v5/certificates_v4_v5.csv)

- `copy_based_oracle` exact 32/56. Giữ exact 32/56, thêm exact 0/56, mất exact 12/56. [Từng chứng chỉ](pilot_v5/certificates_v4_v5.csv)
- `extended_oracle` exact 32/56. Giữ exact 32/56, thêm exact 0/56, mất exact 12/56. [Từng chứng chỉ](pilot_v5/certificates_v4_v5.csv)
- Qua toàn bộ 216 cấu hình mỗi nhánh và lịch thắng của hai oracle, W100 có 14/927 frame đổi ingress hoặc số lượt qua link và 2/927 frame đổi số lượt qua link. W200 tương ứng 14/1.043 và 2/1.043 frame. Mỗi frame được đếm một lần theo cell, seed và ID. Có 404.172 đối chiếu frame với plan ở W100 và 454.748 ở W200. Sau khi giới hạn ở các lịch đã tune, đối chứng cùng radio và lịch oracle thắng, 4 frame đổi ingress hoặc số lượt qua link ở mỗi W, trong đó 2 frame đổi số lượt qua link. Replay đối chứng routing giữ nguyên số protected frame trong 1.288/1.288 lượt so lịch đã chọn. [Đối chiếu toàn lưới](pilot_v5/route_menu_frames.csv) · [Tập lịch đã chọn](pilot_v5/route_frames.csv)
- RLF ép HO ở 0/70 episode train theo radio tham chiếu L0 A3 3 dB và TTT 0 ms. Có ít nhất một cấu hình bị ép HO ở 2/70 episode. [RLF từng episode](pilot_v5/rlf_forced.csv)
- RLF ép HO ở 0/14 episode pilot theo radio tham chiếu L0 A3 3 dB và TTT 0 ms. Có ít nhất một cấu hình bị ép HO ở 1/14 episode. [RLF từng episode](pilot_v5/rlf_forced.csv)

| Arm | Lịch hữu hiệu trên 24 mỗi cell | Vector điểm W200 trên 24 mỗi cell |
| --- | --- | --- |
| L0 | 22 / 20 / 21 / 22 / 21 / 11 / 22 | 22 / 20 / 21 / 22 / 10 / 11 / 16 |
| L1 | 22 / 20 / 21 / 22 / 21 / 11 / 22 | 22 / 20 / 21 / 22 / 21 / 10 / 22 |
| L2 | 24 / 24 / 24 / 24 / 24 / 21 / 24 | 24 / 24 / 24 / 24 / 24 / 21 / 23 |
| L3 | 8 / 16 / 8 / 8 / 16 / 7 / 8 | 8 / 16 / 8 / 8 / 16 / 7 / 8 |
| L4 | 22 / 20 / 21 / 22 / 21 / 11 / 22 | 22 / 20 / 21 / 22 / 21 / 11 / 22 |
| L1-ew | 22 / 20 / 21 / 22 / 21 / 11 / 22 | 22 / 20 / 21 / 22 / 21 / 10 / 22 |
| REF | 23 / 23 / 23 / 23 / 23 / 21 / 23 | 22 / 22 / 23 / 23 / 22 / 20 / 23 |
| L5 | 24 / 24 / 24 / 24 / 24 / 21 / 24 | 24 / 24 / 24 / 24 / 24 / 21 / 24 |
| L5-coord | 8 / 21 / 8 / 8 / 8 / 7 / 8 | 8 / 8 / 8 / 8 / 8 / 7 / 8 |

Thứ tự cell là thứ tự file raw theo tên. Mỗi chữ ký lịch so timeline radio, freeze và lịch gửi trên 10 train seed và hai nhánh. [CSV có tên từng cell](pilot_v5/train_coverage.csv)

## Phân rã H_SPLIT v5

T chọn arm và cấu hình trên train. S chọn một cấu hình tĩnh theo pilot. E chọn theo episode với hai nhánh dùng cùng cấu hình. B chọn cấu hình riêng theo nhánh. O là oracle mở rộng khả thi, bao phủ L5. Giữ thêm `hindsight_t` để đọc theo định nghĩa H_SPLIT v4. Bảng dùng 144 cấu hình L0 tới L5 cho S, E và B. CSV còn lưu tập 192 cấu hình của runner. [Phân rã và nhánh](pilot_v5/h_split/decomposition.csv) · [Đặc trưng E](pilot_v5/h_split/e_features.csv)

| Miền | W | HO | T → S → E → B → O trên offered | S−T | E−S | B−E | O−B | Cận−O |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| CarMap chính | 100 | 6 | 267,328 → 272,432 → 277,793 → 278,29 → 278,787 trên 392 | 5,104/6 | 5,361/6 | 0,497/6 | 0,497/6 | 3,071/6 |
| CarMap chính | 200 | 6 | 298,328 → 303,083 → 308,793 → 309,29 → 309,787 trên 441 | 4,755/6 | 5,71/6 | 0,497/6 | 0,497/6 | 3,071/6 |
| Sensitivity | 100 | 8 | 430,728 → 442,296 → 450,941 → 451,225 → 463,716 trên 535 | 11,568/8 | 8,645/8 | 0,284/8 | 12,491/8 | 14,213/8 |
| Sensitivity | 200 | 8 | 482,728 → 492,296 → 502,941 → 503,225 → 515,716 trên 602 | 9,568/8 | 10,645/8 | 0,284/8 | 12,491/8 | 20,213/8 |

Năm cột cuối là tử số frame chia cho số HO trên mỗi dòng.

## Dự phóng 30 workers

Ba mươi cell cùng chạy ít nhất 238,347 s. Tổng là 12958,347 CPU-s trên 30 cell trong 640,485 s wall. [Thời gian từng cell](pilot_v5/episode_cost.csv) · [Chứng cứ overlap](pilot_v5/concurrency.json)

| Panel hoặc nhóm | Decision cell | Cell đo | CPU-s mỗi cell đo | CPU-s dự phóng | Giờ với 30 workers |
| --- | --- | --- | --- | --- | --- |
| sourced_profiles | 324 | 10 | 416,842 | 352226,174 | 3,624 |
| main_carmap | 324 | 10 | NA | 352226,174 | 3,624 |
| extended_sensitivity | 21 | 5 | 519,231 | 27109,496 | 0,279 |
| emp_model_sensitivity | 110 | 5 | 443,073 | 129197,443 | 1,329 |
| sim_model_sensitivity | 330 | 10 | 397,841 | 379193,882 | 3,901 |
| sensitivity | 461 | 20 | NA | 535500,821 | 5,509 |


Bảy cell chung với v4 tăng từ 1.934,664 lên 3.107,657 CPU-s, bằng 1,606 lần. Hai lượt khác model, lưới và mức đồng thời, nên hệ số này đo thay đổi chi phí tổng hợp. Dự phóng dựa trên các lượt v5 ở 30 workers. Máy có 16 lõi vật lý với hai luồng trên mỗi lõi. [Timing v4](pilot_v4/replay/timing.csv) · [Timing v5](pilot_v5/episode_cost.csv)

## Đối chiếu và tái lập

- Pytest PASS 125/125 trong 18,39 s trên VM. Suite `code/screen` PASS 35/35 trong 39,66 s. Hai lượt đầu báo lỗi kỳ vọng cũ trước khi mở replay. Lượt dùng proxy Cold thử nghiệm đã được dừng khi xác định được giá trị pha ReSync từ hình nguồn. [Pipeline](pilot_v5/pipeline.log) · [Test screen](pilot_v5/pytest_screen.log) · [Lượt 1](pilot_v5/pytest_attempt1.log) · [Lượt 2](pilot_v5/pytest_attempt2.log) · [Lượt dùng proxy Cold](pilot_v5/benchmark_shared_proxy_stopped.log)
- Runner thoát mã 0 với 30/30 cell và 641,371 s wall. Đối chiếu checksum khớp 48/48 tệp đầu ra gốc giữa VM và bản tải về. Manifest của log và bảng kiểm sau replay khớp 32/32 artifact. [Checksum pipeline](pilot_v5/results.sha256) · [Checksum đối chiếu](pilot_v5/derived.sha256)
- Recount khớp 84/84 dấu vân tay radio và input v4 với v5. Kiểm lại 91/91 lựa chọn train, 72.576/72.576 dòng ứng viên, 112/112 probe input, 882/882 dòng summary, 9.408/9.408 đối chiếu dominance copy và 10.752/10.752 đối chiếu dominance mở rộng. Cả hai oracle có cùng điểm khả thi và cận ở 56/56 lượt. Agent độc lập tái lập điểm W200 và kiểm bản ghi 56/56 chứng chỉ W200 tính cả hai oracle. Lượt rà soát cuối của Claude còn mở. [Log recount](pilot_v5/recount.log) · [Dữ liệu từng chứng chỉ](pilot_v5/certificates_v4_v5.csv)
- Rescore đọc bản chỉ có manifest và raw. Khớp 2.352/2.352 dòng và 68.208/68.208 trường tại ngưỡng 10⁻¹² cho biểu diễn số. Bốn ca xóa dữ liệu giả lập đều bị từ chối, gồm cell, seed, nhánh và cửa sổ. [Log rescore](pilot_v5/rescore.log) · [Log đối chiếu](pilot_v5/rescore_verify.log)
- H_SPLIT gốc chạy từ thư mục H_SPLIT và thoát mã 1 với lỗi `T mismatch against raw runner tuned configurations`. Schema ghi thêm cấu hình cố định 3× và baseline chọn trên train, cùng tên mới cho các dòng hồi cứu. Tệp gốc giữ nguyên checksum. Bản tương thích qua 91/91 lượt chọn tune và 588/588 dòng summary, ghi đủ 120 nhóm. [Log gốc](pilot_v5/h_split_original.log) · [Bản tương thích](tools/split_v5.py) · [Log chạy bản tương thích](pilot_v5/h_split.log)
- Phép thử lead 500 ms dùng seed 88100 xác nhận L4, L5 và REF ghi được hint ở slot −500 và A3 ở slot 500. [Log đặc trưng](pilot_v5/feature_smoke.log)

Lệnh sau chạy trên VM trong `~/p3restart/ladder`. Các biến đường dẫn trỏ vào run directory đã nêu ở mục lệnh chạy. Script recount và hậu kiểm được sao sang `verification/tools/` trong lượt thực tế.

```bash
export R1A_M10_INPUTS="$HOME/p3math" PYTHONPATH="$PWD/code"
ladder_python="$R1A_M10_INPUTS/M10_v23/.venv/bin/python3"
run="$PWD/gcp/runs/pilot_v5_fix4_measured"
verify="$run/verification"
out="$verify/results"
"$ladder_python" -B -m runs.ladder_rescore "$verify/raw_only" "$out/rescored"
"$ladder_python" -B "$verify/tools/check_rescore_v5.py" "$run/data" "$out/rescored"
"$ladder_python" -B "$verify/tools/recount.py" "$run/data" --timing-extra "$run/timing_extra" --baseline "$verify/previous" --output "$out"
"$ladder_python" -B "$verify/tools/pilot_v5_diff.py" prepare "$out" --old-raw "$verify/v4_raw" --new-raw "$run/data/raw"
PYTHONPATH="$verify/v4_code" "$ladder_python" -B "$verify/tools/pilot_v5_diff.py" old "$out"
"$ladder_python" -B "$verify/tools/pilot_v5_diff.py" route "$out"
"$ladder_python" -B "$verify/tools/pilot_v5_diff.py" finish "$out"
"$ladder_python" -B "$verify/tools/pilot_v5_diff.py" route-menu "$out" --new-raw "$run/data/raw"
R1A_M10_INPUTS="$PWD/pytest_inputs/p3math" "$ladder_python" -B -m pytest -q -p no:cacheprovider --basetemp "$verify/pytest_screen" code/screen
```

H_SPLIT gốc chạy từ thư mục gốc của H_SPLIT. Bản tương thích chạy trên VM từ `verification/tools/`.

```bash
python3 -B split.py ../ladder/pilot_v5/replay/raw --output ../ladder/pilot_v5/h_split_original
python3 -B split_v5.py "$run/data/raw" --output "$out/h_split"
```

## Kết luận

V5 tái lập điểm khả thi của hai oracle trên pilot, với 32/56 chứng chỉ exact mỗi oracle sau khi sửa cận. Khoảng cách W200 từ baseline chọn trên train tới điểm khả thi lần lượt là 11,459/6 và 32,988/8 frame/HO ở CarMap chính và sensitivity. Phân rã W200 ở CarMap chính cho phần chọn theo episode E−S bằng 5,710/6 frame/HO. Đây là giá trị hồi cứu trên hai seed pilot. Điểm L5 phụ thuộc trực tiếp vào thời lượng checkpoint và restore lấy từ testbed ReSync. Độ chuyển giao giá trị này sang các ứng dụng nhỏ của ladder và mức headroom trên decision seeds còn cần xác nhận. Các bảng và cấu hình nằm trong [pilot_v5](pilot_v5/), [ARMS](ARMS.md), [GRID](GRID.md) và [RUN_PLAN](RUN_PLAN.md). Lượt này dùng bảng số liệu, không tạo biểu đồ.
