**Người soạn** Claude, 09/12/2026, theo ủy quyền chọn hướng của tác giả. Bản nháp trước decision run. Tác giả chưa đọc.

# Hướng duy nhất cho Paper 3 (vùng RAN–MEC)

## 1. Ba cách chấm độc lập

Bộ tiêu chí K1 tới K7 ở [PLAN.md](PLAN.md). Claude khóa quan điểm trước khi đọc hai agent ([CLAUDE_VIEW.md](CLAUDE_VIEW.md), hash trong `logs/claude_view.sha256`).

| Hướng | Claude (sau phụ lục 10:01) | Codex D | Gemini D |
|---|---:|---:|---:|
| A scheduler biết cutover | 18, đỏ K5 | 16, đỏ K5 | 17, đỏ K5 |
| B migration state gắn handover | 22 | 25 | 22, đỏ K5 |
| C codec qua cutover | 18 | 20 | 18, đỏ K5 |
| D RAN và compute theo SLO | 25 | 25 | 28 |
| E nhiều migration chung đường | 19 | 17 | 29, xếp đầu |
| F cutover bảo trì | 16, đỏ K5 | 13, đỏ K5 | 17, đỏ K5 |
| G, H (Gemini thêm) | | | 24, 23 đỏ K3 |

Nguồn [D_codex/SCORES.csv](D_codex/SCORES.csv), [D_gemini/gemini_out.md](D_gemini/gemini_out.md) mục 1.2. Codex xếp B bằng D rồi ưu tiên K3 (B 5, D 2). Gemini đánh đỏ B vì cấu hình tĩnh giữ HO đã sát oracle tất định và đề xuất E (KV-cache nhiều UE). D không được chọn vì cả ba agent chấm K3 thấp (2, 2 và 3), thiếu dữ liệu đối chứng ghép cặp cho quyết định thay thế.

## 2. Kiểm tiền đề của E trước khi chọn

Codex chạy E_PREMISE theo quy tắc Claude khóa lúc 10:51, trước khi lưới chạy ([E_premise/DECISION_LOCK.md](E_premise/DECISION_LOCK.md)). Kết quả **PREMISE FAILS** ([E_premise/REPORT.md](E_premise/REPORT.md), [verdict.json](E_premise/results/verdict.json)).

- BEST trong các policy cài được nằm trong 5 điểm SLO của oracle ở 148/192 cell có nguồn.
- Ở 10 Gb/s có 0/24 cell để oracle vượt ngưỡng, ở 25 Gb/s cũng 0/24.
- Detour P0 (giữ inference ở nguồn) đạt cả hai ngưỡng ở 21.600/21.600 lượt UE. Chi phí detour là giả định của mô hình.
- Trong 5,44 điểm SLO giữa BEST và oracle, 4,65 điểm đến từ biết trước thời điểm và đích, chỉ 0,79 điểm còn lại cho thuật toán cấp phát.
- Kiểm nguồn cho thấy ctHO (IEEE TVT 2026, DOI 10.1109/TVT.2026.3743902) và ImpactHO đã là bài nhiều UE, nên chỗ trống Gemini nêu hẹp hơn mô tả.

Vì vậy E bị loại theo quy tắc khóa trước. Claude chọn **B**.

## 3. Thang baseline của B, từ dễ tới khó

Cách xếp theo khảo sát Gemini 24 bài ([S_gemini/gemini_out.md](S_gemini/gemini_out.md)) với mẫu thường gặp là tầm thường, cổ điển, ablation, một tới hai phương pháp công bố, rồi cận trên. Ba phương pháp mới nhất (CSM, EdgeWarp, ReSync) chưa có bài sau nào dùng làm baseline, nên tiêu chí công bằng với chúng là venue có phản biện và cài đúng theo bài gốc.

| Giai đoạn | Bậc | Nguồn |
|---|---|---|
| 1 | L0 không di trú, L1 reactive cold ("follow me"), L2 reactive pre-copy | Cơ chế chuẩn, MOSE §III, EdgeWarp Table 4 |
| 2 | L3 MOSE | IEEE TNSM 2025, DOI 10.1109/TNSM.2025.3579051 |
| 3 | L4 EdgeWarp, ablation L1-ew | ACM/IEEE SEC 2025, DOI 10.1145/3769102.3770610 |
| 4 | L5 ReSync-slot, CSM là độ nhạy | IEEE TMC 2026, DOI 10.1109/TMC.2026.3716750 |
| Tham chiếu | REF tĩnh (họ S_WAIT_P, có REF-timer) | Không phải baseline công bố |
| Cận trên | Oracle copy-based có cận chứng nhận, oracle mở rộng gồm L5 | Định nghĩa trong [ladder/ARMS.md](ladder/ARMS.md) |

## 4. Kết quả pilot v3 (2 seed pilot, chưa phải decision run)

Pilot sau khi sửa 1 CRITICAL và 7 MAJOR của review độc lập ([V_ladder/FINDINGS.md](V_ladder/FINDINGS.md), [ladder/REPORT_FIX3.md](ladder/REPORT_FIX3.md)). W200, CarMap miền chính, 6 HO, 441 frame.

| Bậc | Có trọng số | Hint đúng | Hint sai |
|---|---:|---:|---:|
| L0 | 275 | 275 | 275 |
| L1 | 264 | 264 | 264 |
| L2 | 280 | 280 | 280 |
| L3 | 261 | 261 | 261 |
| L1-ew | 247 | 247 | 247 |
| L4 | 298,328 | 301 | 264 |
| REF-timer | 284,417 | 285 | 277 |
| Best published | 301,012 | 303 | 275 |
| Oracle menu | 309,787 | 310 | 307 |
| Cận trên | 309,858 | 310 | 308 |

Khoảng cách từ best published tới oracle là 8,775/6 frame/HO (khoảng 2% số frame) ở miền chính và 28,42/8 ở sensitivity. Nhánh hint sai có khoảng cách lớn nhất (L4 264 so với oracle 307), nhưng chỉ chiếm 23 tới 76 trên 1.000 lượt theo Fig. 9 của EdgeWarp.

Nguồn của headroom (pilot v1, [ladder/HEADROOM_SOURCES.md](ladder/HEADROOM_SOURCES.md)) gồm 8/18 frame do chọn cơ chế (ở lại nguồn hay di trú) và 10/18 do mốc radio. Một quy tắc đơn giản dùng thứ tự hint và A3 lấy lại 3/18.

## 5. Đánh giá hiện tại và việc còn lại

Lo ngại K5 của Gemini đứng một phần. Ở miền chính CarMap, khoảng cách còn lại nhỏ (khoảng 2% frame). Chỗ cho phương pháp nằm ở hai nơi. Thứ nhất là nhánh hint sai, nơi mọi bậc công bố rơi về Cold. Thứ hai là sensitivity (state lớn hơn, radio stress), nơi khoảng cách tới 3,55 frame/HO. Theo quy tắc của tác giả ngày 09/12, ngang bằng baseline mạnh nhất ở miền chính là chấp nhận được nếu có lợi thế khác đo được, ví dụ độ bền khi hint sai.

Còn chờ
1. Ghép L5 ReSync-slot vào code đã sửa (job L_MERGE đang chạy) và oracle mở rộng.
2. Decision run trên seed 88000–88019, panel `main_carmap` trước, `sensitivity` sau, trên GCP.
3. Chấm lại độc lập, Claude kiểm, rồi báo cáo giai đoạn có nhãn hướng.
