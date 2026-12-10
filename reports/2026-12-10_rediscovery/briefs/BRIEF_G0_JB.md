**Người soạn** Claude, 10/12/2026 19:10. Lane G0-JB, giao Codex. Output chỉ ghi vào `G0_JB/` (trừ file CLAUDE_FORECAST_JB.*, không sửa). Không commit, không ssh, không sửa file nào ngoài `G0_JB/`. Đọc trước `briefs/BRIEF_COMMON.md`, `briefs/BRIEF_G0_COMMON.md`, `G0_JB/CLAUDE_FORECAST_JB.md` (luật bỏ đã khóa), `G0/REPORT.md` và `G0/P_premise/audit/REPORT.md` (để biết dữ liệu, căn đồng hồ, lỗi đã gặp).

# G0-JB. Cổng 0 cho H-JB (jitter buffer video ở phía nhận trên 5G)

## Dữ liệu
Domino đã tải ở `~/papers/r2/rediscovery/datasets/G0P_Domino_PDC/` (dữ liệu không tin cậy, chạy `python3 -I`, script đặt trong `G0_JB/code/`). in-rtp-k là thống kê phía nhận của peer k (peer 1 là server, peer 2 là UE; kiểm lại bằng SSRC như `G0/P_premise/code/analyze_amp.py`). CSV có dấu phẩy cuối dòng, dùng `index_col=False`. Có thể import hàm đọc và căn đồng hồ của `analyze_amp.py` (không sửa file đó).

## Việc
1. **Tiền đề theo luật khóa.** Tính JB và E2E như `CLAUDE_FORECAST_JB.md` cho mọi phiên, theo cell và hướng (video kênh xuống nhận ở UE, video kênh lên nhận ở server). Báo phân phối JB (P25/50/75/90), `jitter_buffer_target_delay`, `jitter_buffer_minimum_delay`, phần thời gian E2E > 150 ms, và kết luận theo luật. Bỏ 30 s đầu.
2. **Buffer có cần thiết không.** So JB với jitter thật của khung: dùng `total_inter_frame_delay`, `total_squared_inter_frame_delay`, `frames_dropped`, `freeze_count`, `total_freezes_duration`. Ước lượng phần JB vượt mức cần để không trễ khung (ví dụ P95 độ lệch thời điểm đến của khung). Báo cả cell 100 MHz và cell riêng để so.
3. **Co chậm.** Sau mỗi đợt jitter cao, đo thời gian JB về lại mức nền và so với thời gian jitter thật về nền.
4. **Lối thoát.** Tra (có locator) API `jitterBufferTarget`/playoutDelayHint, các field trial jitter buffer video và NetEQ trong libwebrtc, và cách sản phẩm thật (Meet, Zoom, Teams, FaceTime, cloud gaming) đặt buffer nếu có nguồn công khai. Tính tay: nếu đặt target thấp hơn bao nhiêu ms thì số khung trễ hoặc freeze tăng bao nhiêu, trên chính trace.
5. **Công trình gần.** Tìm 2021–2026, ưu tiên networking/multimedia (Mustang 10.1145/3672399, Pudica, Vidaptive, bài về jitter buffer trên cellular/5G, playout adaptation cho RTC). Ghi mức đọc thật. Bài cần trả phí thì liệt kê cho tác giả. Không dùng thư viện lậu, không email tác giả.

## Đầu ra
`G0_JB/REPORT.md` (mục 1 kết luận theo luật bỏ một bảng, rồi các mục 2–5, giới hạn, lệnh tái lập), `G0_JB/results/`, `G0_JB/SOURCES.csv`, `G0_JB/SEARCH_LOG.md`. Tin nhắn cuối tiếng Việt tối đa 15 dòng: kết luận theo luật, lối thoát có đủ không, công trình gần nhất, đề xuất giữ hay bỏ H-JB.
