# Báo cáo giai đoạn P3-loop vòng 3 · Giữ handover có ngân sách airtime, baseline giữ tĩnh, tách headroom và kiểm tiền đề tốc độ copy (09/12/2026)

Người làm: Claude làm toàn bộ vòng 3 (thiết kế, code, chạy GCP, chấm, phân tích) vì workspace Codex vẫn hết credit (kiểm lúc 01:40 và 02:10). Chưa có review độc lập của Codex. Gemini 4 Neon phản biện độc lập vòng 3 theo `G3_round3/BRIEF.md`, Claude kiểm từng điểm (mục 8). Tác giả chưa đọc.
Nhãn hướng đi là **TỆ** cho phương pháp giữ handover thích nghi. Theo luật đọc trong thẻ, hướng giữ handover là REFORM hẹp cuối cùng. Phần còn đứng chỉ là cấu hình tĩnh (giữ UE lâu kèm commit tách rời), còn giữ thích nghi và điểm dừng airtime đã vào KILL_LIST. Theo điều kiện dừng, Claude dừng vòng lặp ở đây và chờ tác giả chọn hướng ở mục 9.

## 1. Mục tiêu giai đoạn
Vòng 2 để lại một hướng là giữ handover vô tuyến trong lúc state edge đang copy, rồi commit edge khi sẵn sàng (R2A, arm M_SAFE). Vòng 3 hỏi ba câu. Thứ nhất, đưa chi phí airtime của UE đối thủ vào điều kiện giữ có giúp đạt luật §5 không (R3A). Thứ hai, phần gain đó có đến từ tính thích nghi hay chỉ từ việc giữ lâu hơn (R3A-b, theo phản biện G2 của Gemini). Thứ ba, nếu chỉ là cấu hình tĩnh thì còn chỗ nào cho phương pháp thích nghi (tách headroom và kiểm tiền đề R3A-c).

## 2. Đã làm gì
- Quan điểm vòng 3 và điều kiện dừng khóa lúc 00:55 trước khi đọc G2 ([CLAUDE_VIEW_R3.md](CLAUDE_VIEW_R3.md)).
- R3A. Thẻ [CARD.md](R3A_rivalhold/CARD.md) băm trước khi chạy. Hai arm mới M_HOLD và M_RIV, 17 test. Chạy 316 cell trên GCP n2-highcpu-32 từ 00:55 tới 01:13, train 18000 tới 18009, test 38200 tới 38209 (seed chưa ai nhìn, vì pilot đã dùng 38100 và 38101).
- R3A-b. Phụ lục thẻ [CARD_B.md](R3A_rivalhold/CARD_B.md) viết sau G2, trước khi thấy kết quả test của R3A. Ba baseline giữ tĩnh S_WAIT, B2A, S_WAIT_P có cùng thời điểm bắt đầu copy và cùng `ready_commit` với phương pháp. 20 test. Chạy từ 01:16 tới 01:37 trên cùng seed. 1.018.960/1.018.960 dòng của arm cũ trùng khớp từng trường với R3A.
- Checksum hai phía khớp ở cả hai lượt. Danh sách SHA-256 trước khi chấm ở `logs/r3a_raw_before_scoring.sha256` và `logs/r3a_b_raw_before_scoring.sha256`.
- Tách headroom hậu kiểm trên seed test đã thấy (`R3A_rivalhold/analysis/decompose_headroom.py`).
- Kiểm tiền đề R3A-c với tốc độ copy thay đổi theo từng lần, thẻ [PREMISE_CARD_C.md](R3A_rivalhold/PREMISE_CARD_C.md) băm trước khi tính, có một DEVIATION ghi trước khi đọc kết quả.
- Tra closest prior sáu query ([SEARCH_LOG.md](R3A_rivalhold/SEARCH_LOG.md)).
- Gemini G3 phản biện độc lập từ 02:24 tới 02:31. Claude kiểm từng điểm và chạy thêm một phép kiểm hậu kiểm cho RLF, đối thủ và bộ lọc tải ([G3_round3/CLAUDE_CHECK.md](G3_round3/CLAUDE_CHECK.md)).

## 3. Kết quả chính
Vùng copy dài, W200, loss cell theo control chính, cell có ít nhất 5 seed test. Có 25 cell, đều ở UMa (17 cell 50 MB qua 1 Gb/s, 8 cell 10 MB qua 1 Gb/s). Đơn vị là frame mỗi lần cutover.

| Arm | Gain so với incumbent | Đạt §5 | Đối thủ trong 1 pp |
|---|---|---|---|
| M_SAFE (vòng 2) | 5,91 | 11/25 | 23/25 |
| M_HOLD | 8,24 | 10/25 (9/25 khi chấm cùng baseline mới) | 20/25 |
| M_RIV | 6,69 | 8/25 | 21/25 |
| S_WAIT, baseline tĩnh | 8,61 | | |
| B2A, baseline tĩnh | 9,05 | | |
| S_WAIT_P, baseline tĩnh | 9,47 | | |

- Dự đoán đúng là P1 (lặp lại R2A trên seed mới, 11/17 thắng incumbent với CI dương), P5 (gain tăng theo S/BW và X) và PB1 (M_HOLD trừ S_WAIT dưới 1 frame, thực tế −0,37). Sai là P2, P3, P4, PB2 (M_RIV thắng S_WAIT ở 1/25) và PB3 (ngược chiều).
- M_HOLD không thắng S_WAIT ở cell nào trong 25 cell (luật rút gọn). Trên toàn bộ 216 cell có ít nhất 5 seed, M_HOLD thua S_WAIT trung bình 0,29 frame và chỉ thắng ở 3 cell.
- Điểm dừng airtime của M_RIV làm mất 1,55 frame so với M_HOLD mà chỉ giữ thêm 0,13 pp cho đối thủ.
- Theo luật đọc trong thẻ, hướng giữ handover thích nghi là REFORM hẹp cuối cùng. Chi tiết ở [R3A_rivalhold/REPORT.md](R3A_rivalhold/REPORT.md).

## 4. Phát hiện quan trọng nhất, luật chọn incumbent bất cân xứng
`train_rank` trong `R3A_rivalhold/code_b/runs/r2a.py` dòng 134 tới 139 xếp khóa đầu tiên là "mọi seed train đều natural", tức không có lần nào bị gắn `cap_fallback`. Baseline B2 (TTT kéo dài) khi hết 320 ms chưa có A3 bị gắn `cap_fallback` (`p3m/coupling.py` dòng 42). Phương pháp giữ tới cùng giới hạn đó lại được gắn `wait_cap` (`p3m/readiness.py` dòng 117), nên vẫn tính là natural. Incumbent và tuned method được chọn bằng cùng hàm này (dòng 143 và 144).
- Trên 10 loss cell UMa của R2A (seed 28000 tới 28009), B2 hơn incumbent 13,18 frame, ngang M_SAFE 13,0. Đối thủ của B2 mất 2,83 pp so với 1,83 pp của M_SAFE. Phương pháp được chọn trừ B2 dao động từ −3,7 tới +6,1 frame, trung bình +0,69 (`R2A_coupling/results/claude_gcp2_methods_scored/claude_b2_check.txt`, script `R3A_rivalhold/analysis/r2a_b2_check.py`).
- Vì vậy phần lớn gain 6 tới 20 frame của R2A so với incumbent là do luật chọn này. Đính chính đã ghi ở ROUND_2 mục 10 và R2A REPORT.

## 5. Tách headroom (hậu kiểm, seed test đã thấy)
| Mức | Trung bình frame đạt, 25 cell, 191 cặp |
|---|---|
| Incumbent | 59,70 |
| M_HOLD | 67,94 |
| A, S_WAIT_P chọn trên train | 69,17 |
| B, một lựa chọn tĩnh tốt nhất mỗi cell theo test (hindsight) | 71,39 |
| C, lựa chọn tốt nhất cho từng seed (hindsight) | 71,96 |
| Oracle trong raw | 72,00 |

Menu gồm h thuộc {0, 20, …, 320} ms và bốn luật commit, chỉ tính frame đạt ở W200. Lựa chọn tĩnh tốt nhất ở 12/25 cell là giữ 320 ms rồi commit khi xong vòng copy đầu. Phần mà thích nghi theo từng lần có thể lấy (C trừ B) chỉ 0,57 frame dù biết trước kết quả. Trong mô hình tất định, đòn bẩy là cấu hình tĩnh.

## 6. Kiểm tiền đề R3A-c, tốc độ copy thay đổi theo từng lần
Thẻ [PREMISE_CARD_C.md](R3A_rivalhold/PREMISE_CARD_C.md). Hệ số tốc độ copy mỗi episode là lognormal trung bình 1 (giả định, chưa lấy từ nguồn đo), có sàn 0,72 theo DEVIATION 01. Menu tĩnh như mục 5. A_train là lựa chọn tốt nhất trên train của từng cell, C là lựa chọn tốt nhất cho từng seed theo test.

| cv danh nghĩa | cv hiệu dụng trên test | A_train | C | C trừ A_train | Cell có C trừ A_train ít nhất 1 |
|---|---|---|---|---|---|
| 0 | 0 | 71,00 | 71,96 | 0,95 | 9/25 |
| 0,25 | 0,163 | 69,03 | 70,06 | 1,03 | 9/25 |
| 0,5 | 0,287 | 68,46 | 69,61 | 1,15 | 11/25 |

- Hàng cv 0 tái lập đúng B và C của mục 5.
- Theo luật đọc là **NO-GO**. Mức tăng so với cv 0 chỉ 0,19 frame, cần ít nhất 0,5. Dự đoán của Claude (tăng 0,5 tới 1 frame) sai. Giới hạn là chỉ có 10 giá trị hệ số khác nhau trên test và cv hiệu dụng thấp hơn danh nghĩa.
- Giới hạn thêm theo G3. Sàn 0,72 cắt đuôi chậm, mười seed test chỉ có một seed rơi vào sàn và copy nhanh hơn trung bình 22%, còn ở 50 MB copy vẫn dài hơn cap 320 ms nên lựa chọn "giữ 320 ms" không đổi. NO-GO chỉ áp cho mức biến thiên và mẫu này, chưa loại được backhaul có đuôi chậm nặng.
- Phát hiện phụ (hậu kiểm). Cấu hình tĩnh chọn trên train đạt 71,00 frame, cách oracle 0,99 frame, hơn S_WAIT_P 1,84 frame (ít nhất 0,5 ở 11/25 cell, âm ở 6/25). Khi chọn đúng như runner (chỉ seed train có tải đạt được), nó hơn S_WAIT_P 1,91 frame (12/25 ít nhất 0,5, âm ở 3/25). Không hành động nào trong menu gây RLF. Đối thủ mất 0,83 pp so với incumbent, quá 1 pp ở 9/25 cell, ngang S_WAIT_P (0,82 pp, 8/25). Khác biệt là luật commit. Ở cell 50 MB với X 20 ms, train chọn "giữ 320 ms rồi commit ngay khi xong vòng copy đầu", chấp nhận break dài hơn để rút ngắn thời gian frame đi đường X. Ở các cell đó lựa chọn tĩnh đã tối ưu cho từng seed (C trừ A_train bằng 0). Chưa xác nhận trên seed mới (`R3A_rivalhold/results/r3a_c/claude_premise_followup.txt`).

## 7. Vấn đề gặp phải và cách xử lý
| Vấn đề | Nguyên nhân | Đã sửa thế nào | Kết quả sau sửa |
|---|---|---|---|
| Script hiệu chỉnh báo không có module p3m | Thiếu PYTHONPATH | Export PYTHONPATH ở mọi lệnh | Chạy được |
| Pilot dùng seed test 38100 và 38101 | Pilot cần seed thật để đo thời gian | Lượt chính chuyển sang 38200 tới 38209, ghi trong thẻ | Seed test chính chưa ai nhìn |
| Lệnh lấy kết quả bị treo | `ssh -n -f` giữ pipe | Dừng tiến trình local theo PID 316947, pipeline trên VM không bị ảnh hưởng | Lấy đủ kết quả, checksum khớp |
| Khóa tuned method trong script phân tích sai | Lỗi của Claude khi viết script | Sửa để luôn điền đủ trường | Bảng tóm tắt đủ |
| Ba lỗi trong báo cáo vòng 2 của Claude | Trộn số W100 với W200, bỏ sót hai cell giữ nhờ frontier, R2C so với B0 | Gemini G2 chỉ ra, Claude kiểm và ghi đính chính | Đã sửa trong R2A, R2C REPORT và ROUND_2 |
| R3A-c lượt đầu lỗi ở cv 0,25 và 0,5 | Copy chậm làm mốc cuối vượt quỹ đạo vô tuyến 1.500 ms | Sàn hệ số 0,72, ghi DEVIATION 01 trước khi đọc kết quả, kiểm 500 cặp không lỗi | Chạy lại xong, cv 0 tái lập phép tách headroom |
| Số kiểm B2 trên R2A tính tạm, chưa lưu file | Phép tính nhanh lúc 01:45 | Lưu thành script và file kết quả lúc 02:15 | Số tái lập khớp |
| Hai câu sai trong R3A REPORT | Claude viết M_RIV không thắng S_WAIT ở cell nào (thật ra 1/25), và viết M_SAFE chạm cùng cap 320 ms với B2 (vòng 2 cap của M_SAFE tối đa 200 ms) | G3 chỉ ra, Claude kiểm trong file và code, ghi đính chính có giờ | Đã sửa |

## 8. Review độc lập
Gemini 4 Neon (xhigh) phản biện độc lập từ 02:24 tới 02:31, đầu ra `G3_round3/gemini_out.md`. Claude kiểm từng điểm trong file và code ở [G3_round3/CLAUDE_CHECK.md](G3_round3/CLAUDE_CHECK.md).
- Gemini kiểm 10 nhóm số trong R3A REPORT và thấy khớp. Gemini chỉ ra hai câu sai của Claude (M_RIV thật ra thắng S_WAIT ở 1/25, và cap của M_SAFE ở vòng 2 tối đa 200 ms). Cả hai đã sửa trong REPORT.
- Gemini đánh giá phát hiện về luật chọn incumbent là ĐÚNG MỘT PHẦN. Lỗi trong code là thật. Gemini thêm rằng B2A cũng chịu cùng luật, nên baseline tĩnh có thể còn mạnh hơn số đã đo, và B2 thắng ngang M_SAFE nhờ chấp nhận đối thủ mất thêm 1 pp.
- Gemini chỉ ra phép tách headroom chưa xét RLF, đối thủ, bộ lọc tải trên train, và oracle trong raw chỉ là cận dưới. Claude kiểm thêm. RLF bằng 0 trong mọi hành động menu. Bộ lọc tải đổi lựa chọn ở 13/25 cell nhưng kết luận giữ nguyên. Đối thủ của cấu hình tĩnh mất ngang S_WAIT_P.
- Gemini cho rằng R3A-c là phép kiểm yếu cho backhaul ngẫu nhiên. Claude đồng ý và ghi giới hạn ở mục 6.
- Chưa có review của Codex vì Codex hết credit. Số trong vòng này chưa được chấm lại bằng script độc lập của agent khác. Gemini chỉ đọc file và so số.

## 9. Việc tiếp theo, tác giả chọn
Theo điều kiện dừng trong `CLAUDE_VIEW_R3.md`, Claude không tự mở hướng mới. Trong mô hình một UE với tham số cố định theo cell, mọi đại lượng quyết định đều là hằng số của cell. Vì vậy một cấu hình tĩnh tune trên train đã học được chúng, và vòng 3 chưa thấy đòn bẩy thích nghi nào vượt baseline tĩnh công bằng. Bốn phương án để tác giả chọn như sau.

| Phương án | Ủng hộ | Chống | Phép kiểm rẻ nhất để loại | Prior gần nhất |
|---|---|---|---|---|
| (a) Bộ lập cấu hình tĩnh không cần tune, tính thời gian giữ và vòng commit từ kích thước state, băng thông, tốc độ bẩn trang, X và fps, có ràng buộc đối thủ | Cấu hình tĩnh chọn trên train cách oracle 0,99 frame, hơn S_WAIT_P 1,91 frame (12/25 cell). Cơ chế rõ là đổi break dài lấy ít frame đi đường X. 0 RLF | Đây là một cấu hình, không có điều khiển thích nghi. Nếu baseline tĩnh cũng được thêm lựa chọn commit sau vòng 1 thì bộ lập chỉ còn lợi thế là không cần tune. Chỉ 25 cell UMa, đối thủ quá 1 pp ở 9/25 cell | Khoảng nửa ngày. Viết công thức, chấm cả đối thủ trên seed mới chưa dùng, so với S_WAIT và B2A có thêm lựa chọn commit sau vòng 1. Loại nếu thua baseline tune trên train quá 0,5 frame hoặc đối thủ quá 1 pp ở hơn 1/3 loss cell | Ngo và cộng sự GLOBECOM 2020 (chọn thời điểm migration và handover phối hợp). MOSE (chọn số vòng pre-copy) và ReSync TMC 2026 (khớp replay với handover) mới ở mức tóm tắt, ReSync cần tác giả tải qua trường |
| (b) Mở rộng mô hình để có trạng thái thay đổi theo từng lần và không biết trước, ví dụ nhiều UE cùng di trú qua một backhaul hoặc tranh chấp GPU ở edge | Là nơi duy nhất mà quyết định không thể học thuộc từ train, vì các UE ảnh hưởng lẫn nhau | Dễ thành dựng bài toán để cứu phương pháp, nên phân phối phải lấy từ nguồn đo. Phải dựng lại harness. Prior đông (He và cộng sự TMC 2023 lập lịch nhiều migration) | Khoảng một ngày. Tìm nguồn đo trước, rồi so oracle có ràng buộc đối thủ với cấu hình tĩnh tune trên train. Loại nếu chênh dưới 1 frame ở hơn 2/3 loss cell | He và cộng sự TMC 2023 (metadata), 5G-Edge Relocator ICC 2023 |
| (c) Dừng Paper 3 như một bài phương pháp | Ba vòng loại khoảng 14 hướng, đòn bẩy còn lại là cấu hình tĩnh. Tiết kiệm thời gian của tác giả | Tác giả muốn bài phương pháp. Gemini gợi ý viết bài về cận và cạm bẫy baseline, nhưng đó là bài kết quả âm, trái luật đóng góp phải là phương pháp | Không cần chạy gì | Không áp dụng |
| (d) Đề xuất của Gemini. Sửa R2C bằng cách tính chi phí bitrate cho intra refresh luôn bật, rồi thử refresh có giới hạn cộng tăng QP tạm thời quanh cutover | Tổn thất codec của B0 lớn (12,13 frame ở UMi, 13,38 ở UMa). R2C chết vì baseline B1 refresh luôn bật mà không phải trả bitrate trong mô hình | Mở lại hướng đã KILL, điểm khác là có phạt bitrate. Cần đường cong bitrate theo chu kỳ refresh từ nguồn đọc được hoặc tự đo bằng x265. B2 tĩnh có thêm bước QP có thể lấy gần hết, giống R3A-b | Khoảng nửa ngày. Lấy đường cong bitrate, chấm lại 17 cell của R2C với B1 có phạt và B2 tĩnh có bước QP. Loại nếu baseline mạnh nhất cách oracle dưới 0,5 frame ở hơn 2/3 loss cell | Các bài codec đã có trong `R2C_codec/PRIOR.md`, Salsify (Gemini ghi chưa kiểm) |

Khuyến nghị của Claude. Nếu tác giả muốn giữ Paper 3, chạy song song hai phép kiểm rẻ (d) và (a), mỗi cái khoảng nửa ngày, rồi mới quyết (b) hay (c). (d) nhắm vào tổn thất lớn nhất đã đo trong vùng này. (a) cho biết cấu hình tĩnh có đủ làm một bài không khi baseline được công bằng hoàn toàn. Chỉ chọn (b) khi tác giả có nguồn dữ liệu đo cho tải nhiều UE hoặc tranh chấp edge. Cả bốn phương án đều nằm trong vùng RAN–MEC. Codex cần được nạp credit hoặc đổi tài khoản trước khi chạy tiếp.

## 10. Bài học cho lần sau
- Luật chọn incumbent phải đối xử như nhau với mọi arm chạm cùng giới hạn của mô hình. Trước mỗi vòng, kiểm xem baseline có sẵn nào đã đạt gain của phương pháp chưa (một dòng "baseline tốt nhất theo test" trong bảng tóm tắt là đủ để thấy).
- Mỗi hướng giữ hoặc chờ cần một baseline tĩnh có cùng mọi thành phần trừ tính thích nghi, ngay từ vòng đầu.
- Đo headroom theo từng tầng (tĩnh tốt nhất, theo từng seed, oracle) trước khi xây phương pháp thích nghi. Nếu C trừ B nhỏ thì không có chỗ cho thích nghi.
- Mọi số kiểm nhanh phải lưu thành script và file kết quả ngay lúc tính.
- Khi thêm biến ngẫu nhiên vào mô hình, kiểm trước rằng biên của quỹ đạo và lưới thời gian còn phủ được trường hợp chậm nhất.

## 11. Đọc lại nhanh
Vòng 3 cho thấy giữ handover thích nghi không hơn một thời gian giữ tĩnh tune trên train (M_HOLD trừ S_WAIT −0,37 frame, thắng 0/25 cell). Phần lớn gain lớn của R2A đến từ luật chọn incumbent bất cân xứng trong code, không từ phương pháp. Trong mô hình một UE tất định, cấu hình tĩnh (giữ 320 ms, commit ngay sau vòng copy đầu khi X lớn) đã cách oracle khoảng 1 frame, và biến thiên tốc độ copy ở mức đã thử chỉ thêm 0,19 frame chỗ cho thích nghi. Claude dừng vòng lặp và chờ tác giả chọn (a), (b), (c) hoặc (d).
