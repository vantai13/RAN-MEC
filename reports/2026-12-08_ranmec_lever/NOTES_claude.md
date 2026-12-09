# Ghi chú làm việc của Claude · vòng 1 kiểm đòn bẩy RAN-MEC · 08/12/2026

Ghi chú nội bộ trong lúc Codex hết giới hạn (12:38, mở lại 13:58). Số lấy từ file job A đã ghi trước khi dừng (`A_smec/decomposition.csv`, `A_smec/schedulers.csv`) và từ PDF SMEC (`~/papers/r2/prior/nsdi26-zhang-xiao-SMEC.pdf`). Claude chưa chấm lại độc lập các số này.

## Đòn bẩy thật có trong dữ liệu SMEC
- Tranh chấp RAN (cell busy) làm AR Dallas trượt SLO 100 ms ở 98,3% request (E2E p50 1.964 ms). SS Dallas busy trượt 100%.
- Tranh chấp compute làm AR trượt từ 3,0–5,1% (nostress) lên 39,7–54,9% (sm-60) ở cả ba thành phố. SS lên 69,4–76,0% ở cpu-40.
- Ba thành phố (Dallas, Nanjing, Seoul) cho cùng xu hướng, nên hiện tượng lặp lại trên ba mạng.

## Ai đã lấy đòn bẩy đó
- SMEC Fig. 9 (static) theo số job A đọc từ vector PDF: SLO-met trung bình hình học Default 11,91%, Tutti 17,63%, ARMA 11,26%, SMEC 94,5%. Dynamic (Fig. 13): 26,61 / 63,05 / 17,11 / 92,28%.
- Phần còn lại sau SMEC trong testbed của họ chỉ khoảng 3–10% miss theo app. Một hệ mới làm cùng việc (lập lịch theo deadline trong một cell, một edge server) không thể thêm +10 điểm so với SMEC trong điều kiện đó.

## Các vấn đề SMEC tự nêu là còn mở (§8, PDF tr. ~13)
1. Admission control khi kênh yếu: app LC kênh yếu chiếm gần hết tài nguyên mà vẫn trượt SLO, làm hại UE khác.
2. Tranh chấp downlink (SMEC chỉ lập lịch uplink).
3. Handover giữa các base station: phải chuyển cả state radio và state phiên edge giữa các site. Họ đề xuất replicate state chủ động, với câu hỏi mở về chi phí đồng bộ và tính nhất quán.
4. Đánh đổi công bằng và độ trễ với traffic best-effort.
5. BSR gộp nhiều request trong một chu kỳ báo cáo, nên chỉ lập lịch được theo nhóm request.
6. Ước lượng thời gian xử lý sai khi pipeline biến động (ví dụ render VR thích nghi).

## Hệ quả cho vòng 2
- Ứng viên phải đi vào vùng SMEC không phủ: nhiều site hoặc handover, nhiều edge server, kênh yếu, downlink, xử lý biến động.
- Mỗi ứng viên vẫn cần đủ bốn điều kiện: tăng từ +10 điểm so với baseline mạnh nhất (nay gồm cả kiểu SMEC), hai bộ dữ liệu thật, tham số có nguồn, prior gần nhất đã đọc.

## Quan điểm ứng viên của Claude, khóa lúc khoảng 13:12 (giờ máy, trước khi chạy G3 lúc 13:13) trước khi đọc ý tưởng G3 hay Codex

Dữ kiện đã thấy thêm từ 13:00. Repo SMEC chỉ công bố dữ liệu đo thương mại §2, thư mục `results/` của testbed rỗng, không có log BSR/PRB/MCS. Bộ cloud gaming NSDI'25 cho phần mạng khoảng 25 ms trong tổng khoảng 137 ms. Bài ETRI VLM qua private 5G (arXiv 2611.37337) đo RTT khoảng 16 ms, lợi ích offload chủ yếu do compute và tải server. EdgeWarp Bảng 6 giảm miss CarMap từ 23–42% xuống 0%, TARMM giảm p95 RTT tới 44% khi handover. VERA là không gian cấu hình vBS cộng video trên chung CPU, ghi theo giây.

| Mã | Ứng viên | Quyết định | Dữ liệu thật khả dĩ | Rủi ro chính |
|---|---|---|---|---|
| K1 | Phục vụ VLM/LLM ở edge qua 5G có deadline TTFT, thời gian xử lý biến động mạnh (SMEC §8 mục 6, ARMA §9) | Admission, thứ tự GPU, độ phân giải ảnh theo tiến độ uplink và dự báo độ dài token | Trace LLM công khai (Azure, BurstGPT), trace uplink 5G (ULR-MC5G, Lumos5G), profile đo trên GPU | Mảng lập lịch phục vụ LLM rất đông. Uplink có thể nhỏ so với prefill trừ khi cell bận |
| K2 | Chọn server edge khi tranh chấp compute, có trạng thái RAN | Server nào cho mỗi request hoặc cửa sổ | SMEC (coi mức tranh chấp là server) | EWMA đơn giản có thể bắt gần hết lợi ích |
| K3 | Admission hoặc giảm chất lượng cho UE kênh yếu (SMEC §8 mục 1) | Bỏ hoặc giảm frame khi dự báo trễ vượt deadline | ULR-MC5G có latency uplink cùng KPI radio | Hiệu ứng nhiều UE không tái tạo được từ trace một UE |
| K4 | Handover gắn migration state | Thời điểm migration, giữ PRB | Trace mobility | EdgeWarp và TARMM đã phủ dày |
| K5 | Chia GPU giữa vRAN và suy luận edge | Phân GPU | Không có trace công khai | Cần stack Aerial, nặng |
| K6 | Chia CPU giữa vBS và dịch vụ edge (VERA) | Cấu hình CPU, MCS, bitrate | VERA | Chính VERA đã làm, dễ thành "bộ học tốt hơn" |

Dự đoán của tôi trước khi có A/B/C: K2 sẽ bị KILL vì EWMA gần oracle. K1 có cơ hội nhất về khoảng trống nhưng phải chứng minh radio thật sự có đòn bẩy trong vùng cell bận. K4 và K5 không nên đi tiếp ở vòng 2.

## Dự đoán của Claude cho R2_weakchannel, khóa lúc khoảng 14:04 (giờ máy, trước khi chạy R2 lúc 14:10)
G3 (Gemini) xếp ứng viên kênh yếu đứng đầu, trùng K3 của tôi. Tiền đề đã kiểm trên full text. SMEC §4.2 ưu tiên tối đa cho request đã trễ, §8 nêu quản lý RAN không xét kênh, §5.3 early drop chỉ ở edge. Zipper (NSDI 2024, tr. 843 và 847) admission theo session với bucket SNR và hợp đồng khoảng 5 phút, tự nói không đề xuất phương pháp admission mới.
Dự đoán: so với SMEC nguyên bản (P1) lợi ích sẽ rất lớn khi có UE kênh yếu, nhưng P3 (drop theo khả thi từng request) sẽ thu gần hết khoảng cách tới oracle. Tôi đoán kết quả là KILL hoặc NEEDS-WORK, trừ khi kênh biến động nhanh làm ước lượng tốc độ sai nhiều. P4 (admission theo session) sẽ thua P3 khi kênh thay đổi trong vài giây.

## Phương án dự phòng C2 của G3, kiểm tóm tắt lúc khoảng 14:25 (giờ máy)
Beaver (arXiv 2610.02522) chia GPU giữa vRAN có deadline và ML best effort, giữ p99.9 vRAN trong 1,5 ms và 74% throughput Llama-3.3-70B trên H200 với NVIDIA Aerial. Weaver (arXiv 2609.35276) dùng GPU thừa ở cell site để huấn luyện foundation model, thiết kế RAN trước. Cả hai coi phần AI là best effort, nên ô "suy luận edge có SLO cùng vRAN trên một GPU" chưa thấy trong hai tóm tắt (mức AI-A). Rào cản là thiết bị: cần Aerial trên GPU cỡ A100 hoặc H200, quota GCP hiện là một GPU L4 hoặc T4, A100 còn chờ duyệt. Chỉ đi hướng này khi R2 cho KILL và tác giả đồng ý về thiết bị.
