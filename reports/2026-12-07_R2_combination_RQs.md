# Báo cáo giai đoạn: tìm 3 RQ ghép chủ đề vòng 2 (07/12/2026)

Người phụ trách: Doan Van Tai. Điều phối: Claude. Thực hiện: Claude, Codex, Gemini Neon (agy).

## Mục tiêu
Mở rộng hướng sau SMR/safe_te: không chỉ "sai số twin", thêm edge computing và 6G như vùng mở rộng (không phải trọng tâm), dùng thư viện trong máy trước,
làm theo cách cũ ở `~/brainstorm_idea` (bảng so sánh → gap ghép vùng → đồng thuận → kiểm novelty/khả thi → chấm) để ra 3 RQ GHÉP chủ đề cho tác giả chọn.

## Đã làm
1. Bảng R2: 218 bài × D1–D16 + E1–E10, vùng A/B/C/W/X/L + E/G6/T mới; văn bản PDF theo trang để tự kiểm trích dẫn (`gap_r2/inputs/`).
2. Vòng gap ghép vùng: Claude (khóa sha trước), Codex, Gemini Neon mỗi bên 5 gap (`gap_r2/{claude,codex,neon}/`). Trích dẫn kiểm bằng `tools/qcheck.py`:
   20/20, 16/16, 19/20 (1 trích có thật nhưng bị cột chen khi trích văn bản).
3. Đồng thuận (`gap_r2/DECISION.md`): 3 cụm được cả ba bên đề xuất (K1 di trú/đặt dịch vụ trên WAN edge, K2 kiểm thay đổi theo hiệu năng, K3 LLM + KV +
   mạng); K4 chẩn đoán đa thiết bị 2/3 làm dự phòng; K5 (TE an toàn bằng world model) bị loại vì gần F1.
4. Kiểm novelty + khả thi (`final_check/{A,B,C}/`, Codex có mạng): 35/33/14 bản ghi, 22/18/14 PDF (lưu `~/papers/r2/final_check/`). Cả ba GO-thu-hẹp.
5. Thẻ RQ (`eval_v2/RQ_CARDS.md`) và chấm độc lập 8 mục /40 (`eval_v2/{claude,codex,neon}.md`, tổng hợp `eval_v2/SYNTHESIS.md`).

## Kết quả
| RQ | Ghép | Kết luận kiểm | Điểm C/Cx/N | Tổng /120 |
|---|---|---|---|---:|
| RQ-B twin lai kiểm rollout OSPF theo vi phạm p99/loss chỉ xảy ra lúc chuyển tiếp | emulation NOS × GNN data plane × leo thang hiệu chuẩn | GO-thu-hẹp; Jingubang (NSDI'24), Aether, SafeSliceTwin đã phủ phần rộng | 25/30/30 | **85** |
| RQ-A lập kế hoạch đích + pacing + cutover di trú theo p99 dịch vụ khác cùng WAN | edge × mô hình hàng đợi/học × twin what-if | GO-thu-hẹp có điều kiện; MoDEMS (JSAC'23), He et al. (TMC'24), COSCO, PhyARS phủ một phần | 24/32/22 | **78** |
| RQ-C đồng điều khiển site + chế độ KV + đường/tốc độ luồng KV trên metro WAN | LLM serving × TE × edge | GO-thu-hẹp nhưng rất đông (GORGO, SkyWalker, Janus, ARK…); hòa vốn kéo KV ≈ 13,5–14,1 Gbps (H100 TP8) | 21/26/17 | **64** |

Nhãn: RQ-B **ỔN** (có điều kiện phép thử), RQ-A **ỔN/HẸP**, RQ-C **TỆ** (bỏ).

## Vấn đề gặp và cách xử lý
- Lần đầu Claude ra 3 đề tài một vùng (R1–R3) → tác giả sửa: RQ phải GHÉP chủ đề, E/6G chỉ để mở rộng. Đã đọc lại cách cũ ở `~/brainstorm_idea` và làm lại
  toàn bộ vòng gap theo khuôn ghép vùng. Thẻ R1–R3 và các chấm cũ trong `eval/` giữ lại, đánh dấu bị thay thế.
- Chờ nhầm PID của `setsid` (thoát ngay) → chờ PID thật lấy bằng `pgrep`.
- `pkill -f` khớp chính shell đang chạy → kill theo PID.
- Văn bản PDF bị cột chen làm kiểm trích dẫn báo sai → thêm bước kiểm lại bằng `pdftotext` theo trang trong `qcheck.py`.
- Codex hết credit sau khi ghi xong file chấm → các bước sau Claude làm; ghi rõ trong tổng hợp.

## Bài học
- Ba bên hội tụ mạnh (3 cụm đều 3/3) nhưng kiểm prior cho thấy các giao vùng DT × edge × LLM đã đông trong 2025–2026; ô trống trong bảng 218 bài không đồng
  nghĩa khoảng trống thật (ví dụ GNN × edge = 0/19 trong bảng, nhưng LQ-GNN TPDS 2025 đã có).
- Hai RQ còn lại đều có rủi ro hiệu ứng ≈ 0 so với baseline mạnh (fluid có backlog; adaptive pacing/LEDBAT++), đúng loại bẫy của SMR. Phải chạy phép thử giết
  trước thiết kế (khớp quy tắc "premise before proposal").
- Kiểm trích dẫn tự động bắt lỗi trang của cả ba bên; nên giữ bước này cho mọi vòng.

## Bước tiếp theo
1. Tác giả chọn RQ-A hoặc RQ-B (hoặc yêu cầu thay RQ-C bằng K4).
2. Chạy phép thử giết ≤ 1 ngày của RQ đã chọn (ngưỡng ghi ở `eval_v2/SYNTHESIS.md`), khóa ngưỡng trước khi chạy. Codex hết credit nên Claude sẽ code/chạy
   nếu tác giả đồng ý.
3. Nếu chọn RQ-A: tác giả tải qua thư viện ReSync (TMC 2026, 10.1109/TMC.2026.3716750) và PhyARS (IoT-J 2026, 10.1109/JIOT.2026.3728793). RQ-B không có bài
   paywall bắt buộc.

## Đọc lại sau một tháng
Vòng 2 dùng bảng 218 bài và ba agent để tìm 3 RQ ghép vùng. Cả ba sống sót ở dạng thu hẹp; RQ-B (twin lai kiểm rollout OSPF theo vi phạm hiệu năng lúc
chuyển tiếp) được hai bên chọn, RQ-A (di trú có dự báo tranh chấp WAN) dự phòng, RQ-C bỏ. Không RQ nào mạnh sẵn; giá trị phụ thuộc vào phép thử giết một
ngày so với baseline fluid/adaptive pacing.
