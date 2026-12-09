# SMEC · Đòn bẩy RAN–MEC đối với deadline ứng dụng

Người phụ trách Doan Van Tai. Phân tích và báo cáo Codex theo brief A, 08/12/2026.

## Kết luận

- **KILL** chọn replica theo cửa sổ trong replay. Gap lớn nhất là **+5,59 pp ở 1 s** (SS, 8.049 vị trí frame) và **+2,56 pp ở 5 s** (AR, 7.104 vị trí frame) so với policy đơn giản tốt nhất. AR dưới ngưỡng **+10 pp** ngay cả với oracle từng request.
- **KEEP trong phép sàng lọc**, oracle từng request cho SS ở một số cặp tải CPU. Cặp Dallas cpu-20/cpu-30 đạt **+16,56 pp** trên **9.273** vị trí frame khi tính ID thiếu là trượt và **+17,33 pp** trên **8.049** frame có phản hồi ở cả hai nhánh. Oracle biết trước kết quả hai lượt rút độc lập. **NEEDS-DATA** cho routing từng request trên hai replica đang hoạt động đồng thời.
- **KILL** chọn một scheduler theo loại workload đã công bố. SMEC cố định đạt ngang oracle ở cả **6/6** ô ứng dụng × workload (**+0,00 pp**), dù chuyển từ một baseline sẵn có sang SMEC tạo chênh lệch lớn. Oracle bật/tắt early drop theo ô chỉ thêm tối đa **+0,25 pp** so với luôn bật.

## 1. Dữ liệu

Bản lưu đúng commit `ef885cf7ff5bc6d81555131c03fb09b16f6eb1f4` và cây blob đã có từ lượt trước. Pipeline kiểm lại kích thước và Git blob SHA-1. Không có thư mục phải bỏ vì vượt giới hạn 2 GB. [Kiểm kê](inventory.md) liệt kê thư mục, schema, số dòng, độ phân giải và cấu hình UE của testbed. [Manifest theo file](file_inventory.csv) ghi SHA-256, timestamp tên file và record count cho cả **421** file đo. [Cây commit ghim](https://api.github.com/repos/smec-project/auto-evaluation/git/trees/ef885cf7ff5bc6d81555131c03fb09b16f6eb1f4?recursive=1)

- Dữ liệu thương mại ở Dallas, Nanjing, Seoul gồm AR (object detection/video analytics), SS (smart stadium/video transcoding) và probe UDP UL/DL. Hai nhóm E2E chia sẻ **67** bản sao log theo SHA-256. Có **240.995** frame E2E sau gộp ID trùng trong file và gộp file giống byte. Phân tích giữ ranh giới mỗi nhóm thí nghiệm, vì vậy cộng hai nhóm sẽ đếm lặp. Log có frame ID và thời lượng. Timestamp từng request, cell ID, BSR, PRB, MCS, grant và lịch scheduler đều vắng trong dữ liệu. [SMEC §2.2–2.3, tr. 1760–1761](https://www.usenix.org/system/files/nsdi26-zhang-xiao.pdf#page=3) [Phụ lục A, tr. 1775](https://www.usenix.org/system/files/nsdi26-zhang-xiao.pdf#page=18)
- Testbed có SS, AR, VC (video conferencing/super-resolution) và FT (file transfer best effort). Repo chứa cấu hình và mã thu log. Cây ghim không có `results/` hay run-level scheduler/app logs. VC và FT vì vậy chỉ có mô tả hoặc số tổng hợp trong bài. Probe UDP có index riêng cho từng hướng, thiếu request E2E và SLO ứng dụng để phân loại trượt. [README và cấu trúc results](https://github.com/smec-project/auto-evaluation/blob/ef885cf7ff5bc6d81555131c03fb09b16f6eb1f4/README.md#running-the-evaluation) [SMEC §7.1, tr. 1767–1768](https://www.usenix.org/system/files/nsdi26-zhang-xiao.pdf#page=10)

## 2. Phân rã latency và điều gì có thể cứu một miss

SLO của AR và SS là 100 ms, của VC là 150 ms. Mỗi video frame là một request. Pipeline dùng `E2E ≤ SLO` như mã đánh giá testbed. Có **884** frame đúng ngưỡng trong bảng thương mại khi đếm theo nhóm. Mã vẽ thương mại in thêm thống kê strict `<`, có thể dùng cột `exactly_at_slo_n` để quy đổi mẫu số hiện có. Giữ toàn bộ range log cho phân tích thương mại, không áp dụng bước cắt warmup/tail của script testbed. [SMEC Bảng 1 và §7.1, tr. 1760 và 1767](https://www.usenix.org/system/files/nsdi26-zhang-xiao.pdf#page=3) [Mô tả app tại §7.1](https://www.usenix.org/system/files/nsdi26-zhang-xiao.pdf#page=10) [Mã đánh giá testbed](https://github.com/smec-project/auto-evaluation/blob/ef885cf7ff5bc6d81555131c03fb09b16f6eb1f4/visualization/figure_reproduce_dynamic.py#L340-L425) [Mã đo thương mại](https://github.com/smec-project/auto-evaluation/blob/ef885cf7ff5bc6d81555131c03fb09b16f6eb1f4/visualization/figure_measurements.py#L681-L710)

**Calculation.** Ghép client và server một-một theo thứ tự thời gian tên file, ưu tiên nhiều cặp rồi tối thiểu tổng lệch giờ. Hiệu chỉnh +8 giờ tên server tại Nanjing, chấp nhận lệch tối đa 60 s cho processing và 25 s cho YOLO. Sau đó ghép theo frame ID. Giữ E2E nhỏ nhất nếu cùng ID có nhiều dòng phản hồi, loại ID xử lý trùng khi join. AR dùng processing từ lúc server đọc packet tới lúc trả kết quả. SS dùng cột transcode interval từ lúc đọc packet tới lúc encode xong, gồm thời gian chờ trong server. Với YOLO, chỉ nối `server_index = frame_id − 1` khi cả hai dãy liên tiếp, khớp độ dài, và inference không vượt processing trong dung sai 0,01 ms. Có **99.026** frame với inference ghép được. Phần `network = E2E − processing` giữ phần ngoài interval server, bao gồm cả UL, DL và phần thời gian phía client lọt vào interval E2E. Không dùng các probe UDP để tách UL/DL của frame ứng dụng. [Cách tính residual của repo](https://github.com/smec-project/auto-evaluation/blob/ef885cf7ff5bc6d81555131c03fb09b16f6eb1f4/visualization/figure_measurements.py#L403-L474) [Mã logging AR](https://github.com/smec-project/smec-measurement/blob/ab610827faa86b5bea40b0fa98fa4b5cd83c3bd6/commercial-5G-latency-apps/video-analytics-ar-rtp/server_analytics/server_analytics.cpp#L517-L535) [Mã logging SS](https://github.com/smec-project/smec-measurement/blob/ab610827faa86b5bea40b0fa98fa4b5cd83c3bd6/commercial-5G-latency-apps/video-transcoding-rtp/server_transcoding/server_transcoding.cpp#L874-L894) [Audit từng cặp file](join_audit.csv)

Với mỗi miss ghép được, thay từng thành phần bằng median `nostress` của cùng app, thành phố và nhóm đo, giữ thành phần còn lại tại giá trị quan sát. Bốn nhóm loại trừ nhau là chỉ sửa compute, chỉ sửa network, từng phép thay đều đủ, và từng phép thay đều không đủ. `nostress` là điều kiện không có stressor compute trong nhóm CPU/GPU và là điều kiện đối chiếu ít tải mạng trong nhóm E2E. Ngay ở mốc này vẫn có biến thiên latency. Kết quả là counterfactual số học giữ hai phần cộng được, chưa phản ánh phản hồi queue hoặc tải của chính sách. Có **276.456** frame ghép E2E/processing và **91.857/104.701** miss có thể phân loại khi đếm theo nhóm. Mẫu số từng thành phần, p50/p95/p99 và tỷ lệ toàn bộ **35** ô app × thành phố × tải nằm trong [decomposition.csv](decomposition.csv). Mẫu số của tỷ lệ trượt chính là các frame quan sát được. CSV cũng cho tỷ lệ nếu tính các ID hổng bên trong span của từng file là trượt.

Các bộ ba dưới đây là p50/p95/p99 tính bằng ms. Tỷ lệ bốn nhóm tính trên cột miss ghép được.

| App | Thành phố | Tải | Trượt / E2E | E2E | Processing | Inference | Network | Miss ghép được | Chỉ compute / chỉ network / cả hai / không bên nào (%) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| AR | Dallas | nostress | 212/7.104 (2,98%) | 71,2/91,0/153,5 | 18,1/25,7/50,2 | 14,8/15,7/16,0 | 52,7/70,2/113,3 | 212 | 24,1 / 51,4 / 9,4 / 15,1 |
| AR | Dallas | sm-60 | 3.110/7.103 (43,78%) | 96,1/238,9/327,4 | 43,1/183,0/270,2 | 20,4/43,6/45,7 | 52,9/69,7/101,9 | 3.110 | 82,6 / 1,7 / 13,3 / 2,4 |
| AR | Dallas | busy | 8.861/9.012 (98,32%) | 1.964,0/2.877,4/3.372,9 | — | — | — | 0 | — |
| SS | Dallas | nostress | 590/9.165 (6,44%) | 70,0/108,0/158,0 | 17,7/37,1/68,9 | — | 51,1/73,4/118,3 | 590 | 33,4 / 42,2 / 16,6 / 7,8 |
| SS | Dallas | cpu-40 | 6.073/7.987 (76,04%) | 156,0/673,0/848,1 | 83,7/600,1/799,4 | — | 56,6/186,3/441,7 | 6.073 | 77,1 / 6,5 / 3,6 / 12,7 |
| SS | Dallas | busy | 3.983/3.983 (100,00%) | 2.383,0/4.561,9/4.955,7 | — | — | — | 0 | — |
| SS | Nanjing | nostress | 2.084/10.506 (19,84%) | 66,0/359,0/695,0 | 13,4/31,1/220,4 | — | 50,9/311,9/549,9 | 2.084 | 4,8 / 80,7 / 4,9 / 9,6 |
| SS | Seoul | nostress | 4.316/9.447 (45,69%) | 91,0/195,7/251,0 | 30,8/90,6/135,1 | — | 46,4/138,9/192,5 | 4.316 | 35,6 / 43,8 / 2,9 / 17,7 |

**Calculation.** AR dưới GPU stress cao nhất trượt **39,70%–54,92%** qua ba thành phố so với **2,98%–5,05%** ở `nostress` của nhóm đo compute. SS dưới CPU stress cao nhất trượt **69,41%–76,04%**. Dallas AR sm-60 và SS cpu-40 có phần lớn miss sửa được chỉ bằng thay compute, trong khi SS Nanjing `nostress` có phần lớn miss sửa được chỉ bằng thay network.

Dallas SS cpu-40 gồm file `latency_20250610_192836836.txt.back` đã được Git theo dõi, có 1.802 frame và có log server đối ứng. Bảng chính giữ file này theo phạm vi toàn bộ dữ liệu ghim. Khi dùng bộ lọc chỉ nhận đuôi `.txt` của mã vẽ gốc, Dallas SS cpu-40 còn **4.574/6.185** frame trượt. Replay lại bốn cặp chứa cpu-40 cho gap oracle cửa sổ lớn nhất **+2,65 pp**, vẫn dưới ngưỡng. [Bộ lọc của mã vẽ](https://github.com/smec-project/auto-evaluation/blob/ef885cf7ff5bc6d81555131c03fb09b16f6eb1f4/visualization/figure_measurements.py#L416-L421) [Replay chỉ dùng .txt](backup_sensitivity.csv) [Cặp run sau lọc](backup_replay_pairs.csv)

Dallas busy có một log E2E mỗi app và các log processing lân cận có nhiều stream transcoding. File client không chỉ ra output stream và thư mục AR chứa schema transcoding thay vì YOLO. Bảng chính dùng E2E và để trống join của hai ca này. **Calculation độ nhạy** thử cả **6** log pipeline, lần lượt giả định cột `Total Time` thuộc stream trả kết quả và chỉ dùng ID đơn nhất với residual không âm. Thay network riêng lẻ đủ cứu **AR 57,29%–79,04% trên 8.855–8.861 miss ghép được mỗi stream; SS 51,62%–79,84% trên 3.978–3.983 miss ghép được mỗi stream**. Các kịch bản cùng dùng lại E2E, có thể thiếu miss chưa ghép và không xác định được stream thật. Bài báo quy Dallas-Busy cho tải RAN cao ở cấp thí nghiệm. [Busy pipeline sensitivity](busy_pipeline.csv) [SMEC §2.2, tr. 1760–1761](https://www.usenix.org/system/files/nsdi26-zhang-xiao.pdf#page=3) [Phụ lục A.1, tr. 1775](https://www.usenix.org/system/files/nsdi26-zhang-xiao.pdf#page=18)

## 3. Scheduler đã đo trên testbed

**Calculation từ thanh vector PDF.** Mỗi % dưới đây là SLO-met xuất bản ở Hình 9 và 13. CSV giữ tọa độ trục, tọa độ thanh, trang và cả geomean. Tỷ lệ gần đúng theo hình. Mẫu số, số miss và CI không công bố theo ô trong cây dữ liệu ghim. Default dùng PF ở RAN và scheduler mặc định ở edge. Tutti và ARMA dùng scheduler RAN riêng với edge mặc định. So sánh cùng workload bao gồm early drop dựa vào độ dài queue ở baseline theo §7.1. [Schedulers.csv](schedulers.csv) [Hình 9, tr. 1768](https://www.usenix.org/system/files/nsdi26-zhang-xiao.pdf#page=11) [Hình 13, tr. 1769](https://www.usenix.org/system/files/nsdi26-zhang-xiao.pdf#page=12)

| Workload | App | Default | Tutti | ARMA | SMEC | SMEC − baseline mạnh nhất (pp) | Trượt còn lại với SMEC |
| --- | --- | --- | --- | --- | --- | --- | --- |
| dynamic | AR | 59,30% | 60,40% | 16,43% | 91,22% | 30,82 | 8,78% |
| dynamic | SS | 4,74% | 55,00% | 4,62% | 95,27% | 40,27 | 4,73% |
| dynamic | VC | 67,07% | 75,45% | 65,98% | 90,42% | 14,97 | 9,58% |
| static | AR | 70,71% | 88,88% | 9,90% | 97,01% | 8,13 | 2,99% |
| static | SS | 5,05% | 5,33% | 4,46% | 91,06% | 85,73 | 8,94% |
| static | VC | 4,72% | 11,55% | 32,29% | 95,53% | 63,24 | 4,47% |

Các đường CDF và phân tích §7.2–7.3 cho thấy UL contention nổi bật ở SS và GPU contention ở VC. Tác giả quy các miss VC dynamic cho GPU bursts khi AR và VC cùng gửi. Không có outcome theo frame cho SMEC để lập tỷ trọng nguyên nhân của phần miss còn lại ở mỗi app. Hình 18 so Default/PARTIES/SMEC ở edge theo **processing latency**, cùng scheduler RAN của SMEC. Hình này thiếu SLO-met E2E cho các arm PARTIES. [SMEC §7.2–7.3, Hình 11–12 và 15–16](https://www.usenix.org/system/files/nsdi26-zhang-xiao.pdf#page=12) [§7.5, Hình 18, tr. 1770](https://www.usenix.org/system/files/nsdi26-zhang-xiao.pdf#page=13)

**Calculation từ Hình 21.** Bật early drop hiện có lợi rõ cho VC static, AR và VC dynamic so với cùng SMEC tắt early drop. Oracle biết trước cả loại workload lẫn app và chọn bật hoặc tắt. Luôn bật đã đạt gần hết mức này. [Hình 21, tr. 1770](https://www.usenix.org/system/files/nsdi26-zhang-xiao.pdf#page=13) [Giải thích §7.6.3, tr. 1770–1771](https://www.usenix.org/system/files/nsdi26-zhang-xiao.pdf#page=14) [Các ô oracle](scheduler_choices.csv)

| Workload | App | Bật | Tắt | Bật − tắt (pp) | Oracle − luôn bật (pp) |
| --- | --- | --- | --- | --- | --- |
| dynamic | AR | 91,22% | 63,85% | 27,37 | 0,00 |
| dynamic | SS | 95,27% | 91,16% | 4,11 | 0,00 |
| dynamic | VC | 90,42% | 68,68% | 21,74 | 0,00 |
| static | AR | 97,01% | 97,26% | -0,25 | 0,25 |
| static | SS | 91,06% | 90,94% | 0,12 | 0,00 |
| static | VC | 95,53% | 77,88% | 17,65 | 0,00 |

## 4. Headroom chọn replica

**Calculation.** Cùng app, thành phố và nhóm đo, coi hai mức contention là hai replica. Thử toàn bộ **50** cặp điều kiện, gồm **18** cặp AR compute, **30** cặp SS compute và hai cặp Dallas `nostress/busy` chỉ minh họa hai trạng thái RAN. Ghép các run theo thứ tự timestamp bên trong mỗi mức và cắt về phần giao span ID. CSV liệt kê cả run dư. Dùng đồng hồ giả định `(frame_id − 1)/fps`, lấy 30 fps AR và 60 fps SS từ thông số video testbed trong §7.1. Trace thương mại thiếu timestamp từng request để kiểm tốc độ thực của từng run. Replay bỏ qua chi phí chuyển replica, chi phí probe và thay đổi tải do routing. Điều kiện `Thiếu = trượt` tính ID hổng ở từng nhánh là trượt. Mẫu `Có phản hồi cả hai` dùng tập con của cùng replay, còn EWMA vẫn dùng lịch phản hồi đầy đủ đã có trước quyết định. [Cặp run và coverage](replay_pairs.csv) [SMEC §7.1, tr. 1767](https://www.usenix.org/system/files/nsdi26-zhang-xiao.pdf#page=10)

- Policy đơn giản gồm luôn chọn tải danh định thấp hơn, luôn chọn nhánh còn lại để tránh baseline cố định yếu, random đều theo kỳ vọng, round robin và EWMA với k = 1, 5, 20. EWMA dùng phản hồi đã hoàn tất trước thời điểm gửi ở cả hai nhánh theo đồng hồ tái dựng. Trọng số suy giảm với hệ số alpha `2/(k+1)`, giữ tối đa k mẫu. Cold start và tie ưu tiên nhánh tải danh định thấp. Giả định có telemetry ở replica không được chọn làm baseline EWMA mạnh hơn.
- Oracle từng request độc lập có SLO-met kỳ vọng `1 − (1 − pA)(1 − pB)`, tương đương chọn min latency của hai lượt rút độc lập từ hai arm. Đây là cận lạc quan theo giả định độc lập và khả năng biết trước cả hai kết quả, kể cả phần biến thiên ngẫu nhiên. Oracle ghép frame ID là kiểm độ nhạy theo một cách ghép cụ thể. Oracle cửa sổ chọn duy nhất một replica tối đa số frame đạt trong từng cửa sổ 1 s hoặc 5 s. Quyền chọn giữa hai arm độc lập với việc chúng có được đo đồng thời. Oracle cửa sổ có thể kém EWMA hoặc round robin đổi arm ở cấp frame.
- CI percentile 95% bootstrap **2.000** lượt, seed **20261208**. Resample cửa sổ chung cho mọi policy, gộp theo số vị trí frame rồi chọn lại baseline tốt nhất trong từng lượt. CSV có thêm bootstrap theo cặp run khi có hơn một cặp. CI theo cửa sổ dùng như độ nhạy có điều kiện trên trace, chịu ảnh hưởng bởi tương quan giữa cửa sổ, số run ít và chọn cực đại trên nhiều cặp. Chúng không đo bất định của mức tương quan giữa hai replica thật.

Bảng dùng cặp có gap lớn nhất mỗi cấu hình. Cột cuối đếm mọi cặp vượt ngưỡng điểm **+10 pp** trong cấu hình đó. [Toàn bộ phép so sánh](headroom.csv)

| Mẫu | Oracle | Bootstrap (s) | Cặp có gap lớn nhất | Vị trí frame / cửa sổ / cặp run | Baseline tốt nhất | Oracle đạt | Gap (pp) [CI 95%] | Cặp ≥ ngưỡng |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Thiếu = trượt | Từng request, lượt rút độc lập | 1 | SS Dallas cpu-20 ↔ cpu-30 | 9.273 / 158 / 4 | Tải thấp 57,99% | 74,55% | +16,56 [14,32 đến 18,13] | 8/50 |
| Thiếu = trượt | Từng request, ghép frame ID | 1 | SS Dallas cpu-20 ↔ cpu-30 | 9.273 / 158 / 4 | Tải thấp 57,99% | 72,90% | +14,91 [12,56 đến 16,54] | 3/50 |
| Thiếu = trượt | Theo cửa sổ | 1 | SS Dallas cpu-20 ↔ cpu-30 | 9.273 / 158 / 4 | Tải thấp 57,99% | 63,51% | +5,52 [3,63 đến 6,52] | 0/50 |
| Thiếu = trượt | Theo cửa sổ | 5 | AR Seoul nostress ↔ sm-20 | 7.104 / 48 / 4 | EWMA 1 96,13% | 98,69% | +2,56 [0,87 đến 3,51] | 0/50 |
| Có phản hồi cả hai | Từng request, lượt rút độc lập | 1 | SS Dallas cpu-20 ↔ cpu-30 | 8.049 / 148 / 4 | Tải thấp 60,52% | 77,84% | +17,33 [15,11 đến 19,12] | 12/50 |
| Có phản hồi cả hai | Từng request, ghép frame ID | 1 | SS Dallas cpu-20 ↔ cpu-30 | 8.049 / 148 / 4 | Tải thấp 60,52% | 76,16% | +15,64 [13,36 đến 17,51] | 7/50 |
| Có phản hồi cả hai | Theo cửa sổ | 1 | SS Dallas cpu-20 ↔ cpu-30 | 8.049 / 148 / 4 | Tải thấp 60,52% | 66,11% | +5,59 [3,89 đến 6,72] | 0/50 |
| Có phản hồi cả hai | Theo cửa sổ | 5 | SS Dallas cpu-20 ↔ cpu-30 | 8.049 / 32 / 4 | Tải thấp 60,52% | 62,82% | +2,30 [0,57 đến 3,60] | 0/50 |

**Calculation.** Ở Dallas SS cpu-20/cpu-30 và mẫu thiếu tính trượt, SLO-met theo policy là Tải thấp 57,99%, Tải cao 39,43%, Random 48,71%, Round robin 48,78%, EWMA 1 56,30%, EWMA 5 55,98%, EWMA 20 57,66%. Hai cặp busy/nostress ở Dallas có gap **0 pp** ngay cả khi oracle được xem từng request trong phần span ghép. Tải busy được đo ở thời điểm khác và chỉ có một run cho mỗi app. Bootstrap ở đây không thiết lập khả năng chọn cell trong một triển khai thực.

## 5. Quyết định qua ngưỡng và dữ liệu còn thiếu

| Quyết định | Phán quyết | Calculation hoặc dữ liệu cần |
|---|---|---|
| Chọn replica SS theo từng request | KEEP cho cận lạc quan. NEEDS-DATA cho routing thật | Tối đa +17,33 [15,11 đến 19,12] pp ở bootstrap 1 s trên 8.049 frame có phản hồi cả hai. Cần cùng request có timestamp trên hai replica cùng lúc, tải và trạng thái RAN tương ứng, chi phí chuyển/nhân bản và phản hồi của queue. |
| Chọn replica AR theo từng request | KILL trong replay | Gap tối đa +6,86 pp qua các cặp AR compute và hai quy tắc mẫu. |
| Chọn replica theo cửa sổ 1 s / 5 s | KILL trong replay | Tối đa +5,59 / +2,56 pp. Cận trên CI cửa sổ lớn nhất qua các cặp là 6,72 pp. |
| Chọn scheduler theo app/workload static hoặc dynamic | KILL cho lựa chọn từ các arm công bố | +0,00 pp trên 6/6 ô so với giữ SMEC. Oracle được biết workload và còn được phép chọn theo app. Mọi cách lấy trung bình trọng số dương trên các ô này cũng cho cùng gap. |
| Bật/tắt early drop theo app/workload trong các ô đã đo | KILL cho quyết định theo ô | Tối đa +0,25 pp so với luôn bật. Gain bật so với tắt được ghi riêng ở bảng Hình 21. |
| Thay scheduler hoặc thay luật early drop theo frame, burst hay UE; phân PRB/MCS/grant và đổi lịch UL/DL | NEEDS-DATA · needs a model | Chưa có gap đủ điều kiện. Cần event log đồng bộ UE/RAN/edge với ID, arrivals, BSR, grants, MCS, retransmit, queue và drop. Counterfactual đổi action cần testbed hoặc mô hình service/queue RAN–edge đã hiệu chuẩn vì policy đổi thời điểm đến server và tải cạnh tranh. |
| Chọn cell, route hay thời điểm cutover/migration | NEEDS-DATA · needs a model | Chưa có gap đủ điều kiện. Cần traces đồng thời ở các tuyến/đích khả dụng, timestamp handover/cutover, in-flight request và độ trễ chuyển trạng thái, cùng mô hình đổi tuyến ảnh hưởng các queue chia sẻ. |

§8 giải thích rằng SMEC lập lịch RAN và edge độc lập, và bàn các giới hạn về kênh yếu, DL và đánh đổi công bằng. Các hình hiện có chứng minh chênh lệch khi thay scheduler trong testbed. Các log thương mại chỉ hỗ trợ replay theo giả định đã nêu. [SMEC §8, tr. 1771](https://www.usenix.org/system/files/nsdi26-zhang-xiao.pdf#page=14)

## Tái lập

Từ thư mục vòng audit chạy một lệnh sau với venv đã có NumPy và PyMuPDF, dữ liệu ghim trong `/home/vantai/papers/r2/ranmec/smec_full/` cùng PDF trong [settings.json](code/settings.json). Lệnh kiểm blob, đọc log, phân rã, trích số từ PDF và tái sinh các bảng, CSV và báo cáo.

```bash
bash -o pipefail -c 'PYTHONDONTWRITEBYTECODE=1 A_smec/.venv/bin/python3 -u A_smec/code/run.py | tee A_smec/run.log'
```

[Mã và cấu hình](code/) · [Log chạy](run.log)
