# Báo cáo giai đoạn P3-E2: hiện tượng thật hay do tham chiếu và thước đo? (11/12/2026)

**Người làm.** Claude điều phối, kiểm số và viết báo cáo, theo ủy quyền của tác giả: "oke tôi giao cho bạn toàn quuyêfn, tiếp tục thực hiện đi". Các lane do agent chạy:
- Codex: X1, X2, K1 và hai review độc lập R6, R7;
- Gemini Neon xhigh: G2.

Brief của từng lane nằm trong `briefs/`. Tác giả chưa đọc báo cáo này.

**Thời gian:** 11:21–13:25. Codex hết credit lúc 12:09; chạy lại lúc 12:59 sau khi tác giả nạp credit.

**Máy:**
- GCP n2-highcpu-32 từ 11:32 đến 12:01, 38.804 CPU-s (X1). VM đã về `n2-custom-12-49152`, TERMINATED.
- Laptop: dưới 1.000 CPU-s cho mọi lane.
- Không dùng Colab hay Kaggle.

**Trạng thái bằng chứng.** E2 (cơ chế), trong mô phỏng, đã có review độc lập. Kết quả là âm:
- 2/4 ứng viên mô phỏng là artifact của bộ mô phỏng (M2, M5);
- 2/4 còn lại là kiến thức hàng đợi sách giáo khoa và đã có lối thoát đơn giản (M1, M3);
- 4/4 quan sát trên dữ liệu thật đã được báo cáo, đầy đủ hoặc một phần (R1–R4).

## 1. Mục tiêu giai đoạn
**Câu hỏi** (UNCONFIRMED, [PLAN.md](PLAN.md)): các ứng viên của vòng khám phá có còn đứng không, khi:
- bộ mô phỏng tham chiếu R-slot dùng HARQ chuẩn và GPU bỏ frame quá hạn như inference server thật;
- thước đo cho chất lượng có giá trị;
- và có ai đã báo cáo chúng chưa?

**Quyết định mà kết quả có thể đổi:** làm cơ chế sâu hơn trên một ứng viên, hay dừng nguồn bằng chứng này.

## 2. Đã làm gì
| Lane | Nội dung | Review | Đầu ra |
|---|---|---|---|
| G2 | Gemini phản biện độc lập 8 ứng viên và bộ mô phỏng; không thấy dự báo hay brief của Claude | Claude kiểm lỗi slot S trong code | [CRITIQUE](G2/CRITIQUE.md), [kiểm](G2/CLAUDE_CHECK.md) |
| X1 | R-slot v2 với cờ H (16/8 HARQ process, tối đa 4 lần phát lại, BLER 0,1 mỗi lần phát, phát lại thích nghi) và cờ S (GPU bỏ frame quá tuổi deadline, theo Triton REJECT và SMEC §5.3). Tắt hai cờ thì tái tạo đúng từng byte. Chạy lại 147 ô D3c, hai ca đổi chiều × 3 độ dài × 6 mức tải GPU, và 1.024 Sobol ở 16 s | R6: 535 số khớp, 0 sai khác; replay H/S 160/160 vector | [REPORT](X1/REPORT.md), [R6](R6/REVIEW.md) |
| X2 | Chấm lại trên dữ liệu đã lưu, không chạy mô phỏng mới: (a) thước đo cũ có suy biến không; (b) thước đo SLO (mức cao nhất có miss ≤ q); (c) lối thoát Q1 (thêm hàng đợi radio, kiểm trung bình) và Q2 (thêm kiểm P95). Chấm trên v1, rồi trên v2 | R7: khớp 13.840 nhãn và 62.316 quyết định; một chỗ đảo số trong bảng gaming | [REPORT](X2/REPORT.md), [R7](R7/REVIEW.md) |
| K1 | Kiểm "đã biết" cho 8 ứng viên (43 nguồn, 37 PDF), cùng hai dữ kiện hiệu chỉnh (mất gói UL thương mại; cách inference server xử lý quá tải) | R7: 21 cặp, 15 đúng, 5 sai vị trí trích, 1 sai nội dung; giữ cả 8 nhãn | [KNOWN_E2](K1/KNOWN_E2.md), [R7](R7/REVIEW.md) |

Claude tự kiểm từ file gốc:
- lỗi slot S ([G2/CLAUDE_CHECK.md](G2/CLAUDE_CHECK.md));
- miss của A030060 và AR110 dưới V0, H, S;
- dấu và CI của hai ca đổi chiều ở 64 s;
- số đếm "mức thấp tối ưu" (971/1.105 theo điểm, khớp với 1.004 khi tính cả hòa theo CI);
- bảng SLO 5% trên v1 và v2;
- câu SMEC §7.2 trong PDF.

## 3. Kết quả chính
**Nguyên nhân chính trong bộ mô phỏng: lần phát lại rơi vào slot đặc biệt.**
- Ở 30 kHz, R-slot đặt lần phát lại sau 8 slot. Với khung 7D/S/2U, TB lỗi ở slot U (pha 8–9) luôn được phát lại ở slot S (pha 7), chỉ có 4 symbol UL.
- Số PRB được giữ nguyên, nên TB không vừa và bị bỏ (`slot.cc:140-146`, `slot.cc:188`, `design.py:16`). Gần như mọi lỗi HARQ ở đường lên thành mất frame.
- Kết quả là 23,6–37,8% frame mất ngay ở tải UL 0,3. Trong khi đó, đo trên 5G NSA thương mại ở 0,25 Mbps thấy mất 0,02–0,30% (K1, RuralUL Bảng VI).
- Lỗi này đi qua D3, D3b, D3c và ba review R3–R5 mà không bị gọi tên. R5 chỉ thấy triệu chứng (chặn đầu hàng).

**Từng ứng viên** (mô phỏng, 64 s trừ khi ghi khác):

| ID | V0 (cũ) | H (HARQ chuẩn) | S (GPU bỏ frame quá hạn) | H+S | Kết luận |
|---|---|---|---|---|---|
| M5 · miss tải thấp A030060, 8 Mbps | 37,83% | 2,11% (mất UL 14.034 → 2/38.400 frame) | 37,83% | 2,09% | **Artifact** của luật phát lại |
| M2 · chênh 4−8 Mbps S0599 / S0959, pp FPS | −2,83 / −5,46 | +0,61 / +0,69 | +21,47 / +21,15 | +31,04 / +22,28 | **Artifact.** Với H, S hoặc H+S, 4 Mbps tốt hơn ở 90/90 tổ hợp (ca, tải GPU, độ dài). Với V0, đổi chiều chỉ có ở tải gốc ρ_GPU 1,079 |
| M1 · quality regret AR110, frame/s | 21,14 | 28,88 (4 Mbps miss 0,9%, 8 Mbps 97,2%) | 21,12 | 28,83 | **Còn, nhưng hiển nhiên:** mức 8 Mbps vượt dung lượng UL (ρ_UL 1,10), còn M-common không có hàng đợi radio. Số ô AR có regret dương giảm 56 → 28/110 |
| M3 · S0583, dự báo 100% miss | 5,64% đo (4 s) | 2,40% | 5,44% | 2,04% | **Còn, sách giáo khoa:** kiểm "trung bình > deadline" khác với P(trễ > deadline) |
| Site regret cực đại | 0,161 | 0,130 | — | 0,285 | Nhỏ ở mọi biến thể |

**Thước đo** (X2, R7 khớp):
- **Thước đo cũ suy biến.** Nó chọn mức có nhiều frame đúng hạn nhất và không cho chất lượng giá trị. "Luôn chọn mức thấp" tối ưu hoặc hòa ở:
  - v1: 1.004/1.105 regime D3 4 s (AR 240/341, gaming 422/422, XR 342/342);
  - v2: 1.024/1.024 Sobol 16 s và 147/147 ô D3c.
- **Với SLO 5% trên v2,** phần lớn không gian Sobol bất khả thi: chỉ 80/1.024 regime có ít nhất một mức đạt miss ≤ 5%. Đây là hệ quả của vùng tham số D3, nơi GPU thường quá tải.
- **Lỗi quyết định của từng mô hình** (SLO 5%, v2):

  | Tập | Mô hình | Lỗi | Chi tiết |
  |---|---|---|---|
  | Sobol 16 s | M-common (Q0) | 40/1.024 | 14 quá lạc quan, 3 bất khả thi không báo, 23 báo bất khả thi sai |
  | Sobol 16 s | Q1 | 30 | — |
  | Sobol 16 s | Q2 | 80 | báo bất khả thi ở mọi regime, 80 lần là sai |
  | D3c | Q0 | 25/147 | — |
  | D3c | Q1 | 10/147 | — |

- **Regret FPS** (Sobol 16 s, v2, có fallback mức thấp): Q0 0,164, Q1 0,024, Q2 0,000 frame/s.

**Đã biết** (K1, R7 kiểm trên PDF):

| ID | Nhãn | Căn cứ |
|---|---|---|
| M1 | partly reported | SMEC §2.3.1, §7.2: backlog radio gây SLO miss dù băng thông đủ. ARMA (MobiSys 2025): chọn bitrate và DNN theo phân phối độ trễ dưới ràng buộc RB/GPU. Chưa thấy bài đo regret của chính gate trung bình |
| M2 | partly reported | SMEC §7.2, PDF tr. 11: "severe uplink congestion causes requests to backlog at the UE sending buffer. When this buffer is full, some requests are dropped, which in turn lowers CPU load at the server." Phần đổi chiều theo thời lượng chưa thấy, nhưng X1 cho thấy nó là artifact |
| M3 | partly reported | SMEC (CDF đuôi dài, median dưới SLO), ARMA (quyết định theo xác suất đạt deadline) |
| R1 | partly reported | — |
| R2, R3, R4 | reported | SMEC, Domino |

**Dự báo của Claude** ([CLAUDE_FORECAST.md](CLAUDE_FORECAST.md), sha 5117c994, khóa trước khi giao lane; Claude tự chấm):

| ID | Dự báo | Chấm |
|---|---|---|
| E2-F1 (85%) | M5 là artifact; mất UL < 1%, miss 4 Mbps < 5% | **Đứng:** 2/38.400 frame mất UL; miss 4 Mbps 0,88% |
| E2-F2 (70%) | AR110 dưới H: 8 Mbps ≥ 50%, 4 Mbps ≤ 10%; gate vẫn sai | **Đứng:** 97,2% / 0,9% |
| E2-F3 (75%) | Dưới H, regret ở ρ_UL(8 Mbps) ≤ 0,6 dưới 0,5 frame/s | **Không đứng:** 5 ô vượt 0,5, tối đa 2,30 frame/s (Claude đếm). R6 đếm 8/43 ô dương ở ρ_UL < 0,7. Đây là regret theo thước đo cũ, nơi chất lượng không có giá trị |
| E2-F4 (65% / 70%) | M2 biến mất dưới H; biến mất dưới S | **Đứng cả hai** |
| E2-F5 (85%) | Ở 64 s, không mức nào của S0599, S0959 đạt SLO 5% | **Đứng:** miss ≥ 29% ở mọi biến thể, ≥ 98% dưới H |
| E2-F6 (75%) | "Luôn mức thấp" tối ưu hoặc hòa ở ≥ 90% regime AR và gaming, D3 4 s | **Không đứng:** 662/763 = 86,8%. Riêng AR là 70,4%, gaming 100% |
| E2-F7 (60%) | Trên v1, biến thể hàng đợi kiểm P95 giảm ≥ 50% lỗi lạc quan ở SLO 5%, nhưng tăng lỗi bi quan | **Đứng với Q2:** lạc quan và bất khả thi không báo 60 → 0, báo bất khả thi sai 0 → 5. Q1 chỉ 60 → 57 |
| E2-F8 (80%) | Dạng tổng quát của M1 đã được báo cáo | **Đứng một phần:** K1 "partly reported" |
| E2-F9 (55% / 80%) | M2 dạng cụ thể không thấy; dạng chung có | **Đứng:** SMEC §7.2 có dạng chung trong chính một bài mạng |
| E2-F10 (25%) | Còn ≥ 1 ứng viên vừa đứng, vừa không tầm thường, vừa chưa thấy | **Không xảy ra** (khớp phía 75%) |

## 4. Vấn đề gặp phải và cách xử lý
| Vấn đề | Nguyên nhân | Đã xử lý thế nào | Kết quả |
|---|---|---|---|
| G2 lần 1 không có đầu ra | Plan mode headless từ chối một lệnh ngoài danh sách cho phép, in rỗng và vẫn thoát 0 | Mở rộng danh sách lệnh chỉ đọc rồi chạy lại | Có bản phản biện 14,6 kB |
| X1 chạm trần CPU trên GCP | Pool dừng ở 1.424/1.520 checkpoint | Chạy bù 96 đơn vị trên laptop, cùng seed và cấu hình | 39.108 CPU-s < 40.000; R6 xác nhận đủ 1.520 khóa duy nhất |
| Codex hết credit lúc 12:09 | Credit workspace | Dừng, không làm thay; ghi `CLAUDE_NOTE.md` cho X2, R6, R7; chạy lại lúc 12:59 sau khi tác giả nạp | Không mất phần đã làm |
| Claude khởi động một waiter bằng `&` | Waiter không thông báo được | Dừng chính waiter đó, chạy lại ở chế độ nền có thông báo | Không ảnh hưởng lane |
| Lỗi nhỏ trong lane | Thiếu `pip` và `--user` trên GCP, `BrokenProcessPool`, trường E2E trống ở XR, `KeyError` | Agent sửa và ghi nguyên văn | Mọi lane hoàn tất |

## 5. Giải thích đang được kiểm
- **M1 ở tải UL gần hoặc trên 1:** giải thích còn lại là M-common thiếu hàng đợi radio. Q1 (thêm hàng đợi) giảm lỗi ở D3c từ 25 xuống 10/147 và regret còn 0,024 frame/s trên Sobol. Không còn giải thích cạnh tranh đáng kể.
- **M3:** nhầm "trung bình > deadline" với xác suất trễ, cộng M/M/1 cho dòng đến gần như tuần hoàn. Đây là kiến thức cơ bản, nên không đầu tư.
- **R-slot v2 vẫn khác 3GPP ở nhiều chỗ** (R6 xác nhận đúng cả sáu điểm G2 nêu):
  - đường lên và đường xuống dùng chung MCS;
  - SR→BSR→PUSCH không có bước cấp grant qua DCI;
  - byte của frame đã mất vẫn được phát;
  - trace GPU lặp lại;
  - XR và gaming dùng thời gian YOLO của AR;
  - PF cập nhật trung bình cả ở slot không dùng được.

  Mọi kết quả trên R-slot vì vậy chỉ có giá trị trong mô phỏng.

## 6. Đánh giá
- **Ta biết được:**
  - các hiện tượng "lạ" trong mô phỏng của vòng khám phá đến từ một lỗi của bộ mô phỏng (phát lại rơi vào slot S) và một thước đo suy biến;
  - sửa hai điều đó, phần còn lại là kiến thức hàng đợi cơ bản, đã có lối thoát rẻ (thêm hàng đợi radio) và đã có bài gần (SMEC, ARMA);
  - dữ liệu thật công khai cho các kết quả đã biết.
- **Điều này khớp với chẩn đoán cũ của Paper 3** (`2026-12-10_gate0/PATTERN_NOTE.md`): chưa có nguồn khó thật trong dữ liệu và mô hình hiện có. Lần này nó được xác nhận bằng một con đường khác (quét hệ thống hiện có thay vì thử phương pháp).
- **Còn khớp câu hỏi lõi?** Câu hỏi "mô hình độ trễ thường dùng có quyết định đúng không" được trả lời: sai ở vùng gần quá tải, nhưng sai theo cách đã biết và sửa được bằng mô hình hàng đợi sách giáo khoa. Câu hỏi này không còn chỗ cho một đóng góp có ý nghĩa với nguồn bằng chứng hiện có.
- **So với SMR:** SMR có một tham chiếu chính xác (CTMC) đã kiểm trước khi quét. Ở đây tham chiếu có lỗi mà ba vòng review không gọi tên, vì chưa ai so nó với một mốc đo thật ở tải thấp.

## 7. Bài học cho lần sau
1. **Kiểm tham chiếu với một mốc đo thật ở tải thấp trước khi quét.** Mất UL 24% ở tải 0,3 so với 0,02–0,30% đo thương mại lẽ ra phải dừng D3 ngay từ pilot. Đã thêm vào skill (`11_discovery_sweeps.md`).
2. **Thước đo quyết định phải định giá đúng thứ mà quyết định đánh đổi.** Thước đo cho "luôn mức thấp" tối ưu ở khoảng 90% regime tạo regret theo định nghĩa. Kiểm hành động tầm thường trước khi đọc regret. Đã thêm vào skill.
3. **Review nên được hỏi thẳng "luật nào của engine tạo ra kết quả này".** R5 thấy triệu chứng nhưng không có câu hỏi đó. G2, không bị mồi, tìm ra trong 6 phút.
4. **Phản biện độc lập rẻ và đáng chạy sớm.** G2 (Gemini) đi trước X1 và đúng ở cả 4 ứng viên mô phỏng.

## 8. Việc tiếp theo (tác giả quyết)
Theo luật dừng của skill, không quét thêm trên R-slot hay cùng nguồn dữ liệu công khai. Ba hướng đổi nguồn bằng chứng:
1. **Tự đo.** Testbed srsRAN hoặc OAI cộng một GPU, nhiều UE, đo UL grant, hàng đợi GPU và frame trên cùng đồng hồ. Đây là thứ mọi vòng Paper 3 đều thiếu. R6 cũng đề xuất cặp trace 64 s ở 4 và 8 Mbps gần ρ_GPU = 1 với timestamp đồng bộ.
2. **Hỏi thầy:** bài toán hoặc dữ liệu mà nhóm có, nơi mô hình hiện có thật sự hỏng.
3. **Trace thương mại hoặc của nhà mạng,** nếu có đường xin.

Claude không đề xuất viết thành bài từ kết quả hiện có. Một "bản đồ lỗi của mô hình trung bình" là kiến thức cơ bản, đã có lối thoát và bài gần.

Việc nhỏ còn treo:
- đồng bộ skill lên mirror GitHub;
- giữ hay xóa các kernel Kaggle dùng để thử (riêng tư);
- Azure để sau.

## 9. Đọc lại nhanh
- **Đang ở đâu:** E2 xong, có review độc lập. Ứng viên mô phỏng là artifact (M2, M5) hoặc kiến thức sách giáo khoa (M1, M3).
- **Nguyên nhân chính:** phát lại HARQ rơi vào slot S, cộng thước đo không cho chất lượng có giá trị.
- **Mở đầu tiên:** báo cáo này, rồi [G2/CRITIQUE.md](G2/CRITIQUE.md) và bảng M1–M5 trong [X1/REPORT.md](X1/REPORT.md).
- **Dữ liệu:** `~/papers/r2/p3e2/{X1,X2,K1,R6,R7}/` (ngoài Git), mỗi thư mục có SHA256SUMS.

## 10. Câu hỏi cho tác giả (tối đa 3)
1. Vì sao một TB lỗi ở slot U luôn bị bỏ trong R-slot cũ, và vì sao lỗi đó làm 8 Mbps bị phạt nặng hơn 4 Mbps?
2. Vì sao "luôn chọn 4 Mbps" gần như luôn đúng theo thước đo cũ, và thước đo SLO sửa điều đó thế nào?
3. Trong ba hướng ở mục 8, bạn chọn hướng nào? Nếu tự đo, phép đo đầu tiên nào có thể giết bài toán?
