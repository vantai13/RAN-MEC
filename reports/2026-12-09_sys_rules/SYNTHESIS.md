**Người soạn** Claude, 09/12/2026 17:40, tổng hợp ba agent độc lập. Tác giả chưa đọc. Nhãn giai đoạn **TỐT** (rút được quy luật, ba agent hội tụ, trích dẫn kiểm khớp). Hướng bài toán B hiện tại giữ nhãn **TỆ**.

# Tổng hợp ba agent về cách bài hệ thống dựng bài toán và hệ thống thực nghiệm

## 1. Đã làm gì
- Năm bài (SMEC NSDI 2026, QCON NSDI 2026, Zipper NSDI 2024, EdgeRIC NSDI 2024, ARMA MobiSys 2025). Ba agent (Codex, Gemini 4 Neon, một phiên Claude mới) chạy trong ba workspace riêng ngoài Git (`~/papers/r2/sysrules/agent_1..3`). Mỗi workspace có bản sao năm bài và cùng brief trung lập. Không agent nào thấy output của agent khác.
- Vòng A rút quy luật (`out/A_RULES.md`). Vòng B chỉ chép vào workspace sau khi vòng A của agent đó đã lưu, gồm chấm bài toán hiện tại và đề xuất cách làm lại (`out/B_EVAL.md`). Hash ở `phaseA_outputs.sha256` và `phaseB_outputs.sha256`.
- Claude khóa quan điểm trước lúc 17:00 (`CLAUDE_VIEW_system.md`, sha ff6f72a5…).
- Claude kiểm khoảng 20 trích dẫn (số, câu, trang) với text bài gốc, cả 20 khớp. Gồm 7% 20% 47% ở SMEC tr.3, "only 0.1∼0.4 Mbps" ở QCON tr.5, "3-4 ms" ở EdgeRIC tr.3, "77% of the time" ở ARMA tr.4, 6,1 ms và 1,66 ms ở ARMA tr.3, đoạn handover ở SMEC §8 tr.14, chỗ con số không khớp nhau trong EdgeRIC (abstract 5–25%, phần mở đầu tới 30%, Bảng 3 có 32,6 so với 18,0).

## 2. Quy luật cả ba agent cùng thấy
| Quy luật | Codex | Gemini | Claude agent | Quan điểm Claude khóa trước |
|---|---|---|---|---|
| Mở bằng thất bại của người dùng đo được, báo theo đuôi phân bố (SLO miss, P95/P99, P01 FPS) | R1 | A1, A2 | A1–A3 | Có |
| Chỉ ra vì sao cách hiển nhiên thất bại, bằng phép so có kiểm soát | R2 | B2, B3 | B1, B2 | Một phần |
| Cái khó đến từ tranh chấp, thông tin thiếu giữa tầng hoặc chủ sở hữu, lệch thang thời gian, không gian tìm kiếm | R2, R3 | B1 | B3 | Có (tranh chấp, động lực) |
| Ràng buộc triển khai (ai sở hữu gì, cái gì không được sửa) thành mục tiêu thiết kế | R3 | A3, C1 | A4 | **Không có** |
| Khoảng trống là giả định mạnh nhất của hệ thống gần nhất, bị gỡ bỏ | ngầm trong R5 | B3 | A5 | **Không có** |
| Đo khoảng cách hiện tại so với lý tưởng trước khi thiết kế | R5 (oracle để chẩn đoán) | E3 | A6 (khoảng nhỏ thì bỏ) | **Không có** |
| 2 tới 3 thách thức, mỗi thách thức một thành phần, tách theo thang thời gian | R3 | C2 | B4, C3 | Có |
| Stack RAN thật cộng emulator chạy trace, có lưu lượng tranh chấp, số UE thật nhỏ và nói rõ giới hạn | R4, R7 | D1–D3 | D1–D6 | Có |
| Baseline gồm mặc định, nghiên cứu gần nhất có ghi cách chỉnh, ablation, oracle khi dựa vào dự đoán, tổ hợp ngây thơ khi đóng góp là ghép hai phía | R5 | E1–E3 | E1–E8 | Có (thiếu tổ hợp ngây thơ) |
| Thứ tự đánh giá cố định, có chi phí với người dùng khác và overhead theo đơn vị deadline | R6 | F1–F5 | F1–F8 | Có một phần |

Ba điều tôi đoán thiếu khi khóa quan điểm là ràng buộc triển khai, giả định bị gỡ bỏ của hệ thống gần nhất, và cổng khoảng trống. Cả ba agent đều nêu ba điều này. Đây là phần học được thật từ năm bài.

## 3. Chẩn đoán bài toán hiện tại (ba agent đồng thuận)
1. **Bài toán đã được giải trong chính mô hình của nó.** Cận trên có chứng nhận chỉ cho phép thêm tối đa 14,6 frame so với EdgeWarp, tức +4,9% tương đối hay 2,4 frame mỗi handover. Mức này dưới headline nhỏ nhất trong năm bài (EdgeRIC 5–25%). Phương pháp nào cũng bị chặn bởi trần này.
2. **Thiếu cả bốn nguồn khó.** Một người dùng nên không có tranh chấp. Hint đúng 92–98% với chỉ một cell đích. State 0,46–5,4 MB truyền mất 0,4–43 ms, nằm gọn trong 100 ms báo trước. Vì vậy cấu hình tĩnh tune tốt đã sát oracle, và đây là hệ quả của cấu trúc bài toán, không do tune may mắn.
3. **Chi tiết đặt sai chỗ.** Kênh vô tuyến mức slot 0,5 ms nằm trong vòng đánh giá, trong khi quyết định chỉ có một lần mỗi handover.
4. **Thứ tự làm việc ngược.** Ba phương pháp được thử sau khi cận trên đã báo dừng.
5. **Phần mất frame lớn nhất không nằm ở di trú.** Ngay cả cận trên vẫn trễ 128 trên 441 frame (29%). Claude tách theo cell trong `pilot_v5b/replay/headroom_main.csv`. Ở cell deadline 100 ms (UMi, 3 km/h) cận trên vẫn trễ khoảng 51% frame trong cửa sổ, còn khoảng cách cận trên so với T là 10,6% tương đối. Mỗi cell chỉ có 2 episode nên con số này chỉ để định hướng.

## 4. Những chỗ tác giả đọc chưa đúng (gộp từ ba agent, Claude đã đối chiếu)
1. "Bài toán quá đơn giản" chỉ đúng một nửa. Nó đơn giản ở chiều quan trọng nhưng lại quá chi tiết ở chiều không quan trọng. Thêm chi tiết kênh hay tham số handover không làm khó hơn. Cần thêm yếu tố khiến luật tĩnh sai, tức tài nguyên chung giữa nhiều người dùng hoặc một đại lượng ẩn thay đổi giữa các lần quyết định.
2. Vòng lặp "chạy, kết quả yếu, nghĩ cơ chế" là vấn đề thứ tự làm việc, không phải do thiếu cố gắng. Cận trên đáng lẽ đã dừng nó. Từ nay tính cận trên so với luật tĩnh mạnh nhất trong mô hình rẻ nhất có nguồn khó, trước mọi phương pháp, với ngưỡng viết trước.
3. Không có SDR không có nghĩa chỉ làm mô hình toán. Phía edge làm thật được rẻ (GPU thật, chuyển state thật giữa hai VM, `tc`). Phía RAN có stack phần mềm. Claude tra tài liệu thì thấy srsUE ở 5G SA không hỗ trợ handover, còn OAI rfsimulator có handover F1 và N2 kích bằng lệnh (mới tra, chưa chạy thử). Đề xuất "srsRAN ZMQ hai gNB" của Gemini vì vậy không khả thi như viết.
4. Kết luận "không có đòn bẩy phía RAN" ở lịch sử bước 2 chỉ đúng khi không có UE tranh chấp. Trong SMEC và ARMA đòn bẩy RAN tồn tại chính vì có UE khác.
5. Không phải handover cell nào cũng cần đổi site edge. SMEC §8 tr.14 viết handover giữa các cell cùng trạm thường được xử lý tại chỗ. Mô hình hiện tại coi mọi handover là đổi site.
6. Trường hợp hint sai (264 so với 307) trông lớn nhưng nhân với xác suất sai 2,3–7,6% chỉ còn tối đa 0,16–0,54 frame mỗi handover.
7. Điểm mạnh nên giữ là cận trên có chứng nhận, ngân sách tune bằng nhau cho mọi baseline, và báo cả kết quả âm. Trong năm bài chỉ Zipper có oracle.

## 5. Các cách làm lại bài toán
Cả ba agent xếp hạng 1 cùng một hướng, trùng với hướng Claude khóa trước. Chỗ khác nhau nằm ở phạm vi.

| Phương án | Nội dung | Agent đề xuất | Rủi ro lớn nhất | Kiểm rẻ nhất |
|---|---|---|---|---|
| **A. Handover theo nhóm, tranh tài nguyên chung** | Nhiều người dùng XR trên cùng xe buýt hoặc tàu, hoặc cùng rời sự kiện, chuyển sang cell của site edge khác gần như cùng lúc. State và tải GPU dồn sang site đích. Người tới và người đang ở đó cùng trễ frame, còn ở lại site xa thì chịu phạt đường vòng. Quyết định cho từng người là di trú ngay, hoãn, ở lại hay chọn site khác, và xếp thứ tự truyền trên link chung | Claude agent R1, Gemini R1, Codex R1 (bản hẹp chỉ link chung) | Phải chứng minh handover theo nhóm đủ lớn là có thật. Trùng với tài liệu đặt dịch vụ theo tải khi di động và MOSE. Luật ngưỡng tĩnh có thể lại sát oracle | 1 giờ đo GPU (độ trễ theo số luồng đồng thời) cộng đo thời gian chuyển state thật giữa hai VM. Sau đó quét mô hình mức sự kiện nhiều người dùng 3 ngày, ngưỡng dừng viết trước |
| B. Dành trước tài nguyên chung ở cell đích và GPU đích | Lúc handover vào cell bận, radio và GPU ở đích không sẵn sàng cùng lúc. Dành trước có hạn và có hết hạn ở cả hai phía | Codex R2 | Trùng với admission của Zipper và lập lịch chung của ARMA | Trace dịch vụ GPU đo thật cộng replay radio, cho bản tham chiếu biết đúng thời điểm tới |
| C. Báo handover cho bên gửi | Bên gửi WebRTC hiểu khoảng ngắt do handover là nghẽn, giảm bitrate rất lâu. Báo trước để điều chỉnh bitrate và keyframe | Claude agent R2, Gemini R2 (bản dùng xApp nhiều cell) | Luật tĩnh "có hint thì giảm x% trong y ms" có thể sát oracle. Chưa tách được spike do handover hay do lỗi kênh | Replay vài khoảng ngắt trong emulator TUN, đo thời gian hồi bitrate của WebRTC thật |
| D. Mang ngữ cảnh deadline qua handover | Bộ lập lịch RAN kiểu SMEC mất mốc thời gian của request khi UE sang cell mới | Claude agent R3 | Dự kiến nhỏ, có thể chỉ là một thành phần | 1 tới 2 ngày trên mô hình slot hiện có |
| E. Trợ lý AR dùng VLM, di trú KV cache | Gắn với khảo sát 132 bài về LLM serving | Gemini R3 | GPU có thể lấn át RAN, khi đó không còn là bài RAN cộng MEC. Hướng LLM KV qua WAN đã bị loại ở vòng R2 trước. Con số 50–500 MB KV cache của Gemini không có nguồn trong năm bài | Đo tỷ lệ độ trễ GPU so với RAN. Nếu GPU lớn hơn 5 lần thì bỏ |

Gemini đưa thêm vài con số không có nguồn trong năm bài, như hint đúng 70–85%, ngưỡng 15 điểm phần trăm và KV cache 50–500 MB. Các con số này chỉ là gợi ý, chưa được kiểm.

## 6. Khuyến nghị của Claude
Chọn **phương án A**, giữ phương án C làm dự phòng. Lý do là ba agent độc lập cùng chọn A. A thêm đúng nguồn khó còn thiếu (tranh chấp, mục tiêu xung đột, thông tin thiếu giữa chủ sở hữu), tái dùng được ladder baseline và cận trên đã có, và trả lời câu hỏi mà SMEC §8 tr.14 để ngỏ về chi phí đồng bộ khi chuyển state giữa các trạm.

Thứ tự hai tuần đề xuất (chưa chạy gì, chờ tác giả duyệt).
1. Ngày 1–2, đóng bài toán hiện tại bằng bằng chứng. Tính (overhead cố định + thời gian theo MB × state + phần dirty còn lại) chia 100 ms từ calibration EdgeWarp, cho mọi regime. Có thể chạy oracle và cận trên ở góc khó nhất (deadline 100 ms, 5,4 MB, 1 Gb/s, 60 km/h) với ít nhất 10 seed. Kết thúc khi có ghi chú đóng nửa trang. Nếu một góc vượt 10% tương đối thì ghi góc đó làm điểm vận hành cho A.
2. Ngày 3–4, đo phía edge thật. Đo độ trễ GPU P50/P99 theo số luồng đồng thời (YOLOv8 trên khung hình MOT/BDD) và thời gian chuyển 0,46–5,4 MB thật giữa hai VM. Kết thúc khi có một hình với các đường 100/150 ms và số luồng mà P99 vượt mỗi đường.
3. Ngày 5–8, kiểm rẻ cho A với ngưỡng dừng viết trước. Dựng mô hình mức sự kiện nhiều người dùng, radio lấy mẫu từ mô hình slot, GPU dùng thời gian đo, link chung. Chạy đủ ladder gồm luật ngưỡng tải tĩnh đã tune. Kết thúc khi có bản đồ khoảng cách cận trên so với luật tĩnh tốt nhất theo số người, tải đích, kích thước state và tốc độ link.
4. Ngày 9–10, nếu A qua thì viết một trang bài toán theo 9 cổng trong skill mới, đọc MOSE và tài liệu đặt dịch vụ khi di động. Nếu A trượt thì chạy kiểm rẻ của D và C.
5. Ngày 11–14, khung đánh giá cho hướng sống sót, gồm hai VM làm hai site, client giả lập replay trace radio, suy luận thật và chuyển state thật.

## 7. Tác giả cần quyết
1. Chọn phương án (A, B, C, D, E hoặc khác).
2. Mô hình sở hữu. RAN và edge cùng một nhà mạng hay tách (SMEC coi tách là ràng buộc chính).
3. Mức venue. Thư IEEE hoặc transactions thì mô hình hiệu chỉnh cộng edge thật là đủ. Nhắm NSDI hay MobiSys thì thiếu đường radio thật vẫn là điểm yếu.
4. Có điện thoại 5G và muốn đo thực địa không (cần log serving cell để biết lúc handover).
5. Có cho chạy bước 1 (đóng bài toán cũ, cần chạy lại oracle trên GCP với seed mới) hay chỉ viết ghi chú đóng từ dữ liệu pilot đã có.

## 8. Skill mới
`~/research-skills/skills/tai-paper/10_system_problem.md`, gồm 9 cổng có điều kiện kết thúc, quy tắc "khó ở chỗ cần, đơn giản ở chỗ không cần", bậc hệ thống thực nghiệm khi không có SDR, baseline, thứ tự đánh giá, anti-pattern và red flag. SKILL.md đã thêm dòng vào bảng giai đoạn. `09_method_loop.md` thêm một dòng yêu cầu qua cổng của file 10 trước. Chưa commit repo skill (repo này còn thay đổi chưa commit từ 08/12).

## 9. Hạn chế
Thứ nhất, cả ba agent chỉ đọc năm bài, nên quy luật mang thiên lệch của NSDI và MobiSys. Bài trong nhóm IEEE letters và transactions có chuẩn thực nghiệm khác. Thứ hai, Claude kiểm khoảng 20 trích dẫn, không kiểm toàn bộ. Thứ ba, kết quả tra handover của srsRAN và OAI là tra tài liệu, chưa chạy thử. Cuối cùng, chưa tra tài liệu ngoài năm bài cho phương án A (đặt dịch vụ theo tải khi di động, MOSE).
