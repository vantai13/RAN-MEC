# T1 · Kiểm định công cụ replay uplink

**Người phụ trách** Doan Van Tai. Codex triển khai, chạy và kiểm tra theo brief T1 ngày 11/12/2026. **V1 FAIL.** Chỉ **1/9 phiên held-out** qua hai ngưỡng sai số và **0/3 cell** qua gate. **V2 PASS** cho phép tự kiểm bằng probe CellReplay, còn tái chạy các trial live của bài thiếu dữ liệu. **V3 PASS** với 13 test. Lane dừng sau chẩn đoán V1. [Cấu hình khóa](CHOICES.md) · [Gate V1](/home/vantai/papers/r2/p3tr/T1/raw/domino/gate.json)

## Dữ liệu và phạm vi

Domino có **18/18 phiên có thể chấm**, chia 9 calibration và 9 held-out theo ngày trong từng cell. Có 9 phiên dùng published join và 9 phiên dùng hai tap phục hồi trong D2. Replay **8.453.511/8.497.532** lượt gửi video IP hợp lệ trong **23.657,24 s** phần giao timestamp. Trong đó **8.414.927** cặp đủ điều kiện chấm OWD. Có **44.021** lượt gửi ngoài phần giao và **38.584** lượt gửi trong giao thiếu match duy nhất ở tap nhận. Không có cặp đủ match ở phần giao bị loại do OWD ≤ 0 hoặc nhận sau giới hạn log radio. Các phiên dùng published join chỉ quan sát được lượt gửi đã ghép sẵn. Tap nhận GCP có thể gồm trễ WAN. Mẫu LTE riêng, Mosolabs và wired được ghi ở inventory ngoài phạm vi. [Domino PDC](https://doi.org/10.34770/wrnz-fz39) · [Domino §2.3–3](https://olivermichel.github.io/doc/domino-imc25.pdf#page=4) · [Inventory V1](/home/vantai/papers/r2/p3tr/T1/raw/domino/sessions.csv) · [Ngoài phạm vi](/home/vantai/papers/r2/p3tr/T1/raw/domino/out_of_scope.csv)

| Nguồn | Miền đo dùng cho T1 | License và giới hạn |
| --- | --- | --- |
| Domino PDC | 8 phiên T-Mobile 15 MHz, 6 phiên T-Mobile 100 MHz, 4 phiên Amarisoft. DCI và PUSCH cấp transport block, các tap cung cấp TX/RX của video UL. | CC BY 4.0 theo `Domino-IMC-Data_readme.txt`, mục Sharing/Access 1. Mẫu trong repo Domino đi kèm LICENSE MIT của mã, không vào V1. |
| CellReplay | 6 môi trường của T-Mobile và Verizon, 12 trace-hướng. Có base delay và light PDO, heavy PDO, bảng size compensation. | Repo GPL-3.0, trong archive/README chưa tìm thấy điều khoản dữ liệu riêng. |
| SMEC | 4 log inference của AR Dallas nostress, 7.200 sample, giữ cả sample khởi động. | Artifact Apache-2.0. `Inference_Time_ms` là thời gian inference log ghi, không có số đo GPU scheduler riêng cho cấu hình T1. |

[Bộ CellReplay và README](https://github.com/williamsentosa95/cellreplay/tree/2ca662cb01a222dd7fcc10f9ed79293803b4ef21) · [SMEC artifact](https://github.com/smec-project/auto-evaluation/tree/ef885cf7ff5bc6d81555131c03fb09b16f6eb1f4) · [Hồ sơ L1 SMEC](/home/vantai/brainstorm_idea/r2/reports/2026-12-10_rediscovery/L1_smec/REPORT.md)

## V1 · Sai số OWD theo phiên

Offset từ tập calibration là **0 ms** cho hai cell T-Mobile và **5,0625 ms** cho Amarisoft. Ngưỡng giữ nguyên là lỗi p50 ≤ 20% và p95 ≤ 30% trong mọi phiên held-out của ít nhất hai cell. Ký hiệu ∞ là phân vị đã chạm vào phần packet chưa giao hết khi trace radio kết thúc. Mỗi ô p50/p95/p99 dưới đây ghi **đo → replay (lỗi tương đối)**, tính theo ms. PASS/FAIL trong bảng áp dụng ngưỡng theo phiên. Chỉ hàng held-out được tính vào gate. [Số theo phiên](/home/vantai/papers/r2/p3tr/T1/raw/domino/sessions.csv)

| Cell | Phiên | Tập | Cặp OWD | p50 (ms) | p95 (ms) | p99 (ms) | Spearman ρ | Ngưỡng phiên |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| T-Mobile 15 MHz | 0416 | calibration | 161.157 | 34,61 → 42.175,31 (121.762,3%) | 60,61 → ∞ (∞%) | 76,49 → ∞ (∞%) | 0,074 | FAIL |
| T-Mobile 15 MHz | 0417 | calibration | 111.354 | 35,57 → 39.040,39 (109.659,6%) | 67,48 → ∞ (∞%) | 346,60 → ∞ (∞%) | -0,030 | FAIL |
| T-Mobile 15 MHz | 0418 | calibration | 339.646 | 37,96 → 54.246,82 (142.809,0%) | 68,13 → ∞ (∞%) | 89,63 → ∞ (∞%) | 0,019 | FAIL |
| T-Mobile 15 MHz | 0422 | calibration | 1.036.058 | 32,82 → 109.423,27 (333.344,9%) | 62,30 → ∞ (∞%) | 87,44 → ∞ (∞%) | -0,138 | FAIL |
| T-Mobile 15 MHz | 0502 | held-out | 213.107 | 37,55 → ∞ (∞%) | 106,81 → ∞ (∞%) | 259,63 → ∞ (∞%) | -0,064 | FAIL |
| T-Mobile 15 MHz | 0503 | held-out | 842.232 | 34,85 → ∞ (∞%) | 66,42 → ∞ (∞%) | 119,39 → ∞ (∞%) | 0,004 | FAIL |
| T-Mobile 15 MHz | 0504 | held-out | 928.194 | 34,29 → ∞ (∞%) | 62,09 → ∞ (∞%) | 93,38 → ∞ (∞%) | 0,086 | FAIL |
| T-Mobile 15 MHz | 0509 | held-out | 103.317 | 26,95 → 28,47 (5,6%) | 42,78 → 512,78 (1.098,6%) | 49,44 → 3.069,63 (6.108,9%) | 0,392 | FAIL |
| T-Mobile 100 MHz | 0419 | calibration | 359.625 | 26,43 → 25.931,52 (98.032,5%) | 44,64 → ∞ (∞%) | 55,89 → ∞ (∞%) | -0,062 | FAIL |
| T-Mobile 100 MHz | 0423 | calibration | 1.090.521 | 26,94 → 25.315,76 (93.870,9%) | 48,07 → 55.944,81 (116.279,5%) | 67,04 → ∞ (∞%) | -0,004 | FAIL |
| T-Mobile 100 MHz | 0505 | calibration | 1.099.563 | 28,87 → 484.751,51 (1.679.042,0%) | 50,22 → ∞ (∞%) | 64,43 → ∞ (∞%) | -0,012 | FAIL |
| T-Mobile 100 MHz | 0506 | held-out | 1.116.289 | 27,35 → 76.243,50 (278.649,3%) | 45,95 → ∞ (∞%) | 56,94 → ∞ (∞%) | -0,040 | FAIL |
| T-Mobile 100 MHz | 0507 | held-out | 73.657 | 20,45 → 44,39 (117,1%) | 34,20 → 266,85 (680,4%) | 38,76 → 458,63 (1.083,3%) | 0,179 | FAIL |
| T-Mobile 100 MHz | 0508 | held-out | 103.872 | 22,50 → 19,71 (12,4%) | 36,26 → 75,95 (109,5%) | 40,26 → 161,13 (300,3%) | 0,702 | FAIL |
| Amarisoft | 0312 | calibration | 44.281 | 36,22 → 36,52 (0,8%) | 81,86 → 67,15 (18,0%) | 171,88 → 135,30 (21,3%) | 0,859 | PASS |
| Amarisoft | 0420 | calibration | 122.381 | 36,54 → 36,24 (0,8%) | 105,89 → 85,65 (19,1%) | 200,71 → 162,56 (19,0%) | 0,886 | PASS |
| Amarisoft | 0421 | held-out | 149.458 | 39,61 → 146.676,75 (370.230,4%) | 99,28 → 392.030,03 (394.789,0%) | 178,05 → 420.736,88 (236.197,3%) | 0,014 | FAIL |
| Amarisoft | 0501 | held-out | 520.215 | 46,99 → 39,16 (16,7%) | 94,17 → 74,46 (20,9%) | 159,93 → 117,43 (26,6%) | 0,814 | PASS |

CI 95% bên dưới lấy bootstrap 10.000 lần theo phiên held-out trong từng cell, seed 20261211. Tỷ lệ qua 0/4 và 0/3 cho CI bootstrap [0%, 0%] do mẫu quá nhỏ và đồng nhất. Khoảng này chỉ mô tả tập phiên đã đo.

| Cell | Cặp held-out | Qua ngưỡng, CI 95% | Median ρ [CI 95%] | Median lỗi p50 / p95 / p99 [CI 95%] |
| --- | ---: | --- | --- | --- |
| T-Mobile 15 MHz | 2.086.850 | 0/4 [0%, 0%] | 0,045 [−0,064; 0,392] | ∞ [5,6%; ∞] / ∞ [1.098,6%; ∞] / ∞ [6.108,9%; ∞] |
| T-Mobile 100 MHz | 1.293.818 | 0/3 [0%, 0%] | 0,179 [−0,040; 0,702] | 117,1% [12,4%; 278.649,3%] / 680,4% [109,5%; ∞] / 1.083,3% [300,3%; ∞] |
| Amarisoft | 669.673 | 1/2 [0%, 100%] | 0,414 [0,014; 0,814] | 185.123,5% [16,7%; 370.230,4%] / 197.405,0% [20,9%; 394.789,0%] / 118.112,0% [26,6%; 236.197,3%] |

Trên held-out, **1.187.233/4.050.341** cặp (29,31%) chưa hoàn tất replay khi hết log. Amarisoft **0501** qua ngưỡng với lỗi p50 **16,7%**, p95 **20,9%**, p99 **26,6%** và ρ **0,814** trên **520.215** cặp. Các phiên 15 MHz 0509 và 100 MHz 0508 qua ngưỡng p50 riêng, nhưng p95 lần lượt sai **1.098,6%** và **109,5%**. [Gate và CI](/home/vantai/papers/r2/p3tr/T1/raw/domino/gate.json)

### Chẩn đoán V1

- **Giả định hỏng là TBS ghi được đủ đại diện cho chuỗi byte UL đã phục vụ trên đồng hồ tap.** Trên held-out, **7.083/15.549** cửa sổ 1 s (45,55%) có tổng IP byte của các packet vừa gửi vừa nhận ngay trong cửa sổ lớn hơn toàn bộ TBS ghi cho UE trong cửa sổ đó. Những byte này phải đi qua UL ở giữa hai timestamp đo. Tính cả grant đánh dấu retransmission làm kiểm tra rộng hơn, và vẫn thiếu **1.329.222.436 B** qua các cửa sổ có thâm hụt. Ngay với offset bằng 0, **3.330.321/4.050.341** packet (82,22%) đến tap trước thời điểm FIFO dự đoán hoặc chưa được dự đoán giao. Offset không âm không thể cung cấp byte còn thiếu. [Các cửa sổ và thống kê](/home/vantai/papers/r2/p3tr/T1/raw/domino/sessions.csv) · [Các đợt dài nhất](/home/vantai/papers/r2/p3tr/T1/raw/domino/deficit_runs.csv)
- **Với T-Mobile, thâm hụt kéo dài qua nhiều cửa sổ, dù đã tính mọi TBS ghi được.** Ví dụ 15 MHz 0504 có **1.125 s liên tiếp**, với **651,45 MB** packet IP cùng cửa sổ và **282,19 MB** TBS. 100 MHz 0506 có **456 s liên tiếp**, với **329,16 MB** IP và **240,39 MB** TBS. Giữ được kết luận về sự bất nhất byte trên các log. Chưa phân rã được đóng góp của grant bị bỏ sót, ghép RNTI, trường TBS, K2 và clock, hoặc khác biệt vị trí tap. Định danh RV/Retx không cung cấp byte MAC giao thành công. [Đợt thâm hụt](/home/vantai/papers/r2/p3tr/T1/raw/domino/deficit_runs.csv)
- **Amarisoft 0421 có khoảng trống trong đầu vào PUSCH.** Có **91 s đầu** với **32.128.506 B** video IP đo đã đến trong cùng cửa sổ, trong khi log PUSCH đã parse có **0 dòng ở mọi RNTI**. Hai RNTI 24147 và 24167 đều đã được đưa vào phép chọn. Rotation log gNB hiện có bắt đầu lúc 15:23:55 giờ Princeton, sát mốc bản ghi PUSCH đầu tiên của RNTI 24167. Giới hạn span bằng min/max của toàn bộ log tạo khoảng đầu có tap video nhưng thiếu radio. Phiên được giữ nguyên trong gate. Amarisoft 0501 có 0 giây thiếu byte trong 1.642 cửa sổ 1 s, phù hợp với mức sai số thấp hơn của phiên đó. [Chẩn đoán 0421](/home/vantai/papers/r2/p3tr/T1/raw/domino/amari_0421_gap.json) · [Cửa sổ 0501](/home/vantai/papers/r2/p3tr/T1/raw/domino/Private_Amarisoft__0501__windows.csv)
- Công thức FIFO độc lập trong lần tự kiểm tính lại thời điểm hoàn tất cho **8.453.511 packet**, khớp từng timestamp, các phân vị, rho và gate trên 18 phiên. Kiểm tra này do cùng người triển khai thực hiện bằng một thuật toán khác. [Log tái tính](/home/vantai/papers/r2/p3tr/T1/raw/v1_rescore.log)

## V2 · CellReplay

**PASS, tái tạo probe dùng để lập trace.** Khớp **7.435.189/7.435.189** packet probe, **12/12 trace-hướng**, sai lệch tối đa **0 µs**. Mỗi lần khởi tạo lại state tại thời điểm ghi một train, phục vụ đúng số packet 1.400 B của train, và so thời điểm ra với base delay cộng offset light PDO. Mean OWD theo môi trường là UL **28,19 ms** (CI 95% **[26,54; 29,93] ms**) và DL **34,56 ms** (CI **[30,75; 38,61] ms**). Bootstrap lấy 6 môi trường trong mỗi hướng, 10.000 lần, seed 20261211. Kiểm chuẩn này dùng probe cấu thành trace. **Chưa chấm được V2 live/replay theo trial** do archive gồm PDO, base delay và size compensation, thiếu send schedule và bảng kết quả paired của §5.4. [Các trace-hướng](/home/vantai/papers/r2/p3tr/T1/raw/cellreplay/directions.csv) · [CI và tổng kiểm](/home/vantai/papers/r2/p3tr/T1/raw/cellreplay/checks.json) · [Inventory ZIP](/home/vantai/papers/r2/p3tr/T1/raw/cellreplay/archive_members.txt)

Phần có thể đọc lại từ công bố là **Hình 10**. Bảng dưới đọc xấp xỉ median RTT từ CDF và mean train completion time tại 200 packet từ đồ thị. Bài ghi microbenchmark thực hiện 30 trial ngẫu nhiên, mỗi lần đo 10 s ở điều kiện stationary-good. Dữ liệu theo trial để tính lại CI không có trong archive công khai đã dùng. Các sai số tính từ hình chịu độ phân giải của đồ thị. [CellReplay §5.4](https://www.usenix.org/system/files/nsdi25-sentosa.pdf#page=11) · [Hình 10](https://www.usenix.org/system/files/nsdi25-sentosa.pdf#page=12) · [CSV đọc hình](/home/vantai/papers/r2/p3tr/T1/raw/cellreplay/figure10_digitized.csv)

| Nhà mạng | RTT p50 live / CellReplay / Mahimahi (ms) | TCT 200 packet live / CellReplay / Mahimahi (ms) |
| --- | --- | --- |
| T-Mobile | 51,1 / 50,7 / 42,2 | 70,3 / 65,9 / 51,7 |
| Verizon | 46,5 / 45,9 / 40,1 | 84,3 / 78,0 / 48,0 |

Thư viện cài lịch sự kiện §4.3 và Hình 7, với base delay nội suy, light PDO tương đối, ngưỡng nối heavy +1 ms, F, queue byte và compensation §A.1. Kiểm unit tái tạo cả chuyển light → heavy của Hình 7. Các lựa chọn xử lý sự kiện cùng timestamp, phần cuối hữu hạn và timer lúc packet đang pre-delay được ghi trong RUN.md. Artifact C++ dùng đường light-bypass và xử lý timestamp ms riêng, nên phạm vi sau khi kiểm là quy tắc trong bài và định dạng công khai. [§4.3 và Hình 7](https://www.usenix.org/system/files/nsdi25-sentosa.pdf#page=8) · [RUN.md](/home/vantai/papers/r2/p3tr/T1/RUN.md)

## V3 · Kiểm giải tích và các stage

| Kiểm | Kết quả thực chạy | Trạng thái |
| --- | --- | --- |
| Constant capacity | Packet 3.000 B trên 1.000 B/ms với base 5 ms hoàn tất đúng **8 ms** | PASS |
| Conservation | So với mô hình tách từng byte trên **100 ca ngẫu nhiên**, kiểm byte gửi, phục vụ, chờ và phần bỏ sau khi packet đã phục vụ một phần | PASS |
| Causality | TraceLink, CellReplay và các lượt giao V1 không giao trước send time | PASS |
| Nối frame và GPU | Frame đến khi nhận packet cuối. Đã kiểm fixed rate, callable, drop stale, GPU FIFO, drop khi quá D và hai chế độ DL | PASS |

Kết quả **13/13 test**. Kiểm tích hợp AR với 30 fps, 8 Mbps, D=100 ms dùng UL tổng hợp cho một frame, inference đầu tiên **226,36 ms** và fixed DL **24 ms**. UL hoàn tất lúc **4,00 ms** và phản hồi về lúc **254,36 ms**. FIFO lấy 7.200 sample AR Dallas từ 4 log SMEC, với phân vị **14,79 / 15,73 / 16,23 ms**. Các giá trị này mô tả mẫu đầu vào; 254,36 ms là phép kiểm nối stage, không suy rộng thành OWD hay miss rate của mạng thật. [SMEC Bảng 1, §7](https://www.usenix.org/system/files/nsdi26-zhang-xiao.pdf#page=10) · [Test log](/home/vantai/papers/r2/p3tr/T1/raw/v3.log) · [Profile và phép kiểm](/home/vantai/papers/r2/p3tr/T1/raw/smec/profile.json)

## Lệnh chạy, thời gian và lỗi

Chạy bằng Python 3.14.5 với `-B -I`, xử lý NumPy một thread và tối đa 6 process V1 trên máy hiện tại. CPU-s là user + system. Wall V1 dưới đây cộng wall lớn nhất của sáu nhóm song song với các bước chấm, tự kiểm và chẩn đoán tuần tự.

| Bước | Lệnh thực thi | CPU-s | Wall s | Trạng thái |
| --- | --- | ---: | ---: | --- |
| V1 lấy dữ liệu và replay | `python3 -B -I domino.py collect <danh sách phiên của từng nhóm>` | 172,54 | 55,57 | 6/6 process exit 0, 18/18 phiên |
| V1 chấm và bootstrap | `python3 -B -I domino.py score` | 24,60 | 24,61 | Exit 0, gate FAIL |
| V1 tự tính lại | `python3 -B -I rescore.py` | 5,24 | 5,24 | PASS |
| V1 chẩn đoán | `python3 -B -I diagnose.py` | 1,16 | 1,18 | Exit 0 |
| V2 tự kiểm tất cả trace và đọc hình | `python3 -B -I cellcheck.py` và gọi lại `digitize_figure10` | 114,76 | 114,82 | 12/12 trace-hướng khớp, CSV hình hoàn tất sau sửa |
| V3 unit tests | `python3 -B -I test_replay.py` | 0,10 | 0,11 | 13/13 PASS |
| SMEC profile và tích hợp | `python3 -B -I profile_smec.py` | 0,16 | 0,16 | Exit 0 |

V1 lượt chính **203,54 CPU-s**, wall theo chuỗi bước **86,60 s**. Tổng trên không tính lần đọc lỗi schema, lần bị ngắt và lần ghi CI chưa biểu diễn censoring đầy đủ. Log trước khi sửa được giữ riêng. [Lệnh đầy đủ](/home/vantai/papers/r2/p3tr/T1/RUN.md)

- Thử V1 lần đầu ghi `no main UL video SSRC` ở 17 phiên do pandas đọc lệch cột khi suy ra index. Ép `index_col=False` theo parser D2 khôi phục được lựa chọn SSRC. Thử kế tiếp nhận **exit 143**, dừng sau 5 phiên, tệp timing trống. Lượt chính đọc DCI theo chunk và lưu checkpoint theo phiên. Một số chunk phát `DtypeWarning` do cột hỗn hợp, trường số được chuyển kiểu rõ ràng trước khi lọc. [Lỗi schema](/home/vantai/papers/r2/p3tr/T1/raw/v1_schema_failure/v1.log) · [Lần bị ngắt](/home/vantai/papers/r2/p3tr/T1/raw/v1_interrupted/v1.log)
- V2 lần đầu đọc hình dừng với `ValueError: missing colored curve pixels for Verizon live`. Phần probe đã hoàn tất. Mở dải lấy mẫu pixel quanh mức CDF 0,5 từ hai lên tám hàng rồi chạy lại riêng phép đọc hình. [Log V2](/home/vantai/papers/r2/p3tr/T1/raw/v2.log) · [CSV cuối](/home/vantai/papers/r2/p3tr/T1/raw/cellreplay/figure10_digitized.csv)

## Kết luận và phép đo kế tiếp

Instrument thực hiện đúng các ca kiểm giải tích và tái tạo phần PDO cấu thành trace. Gate held-out xác nhận rằng FIFO chạy bằng log TBS Domino với một offset mỗi cell chưa tái tạo đủ OWD trong ba cell. Dữ liệu log hiện có để lại lỗ TBS và chênh byte kéo dài. Giới hạn chính còn lại là chưa xác định được TBS thiếu do capture, mapping RNTI, clock hoặc cách log biểu diễn grant, và chưa có paired live/replay trials cho CellReplay. Lane dừng ở V1 theo brief. Chưa có đánh giá độc lập bên ngoài lần tự tính lại.

**Phép đo tiếp theo duy nhất** là một phiên video UL trên 15 MHz có tap TX/RX đồng bộ và log modem của chính UE ghi thời điểm PUSCH, TBS, K2, HARQ/NDI và byte dữ liệu đã giải mã hoặc nhận ACK. Cùng một phiên cho phép đối chiếu log DCI với lịch phục vụ thực và kiểm thiếu byte ngay trong từng đoạn có sai số, trước khi dùng trace cho workload sweep.

- Bằng chứng nào cho thấy một offset không thể sửa sai số V1?
- Vì sao khớp probe V2 vẫn để ngỏ độ chính xác với workload live khác?

[Mã replay](/home/vantai/papers/r2/p3tr/T1/replay/) · [Raw outputs và log](/home/vantai/papers/r2/p3tr/T1/raw/) · [SHA256SUMS](SHA256SUMS)
