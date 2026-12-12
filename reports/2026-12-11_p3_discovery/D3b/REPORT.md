# D3b · Độ nhạy của bản đồ RAN–MEC theo thời lượng phiên

Ngày 11/12/2026. Người phụ trách **Doan Van Tai**. Codex triển khai và phân tích theo brief D3b, kế thừa quy ước D3 và COMMON. Sweep đã đủ 1.105 regime ở từng cửa sổ. Site regret lớn nhất của D3 suy giảm sau khi kéo dài phiên. Quality regret lớn nhất giữ gần 17,2 frame đúng hạn/s, và hai ca AR đổi chiều lợi thế giữa 4 và 64 s.

## 1. Inventory và độ phủ

Thiết kế dùng 1.024 regime Sobol và 81 ô lưới của D3, một cell n78 và một UE ứng dụng mỗi regime, tổng 1–12 UE kể cả BE. Bốn arm là near/far × low/high. Các arm dùng chung số frame phát và seed trong session. Mỗi phiên có 1 s warm-up, 4/16/64 s phát frame và tối đa 5 s drain. Độ dài 4 s lấy từ raw D3. Hai seed role mới là `sweep_long16=1617531` và `sweep_long64=6417531`, theo ID và panel. Số phiên trên mỗi arm là `max(20, ceil(4*N4/L))`, với N4 là số phiên D3 đã dùng và L là cửa sổ phát tính bằng giây. Mức sàn có thể tăng tổng thời gian phát đối với các ca có N4 nhỏ. [Quy ước](CHOICES.md) · [Phân bổ](/home/vantai/papers/r2/p3disc/D3b/inputs/assignment.csv)

| Nguồn | Dữ liệu và clock | Phạm vi |
|---|---|---|
| SMEC Dallas AR | 28.784 mẫu inference theo frame ID, đơn vị ms, từ 16 cửa sổ ở mức stress 0/20/40/60 sau lọc warm-up. | Khoảng 960 s ở 30 FPS danh định. Thiếu timestamp frame để ghép RAN–GPU, UE ID, cell ID và utilization GPU thực. D3b tiếp tục đọc vòng trong cùng tệp, dùng proxy AR cho XR/gaming. |
| P3-math M10_v23, M2 và bản sao D3 | NR slot 0,5/1 ms, PRB/RBG, TBS B, TDD, MCS, BLER/HARQ, PF/RR. Clock sự kiện và tổng thành phần bằng µs. | Có UL SR/BSR, PDU/reassembly, GPU FIFO và RTT hai chiều. Thiếu đo HARQ combining, K2, PUCCH congestion và render/decode đầu cuối. |
| Workload và transport | AR 30 FPS/100 ms, XR 60 FPS/20 ms, gaming 60 FPS/50 ms. Payload từ hai bitrate tier cho mỗi ứng dụng. RTT near 6/10,25 ms, far 20/30,81/35,82 ms. | Kết hợp cấu hình radio và các mốc RTT từ nhiều nguồn. Thiếu trace đo chung cùng cell, app và GPU. |

Tất cả frame phát trong cửa sổ vào mẫu số. Bị mất HARQ hoặc còn in flight với cận dưới latency quá deadline đều tính miss. Latency unconditional dùng +∞ cho loss và báo cận hoặc giá trị chưa xác định cho censor. P95/P99 trên frame hoàn tất có mẫu số riêng. Báo cả các regime chưa đạt CI 95% hẹp hơn 1 pp ở đủ bốn arm. [Nguồn và locator D3](../D3/SOURCES.md)

## 2. Kết quả đã công bố và phần D3b bổ sung

- SMEC §2.2 Hình 1 báo 7%, 20% và 47% miss cho tải smart stadium tại ba thành phố. §§2.3.1–2.3.2 và App. A.2 mô tả biến động UL, backlog BSR và đuôi compute khi tăng contention. §§7.2–7.3 mô tả tải UL làm đổi luồng request tới GPU. Bài báo không xác nhận các cặp regret hoặc độ nhạy với cửa sổ 4/16/64 s của D3b. [SMEC](https://www.usenix.org/system/files/nsdi26-zhang-xiao.pdf)
- Aljobory và Yazici §§3.1–3.2, (9)/(11) cộng các kỳ vọng để quyết định nơi offload. Li và Zhou §4.1, (13)–(17) cộng transmission, waiting và service. D3b giữ M-common của D3: chia bytes cho average rate, cộng RTT và mean GPU FIFO M/M/1, rồi dùng mean tại deadline gate. Ở D3b, cùng các lựa chọn đó được chấm với số frame đúng hạn/s trong cửa sổ dài hơn. [Aljobory và Yazici](https://doi.org/10.3390/s25113443) · [Li và Zhou](https://doi.org/10.3390/app15084307)
- Ca kiểm LTE/EPA V5 cho 48,2696% competitor grant hữu dụng ở P3-math và 48,1824% ở ns-3. Parity PRB/served bytes khớp 18.000 UE-slot NR được replay. Profile SMEC có p95 replay 15,72/33,263/38,34/43,67 ms so với 15,73/33,025/38,343/43,61 ms gốc theo bốn mức stress. Kiểm native giữa hai engine D3 và D3b ở 4 s khớp 72/72 tổ hợp ca × arm × seed. [Test](/home/vantai/papers/r2/p3disc/D3b/logs/tests_resumed.log) · [Parity](/home/vantai/papers/r2/p3disc/D3b/logs/d3_parity_verified.log)

## 3. Bản đồ regime

Đã ghép đủ 2.210 cặp regime–độ dài mới và 8.840 hàng arm, mỗi khóa xuất hiện đúng một lần. Bảng cộng frame theo cả bốn arm ở ba cột giữa. Mỗi lượt arm mô phỏng cùng cohort với các arm còn lại. Các cột miss và MAE lấy trung bình bằng trọng số regime trên arm near tại quality offered. Sai số miss là M-common trừ R-slot, đơn vị điểm phần trăm (pp). Regret đo frame đúng hạn mất mỗi giây và phần trăm FPS danh định. [Kiểm số khóa](/home/vantai/papers/r2/p3disc/D3b/logs/final_qa.log) · [Inventory](/home/vantai/papers/r2/p3disc/D3b/results/inventory_long.csv) · [Số theo arm](/home/vantai/papers/r2/p3disc/D3b/results/arms_long.csv)

| Cửa sổ | Arm-session | Frame offered | Đúng hạn / hoàn tất | Còn in flight đã biết trễ | R-slot miss near offered | MAE miss |
|---:|---:|---:|---:|---:|---:|---:|
| 4 s | 2.555.200 | 539.135.204 | 46.032.551 / 379.663.311 | 21.893.922 | 89,418% | 8,161 pp |
| 16 s | 638.800 | 539.135.780 | 44.996.704 / 328.392.859 | 87.692.924 | 89,868% | 7,720 pp |
| 64 s | 164.960 | 549.734.700 | 51.301.052 / 306.912.333 | 126.696.385 | 90,129% | 7,471 pp |

Phân bổ số phiên trên mỗi arm là 20/40/80/160 ở 16 s trên 37/76/35/957 regime, và 20/40 ở 64 s trên 148/957 regime. Mức sàn tăng tổng thời gian phát cộng cả bốn arm từ 10.220.800 s ở 4/16 s lên 10.557.440 s ở 64 s, nên tổng frame đúng hạn giữa các độ dài có trọng số khác nhau. Bootstrap 600 lượt theo session, ghép cặp giữa arm và lấy mẫu độc lập giữa độ dài. Wilson guard ở biên giữ CI rộng khi số session thấp. Đạt tiêu chí <1 pp cho cả bốn arm ở 977/141/146 trên 1.105 regime, ứng với 4.224/1.400/1.335 trên 4.420 arm. Giữ toàn bộ regime. [Thống kê](/home/vantai/papers/r2/p3disc/D3b/results/summary_long.csv)

### Ảnh hưởng theo tải và lớp ứng dụng

| Near offered | Regime | Frame offered, 4 → 64 s | R-slot miss, 4 → 64 s | Δ miss pp, CI 95% có Wilson guard |
|---|---:|---:|---:|---:|
| ρ_radio <0,9 | 819 | 91.814.390 → 94.464.032 | 85,770% → 86,711% | +0,942 [−5,445; +1,857] |
| ρ_radio 0,9–1 | 71 | 10.406.308 → 10.406.430 | 99,575% → 99,713% | +0,138 [−7,951; +0,741] |
| ρ_radio >1 | 215 | 32.563.103 → 32.563.213 | 99,961% → 99,986% | +0,025 [−8,664; +0,618] |
| ρ_gpu <0,9 | 118 | 3.292.800 → 5.222.400 | 28,321% → 28,414% | +0,093 [−1,417; +1,456] |
| ρ_gpu 0,9–1 | 27 | 2.073.600 → 2.073.600 | 44,744% → 46,988% | +2,244 [−0,625; +5,102] |
| ρ_gpu >1 | 960 | 129.417.401 → 130.137.675 | 98,184% → 98,929% | +0,744 [−6,982; +1,455] |

Ở 341 regime AR, MAE miss 26,197 → 24,950 → 24,190 pp, và quality regret dương ở 193 → 178 → 173 regime. Ở 341 regime Sobol gaming, MAE miss 0,247 → 0,067 → 0,019 pp, và site regret dương ở 50 → 37 → 31 regime. Các nhóm trên cùng một trục dùng arm near offered. Vì ρ là tải offered, frame bị loại ở UL có thể làm giảm tải thực tới GPU. [Bảng tải, mẫu số và CI của cả ba cặp thời lượng](/home/vantai/papers/r2/p3disc/D3b/results/load_changes.csv) · [Covariate 4 s](/home/vantai/papers/r2/p3disc/D3b/results/covariates_4s.csv) · [Covariate 16 s](/home/vantai/papers/r2/p3disc/D3b/results/covariates_16s.csv) · [Covariate 64 s](/home/vantai/papers/r2/p3disc/D3b/results/covariates_64s.csv)

### Phân loại thay đổi

Mỗi hàng có 1.105 regime. Đổi chiều site/quality dùng chênh số frame đúng hạn có dấu của lựa chọn M-common trừ lựa chọn còn lại. Ngưỡng là 1 pp. Miss error giữ dấu vì mean gate là 0 hoặc 100% và không đổi theo cửa sổ.

| Cặp | Đại lượng | Đổi chiều | Về ≤1 pp | Vượt 1 pp | Tăng | Giảm | Ổn định | Chưa phân loại theo CI |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| 4→16 | Miss error | 0 | 9 | 0 | 0 | 57 | 74 | 965 |
| 4→16 | Site regret | 0 | 5 | 0 | 0 | 3 | 1.092 | 5 |
| 4→16 | Quality regret | 0 | 6 | 1 | 26 | 2 | 977 | 93 |
| 4→64 | Miss error | 0 | 33 | 0 | 1 | 44 | 45 | 982 |
| 4→64 | Site regret | 0 | 8 | 0 | 0 | 0 | 1.093 | 4 |
| 4→64 | Quality regret | 2 | 19 | 1 | 34 | 3 | 976 | 70 |
| 16→64 | Miss error | 0 | 8 | 0 | 0 | 23 | 69 | 1.005 |
| 16→64 | Site regret | 0 | 2 | 0 | 0 | 0 | 1.099 | 4 |
| 16→64 | Quality regret | 1 | 4 | 0 | 18 | 3 | 995 | 84 |

Theo ước lượng điểm 4→64 s có 5 ca quality và 1 ca site đổi chiều. CI giữ được 2 ca quality. Trong 34 ca quality regret tăng theo CI, 28 nằm ở ρ_gpu>1 và 6 ở 0,9–1. Cả 8 ca site regret về ngưỡng ≤1 pp và cả 2 ca quality đổi chiều đều ở ρ_gpu>1. CI theo từng regime, chưa hiệu chỉnh đa kiểm định. [Phân tầng đầy đủ theo app panel và 3×3 tải radio/GPU, gồm cả số đếm điểm](/home/vantai/papers/r2/p3disc/D3b/results/change_counts.csv) · [Hiệu số theo ID](/home/vantai/papers/r2/p3disc/D3b/results/changes.csv)

### R² ngoài fold

Cùng bin của D3, 4 fold cố định theo ID trên 1.024 Sobol, backfill bằng mean train ở 3 lượt thiếu bin khi không tách app. Bảng dùng hai trục ρ_radio và ρ_gpu. ρ_gpu có mặt trực tiếp trong M-common nên mức phù hợp cao của sai số miss chưa xác nhận một cơ chế chung.

| Cửa sổ | Sai số miss | Site regret | Quality regret |
|---:|---:|---:|---:|
| 4 s | 0,9075 | 0,0104 | 0,7392 |
| 16 s | 0,9071 | 0,0105 | 0,6949 |
| 64 s | 0,9063 | 0,0020 | 0,6477 |

[Đủ các lựa chọn trục và cột tách app](/home/vantai/papers/r2/p3disc/D3b/results/collapse_long.csv) · [Bản đồ lưới 4 s](/home/vantai/papers/r2/p3disc/D3b/results/plot_4s/grid.png) · [16 s](/home/vantai/papers/r2/p3disc/D3b/results/plot_16s/grid.png) · [64 s](/home/vantai/papers/r2/p3disc/D3b/results/plot_64s/grid.png)

## 4. Mẫu bất thường

| Ca và đại lượng | 4 s | 16 s | 64 s |
|---|---:|---:|---:|
| S0331 quality regret, frame/s | 17,227 [17,111; 17,352] | 17,187 [17,064; 17,323] | 17,152 [16,968; 17,313] |
| S0798 site regret, frame/s | 5,286 [4,619; 5,860] | 1,784 [1,332; 2,249] | 0,565 [0,351; 0,829] |
| S0798 near-low miss, % | 91,190 [90,047; 92,302] | 97,026 [96,144; 97,779] | 99,059 [98,537; 99,415] |
| S0087 near-high miss, % | 6,146 [5,683; 6,644] | 5,927 [5,385; 6,497] | 5,760 [5,532; 5,998] |

**S0331.** AR 30 FPS, deadline 100 ms, 76.800 frame mỗi arm ở mỗi độ dài. M-common chọn 8 Mbps, còn R-slot cho 4 Mbps nhiều frame đúng hạn hơn. Khi tăng payload, ρ_UL tăng từ 0,792 lên 1,122 và ρ_gpu giữ 0,539. Các cận latency, clock và loss HARQ đều kiểm theo cùng quy tắc D3. Quality regret ở 64 s đạt 57,17% FPS. Chênh 4→64 s là −0,253 pp [−1,029; +0,530], giữ dấu tác động nhưng chưa xác nhận toàn khoảng nằm trong ±1 pp. Cặp quyết định chưa được xác nhận trong SMEC §2.3.1.

**S0798.** Gaming 60 FPS, deadline 50 ms, ρ_radio=0,383, ρ_gpu near/far=1,079/0,894 và RTT near/far=6/35,82 ms. M-common chọn far. Xác suất frame near-low trượt tăng dần với độ dài, đúng kỳ vọng ở ca GPU quá tải này. Mức regret 64 s nhỏ hơn 1% FPS theo ước lượng điểm, khoảng paired phía trên vẫn đi qua ngưỡng. Near đạt 13.533/153.614, 4.568/153.603 và 1.446/153.597 frame đúng hạn. Far đạt 0 ở cả ba cửa sổ. Site regret giảm 7,87 pp FPS [−9,09; −6,72]. Arm near-low có 271 frame còn in flight ở 64 s và tất cả đã trễ tại drain cap. Mức tăng miss phù hợp với thời gian chờ kéo dài ở ca GPU này. Cặp quyết định chưa được xác nhận trong các mục nguồn đã rà. [Hồ sơ ca D3](../D3/REPORT.md)

**S0599 đổi chiều lợi thế quality.** AR 30 FPS, deadline 100 ms, PF/DDDSU. M-common luôn chọn 4 Mbps. Chênh đúng hạn của 4 trừ 8 Mbps tính theo FPS danh định là +6,59 pp [5,37; 7,96] ở 4 s, +2,57 pp [1,16; 4,11] ở 16 s, −2,83 pp [−4,53; −1,08] ở 64 s. Tại 64 s, mỗi arm phát 76.800 frame. Arm 8 Mbps mất 23.689 frame ở UL, so với 14.671 ở 4 Mbps, và vẫn có 15.197 frame đúng hạn so với 13.021. ρ_gpu offered=1,079 ở cả hai. Kiểm clock, bảo toàn frame, mẫu số, pairing và censor (0 ở hai arm near). Quan sát phù hợp với hiện tượng giới hạn luồng vào GPU trong SMEC §§7.2–7.3, còn cơ chế của ca này cần trace tại ranh giới UL–GPU. [Số theo arm](/home/vantai/papers/r2/p3disc/D3b/results/arms_long.csv)

**Ca đổi chiều thứ hai và regret tăng.** S0959 cũng có ρ_gpu=1,079. Chênh 4 trừ 8 Mbps từ +3,16 pp [2,07; 4,47] sang −5,46 pp [−7,28; −3,58] trên 76.800 frame mỗi arm ở mỗi độ dài. Quality regret ở 64 s là 1,638 frame/s [1,075; 2,184]. Ở S0272, ρ_gpu=1,145, quality regret tăng 4,734 → 6,890 → 8,712 frame/s. Chênh 4→64 s là +13,26 pp FPS [10,66; 15,48]. Hai ca cùng dùng mẫu số deadline 100 ms và retention của loss/censor. S0343 là ca miss error giảm mạnh nhất theo điểm, +24,33 → +4,49 pp, chênh −19,84 pp [−22,80; −16,69], trong khi quality regret tăng 1,825 → 3,443 frame/s. Sai số miss của một arm và regret giữa hai arm phản ánh hai đại lượng khác nhau. Các cặp này chưa được xác nhận trong những mục SMEC đã rà. [Hiệu số có CI](/home/vantai/papers/r2/p3disc/D3b/results/changes.csv)

## 5. Vùng ít hiệu ứng và giới hạn

- Toàn bộ **342 regime XR và 81 ô lưới gaming** có site regret và quality regret bằng 0 ở mọi độ dài, với near offered miss 100%. Mọi arm XR có 0 frame đúng hạn. Ở lưới, cả hai regret bằng 0 và các đại lượng latency vẫn thay đổi. G00 có p99 trên frame hoàn tất tăng 1.859,631 → 5.364,267 → 17.002,183 ms. G88 tăng 5.364,425 → 12.182,289 → 40.116,224 ms. Lưới phủ ρ_gpu≥1,079 và ρ_radio≥0,921. [Inventory](/home/vantai/papers/r2/p3disc/D3b/results/inventory_long.csv) · [Theo regime 64 s](/home/vantai/papers/r2/p3disc/D3b/results/regimes_64s.csv)
- S0087 là kiểm độ nhạy tải nhẹ với ρ_radio=0,403 và ρ_gpu=0,539. Miss gần 6% trên 9.600/9.600/38.400 frame. Δ miss 4→64 s là −0,385 pp [−1,112; +0,315], sát biên ổn định và chưa đủ để xác nhận nằm trong ±1 pp. Regret chọn site luôn 0 theo điểm. Quality regret giữ 0,609/0,622/0,600 frame/s. [Ca đối chiếu](/home/vantai/papers/r2/p3disc/D3b/results/cases.csv)
- Ở 64 s, CI phía trên của site regret nằm trong 1% FPS ở 1.092/1.105 regime, và quality regret ở 982/1.105. Với miss error chỉ 90/1.105 regime nằm trọn ±1 pp theo CI có guard, so với 841/1.105 ở 4 s. Sự giảm độ chính xác ở biên gắn với số session độc lập thấp hơn. Tỉ lệ 100% theo điểm vẫn xuất hiện ở 739/772/803 regime qua ba độ dài.
- Trên near offered đã hoàn tất, không có p99 tổng vượt tổng p99 thành phần ở 1.105 regime của mỗi độ dài. Có 90.868.977/69.931.969/61.719.655 frame hoàn tất làm cơ sở cho so sánh theo thứ tự thời lượng. P99 unconditional chỉ xác định được theo luật loss/censor. Chưa xác nhận cơ chế hoặc độ lớn effect trên hệ thống thật. GPU dùng mẫu AR đọc vòng, còn endpoint và ghép clock liên tầng thiếu dữ liệu. Báo cáo này mô tả độ nhạy trong mô phỏng. [Theo chế độ](/home/vantai/papers/r2/p3disc/D3b/results/summary_long.csv)

## 6. Phép đo tiếp theo

Phát lại cặp AR 4/8 Mbps của S0599 trên cùng một UE/cell với 30 FPS và deadline 100 ms, theo dõi mỗi giây qua 64 s sau warm-up. Đồng bộ ingress UL, timestamp trước/sau queue GPU và ID frame tới UE. Cặp đo này kiểm liệu arm 8 Mbps nạp ít request GPU hơn và thời điểm lợi thế đổi chiều có đi cùng queue GPU tích lũy hay không.


## Vận hành và kiểm chứng

Phiên Codex dừng lúc khoảng 09:35 ICT do đổi tài khoản. Lần mở lại 09:37:29 báo “Your access token could not be refreshed because you have since logged out or signed in to another account”. GCP chạy xuyên qua lần đổi tài khoản và đã kết thúc rc=0. Log cũ giữ nguyên. Bốn kernel Kaggle đã được gửi lần đầu trước khi phiên cũ thoát. Lần đầu gặp `StopIteration` khi tìm archive vì dataset đã được giải nén khi mount. Sau khi sửa mount, một kernel còn gặp `run_shard.sh: line 28: /usr/bin/time: No such file or directory`. Bản tiếp theo kiểm input SHA-256 và dùng `resource.getrusage` cho timing ở môi trường thiếu GNU time. Gemini C4 nhận shard và chạy trên V5E1 24 core. [Manifest sự kiện](/home/vantai/papers/r2/p3disc/D3b/results/server_events.csv) · [Log lần trước](../logs/D3b.run1.log)

| Máy | vCPU / worker | Job sweep | Job đối chiếu | CPU-s gồm build | Wall từ start đến end | Peak RSS tiến trình build hoặc chạy (KiB) |
|---|---:|---:|---:|---:|---:|---:|
| GCP pilot | 32 / 5 | 5 pilot | 0 | 101,44 | 00:31 | 147.464 |
| GCP sweep | 32 / 30 | 1.401 | 3 | 20.395,22 | 11:23 | 147.416 |
| Colab C4 | 24 / 24 | 581 | 3 | 7.006,51 | 05:01 | 140.208 |
| Kaggle 1, Xeon | 4 / 4 | 57 | 3 | 1.197,959 | 05:09 | 138.700 |
| Kaggle 2, Xeon | 4 / 4 | 57 | 3 | 1.274,860 | 05:30 | 138.844 |
| Kaggle 3, EPYC | 4 / 4 | 57 | 3 | 615,404 | 02:40 | 138.632 |
| Kaggle 4, Xeon | 4 / 4 | 57 | 3 | 1.215,559 | 05:15 | 138.740 |

Tổng build và chạy hoàn tất là **31.806,95 CPU-s**, gồm 20.496,66 ở GCP, 7.006,51 ở Colab và 4.303,78 ở Kaggle. GCP có thêm 2,17 CPU-s đã đo cho build và khởi chạy pilot lỗi v2. GCP pilot v3 báo `nproc=1` khi môi trường OpenMP bị giới hạn, trong khi runner dùng 5 worker, GNU time đo 347% CPU và sweep chính ghi 32 vCPU. CPU chính cao hơn dự toán 20.615 CPU-s và thấp hơn trần 120.000. Wall toàn sweep **20:59**, từ 02:28:43 đến 02:49:42 UTC, gồm thời gian các shard bắt đầu lệch nhau. Thời gian CPU của ghép bản cuối, kiểm arm và phân tích lần lượt 4,55/1,56/54,55 s trên laptop giới hạn hai core. Chi phí đầu cuối của phiên Colab là **0,57 CU**, từ 139,09 xuống 138,52, với 0 assignment còn mở sau khi C4 dừng. GCP VM tiếp tục chạy. [Manifest máy, phiên bản và thời gian](/home/vantai/papers/r2/p3disc/D3b/results/server_manifest.csv) · [Phân bổ thực theo ID](/home/vantai/papers/r2/p3disc/D3b/results/regime_manifest.csv) · [Biên bản Colab](/home/vantai/papers/r2/p3disc/D3b/shards/colab/c4_logs/SUMMARY.md)

Cả sáu shard build `slot.so` riêng với `g++ -O3 -std=c++17 -fPIC -shared slot.cc -o slot.so`. GCP dùng Python 3.14.5 / numpy 2.5.3 / g++ 11.4.0, Colab 3.13.18 / 2.4.6 / 13.3.0, Kaggle 3.13.18 / 2.1.3 / 13.3.0. Ba ca S0087, S0331, S0798 tại 64 s cho 15/15 mảng session khớp với GCP. Ba tệp Colab khớp byte. Mười hai tệp Kaggle có sai khác ở `completed_mean`, tối đa 1,819×10⁻¹² ms. Tính lại từ tổng latency µs nguyên và số completion cho cùng thương số. Sai khác nằm ở phép cộng float khi NumPy lấy trung bình latency từng frame. Mọi trường quyết định và mô hình M-common khớp D3 ở 8.840 hàng arm. [Đối chiếu máy](/home/vantai/papers/r2/p3disc/D3b/results/cross_server.csv) · [Kiểm M-common](/home/vantai/papers/r2/p3disc/D3b/logs/verify_release.log)

Các lệnh chính đã chạy:

```bash
python3 -IB driver.py unittest -v tests.test_d3 tests.test_long
rsync -az dt4n-gcp:p3disc/D3b/gcp/out/ shards/gcp/out/
python3 -IB driver.py kaggle_lane collect kaggle3
kaggle kernels output vantai13/p3-d3b-long-cpu-kaggle1/3 --file-pattern '^kaggle1-out[.]tar[.]gz$' -p shards/kaggle_delivery/fetched_versioned/kaggle1
python3 -IB driver.py collect_long
python3 -IB driver.py verify_release ../D3/results/arms.csv results
python3 -IB driver.py analyze_long ../D3/raw/sweep
sha256sum -c --quiet SWEEP_INPUTS.sha256
```

Test laptop đạt 7/7. Native parity D3 đạt 72/72 sau khi chạy lại job bị dừng khi đổi tài khoản. Audit mẫu số kiểm bảo toàn frame, tổng chặng theo µs, offered bằng nhau giữa arm, CI chứa ước lượng, đủ ID và regret không âm. Cả sáu shard đã kiểm SHA-256. Tất cả regime theo kế hoạch đều có kết quả. [Kiểm cuối](/home/vantai/papers/r2/p3disc/D3b/logs/final_qa.log) · [Raw và mã kiểm](/home/vantai/papers/r2/p3disc/D3b/SHA256SUMS) · [Danh mục hiện tượng](PHENOMENA.csv)

Các lỗi triển khai và truyền đã phục hồi:

- Hai pilot GCP trước lần thành công ghi `The virtual environment was not created successfully because ensurepip is not available.`, `ModuleNotFoundError: No module named 'numpy'`, `Because numpy was not found in the cache and you require numpy==2.5.3, we can conclude that your requirements are unsatisfiable.` và `ValueError: not allowed to raise maximum limit`. Môi trường 3.14 được dựng trong lane từ gói đã có trên VM. Phiên pilot thành công có timing đủ 5/5. [Log pilot](/home/vantai/papers/r2/p3disc/D3b/shards/pilot) · [Nhật ký lỗi ban đầu](/home/vantai/papers/r2/p3disc/D3b/logs/operational_notes.md)
- Kaggle trả `timed out after 150 seconds` ở upload dataset ban đầu và có lỗi kết nối khi hỏi trạng thái. Lần đầu chạy bốn kernel gặp `StopIteration`, sau đó Kaggle 1 gặp `run_shard.sh: line 28: /usr/bin/time: No such file or directory`. Sau khi sửa mount và timing, bốn kernel hoàn tất. Lượt tải Kaggle 1 gặp `Connection to www.kaggleusercontent.com timed out. (connect timeout=300)`, tải lại thành công theo version 3. Phần chữ ký tạm trong URL được che trong log. [Log Kaggle](/home/vantai/papers/r2/p3disc/D3b/logs/kaggle)
- Colab gặp hai lần `WebSocketConnectionClosedException: socket is already closed.` khi poll và đóng gói. C4 thử lại thành công, đã kiểm 594/594 tệp dự kiến và ghi DONE_COLAB. [Log Colab](/home/vantai/papers/r2/p3disc/D3b/shards/colab/c4_logs/SUMMARY.md)
- Lần đầu chạy lại parity từ command log gặp `SyntaxError: unexpected character after line continuation character` do escape dấu nháy của log, sửa rồi đạt 72/72. Hai lần thử collector trung gian báo `No such file or directory` do đường dẫn checksum pilot và đọc khi rsync còn dang dở. Sau khi sửa thư mục kiểm và đợi rsync xong, collector cuối hoàn tất rc=0. [Parity](/home/vantai/papers/r2/p3disc/D3b/logs/d3_parity_verified.log) · [Collect cuối](/home/vantai/papers/r2/p3disc/D3b/logs/collect_final.log)

Ba câu đọc kết quả

1. Vì sao quality regret S0331 giữ mức cao, trong khi site regret S0798 giảm theo độ dài?
2. Ở S0599, số frame mất tại UL và số frame đúng hạn biến đổi thế nào khi lựa chọn tốt đổi từ 4 sang 8 Mbps?
3. Vì sao 0 regret ở XR và lưới gaming vẫn đi cùng 100% miss ở near offered?
