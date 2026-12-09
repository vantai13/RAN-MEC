**Provenance:** Gemini (Reviewer độc lập về thông điệp, narrative và góc nghiên cứu) | **Brief:** `gemini.md` (dựa trên gói dữ liệu Codex ngày 07/12/2026; không dùng tool hay dữ liệu ngoài).

### 1. Ba hướng phát triển IEEEtran 12 trang

1. **Idea 1 (Tốt nhất — Khuyến nghị chọn): Giao diện đường bao 64 byte kiểm trước cutover và giới hạn cấu trúc của bài toán cơ chế.**
   - *Đóng góp thực sự:* Định vị bài báo là nghiên cứu cơ chế về giao diện nén 6 record (64 byte) bảo đảm 0 duyệt sai trên FIFO, lý giải vì sao kết hợp cận burst tích lũy và đỉnh cục bộ (hybrid, split 2/4: **322/550**, 58,55%) vượt xa cận đỉnh từng slot (**38/550**, 6,91%, split 3/3) và tổng đoạn (**64/550**, 11,64%, split 3/3), đồng thời trung thực rằng mức hơn multi-bucket (**309/550**, 56,18%, split 2/4) chỉ là **+2,36 điểm phần trăm** (dưới ngưỡng 5 điểm) và split cố định 2/4 đã chạm trần lưới codec.
   - *Planned evidence:* Đã có đủ dữ liệu lõi (11.673 lịch FIFO vét cạn; tuning 324 ca/seed 71620261 đưa hybrid 3/3→2/4 từ 216 lên 233 và multi-bucket từ 212 lên 228; holdout 648 ca/seed 71620262 gồm 550 an toàn, 98 vi phạm @ 8 ms; trần phân bổ động trên 648 ca: hybrid tối đa 322/550, multi-bucket 313/550 hơn 309/550 đúng 4 ca hay +0,73 đpt; TCP loopback 12 case ID, 4.485+43 gói khớp 421 gói trễ). `[CẦN BẰNG CHỨNG MỚI]` Phân tích nguyên nhân **326/648** ca hybrid vẫn "chưa đủ căn cứ" và thử mở rộng ngoài 3 split/64 byte nếu muốn vượt trần 322/550.

2. **Idea 2: Đánh đổi an toàn tuyệt đối (0 duyệt sai) và chi phí "chưa đủ căn cứ" trên hai miền đo FIFO vs. LTE.**
   - *Đóng góp thực sự:* So sánh triết lý bảo toàn an toàn trên FIFO (0/98 vi phạm nhưng bỏ qua 326–339/648 ca với hybrid/multi-bucket) với bộ phân loại chấp nhận rủi ro trên EPA LTE 240 ca @ 20 ms (103 an toàn, 137 vi phạm: phase profile 4 ms đạt **103/103** và **10/137** duyệt sai; flat probe đạt **103/103** và **11/137**; KNN chỉ dùng thông tin kịch bản đạt **103/103** và **10/137**).
   - *Planned evidence:* `[CẦN BẰNG CHỨNG MỚI]` Đánh giá chi phí fallback khi từ chối 326/648 ca và chạy kiểm chứng liên miền thống nhất cùng SLO/kênh.

3. **Idea 3: Ranh giới đo lường khi chuyển từ FIFO trừu tượng sang LTE EPA/EVA và probe bão hòa.**
   - *Đóng góp thực sự:* Biến hai kết quả âm thành cảnh báo phương pháp luận: phase profile 4 ms tăng **0 điểm phần trăm** (dưới ngưỡng 5 điểm), và probe bão hòa giữ quá ít payload ở block ngắn (1 ms: **0%** EPA 0/96 & EVA 0/60; 4 ms: **1,03%** 0/96 EPA & **0,59%** 0/60 EVA) trước khi vượt cận ở 8–12 ms (**32,95%** 7/96 & **76,92%** 13/96 EPA; **33,51%** 11/60 & **76,60%** 12/60 EVA).
   - *Planned evidence:* `[CẦN BẰNG CHỨNG MỚI]` Thiết kế phép đo nối trực tiếp probe LTE với bộ kiểm tra đường bao trước cutover.

**Lựa chọn tốt nhất:** **Idea 1**, vì khớp tuyên bố "bản thảo nghiên cứu cơ chế", không che giấu kết quả dưới ngưỡng 5 điểm và sử dụng trọn vẹn bằng chứng hiện có để lấp đầy 12 trang mà không đòi hỏi xây lại hệ thống RAN mới.

### 2. Sắp xếp cấu trúc v2 theo mạch xuyên suốt

- **Introduction:** Đặt bài toán kiểm trước cutover giới hạn 64 byte với chuẩn đánh giá kép: giữ 0 duyệt sai trên FIFO (8 ms) và phân tách rõ biên giới khi đối chiếu LTE thực (20 ms).
- **System Model and Problem Formulation:** Mô hình hai miền edge/RAN, ngân sách 6 record/64 byte, ranh giới đồng hồ logic vs. fading. **Table 1:** Bản đồ thực nghiệm và mẫu số (11.673 lịch; 324 tuning; 648 holdout; 12 TCP case; 240 EPA; 96 EPA/60 EVA probe).
- **Proposed Solution:** Trình bày các codec (slot peak, segment sum, multi-bucket, hybrid burst+peak, hybrid tổng đoạn), phép đóng interval và quy tắc khóa split 2/4 trên 324 ca trước khi sinh tập đánh giá. **Figure 1:** Sơ đồ giao diện 64 byte (2/4) và luồng quyết định An toàn / Chưa đủ căn cứ.
- **Simulation Results and Discussion:**
  - **Table 2:** Bảng chính 648 ca @ 64 byte, 8 ms (550 an toàn, 98 vi phạm, đủ 5 codec cùng số ca chưa đủ căn cứ 610/584/339/326/326).
  - **Figure 2:** So sánh tuning (216→233; 212→228) và trần phân bổ động (hybrid 322/550; multi-bucket 313 vs. 309/550).
  - **Table 3 & Figure 3:** Kết quả kiểm TCP (4.485+43 gói, khớp 421 gói trễ đồng hồ logic), EPA 240 ca @ 20 ms (cùng mốc 8/12/25 ms chỉ có 0/31/109 ca đạt) và bảng cận payload probe bão hòa (1/4/8/12 ms). `[CẦN BẰNG CHỨNG MỚI]` Phân rã 326 ca chưa đủ căn cứ theo thông số burst/floor.
- **Conclusion:** Tổng kết vai trò cần thiết của cận burst tích lũy + đỉnh cục bộ, giới hạn của phân bổ động trong lưới 64 byte và điều kiện mở đánh giá RAN thực.

### 3. Năm chỗ v2 dễ overclaim / lẫn mô hình & câu tiếng Anh thay thế

1. **Thổi phồng chênh lệch hybrid vs. multi-bucket:** Không viết hybrid vượt trội đáng kể vì +2,36 đpt vẫn dưới ngưỡng 5 đpt.
   - *Replacement:* "On the 648-case holdout set (64 B, 8 ms SLO, 2/4 split), the hybrid envelope admits 322/550 safe cases (58.55%) versus 309/550 (56.18%) for multi-bucket—a +2.36 percentage-point difference below our pre-registered 5-point threshold."
2. **Nhầm trần phân bổ động thành thuật toán chạy thật:** Đây chỉ là oracle hậu kiểm trên 648 ca đã thấy qua 3 split (2/4, 3/3, 4/2).
   - *Replacement:* "Exhaustive post-hoc oracle selection across the 2/4, 3/3, and 4/2 splits (64 B, 648 seen FIFO cases) matches fixed 2/4 for hybrid (322/550) and adds 4 cases (+0.73 pp, 313 vs. 309/550) for multi-bucket, bounding codec-grid headroom rather than providing an online policy."
3. **Diễn giải quá mức kiểm chứng TCP:** Loopback khớp trên đồng hồ logic không chứng minh độ trễ mạng thực.
   - *Replacement:* "TCP loopback replay across 12 predefined case IDs (4,485 new-session and 43 backlog packets with sequence IDs) matches 421 delayed packets on the logical clock, verifying framing integrity rather than live radio-timing performance."
4. **Lẫn mô hình giữa FIFO (0/98 duyệt sai @ 8 ms) và LTE EPA (10–11/137 duyệt sai @ 20 ms):** Tuyệt đối tách hai ranh giới đo.
   - *Replacement:* "Zero false admissions (0/98 at 8 ms) apply strictly to the 648-case synthetic FIFO model; in the separate 240-case LTE EPA test (20 ms SLO), the 4 ms phase profile and flat probe each admit 103/103 safe cases with 10/137 and 11/137 false admissions, respectively."
5. **Gắn công dụng dự đoán cho phase profile hoặc saturated probe block ngắn:** Phase profile tăng 0 đpt (bằng KNN kịch bản), còn probe 1–4 ms gần như không giữ được payload.
   - *Replacement:* "In LTE EPA (240 cases, 20 ms), 4 ms phase profiling yields 0 pp true-admission gain over flat probing (both 103/103; 10/137 vs. 11/137 false admits, matched by scenario-only KNN), while saturated probing retains 0%–1.03% (EPA) and 0%–0.59% (EVA) payload at 1–4 ms before exceeding bounds in 7–13/96 (EPA) and 11–12/60 (EVA) blocks at 8–12 ms."
