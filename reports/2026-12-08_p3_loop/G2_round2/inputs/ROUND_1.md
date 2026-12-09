# Báo cáo giai đoạn P3-loop vòng 1 · Ba phương pháp một thành phần (08/12/2026)

Người làm: Claude điều phối, kiểm cuối và viết báo cáo này. Codex chạy ba job R1A, R1B, R1C theo brief `briefs/R1_COMMON.md`, `briefs/R1A.md`, `briefs/R1B.md`, `briefs/R1C.md`, sau đó review độc lập R1A và R1B theo `briefs/R1_REVIEW.md`. Gemini 4 Neon (xhigh) phản biện cả vòng theo `briefs/G1.md`. Claude chạy phần nặng của R1C trên GCP. Thời gian thực từ 21:16 tới 22:55, có một quãng Codex hết credit từ 21:23 tới 21:28.
Nhãn hướng đi là **TỆ** cho cả ba phương pháp đã thử, nhưng vòng này chỉ rõ đòn bẩy còn lại nằm ở đâu và loại được ba hướng bằng số.

## 1. Mục tiêu giai đoạn
Thử ba thành phần cutover mà vòng 0 chọn, mỗi thành phần một job, có tune baseline cùng mức. R1A chọn thời điểm commit của di trú state theo lịch frame và độ sẵn sàng. R1B đưa ngân sách còn lại của frame từ edge sang gNB khi hai bên dùng hai clock khác nhau. R1C kiểm what-if trước khi commit, bắt đầu bằng phép thử tiền đề xem còn bao nhiêu headroom.

## 2. Đã làm gì
- Ba job Codex chạy song song từ 21:16. Lúc 21:23 cả ba dừng vì workspace hết credit. Claude chạy thay hai bước đang dở là premise R1B lượt hai (1.000 trên 1.000 design, 2.813,5 CPU-s worker, 954 s) và screen upstream của R1A, rồi viết ghi chú bàn giao `CLAUDE_NOTE.md` cho từng job.
- 21:28 Codex hồi lại. Claude khởi chạy lại ba job đọc ghi chú bàn giao trước ([pids](logs/pids.txt)).
- R1C cần chạy nặng nên Codex viết [RUNPLAN](R1C_verifier/RUNPLAN.md). Claude chạy trên VM n2-highcpu-32 từ 21:57 tới 22:15. Kết quả có 38 trên 38 design thoát mã 0, checksum khớp hai phía, sau đó VM được trả về n2-custom-12-49152 và tắt.
- Review độc lập bằng Codex chỉ đọc cho R1A ([review](R1A_commit/REVIEW_codex.md)) và R1B ([review](R1B_bridge/REVIEW_codex.md)). Review R1C hỏng do lỗi đăng nhập nên Claude tự tính lại các số chính từ CSV.
- Claude viết quan điểm riêng cho vòng 2 và băm SHA-256 trước khi đọc phản biện ([CLAUDE_VIEW_R2.md](CLAUDE_VIEW_R2.md), `logs/claude_view.sha256`). Gemini phản biện cả vòng ([gemini_out.md](G1_round1/gemini_out.md)).

## 3. Kết quả chính
Mọi số dưới đây dùng frame mỗi lần cutover. Loss cell là cell thực tế mà baseline mạnh nhất đã tune mất ít nhất 0,5 frame.

| Job | Thành phần | Nhãn của job | Review độc lập | Claude kiểm cuối | Số quyết định |
|---|---|---|---|---|---|
| R1A | Commit theo lịch frame và độ sẵn sàng của state | REFORM | Codex đồng ý một phần. Gemini cho là rộng tay | Coi phần commit thuần là KILL, giữ keep-source làm tín hiệu | Vùng upstream có nguồn đạt ngưỡng ở 3/13 loss cell (W100) và 4/14 (W200). Ở mô hình slot đạt 1/3 và 0/2, và gain về 0 trên cohort cố định. Keep-source M4 với 8 ms overlap cứu 0,5 tới 0,9 frame |
| R1B | Thẻ ngân sách còn lại giữa edge và gNB khi hai clock khác nhau | REFORM | Codex đồng ý một phần | Thẻ S2 là KILL, S4 là REFORM hẹp | S2 sau khi tune mốc CN đạt −0,031 trên 48 cell. S4 mở sớm End Marker hold giảm 1,10 xuống 0,50 và 0,60 ở hai design n78 với hold 20 ms. Hold 20 ms vẫn là giả định, và ở W100 dịch vụ đối thủ giảm 5,00 tới 6,67 điểm phần trăm |
| R1C | Kiểm what-if trước khi commit | KILL | Review Codex hỏng do lỗi đăng nhập. Gemini đồng ý | KILL, các số tính lại khớp | H dưới 0,5 ở 115/144 cell timing và 18/18 cell procedure mỗi receiver. Khi neo cửa sổ theo trigger, H trung bình giảm từ 0,201 xuống 0,047. G4 tối ưu hoặc đồng hạng ở 319/320 cặp seed vùng stress |

Kết luận chung của vòng là mọi đòn bẩy điều khiển đã thử đều dưới khoảng 0,5 frame mỗi lần cutover so với baseline đã tune. Phần mất lớn còn lại mang tính cấu trúc. Thứ nhất là các frame không rời được edge nào trong lúc chép state, khoảng 5 tới 10 frame với state 2,3 tới 10 MB khi phải stop-and-copy. Thứ hai là độ trễ thêm X của đường cũ cho mọi frame gửi sau handover vô tuyến. Thứ ba là các khoảng hold G4 và G6.

## 4. Vấn đề gặp phải và cách xử lý
| Vấn đề | Nguyên nhân | Đã sửa thế nào | Kết quả sau sửa |
|---|---|---|---|
| Ba job dừng lúc 21:23 | Workspace Codex hết credit | Claude chạy thay hai bước đang dở, viết ghi chú bàn giao, chạy lại khi Codex hồi | Ba job hoàn tất, phần do Claude chạy được ghi trong TRIALS và ghi chú |
| Lần khởi chạy lại đầu không đọc ghi chú bàn giao | Lệnh khởi chạy thiếu chỉ dẫn tới `CLAUDE_NOTE.md` | Dừng theo PID sau vài giây, sửa `logs/launch_r.sh`, chạy lại | Ba job đọc ghi chú trước khi làm |
| Lệnh chấm R1C lần đầu lỗi | Glob lấy nhầm thư mục summary | Chạy lại với glob đúng, giữ log lỗi với hậu tố `_attempt1_globbed_summary.log` | 4/4 mode qua kiểm |
| Venv trên VM không tạo được | Đường dẫn python3.14 trên VM khác laptop | Dùng bản CPython 3.14.5 do uv cài | 11/11 test verifier qua trên VM |
| Một test R1A lỗi | Lệch đơn vị trong chính test | Báo Codex sửa test | 89/89 test qua |
| Review R1C và Codex hỏng lúc 22:25 | Token đăng nhập Codex bị thu hồi | Claude tự tính lại các số chính của R1C, tác giả đăng nhập lại lúc 23:03 | Số của R1C khớp CSV |
| Gemini lượt đầu không ra kết quả | Chế độ headless tự từ chối quyền đọc file khi chạy từ trong thư mục workspace | Chạy lại từ thư mục vòng lặp với cùng cấp quyền như vòng 0 | Phản biện 4.053 từ |
| Lỡ chạy trùng một lượt Gemini | `setsid` tách tiến trình nên PID ghi lại là của tiến trình cha, Claude tưởng lượt trước đã dừng | Dừng lượt trùng theo PID, ghi đính chính vào `logs/pids.txt` | Còn một lượt duy nhất |

## 5. Cải thiện đã thử
- R1A thử hai cải biên dirty pattern và cadence, thêm keep-source có giới hạn (M4) khi phần commit thuần không đạt.
- R1B thêm S4 mở sớm hold G6 theo deadline sau khi thẻ S2 không có gain, và tune mốc CN cho mọi arm.
- R1C chấm lại trên cohort neo trigger để tách phần headroom do đổi cohort, kết quả là 76,5% headroom timing của `core` biến mất.

## 6. Đánh giá
- Nhãn TỆ cho ba thành phần đã thử. Dự báo của Claude trước vòng 1 là R1A có khả năng nhất. Dự báo này sai, vì gain của R1A chủ yếu do cửa sổ chấm dời theo commit.
- Phản biện của Gemini chỉ ra ba lỗi mô hình có thể làm sai lệch kết quả. Thứ nhất là cửa sổ chấm neo theo commit. Ví dụ gain của M1 đổi dấu từ +1,35 xuống −0,79 trên 58 cell khi neo theo trigger. Thứ hai là mỗi arm của R1B có control riêng, nên RG có gain ảo +11,7 vì nó làm hỏng control của chính nó. Thứ ba là 75/150 cặp cell và seed của R1A đã quá tải ngay ở control. Ba lỗi này đã được sửa trong luật chung của vòng 2 ([R2_COMMON.md](briefs/R2_COMMON.md) mục 4).
- Hai ứng viên vòng 2 trong quan điểm đã khóa của Claude đều đã có công trình gần. Pre-sync theo dự đoán handover có EdgeWarp (dự đoán BS đích 100 ms trước, đúng 97%), Pallas và MAPSM. AF chấp nhận hay từ chối relocation có 5G-Edge Relocator (ICC 2023). Claude bỏ hai hướng này và chọn ba đề xuất của Gemini đã chỉnh lại.
- Gemini còn gợi ý viết bài giới hạn hoặc kết quả âm, hoặc chuyển sang di trú KV-cache của AI-RAN. Không theo, vì đóng góp phải là phương pháp và việc rời vùng cần tác giả đồng ý.

## 7. Bài học cho lần sau
- Mọi so sánh cutover phải chấm trên cùng một tập frame với một control chung. Kiểm điều này trước khi đọc bất kỳ gain nào.
- Khi chạy tiến trình nền bằng `setsid` trong shell tương tác, `$!` trả về PID của tiến trình cha. Lấy PID thật bằng `pgrep`.
- Waiter dùng `pgrep -f` phải tránh khớp với chính dòng lệnh của nó.
- Tra closest prior trước khi viết brief, vì hai ứng viên của Claude chết ngay ở bước này.

## 8. Việc tiếp theo
- Vòng 2 đã khởi chạy lúc 23:08 với ba job Codex, mỗi job tối đa 4 giờ. R2A giữ handover vô tuyến cho tới khi state ở edge đích sẵn sàng, qua điều kiện thực thi của CHO hoặc LTM ([brief](briefs/R2A.md)). R2B chạy song song nguồn và đích có giới hạn, với epoch fence theo deadline ở UPF ([brief](briefs/R2B.md)). R2C cho encoder ở replica đích biết trạng thái codec, chấm theo frame giải mã được ([brief](briefs/R2C.md)). Mỗi job tra closest prior trước, rồi làm phép thử tiền đề, sau đó mới dựng phương pháp.
- Sau vòng 2 có review độc lập, Claude kiểm cuối, rồi viết `ROUND_2.md`.
- Cần tác giả xem khi rảnh. Tác giả chọn vùng nếu vòng 2 cũng không đạt, và xem các bài trả phí trong `PAYWALLED.md` của từng job.

## 9. Đọc lại nhanh
Vòng 1 loại ba thành phần điều khiển (thời điểm commit thuần, thẻ ngân sách ở gNB, kiểm what-if) vì mỗi cái thêm dưới 0,5 frame. Hai tín hiệu dương còn lại là giữ nguồn chạy tiếp và mở sớm hold. Mất frame lớn nằm ở lúc chép state và ở đường cũ sau handover. Đọc bảng ở mục 3, rồi phản biện Gemini mục 2, rồi ba brief vòng 2.
