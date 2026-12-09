**Người thực hiện** Claude (thay Codex vì workspace Codex hết credit từ khoảng 23:59 ngày 08/12, kiểm lại lúc 01:40 ngày 09/12 vẫn hết). Tác giả chưa đọc. Chưa có review độc lập của agent khác.

# R3A · Giữ handover có ngân sách airtime cho đối thủ, và R3A-b baseline giữ tĩnh công bằng (09/12/2026)

## Đã làm
- Thẻ dự đoán [CARD.md](CARD.md) viết và băm lúc 00:54 trước khi chạy. Phụ lục [CARD_B.md](CARD_B.md) viết lúc 01:00 sau phản biện G2 của Gemini và trước khi thấy kết quả test của R3A. Băm ở `../logs/r3a_card.sha256`.
- Code `code/` là bản chép R2A, thêm M_HOLD (cap tới 320 ms, chọn knob trên train có ràng buộc đối thủ trong 1 pp) và M_RIV (M_HOLD cộng điểm dừng theo airtime tích lũy). `code_b/` thêm ba baseline giữ tĩnh có cùng thời điểm bắt đầu copy và cùng `ready_commit` như B0 tới B3. S_WAIT giữ đúng một khoảng 0 tới 320 ms. B2A dùng lưới A3 và TTT của B2. S_WAIT_P là S_WAIT với luật chọn ưu tiên frame bảo vệ. Test 17 và 20 test qua, gồm phép rút gọn về M_SAFE, tính đơn điệu theo ngân sách, tính nhân quả của điểm dừng và phép tính tay.
- Chạy hai lượt trên VM n2-highcpu-32, 316 cell, train 18000 tới 18009, test 38200 tới 38209 (seed chưa ai nhìn). R3A từ 00:55 tới 01:13, R3A-b từ 01:16 tới 01:37. Checksum hai phía khớp, danh sách SHA-256 trước khi chấm ở `../logs/r3a_raw_before_scoring.sha256` và `../logs/r3a_b_raw_before_scoring.sha256`. 1.018.960/1.018.960 dòng không phải oracle của R3A trùng khớp từng trường trong R3A-b. VM đã trả về n2-custom-12-49152 và tắt.
- Chấm bằng `runs.r2a_score` và `runs.r2a_methods_score` của job. Đọc theo thẻ bằng `analysis/analyze_r3a.py`, kết quả ở `results/r3a_methods_scored/claude_r3a_summary.md` và `results/r3a_b_methods_scored/claude_r3a_summary.md`.

## Kết quả theo thẻ
Vùng copy dài, W200, loss cell theo control chính, cell có ít nhất 5 seed test. Có 25 cell, tất cả ở UMa (17 cell 50 MB qua 1 Gb/s, 8 cell 10 MB qua 1 Gb/s). Gain tính bằng frame mỗi lần cutover.

| Arm | Gain so với incumbent | Đạt §5 | Đối thủ trong 1 pp | Mean HO sau anchor |
|---|---|---|---|---|
| M_SAFE (vòng 2) | 5,91 | 11/25 | 23/25 | 139 ms |
| M_HOLD | 8,24 | 10/25 (9/25 khi chấm cùng các baseline mới) | 20/25 | 226 ms |
| M_RIV | 6,69 | 8/25 | 21/25 | 164 ms |
| S_WAIT (baseline tĩnh) | 8,61 | không chấm như phương pháp | | 243 ms |
| B2A (baseline tĩnh) | 9,05 | | | 263 ms |
| S_WAIT_P (baseline tĩnh) | 9,47 | | | 262 ms |
| B2 (đã có trong nhóm incumbent) | 8,61 | | | 265 ms |

| Dự đoán | Kết quả | Đúng hay sai |
|---|---|---|
| P1, lặp lại R2A trên seed mới | 17 loss cell UMa 50 MB qua 1 Gb/s. Tuned method vòng 2 thắng incumbent với CI dương ở 11/17, thắng B3S ở 17/17 | Đúng |
| P2, M_RIV giữ đối thủ ở ít nhất 2/3 cell và nhiều hơn M_SAFE | 21/25, nhưng M_SAFE 23/25 | Sai |
| P3, M_RIV đạt §5 ở ít nhất 1/3 | 8/25 | Sai |
| P4, M_RIV hơn M_HOLD ít nhất 0,5 pp ở đối thủ, gain chênh không quá 1 frame | +0,13 pp, gain thấp hơn 1,55 frame | Sai |
| P5, gain tăng theo S/BW và X | 50 MB 5,22 so với 10 MB 0,45. Cross 20 ms 7,22 so với 2 ms −0,37 | Đúng |
| PB1, M_HOLD trừ S_WAIT dưới 1 frame | −0,37 | Đúng |
| PB2, M_RIV thắng S_WAIT ở ít nhất 1/3 | 1/25 | Sai |
| PB3, lợi thế của M_HOLD so với S_WAIT lớn hơn ở 60 km/h | −0,99 ở 60 km/h, −0,07 ở 3 km/h | Sai, ngược chiều |

Theo luật đọc trong thẻ, M_RIV không đạt §5 ở vùng copy dài và cả M_HOLD lẫn M_RIV không thắng đồng thời S_WAIT và B2A ở cell nào (0/25 theo luật rút gọn). Riêng M_RIV thắng S_WAIT ở 1/25 cell (đính chính 02:45 theo G3, câu cũ viết là không thắng S_WAIT hay B2A ở cell nào). Hướng giữ handover thích nghi vì vậy là **REFORM hẹp cuối cùng**. Điểm dừng airtime không được tính là thành phần, vì nó làm giảm 1,55 frame mà chỉ giữ thêm 0,13 pp cho đối thủ.

## Phân tích nguyên nhân (hậu kiểm, chạy sau khi đã thấy kết quả)
- **Phần lớn "gain" so với incumbent đến từ luật chọn incumbent.** Trên 25 cell trên, B2 (TTT kéo dài, vốn có trong nhóm incumbent) hơn incumbent 8,61 frame. B2 không được chọn làm incumbent vì `train_rank` xếp "natural" lên đầu, mà B2 thường hết 320 ms chưa có A3 nên bị gắn `cap_fallback`. M_SAFE (cap tối đa 200 ms ở vòng 2) và M_HOLD (cap tới 320 ms) khi chạm cap của mình được gắn `wait_cap` nên vẫn tính là natural. Ở vòng 2 cap của M_SAFE ngắn hơn giới hạn 320 ms của B2, nên bất cân xứng nằm ở cách gắn nhãn, còn hai giới hạn thật ra khác nhau (đính chính 02:45 theo G3). Kiểm lại trên R2A (seed 28000 tới 28009), ở 10 loss cell UMa B2 hơn incumbent 13,18 frame, ngang M_SAFE (13,0), đối thủ −2,83 pp so với −1,83 pp của M_SAFE. Phương pháp được chọn trừ B2 dao động từ −3,7 tới +6,1 frame, trung bình khoảng +0,7.
- **Đòn bẩy là cấu hình tĩnh.** Giữ UE trên cell A lâu (khoảng 240 tới 265 ms), bắt đầu copy từ lúc vào A3 và commit tách khỏi handover cho kết quả tốt nhất. Một baseline tĩnh tune trên train đạt điều đó. Guard vô tuyến của M_HOLD dừng sớm hơn (226 ms) mà không tránh được RLF nào, vì không arm nào có RLF ở các cell này.
- **Oracle vẫn hơn baseline tĩnh tốt nhất.** Kể cả khi chọn baseline tĩnh tốt nhất cho từng cell theo kết quả test (cận lạc quan cho baseline), oracle hơn 2,76 frame và hơn ít nhất 0,5 frame ở 24/25 cell. Oracle handover sớm hơn S_WAIT_P ở 109/191 cặp và commit sớm hơn ở 120/191 cặp, với break gần như nhau (29 so với 27 ms). Phần headroom còn lại vì vậy nằm ở việc chọn thời điểm handover và thời điểm dừng pre-copy theo chi phí đường X của từng lần, chưa phải ở việc giữ lâu hơn.

## Tách headroom (hậu kiểm trên seed test đã thấy, chưa phải xác nhận)
Script `analysis/decompose_headroom.py`, log `logs/decompose_headroom.log`, bảng từng cell `results/r3a_b_methods_scored/claude_headroom_decomposition.csv`. Menu tĩnh gồm thời điểm handover h thuộc {0, 20, …, 320} ms sau anchor và bốn luật commit (ngay khi handover, hoặc khi xong vòng copy thứ 1, 2, 3). Chỉ tính frame đạt ở W200, bỏ qua đối thủ, nên các mức B và C dưới đây là cận lạc quan về frame.

| Mức | Trung bình frame đạt trên 25 cell, 191 cặp |
|---|---|
| Incumbent | 59,70 |
| A, S_WAIT_P chọn trên train | 69,17 |
| M_HOLD | 67,94 |
| B, một lựa chọn menu tốt nhất cho mỗi cell theo test (hindsight) | 71,39 |
| C, lựa chọn menu tốt nhất cho từng seed (hindsight) | 71,96 |
| Oracle trong raw | 72,00 |

- B trừ A bằng 2,22 frame. Phần này gồm lưới tĩnh giàu hơn cộng với việc chọn theo test, và tập trung ở ít cell (4 cell trên 5 frame, trung vị 1,0). Lựa chọn tốt nhất ở 12/25 cell là "giữ 320 ms rồi commit khi xong vòng copy đầu".
- C trừ B bằng 0,57 frame, tức phần mà thích nghi theo từng seed có thể lấy, kể cả khi biết trước kết quả. Có 12/25 cell đạt ít nhất 0,5 frame.
- Oracle trừ C bằng 0,04. Ở 8 cell C cao hơn oracle tối đa 0,67 frame, vì oracle trong raw dùng lưới bước 8 ms và giới hạn 8 lần chấm thêm (`--oracle-step 8 --oracle-max-extra 8`), nên chưa vét cạn. Vì vậy oracle này chỉ là cận dưới của tối ưu thật, và con số 0,04 không chứng minh ngoài menu không còn gì.
- Đọc. Trong mô hình tất định này, phần lớn khoảng cách tới oracle là cấu hình tĩnh (giữ lâu, commit theo vòng copy). Phần thích nghi theo từng lần còn lại dưới 0,6 frame ngay cả với hindsight. Điều này ủng hộ nhận định của Gemini ở G2. Phép kiểm tiền đề tiếp theo ([PREMISE_CARD_C.md](PREMISE_CARD_C.md)) hỏi liệu tốc độ copy thay đổi theo từng lần có mở thêm chỗ cho thích nghi không.

## R3A-c, kiểm tiền đề tốc độ copy thay đổi theo từng lần (02:02 tới 02:20, GCP n2-highcpu-32)
Thẻ [PREMISE_CARD_C.md](PREMISE_CARD_C.md), băm `../logs/r3a_c_card.sha256` và sau DEVIATION 01 là `../logs/r3a_c_card_dev01.sha256`. Lượt đầu lỗi ở cv 0,25 và 0,5 vì copy chậm làm mốc cuối vượt quỹ đạo 1.500 ms. Claude thêm sàn hệ số 0,72, ghi deviation trước khi đọc dòng kết quả nào, rồi chạy lại hai mức đó. Output lượt lỗi giữ nguyên tên cũ. Checksum hai phía khớp, danh sách SHA-256 trước khi chấm ở `../logs/r3a_c_raw_before_scoring.sha256`. Tóm tắt ở `results/r3a_c/claude_premise_summary.txt`.

| cv danh nghĩa | cv hiệu dụng trên test | A_train | B | C | C trừ A_train | Cell có C trừ A_train ít nhất 1 |
|---|---|---|---|---|---|---|
| 0 | 0 | 71,00 | 71,39 | 71,96 | 0,95 | 9/25 |
| 0,25 | 0,163 | 69,03 | 69,37 | 70,06 | 1,03 | 9/25 |
| 0,5 | 0,287 | 68,46 | 68,84 | 69,61 | 1,15 | 11/25 |

- Kiểm tính đúng đạt. Hàng cv 0 tái lập đúng B 71,39 và C 71,96 của phép tách headroom ở mọi cell.
- Theo luật đọc, kết quả là **NO-GO**. Điều kiện số cell (11/25, cần ít nhất 9) đạt, nhưng mức tăng so với cv 0 chỉ 0,19 frame (cần ít nhất 0,5). Biến thiên tốc độ copy theo từng lần chỉ thêm rất ít chỗ cho thích nghi. Dự đoán của Claude (tăng 0,5 tới 1 frame) sai, giá trị thật nhỏ hơn.
- Giới hạn. Hệ số tốc độ copy tất định theo seed nên chỉ có 10 giá trị khác nhau trên test và 10 trên train, dùng chung cho mọi cell. Mười seed test rút được hệ số trung vị 1,145 ở cv 0,5, tức copy trên test nhanh hơn trung bình. Sàn 0,72 và mẫu nhỏ làm cv hiệu dụng chỉ 0,287. Mức cv là giả định, chưa lấy từ nguồn đo.

## Phát hiện phụ từ hàng cv 0 (hậu kiểm)
Hàng cv 0 cho phép so cấu hình tĩnh chọn trên train với các baseline đã chấm, trên cùng 191 cặp test (`results/r3a_c/claude_static_vs_swaitp.txt`). Chỉ tính frame đạt ở W200, chưa chấm đối thủ.
- Lựa chọn tĩnh tốt nhất trên train (A_train) đạt 71,00 frame, cách oracle 0,99 frame. Nó hơn S_WAIT_P 1,84 frame (ít nhất 0,5 ở 11/25 cell, âm ở 6/25) và hơn M_HOLD 3,06 frame.
- Khác biệt chính là luật commit. Ở cell 50 MB với X 20 ms, train chọn "giữ 320 ms rồi commit ngay khi xong vòng copy đầu", tức chấp nhận break dài hơn để rút ngắn thời gian frame đi đường X. Lưới của S_WAIT_P chỉ có `ready_commit` (chờ residual nhỏ hoặc đủ 3 vòng), nên thiếu lựa chọn này. Hai cell 50 MB với X 20 ms chênh tới 12,6 và 12,3 frame. Ở các cell này C trừ A_train bằng 0, tức cấu hình tĩnh đã tối ưu cho từng seed.
- Đây là kết quả hậu kiểm trên seed đã thấy với menu thiết kế sau khi xem phép tách headroom. Muốn dùng làm claim cần xác nhận trên seed mới và chấm cả đối thủ.

## Kiểm tiếp theo phản biện G3 (02:33 tới 02:45, hậu kiểm trên seed đã thấy)
Gemini G3 (`../G3_round3/gemini_out.md`) chỉ ra ba điểm mà menu chưa xét. Claude kiểm bằng `analysis/premise_followup.py`, kết quả ở `results/r3a_c/claude_premise_followup.txt`.
- RLF. Không có hành động nào trong 68 × 191 hành động menu trên test gây RLF. Các lựa chọn A_train và lựa chọn tốt nhất theo từng seed cũng có 0 RLF.
- Bộ lọc tải đạt được trên train. Runner chỉ dùng seed train có tải đạt được (`runs/r2a.py` dòng 132), còn bản đầu của A_train dùng cả 10 seed. Khi áp đúng bộ lọc (7 tới 9 seed mỗi cell), lựa chọn đổi ở 13/25 cell. A_train mới hơn S_WAIT_P 1,91 frame (ít nhất 0,5 ở 12/25 cell, âm ở 3/25) và hơn incumbent 11,38 frame.
- Đối thủ. A_train mới làm đối thủ mất trung bình 0,83 pp so với incumbent, quá 1 pp ở 9/25 cell. S_WAIT_P mất 0,82 pp, quá 1 pp ở 8/25 cell. Chi phí đối thủ đến từ việc giữ UE trên cell A, không do luật commit. Một bộ lập cấu hình tĩnh vì vậy vẫn cần ràng buộc đối thủ khi chọn thời gian giữ.
- Các điểm khác của G3 đã kiểm đúng trong code. B2A cũng chịu luật "natural trước" vì gọi `static_radio` (`code_b/p3m/coupling.py` dòng 38 tới 43, `runs/r2a.py` dòng 153), nên baseline tĩnh có thể còn mạnh hơn số đã đo. Khi gợi ý handover sai, B2 bắt đầu copy lúc handover còn phương pháp bắt đầu từ anchor (`coupling.py` dòng 55 tới 57). Phép kiểm độ nhạy định nghĩa tải hứa trong `CLAUDE_VIEW_R3.md` chưa làm.
