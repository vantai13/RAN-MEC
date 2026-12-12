# R7 · Rà soát độc lập X2 v1 và K1

**Người phụ trách** Doan Van Tai. Rà soát ngày 11/12/2026, có hỗ trợ Codex theo [brief R7](../briefs/R7_review_X2_K1.md) và [COMMON](../briefs/COMMON.md). Phạm vi X2 là tham chiếu v1 đã lưu. Câu hỏi làm việc E2 vẫn ở trạng thái UNCONFIRMED. Dùng [quy ước R7 đã khóa](CHOICES.md) và [SHA-256](CHOICES.sha256) `5c3da26e4b9081a0c694369fd423afc418eda845140a2b6d06f91fbf6cb00e80`.

## X2 v1

Mã R7 tự đọc các CSV arm, manifest và checkpoint D3/D3b/D3c. Có **3.462/3.603** regime có kết quả, **13.848 arm** và **862.340 session ghép bốn arm**. D3c giữ danh sách **141/288** ID thiết kế `gpu_below_floor` (33 AR, 108 gaming), thiếu outcome; 147 ID còn lại được chấm. Hai ID XR D3c dùng cohort gNB→UE, tám arm có cấu hình nhưng không có nhãn quyết định gốc. CI 95% dùng bootstrap ghép session, 600 lượt, seed 917023. Đối chiếu CI gộp dùng cùng phép hoán vị draw theo ID như X2. CI chứa 0 chỉ cho thấy mẫu chưa phân biệt được hai tier. [Kết quả audit](/home/vantai/papers/r2/p3e2/R7/results/audit.json) · [141 ID](/home/vantai/papers/r2/p3e2/R7/results/unscored.csv)

| Claim | X2 | R7 | Nhãn |
|---|---|---|---|
| Thứ tự khóa | CHOICES và digest có trước chấm | Cả hai mtime **11:26:55.083** UTC+7. Log lượt thử đầu đóng **11:31:43.367**, chấm thành công đầu **11:33:31.955**. Cả hai log mở đầu bằng cùng digest `5866536c…8dea`; `run.json` và SHA kiểm lại khớp. Đây là chứng cứ từ hồ sơ local. [Mốc và mã băm](/home/vantai/papers/r2/p3e2/R7/results/followup.json) | **MATCH** |
| Low tối ưu hoặc chưa tách ở CI, D3 4 s | 1.004/1.105 | **1.004/1.105** = 284 low thắng + 687 hòa đúng + 33 high thắng point, CI chứa 0 | **MATCH** |
| Low tối ưu hoặc chưa tách, D3b 16 s | 1.015/1.105 | **1.015/1.105** = 252 + 734 + 29 | **MATCH** |
| Low tối ưu hoặc chưa tách, D3b 64 s | 1.016/1.105 | **1.016/1.105** = 230 + 761 + 25 | **MATCH** |
| Low tối ưu hoặc chưa tách, D3c 64 s | 120/147 | **120/147** = 118 + 1 + 1 | **MATCH** |
| Gaming, D3b 64 s, §2 báo cáo | 81 low thắng / 341 hòa đúng | **341 low thắng / 81 hòa đúng**, vẫn 422/422. CSV X2 ghi đúng, lỗi nằm ở bảng văn bản. [Bảng gốc](../X2/REPORT.md#2-câu-1--luôn-chọn-tier-thấp-dưới-metric-fps) | **MISMATCH** |
| Q0 E2E mean và nhãn chất lượng/site | Mean 13.848/13.848, `quality_m` và `site_m` mỗi nhãn 13.840/13.840 | Cả ba khớp như công bố. Mean DL của 8 arm XR khớp 8/8. Nhãn quality/site của 8 arm này thiếu nhãn nguồn. | **MATCH** trên các dòng có đối chiếu |
| SLO 1%, point / conservative | Oracle infeasible 3.462/3.462 ở cả hai. Q0/Q1/Q2 bỏ sót infeasible lần lượt 212/199/0. | **3.462/3.462**, bỏ sót **212/199/0** (6,12% / 5,75% / 0%). Mọi lỗi thuộc lớp bỏ sót infeasible. | **MATCH** |
| SLO 5%, point / conservative | Oracle khả thi 5 / 4 mỗi panel D3 và D3b, 0 với D3c. | Oracle infeasible **3.447 / 3.450** trên 3.462. Tổng lỗi Q0/Q1/Q2 **212/199/15** point và **212/199/12** conservative. Cả 15/12 lỗi Q2 là báo infeasible sai. | **MATCH** |
| SLO 10%, point / conservative | Oracle khả thi 20–21 / 19–20 ở ba panel D3/D3b, 0 với D3c. | Oracle infeasible **3.400 / 3.404** trên 3.462. Tổng lỗi Q0/Q1/Q2 **220/207/62** point và **219/206/58** conservative. Cả 62/58 lỗi Q2 là báo infeasible sai. | **MATCH** |
| SLO, mọi app/load band | Các CSV quyết định và bảng nhóm | Khớp oracle, hành động, lớp lỗi và regret bậc trên **62.316/62.316** quyết định. Khớp số đếm trên **7.200/7.200** dòng nhóm, gồm nhóm n=0. [Từng quyết định](/home/vantai/papers/r2/p3e2/R7/results/decisions.csv) · [Bảng số đếm](/home/vantai/papers/r2/p3e2/R7/results/slo_counts.csv) | **MATCH** |
| D3c regret FPS Q0, 147 regime | 2,398 [2,389–2,409] | **2,398 [2,389–2,409] frame/s** | **MATCH** |
| D3c regret FPS Q1 | 0,682 [0,675–0,689] | **0,682 [0,675–0,689] frame/s** | **MATCH** |
| D3c regret FPS Q2 | 0,331 [0,326–0,337], fallback low | **0,331 [0,326–0,337] frame/s**. Thực thi abstain với 0 FPS cho **11,358 [11,347–11,369] frame/s**, cũng khớp. Q2 báo infeasible ở cả 3.462 regime. [Điểm và CI đầy đủ](/home/vantai/papers/r2/p3e2/R7/results/fps_regret.csv) | **MATCH** |
| Q1 là M/M/1 FCFS | Thay mỗi chặng radio bằng mean sojourn, nguồn khóa ghi Weiss §1.5.1 | Với `λ=FPS`, `μ=R/B` frame/s, mean sojourn là `1000/(μ−λ)` ms khi ổn định. Phép cộng RTT và mean GPU đúng mô hình khóa. Weiss **§1.3**, Example 1.2 và Theorem 1.3, tr. in/PDF 9. X2 đã đính chính trong REPORT. [PDF Weiss](/home/vantai/papers/r2/p3e2/X2/sources/Weiss.pdf#page=9) | **MATCH** công thức, **MISMATCH** locator bản khóa |
| Q2 là P95 của tổng các sojourn mũ | Walrand–Varaiya, bản khóa ghi §1, tr. 112 và Thm. 3.1 | Nguồn đúng đã đọc là bản kỹ thuật **§1 và Thm. 4.1 tr. in 16, PDF 18**. Định lý cần mạng Jackson cân bằng và đường không vượt thứ tự. Với giả định đó, xác suất hấp thụ của chuỗi ba pha tại `D−RTT` so với 0,95 tương đương kiểm P95. Chặng DL đơn dùng `−ln(0,05) × mean`. X2 giữ P95 cố định khi đổi q oracle. [PDF bản kỹ thuật](/home/vantai/papers/r2/p3e2/X2/sources/Walrand-Varaiya.pdf#page=18) · [Bản tạp chí, tr. 1000–1018](https://www.cambridge.org/core/journals/advances-in-applied-probability/article/abs/sojourn-times-and-the-overtaking-condition-in-jacksonian-networks/E776C24692FBBEDEB652238FA94E39D9) | **MATCH** phép tính, **MISMATCH** locator bản khóa |
| Không fit Q1/Q2 trên outcome | Cùng đầu vào Q0, P95 định trước | `models.py` khớp SHA trong manifest v1. Các hàm gate chỉ dùng FPS, cỡ frame, rate, RTT, GPU service/ρ và deadline từ thiết kế, với P95 cố định. Không thấy bước fit từ met/miss/checkpoint. Radio theo slot, frame gần tuần hoàn, HARQ/drop, GPU trace và phiên hữu hạn khiến giả định Jackson chưa được kiểm cho R-slot. [Mã mô hình X2](/home/vantai/papers/r2/p3e2/X2/models.py) | **MATCH** thiết kế/triển khai |
| q=1%, XR | TR 38.838 V17.0.0 Bảng 5.1.1.4-1 và §7.2.1 | Baseline **99%** cho packet DL single-stream, với delay gNB→UE (§5.1.1.3). §7.2.1 xét PER và PDB theo từng stream, §5.3.1 Bảng 5.3.1-1 cho PDB 10 ms và §5.1.1.5 có mô hình một frame một packet. D3c XR DL có neo phù hợp nếu coi frame đã vào gNB là một packet logic. XR D3/D3b 20 ms E2E chỉ dùng q làm proxy. [TR 38.838 v17.0.0](https://www.3gpp.org/ftp/Specs/archive/38_series/38.838/38838-h00.zip) | **MATCH** neo DL, **NOT RECOMPUTABLE** SLO frame E2E từ chuẩn này |
| q=1%, AR | SMEC 100 ms E2E, TR 38.838 99% | SMEC §2.1 Bảng 1, A.1 Hình 22 và §7.2 xác nhận deadline 100 ms và đo tỷ lệ request đạt. TR §5.5.1 dẫn sang §5.3.1 cho AR **DL**, không xác lập tỷ lệ AR frame E2E. Giữ 1%, 5%, 10% như sensitivity. [SMEC, PDF 3](https://www.usenix.org/system/files/nsdi26-zhang-xiao.pdf#page=3) · [TR 38.838](https://www.3gpp.org/ftp/Specs/archive/38_series/38.838/38838-h00.zip) | **MATCH** hai neo riêng, **NOT RECOMPUTABLE** SLO frame E2E từ hai nguồn này |
| q=1%, cloud gaming | TR 38.838 §5.4.1, Bảng 5.4.1-2 | 99% và 12 ms là cặp **tùy chọn** cho DL single-stream, không phải tỷ lệ đạt 50 ms E2E. Không tìm thấy neo trực tiếp cho cặp 99%/50 ms trong nguồn X2. [TR 38.838](https://www.3gpp.org/ftp/Specs/archive/38_series/38.838/38838-h00.zip) | **MATCH** neo DL, **NOT RECOMPUTABLE** SLO frame E2E từ chuẩn này |

Dùng q của RAN cho frame đầu cuối là phép thử độ nhạy. Mẫu số, điểm bắt đầu/kết thúc và đơn vị packet/frame có thể đổi, đặc biệt khi frame gồm nhiều packet hoặc mất trước khi tới gNB. Q2 đúng theo mô hình lý tưởng với P95, chưa ước lượng tail probability thực của R-slot. Mức 0 lỗi ở q=1% đến từ hai bên cùng từ chối toàn bộ. [Quy ước X2](../X2/CHOICES.md)

**Ca kiểm cơ chế.** Với CI ghép session 95%, chênh on-time FPS **low − high** của M1 S0331 là **+17,152 [16,968–17,313]** ở 64 s (40 phiên), AR110 là **+21,138 [20,857–21,396]** (160 phiên). M2 S0959 đi từ **+0,947 [0,622–1,342]** ở 4 s đến **−1,638 [−2,184 đến −1,075]** ở 64 s (640 và 40 phiên). S0599 từ **+1,977 [1,611–2,389]** đến **−0,850 [−1,359 đến −0,323]** cùng hai mẫu số. M1/M2 vẫn infeasible ở cả ba q. Ở M3 S0583 near low, Q0 là **120,70 ms**, mô phỏng miss **1.083/19.200 = 5,64% [4,90–6,50]%** tại 4 s, 160 phiên. Q0/Q1/Q2 bỏ lỡ tier khả thi ở q=10%. Với M5 A030060 (20 phiên), chênh **+4,266 [4,151–4,377] frame/s**. Tỷ lệ miss high **37,83% [37,32–38,34]%**, gồm **14.034/38.400** frame mất UL theo CSV D3c. [CI ghép theo regime](/home/vantai/papers/r2/p3e2/R7/results/regimes.csv) · [CSV arm D3c](/home/vantai/papers/r2/p3disc/D3c/results/arms_cov.csv)

## K1

Mẫu cố định `random.Random(917023)` chọn **R3, R2, R1** từ R1/R2/R3/R4/G, ngoài ba dòng bắt buộc M1–M3. Kiểm **21** cặp ứng viên–nguồn thuộc sáu dòng, theo PDF đã lưu, với **15 VERIFIED, 5 WRONG LOCATOR, 1 WRONG CLAIM**. Đọc mục đích và locator, gồm hình khi cần. Cột nhãn đánh giá đúng claim gắn với locator, kể cả khi tìm được bằng chứng liên quan ở chỗ khác. [Bảng K1 gốc](../K1/KNOWN_E2.md) · [Kho PDF](/home/vantai/papers/r2/p3e2/K1/pdfs)

| Claim | Nguồn và locator K1 | Kiểm từ PDF/artifact | Nhãn |
|---|---|---|---|
| M1 · Backlog UL và miss dù tổng băng thông đủ | SMEC §2.3.1, §7.2, Hình 3, 11 | §2.3.1 PDF 4, §7.2 PDF 11–12. Cấp phát giữa LC và BE tạo backlog và miss. Thử nghiệm không đổi tier theo mean gate. | **VERIFIED** |
| M1 · Proxy bitrate và scheduler | ARMA §§5.1–5.2, 7.2, 8.2, Hình 15, 17 | PDF 6–7, 9–10. Proxy từ cỡ frame/thời gian nhận bỏ RB rỗi và đánh giá **thấp** bitrate tối đa. Macrobenchmark đo độ trễ và accuracy. | **VERIFIED** |
| M1 · Latency trung bình và cấu hình | JCAB §§2.3, 3, Hình 8, 11 | PDF 4–7, 11. Có constraint latency dài hạn, virtual queue và giới hạn compute. Hình 8 thay bandwidth, Hình 11 theo dõi cấu hình. | **VERIFIED** |
| M1 · Harmonic-mean gate và feedback | MoS §§3.4, 4.2.2, B.1 | PDF 7–9, 11–12, 19–20. Goodput 5 upload trước, dự báo khả thi, latency debt theo segment 1 s và trace replay. | **VERIFIED** |
| M2 · Mất ở UE làm giảm tải compute | SMEC §7.2 Hình 11–12 | PDF 11. Default/ARMA có UE sending buffer đầy, request rơi và CPU smart-stadium nhận ít việc. | **VERIFIED** |
| M2 · Tương tác bitrate/workload và queue GPU | ARMA §3.2 Hình 5–7, §§5.2, 6.3, 8.2 | §3.2 và §5.2 nói về bitrate–DNN. §6.3 PDF 8 có GPU queue. Hình 5 minh họa thiếu RB trong ước lượng ở §2.4/§7.2, Hình 6–7 thuộc thiết kế §4.2. | **WRONG LOCATOR** |
| M2 · Arrival và GPU batching | ARISE §§3.1–3.2, Hình 4–6, §4.4.2 | PDF 4–5 và 7–8. Timing/frequency ảnh hưởng queue và batching. Hình 6 là workflow. SLA chính của ARISE là accuracy. | **VERIFIED** |
| M2 · Lọc frame giảm tải truyền và inference | Reducto §§1, 3, 5.2 Hình 12, §5.3 Hình 13 | **§5.2, Bảng 4 và Hình 12, PDF 9** định lượng bandwidth và backend. Hình 13 PDF 10 vẫn thuộc phân tích độ dài segment của §5.2, §5.3 so chiến lược lọc. | **WRONG LOCATOR** |
| M3 · Median dưới deadline, đuôi dài | SMEC §2.2 Hình 1 và A.2 Hình 23–25 | PDF 3 và 18. R7 tính từ export D1: Dallas AR sm-60, **113,55 ms mean**, **96,11 ms median**, **3.993/7.103** đạt 100 ms (4 phiên). Áp mean gate lên mẫu là hậu kiểm. | **VERIFIED** |
| M3 · Đo phân phối và dùng xác suất đạt deadline | ARMA §2.3 Hình 3 và §§5.1–5.2 | Hình 3 được diễn giải trong **§2.4**, PDF 2–3. Mô hình phân phối và objective xác suất có ở §§5.1–5.2, PDF 6–7. | **WRONG LOCATOR** |
| M3 · JCAB cho phép quá ngưỡng tạm thời | JCAB §§2.3, 3.1, 5 Hình 8 | §5 phần baselines và §5.1 Hình 5 mới gắn với ràng buộc dài hạn và biến thiên theo thời gian. Hình 8 là latency trung bình hội tụ khi thay bandwidth. | **WRONG LOCATOR** |
| R1 · Miss AR Dallas-Busy | SMEC A.1 Hình 22, PDF 18 | Bài báo trên 98% miss 100 ms. R7 từ artifact D1 được **8.861/9.012** và chuỗi **737 frame**; tại 200 ms là **8.534/9.012** và **563 frame**, một phiên. | **VERIFIED** |
| R1 · FPS tụt rồi hồi | QCON §3.2 Hình 4 | PDF 4–5. Trace RTS có đoạn FPS sụt mạnh đi cùng delay tăng rồi hồi. Workload RTS khác AR Dallas. | **VERIFIED** |
| R1 · Freeze và hồi FPS | Domino §6.1 Hình 21 | PDF 11. Jitter buffer cạn, video freeze, hồi đủ 30 FPS ở giây 4,6. | **VERIFIED** |
| R1 · Cụm AR request và chờ GPU | ARISE §§3.1–3.2 Hình 4–6 | PDF 4–5. Hình 4–5 minh họa lịch batch và đánh đổi, §4.1 giải thích chờ trong/giữa batch. Đây là chứng cứ liên quan đến hàng đợi. | **VERIFIED** |
| R2 · Tăng GPU stress làm tăng AR miss | SMEC A.2 Hình 23–25, §7.2 Hình 12 | Bằng chứng AR stress trực tiếp ở **Hình 25–27**, PDF 18. Hình 23–24 là smart-stadium CPU. Dallas AR 100 ms **3.110/7.103** khi sm-60 và **212/7.104** khi nostress, 4+4 phiên, **+40,80 pp [29,17–52,45]** (CI D1). | **WRONG LOCATOR** |
| R2 · ARMA kiểm tăng workload inference/tải cạnh tranh | ARMA §2.3 Hình 2–3, §8.2 Hình 16, §8.3 Hình 20 | Hình 2 phân rã trễ và §2.4 Hình 3 đổi bitrate/backbone. Hình 16 phân rã theo scheduler, Hình 20 thay scheduler/cách chia budget. Có video analytics và khác biệt compute, chưa chứng minh đối chứng tăng riêng GPU stress đối với AR như mô tả. | **WRONG CLAIM** |
| R2 · GPU queue và số client đạt SLA | ARISE §§3.1–3.2 Hình 4–6, §6.4 | PDF 4–5, 10–11. CPU/GPU stress trực tiếp do SMEC kiểm. ARISE hỗ trợ cơ chế tranh tài nguyên và số client thỏa **accuracy SLA**. | **VERIFIED** |
| R3 · Giao CDF Seoul–Nanjing | SMEC §2.2 Hình 1, PDF 3 | Giao CDF có trên hình. Artifact SS no-stress, 5+5 phiên: Seoul/Nanjing **4.316/9.447 và 2.084/10.506** miss 100 ms, **416/9.447 và 1.005/10.506** miss 200 ms. Tại 200 ms, CI từng site từ D1 **[2,21–6,54]%** và **[4,75–15,31]%** chồng lấn. | **VERIFIED** |
| R3 · Edge–cloud performance inversion | Hidden Cost §§3–5 | §4.2–4.3, PDF 10–11 đo latency đổi thứ hạng theo utilization. Đây là lật thứ hạng theo thay tải. | **VERIFIED** |
| R3 · Đối chiếu vị trí và transport | ContextAR §IV Hình 4, PDF 6–7 | PDF 7 cho 5G edge **47,0 ms**, 5G cloud **71,1 ms** tổng latency, có breakdown và jitter. | **VERIFIED** |

**Nhãn kết luận của cả tám ứng viên.** Ba dòng M1/M2/M3 và R1 giữ **partly reported**. M1 có backlog và lỗi chọn cấu hình do không khớp tài nguyên, nhưng phép thử mean-sum, tier 8/4 Mbps và regret tại biên UL chưa được xác nhận trong các nguồn đã kiểm. Với M2, SMEC xác nhận giảm tải **CPU** do drop thượng nguồn. Tổ hợp GPU quá tải, hai bitrate và đổi dấu theo thời lượng chưa được xác nhận. M3 có witness trên artifact và các báo cáo phân phối, còn nhãn mean gate là phép tính bổ sung. R1 xác nhận tỷ lệ miss trong bài, độ dài chuỗi đến từ artifact. R2 giữ **reported** nhờ SMEC Hình 25–27. R3 giữ **reported** với giao CDF đã vẽ, còn đối chiếu định lượng ở hai budget là phép tính artifact. R4 giữ **reported** cho đúng hai cell và mẫu hình trong Domino Bảng 1, §3 và Hình 8(a,b,i,j), PDF 2–5. D2 đo **39,83 / 12,39 ms** OWD DL, Δ **27,45 [15,20–38,34] ms**; FPS **27,52 / 28,02**, Δ **−0,49 [−1,62 đến 0,79]** trên 5+5 phiên. Khác biệt cùng lúc về cell, bandwidth, duplex và tải giới hạn suy luận nguyên nhân. G giữ **reported** về phối hợp cấu hình và tài nguyên. ARMA §§5–6 điều phối GoP/frame/TTI và GPU queue. ARISE §§4.4–4.5 dùng lịch offload và batch (200 ms áp cho quyết định phụ thuộc task). JCAB §§2–3 dùng virtual queue dư latency, Chameleon §§2.2, 4–6 dùng cấu hình đoạn video và GPU cost. AccMPEG §6.1 loại server-side inference delay khỏi số đo delay, nên cần ghi đúng phạm vi. [Tính lại SMEC](/home/vantai/papers/r2/p3e2/R7/results/k1.json) · [Hai nhóm Dallas bổ sung](/home/vantai/papers/r2/p3e2/R7/results/followup.json) · [Domino Hình 8](https://olivermichel.github.io/doc/domino-imc25.pdf#page=5)

| Claim | K1 | R7 | Nhãn |
|---|---|---|---|
| Query/count · Web W1–W13 | 13 batch, 4 query/batch, 267 lượt hit hiển thị | **52/52 query** khớp nguyên văn, **13/13 count** khớp record, 267 hit có title/URL/ref, **227 URL** sau dedup nguyên chuỗi. Count là theo batch. Sàng giữ/loại và chỉ số toàn bộ provider có phạm vi khác. [Log K1](../K1/SEARCH_LOG.md) · [Hit lưu gốc](/home/vantai/papers/r2/p3e2/K1/raw/search_results.json) | **VERIFIED** |
| Query/count · học thuật | 16, 0 và 20 | Hai query có kết quả cùng 16 và 20 hit đối chiếu được. Lượt DBLP có query trong SEARCH_LOG và payload `{"result": []}`, payload thiếu trường request/query nên không ghép nguyên văn query đó với response một cách độc lập. | **VERIFIED** số đếm, **NOT FOUND** request gốc DBLP |
| OffloadMAR | 10.1109/TMC.2025.3640384 | Crossref và IEEE Xplore cùng DOI và tên. Xplore ghi bản chính thức, kiểm ID qua metadata. [IEEE Xplore](https://ieeexplore.ieee.org/abstract/document/11278008) | **VERIFIED** |
| HiddenCost | 10.1145/3458817.3476142 | IEEE Xplore SC21 và Crossref khớp DOI. PDF nội dung của K1 là arXiv:2104.14050v1. [IEEE Xplore](https://ieeexplore.ieee.org/abstract/document/9910040) | **VERIFIED** |
| Reducto | 10.1145/3387514.3405874 | Trang ACM theo DOI và Crossref khớp ID. [ACM](https://doi.org/10.1145/3387514.3405874) | **VERIFIED** |
| RemoteUAV | 10.1145/3517745.3561465 | Crossref và PDF proceedings ACM trang 1 khớp DOI, trang ACM IMC xác nhận bài và TUM ghi cùng DOI. Landing ACM DL không mở được qua web tool. [ACM IMC](https://conferences.sigcomm.org/imc/2022/program/) · [TUM](https://portal.fis.tum.de/en/publications/analyzing-real-time-video-delivery-over-cellular-networks-for-rem/) · [PDF ACM bản tác giả](https://vaibhavbajpai.com/documents/papers/proceedings/uav-imc-2022.pdf#page=1) | **VERIFIED** qua hồ sơ chính thức và PDF |
| Midband | 10.1145/3651890.3672269 | Crossref và PDF proceedings ACM trang 1 khớp DOI, trang ACM SIGCOMM xác nhận bài. Landing ACM DL không mở được qua web tool. [ACM SIGCOMM](https://conferences.sigcomm.org/sigcomm/2024/program/) · [PDF ACM bản tác giả](https://feng-qian.github.io/paper/midband_sigcomm24.pdf#page=1) | **VERIFIED** qua hồ sơ chính thức và PDF |

R7 dùng mẫu 5/31 mục có DOI hoặc arXiv ID, seed 917023 với RNG riêng, cả 5 tình cờ là DOI. Kết quả Crossref và chứng cứ trang chính thức có trong [JSON](/home/vantai/papers/r2/p3e2/R7/results/k1.json) và [nhật ký lookup](/home/vantai/papers/r2/p3e2/R7/logs/official_pages.log). K1 ghi rõ tìm kiếm chưa đạt bão hòa. Nhãn “partly reported” có phạm vi là tập nguồn đã đọc.

## Các sửa đổi ưu tiên

1. Sửa hai ô gaming 64 s trong §2 X2 thành **341 low thắng, 81 hòa**. Khi báo regret Q2, ghi hành động fallback low cùng điều kiện q và số oracle khả thi. Nếu triển khai bằng abstain, dùng regret tương ứng của abstain.
2. Dùng locator Q1/Q2 đã đính chính. Ghi rõ q=1% chỉ là proxy cho frame E2E và đừng dùng các tỷ lệ này để xác nhận application SLO trên hệ thống thật.
3. Sửa locator K1 cho ARMA, Reducto, JCAB và SMEC theo bảng. Giới hạn chứng cứ ARMA R2 ở compute/config/scheduler và giữ đối chứng GPU stress trực tiếp từ SMEC Hình 25–27. Ghi request của mỗi lookup cạnh response gốc, kể cả batch rỗng.

## Kiểm, thời gian và tái lập

| Máy | Bước | CPU-s | Wall s | Exit |
|---|---|---:|---:|---:|
| Laptop | Rescore lượt đầu, chưa hoán vị draw theo ID | 10,85 | 11,81 | 1 |
| Laptop | Rescore đã khớp quy ước X2 | 9,95 | 9,95 | 0 |
| Laptop | Kiểm K1 lần đầu | 0,08 | 0,09 | 1 |
| Laptop | Kiểm K1, sample và Crossref | 5,24 | 22,30 | 0 |
| Laptop | Kiểm mốc khóa và bổ sung hai nhóm Dallas | 6,42 | 6,43 | 0 |
| Laptop | Unit test và sanity check đầu ra | 0,90 | 0,91 | 0 |
| **Laptop** | **Tổng các lệnh có đo** | **33,44** | **51,49** | |
| GCP/cloud | Tác vụ R7 | 0 | 0 | |

Thời gian CPU cộng user và system, wall cộng các lệnh được đo. Đọc PDF, web lookup và checksum kiểm lại thiếu timing riêng. Lượt rescore đầu có **48 cận CI gộp** chênh, ví dụ Q0 D3 4 s cận dưới **0,343811** so với **0,343602**. Dữ liệu point khớp. Sau replay đúng phép hoán vị, audit trả `"differences": []`. Lượt K1 đầu báo `KeyError: 'topic'` vì response DBLP rỗng chỉ có `result`. Lượt trích PDF có cảnh báo nguyên văn `Syntax Warning: Mismatch between font type and embedded font file`; bảng/hình quyết định đã xem lại bằng render. Tìm file ban đầu báo `/bin/bash: line 2: rg: command not found`, đã chuyển sang `find`. Lượt kiểm checksum X2 từ thư mục cha báo `sha256sum: CHOICES.md: No such file or directory`, chạy trong X2 thì PASS. [Log và timing](/home/vantai/papers/r2/p3e2/R7/logs)

Các lệnh đã chạy, với code/data R7 trong `~/papers/r2/p3e2/R7`. Hai lượt rescore và K1 đã hoàn tất trước khi đổi tài khoản, được kiểm và dùng lại.

```bash
python3 -I -B recompute.py --discovery /home/vantai/papers/r2/p3disc --comparison ../X2/results --out results
python3 -I -B check_k1.py /home/vantai/brainstorm_idea/r2/reports/2026-12-11_p3_e2/K1 ../K1 /home/vantai/papers/r2/p3disc --out results/k1.json
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 /usr/bin/time -v -o logs/finish_checks.time python3 -I -B finish_checks.py /home/vantai/brainstorm_idea/r2/reports/2026-12-11_p3_e2/X2 ../X2 /home/vantai/papers/r2/p3disc/D1/raw/smec.csv.gz --out results/followup.json
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 /usr/bin/time -v -o logs/tests.time python3 -I -B test_review.py
```

`sha256sum -c R7/CHOICES.sha256` từ thư mục báo cáo E2 và `sha256sum -c CHOICES.sha256` từ X2 đều PASS. `sha256sum -c SHA256SUMS` từ thư mục dữ liệu K1 khớp **37/37 PDF**. PASS **9/9 test** R7, gồm CDF mũ một pha, Erlang nhiều pha cùng rate, hai rate khác nhau, scope DL/không ổn định, pairing, số đếm và mẫu K1. Dùng Python 3.14.5, NumPy 2.5.3, SciPy 1.18.1. [Mã rescore](/home/vantai/papers/r2/p3e2/R7/recompute.py) · [Mã kiểm K1](/home/vantai/papers/r2/p3e2/R7/check_k1.py) · [Mã bổ sung](/home/vantai/papers/r2/p3e2/R7/finish_checks.py) · [Test](/home/vantai/papers/r2/p3e2/R7/test_review.py) · [CSV/JSON](/home/vantai/papers/r2/p3e2/R7/results) · [SHA256SUMS](/home/vantai/papers/r2/p3e2/R7/SHA256SUMS)

## Kết luận

Kết quả X2 v1 tái lập dưới các quy tắc metric đã khóa. Cần sửa số đếm con gaming và giới hạn cách diễn giải q/P95. K1 giữ được nhãn của cả tám ứng viên sau khi thu hẹp hoặc sửa các dòng dẫn nguồn. Bằng chứng hiện có cho M2 xác nhận một mắt xích về giảm tải ở CPU, còn cơ chế đảo thứ hạng theo thời lượng trong pipeline UL–GPU mới thấy ở mô phỏng. Phạm vi R7 dùng dữ liệu đã lưu và chỉ kiểm X2 v1.

**Một phép đo tiếp theo có giá trị nhất.** Đo cặp AR 4/8 Mbps trên cùng đường UL và GPU quá tải, trên một clock, ghi frame phát, mất UL, vào và rời GPU, cùng deadline 100 ms. Dùng các phiên đủ dài để tính on-time FPS ở cả mốc 4 và 64 s trên cùng cặp. Phép đo kiểm mắt xích còn thiếu của M2 và cung cấp tỷ lệ miss frame E2E có mẫu số trực tiếp.

**Câu hỏi đọc lại.** Vì sao Q2 có thể giảm regret khi dùng fallback low mà vẫn bỏ lỡ tier khả thi? Bằng chứng SMEC đã xác nhận phần nào của M2?
