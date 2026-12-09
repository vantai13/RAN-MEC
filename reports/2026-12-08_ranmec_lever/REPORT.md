# Báo cáo giai đoạn vòng 1 · Tìm đòn bẩy RAN-MEC sau Paper 3 (08/12/2026)

Người làm: Claude điều phối và kiểm. Codex làm brief A, B, C (laptop, mức thường sau khi tắt Fast). Gemini Neon làm G1, G2, G3. Một subagent Claude kiểm Paper 3. Thời gian thực từ 12:28 (giờ tạo brief) đến khoảng 14:20, trong đó Codex hết quota từ 12:38 đến 14:00. Không dùng GCP.

Nhãn hướng đi ỔN (sàng lọc). Chưa có ứng viên nào đạt đủ bốn điều kiện. Hai hướng bị loại bằng số, một ứng viên có tiền đề đã kiểm trên full text đang vào phép thử loại R2.

## 1. Mục tiêu giai đoạn
Tìm một RQ dạng hệ thống trong vùng RAN-MEC có thể đạt bốn điều kiện tác giả đặt (tăng từ 10 điểm trên hai bộ dữ liệu thật, tham số có nguồn, oracle thắng mọi chính sách đơn giản, đã đọc prior gần nhất). Song song, kiểm lại Paper 3 từ đầu bằng một agent độc lập.

## 2. Đã làm gì
- Kiểm Paper 3 bằng subagent Claude, kết quả ở [AUDIT_paper3/AUDIT_REPORT.md](AUDIT_paper3/AUDIT_REPORT.md), phần Claude kiểm lại ở [AUDIT_paper3/CLAUDE_CHECK.md](AUDIT_paper3/CLAUDE_CHECK.md).
- Brief A kiểm đòn bẩy trên dữ liệu đo thương mại của SMEC, kết quả ở [A_smec/REPORT.md](A_smec/REPORT.md). Lệnh tái lập ghi trong báo cáo.
- Brief B tìm bộ dữ liệu thứ hai, kết quả ở [B_datasets/REPORT.md](B_datasets/REPORT.md) và [B_datasets/DATASETS.md](B_datasets/DATASETS.md).
- Brief C ước lượng độ lớn đòn bẩy trên giấy có nguồn, kết quả ở [C_levers/REPORT.md](C_levers/REPORT.md) và [C_levers/LEVERS.md](C_levers/LEVERS.md).
- Gemini G1 lập bảng 30 hệ thống RAN-edge ([ws_G1_lit/REPORT.md](ws_G1_lit/REPORT.md)), G2 tìm thành phần có thể đưa vào ([ws_G2_components/REPORT.md](ws_G2_components/REPORT.md)), G3 sinh ý tưởng độc lập và tự loại ([ws_G3_ideas/REPORT.md](ws_G3_ideas/REPORT.md)).
- Claude ghi khóa quan điểm ứng viên trước khi đọc G3 và dự đoán trước khi chạy R2 ([NOTES_claude.md](NOTES_claude.md)), kiểm prior gần nhất cho ứng viên kênh yếu ([R2_prior_check_weakchannel.md](R2_prior_check_weakchannel.md)), viết brief R2 ([briefs/R2_weakchannel.md](briefs/R2_weakchannel.md)) và brief kiểm độc lập job A ([briefs/RV_A.md](briefs/RV_A.md)).

## 3. Kết quả chính
Mọi số dưới đây là exploratory.

### 3.1 Paper 3
Toán đúng như phát biểu. Subagent cài lại certificate và oracle, khớp 672/672 cận, 30 số lần về raw không lệch, Bảng I khớp 56/56 ô. Cơ chế chính không có lợi. Ở EPA, receiver rule đạt 86/162 ca so với 87 của incumbent, mốc cố định 332 ms đạt 92 ca với 0 đảo nhãn ở cả ba lớp và ít hơn 868 miss. Claude đã kiểm lại các số này trong `rescore_receiver.json`. Phần lợi ích đến từ hai hành vi của scheduler RR trong ns-3 (bỏ phí 2 PRB do phép chia nguyên 50/3 ở dòng 437 mã gốc, chia RBG đều bất kể buffer nên UE cạnh tranh chỉ dùng 48,2% TBS được cấp) và tải đặt sát dung lượng (0,965 ở rate 4). Trong 324 ca có 216 ca trùng byte ở mọi arm. Nhãn TỆ cho claim hiệu quả, ỔN cho phần toán.

### 3.2 Đòn bẩy thật và ai đã lấy
Dữ liệu SMEC đo thương mại ở ba thành phố cho hai nguồn miss. Cell bận làm AR trượt 100 ms ở 98,3% frame. Tranh chấp GPU làm AR trượt từ 3,0 đến 5,1% lên 39,7 đến 54,9%. SMEC (NSDI 2026) đã lấy phần lập lịch chung trong một cell và một server, SLO-met trung bình hình học 94,5% so với 11,91% của default (đọc từ Hình 9). Một hệ làm cùng việc không còn chỗ thêm 10 điểm. Repo SMEC chỉ công bố dữ liệu đo thương mại, thư mục kết quả testbed rỗng, không có log BSR, PRB hay MCS.

### 3.3 Kết quả theo quyết định
| Quyết định | Số chính | Trạng thái |
|---|---|---|
| Chọn replica edge theo cửa sổ (K2) | Tối đa +5,59 điểm ở cửa sổ 1 s, +2,56 điểm ở 5 s so với chính sách đơn giản tốt nhất | KILL, đúng dự đoán đã khóa |
| Chọn replica theo từng request | +17,33 điểm, CI 95% từ 15,11 đến 19,12, chỉ là cận lạc quan vì lấy min của hai lượt rút độc lập. RV-A thấy số này nhạy với giả định 60 fps khi dựng lại thời điểm frame. Với 30 fps còn +10,17 điểm, và cửa sổ 1 s còn +0,10 điểm | Không thực hiện được, cần dữ liệu đồng thời hai replica |
| Chọn scheduler theo loại workload | SMEC cố định đã bằng oracle ở 6/6 ô | KILL |
| VLM hoặc LLM ở edge qua 5G (K1, G3 C7) | Bài ETRI (arXiv 2611.37337) đo RTT khoảng 16 ms, RRC thêm 2,3 điểm, luật ngưỡng tải đơn giản ngang PPO | Bỏ |
| Handover gắn migration (K4) | EdgeWarp Bảng 6 giảm miss CarMap từ 23 đến 42% xuống 0%, TARMM giảm p95 tới 44% | Bỏ vì prior phủ dày |
| Admission hoặc giảm chất lượng từng request cho UE kênh yếu (K3, G3 C1) | Tiền đề đã kiểm trên full text, chưa có số | Đang thử ở R2 |

Kiểm độc lập job A (RV-A, Codex read-only, [RV_A/codex_last.md](RV_A/codex_last.md)) cho MATCH ở phép ghép client và server (276.456 frame, 0 network âm), ba dòng phân rã, sáu giá trị đọc từ Hình 9 và 13, hai cặp headroom, các nhãn theo ngưỡng 10 điểm và tái lập 12/12 đầu ra khớp từng byte. Không nhãn nào đổi. Hai điểm yếu được ghi lại. Attribution của hai ca Dallas busy phụ thuộc stream được ghép, chênh tới 22 đến 28 điểm, nên báo cáo A để trống là đúng. EWMA nhận sớm 68 phản hồi do sai số dấu phẩy động, chỉ đổi gap tối đa 0,0122 điểm. Claude kiểm cuối hai số (AR Dallas sm-60 trượt 3.110/7.103, SS Dallas cửa sổ 1 s 5.889 so với 5.377 trên 9.273) trong `decomposition.csv` và `headroom.csv`, đều khớp.

### 3.4 Độ lớn đòn bẩy trên giấy (job C)
6/9 quyết định đạt mức LEVER trong ít nhất một điều kiện. Lớn nhất là đổi cấu hình DNN (ARMA, khoảng 95 đến 115 ms p95 trên deadline 150 ms), sau đó là điều khiển chung bitrate, DNN và lịch RAN/GPU (54,99 ms), chia GPU (17,3 đến 27,9 ms trên dữ liệu SMEC). Ưu tiên downlink và placement theo cell chỉ ở mức WEAK. Phần lớn các đòn bẩy lớn đã có hệ thống sở hữu (ARMA, SMEC, Orion).

### 3.5 Dữ liệu (job B)
Không tìm được bộ công khai nào cho phép đánh giá một quyết định thay thế trên cùng request. Các bộ đã tải (cloud gaming NSDI 2025, VERA, WolfLatency, DAUS 2026) chỉ đo một cấu hình hoặc chỉ đo một phía. Điều kiện "hai bộ dữ liệu thật" vì vậy chỉ đạt được theo kiểu replay, ghép thành phần đo thật (kênh, compute) bằng một mô hình.

### 3.6 Ứng viên còn lại
SMEC §4.2 ưu tiên tối đa cho request đã trễ, §8 nói quản lý RAN không xét kênh và nêu admission cho kênh yếu là vấn đề mở, §5.3 chỉ early drop ở edge server. Zipper (NSDI 2024, tr. 843 và 847) và O-JARA (arXiv 2612.07056) chỉ admission theo session hoặc lớp dịch vụ. Trong các nguồn đã đọc, quyết định cấp từng request theo chi phí PRB tức thời chưa được xác nhận là đã có. Đây không phải kết luận novelty.

## 4. Vấn đề gặp phải và cách xử lý
| Vấn đề | Nguyên nhân | Đã sửa thế nào | Kết quả |
|---|---|---|---|
| Codex Fast tốn quota nhanh | `service_tier` priority | Đổi sang `default`, giữ bản sao cấu hình cũ | Chạy lại ở mức thường |
| Codex hết quota lúc 12:38 | Tài khoản mới đăng nhập gần cạn | Viết script chạy lại và waiter thăm dò, Claude làm phần phân tích trong lúc chờ | Ba job chạy lại lúc 14:00 và xong |
| Gemini không ghi được file | Chế độ plan từ chối công cụ, cờ bỏ qua quyền bị bộ lọc tự động chặn | Dùng chế độ mặc định với danh sách quyền riêng cho từng workspace | G1, G2, G3 chạy xong |
| Kiểm arXiv báo không tìm thấy | Dùng http và regex bắt nhầm tiêu đề feed | Đổi sang https, regex theo thẻ entry | 17/17 ID đã kiểm là có thật |
| Lệnh dừng tiến trình tự kết thúc shell của Claude | `pkill -f` khớp chính lệnh đang chạy | Chỉ dừng theo PID | Không mất dữ liệu |
| Giờ ghi trong tin nhắn và ghi chú lệch khoảng 30 phút | Claude ước lượng giờ, không đọc đồng hồ | Sửa theo mtime của file và lệnh `date` | Thứ tự khóa trước khi chạy vẫn đúng |
| Gemini viết TARMM để ngỏ lập lịch compute ở Hình 20 | Suy diễn từ hình phân rã độ trễ | Claude đọc full text, ghi lại là suy diễn | Không dùng claim đó |

## 5. Cải thiện đã thử
Chưa có kết quả xấu cần cứu trong vòng này. Các KILL của job A giữ nguyên.

## 6. Đánh giá
- Nhãn ỔN cho vòng sàng lọc. Dự đoán đã khóa đúng ở K2 (KILL). Dự đoán cho R2 chưa có kết quả.
- Vẫn khớp câu hỏi lõi của tác giả (hệ thống trong vùng RAN-MEC, có kết quả thật). Chưa đổi vùng.
- Rủi ro lớn nhất là dữ liệu. Muốn đạt điều kiện hai bộ dữ liệu thật cho một quyết định RAN, cần replay từ trace kênh thật hoặc tự dựng testbed srsRAN với RF ảo (nhóm SMEC đã công bố đủ mã).

## 7. Bài học cho lần sau
- Trước khi viết brief dựa trên một repo dữ liệu, kiểm repo thật sự có những log nào. Repo SMEC không có log testbed nên câu hỏi về scheduler chỉ trả lời được từ hình.
- Mọi "vấn đề còn mở" Gemini nêu phải đối chiếu full text, vì có câu là suy diễn từ hình.
- Ghi giờ bằng lệnh `date` hoặc mtime, không ước lượng.
- Dừng tiến trình theo PID, không dùng `pkill -f`.

## 8. Việc tiếp theo
- R2 (Codex) đang chạy. Luật KEEP, NEEDS-WORK, KILL đã chốt trong brief trước khi chạy.
- Nếu R2 cho KEEP: dò forward citation của SMEC và Zipper kỹ hơn, đọc Tutti, ARMA, EdgeRIC ở góc admission, xác nhận một lần trên trace chưa dùng, rồi viết RQ một câu kèm bảng bằng chứng.
- Nếu R2 cho KILL: các lựa chọn còn lại là G3 C2 (chia GPU giữa vRAN và suy luận edge có SLO) và tự dựng testbed srsRAN với RF ảo để có dữ liệu. Việc chọn thuộc về tác giả nếu cần rời vùng hoặc cần thiết bị.

## 9. Đọc lại nhanh
Vòng 1 loại chọn replica và chọn scheduler bằng số trên dữ liệu SMEC, bỏ hướng VLM và handover vì prior. Ứng viên duy nhất còn sống là admission theo chi phí PRB từng request cho UE kênh yếu, đang thử ở R2. Mở [NOTES_claude.md](NOTES_claude.md) trước, rồi [R2_weakchannel/REPORT.md](R2_weakchannel/REPORT.md) khi có. Tái lập job A bằng lệnh trong [A_smec/REPORT.md](A_smec/REPORT.md).
