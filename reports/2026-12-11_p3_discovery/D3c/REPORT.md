# D3c · Độ phủ của mô hình trễ trung bình trên lưới tải radio–GPU

Doan Van Tai phụ trách. Codex triển khai và tổng hợp ngày 11/12/2026 theo briefs COMMON/D3/D3c. **Đã chấm 147/147 ô khả thi trên 288 ID thiết kế.** Đây là khảo sát khám phá trên mô phỏng R-slot. Câu hỏi là ở đâu dự báo miss và hai quyết định site/quality của M-common lệch so với R-slot khi kéo cohort lên 64 s.

Lượt trước dừng lúc 09:35 UTC+7 vì đổi tài khoản. Tiếp tục khoảng 09:38. Đã kiểm SHA-256 của CHOICES, giữ 5 checkpoint pilot và nạp lại đúng 20 session/ô theo seed gốc. Phụ lục chỉ dùng timing pilot và thông số thiết kế để khóa phân bổ trước khi đọc outcome. [Quy ước](CHOICES.md) · [Phụ lục](CHOICES.addendum.2026-12-11.md)

## 1. Inventory và độ phủ

| Nguồn | Trường, đơn vị và clock | Phạm vi |
|---|---|---|
| SMEC Dallas, commit ef885cf7 | Frame ID cục bộ, inference tính bằng ms, 4 log/mức stress 0/20/40/60 | 28.784 mẫu inference dùng để replay, 7.196/mức sau loại frame 0 từ 16 log. Khoảng 960 s theo 30 fps danh định. Thiếu đồng bộ với grant/HARQ, mã UE/cell và utilization GPU đo trực tiếp. Gaming và XR dùng proxy service AR. |
| D3/P3-math M10_v23 và tham số NR | TBS byte, PRB/RBG, MCS, TDD, PF, SR/BSR, HARQ, clock slot 0,5/1 ms và sự kiện µs | Mỗi ô có 1 cell n78 và 1 UE ứng dụng. AR có 6 UE kể cả tải nền, gaming có 3, hai XR có 1 và 5. Thiếu chuỗi đo radio và GPU chung trên một đường. |
| Lưới AR từ S0468 | 30 fps, 4/8 Mbps, hạn 100 ms, 40 MHz/30 kHz, 7DS2U, PF/MCS23, CV kích thước 0,030, RTT near/far 10,25/20 ms | 88/121 ô thô và 22/22 ô đường mịn khả thi. Tải GPU sàn 0,5393. Chỉ BE và job đồng cư thay đổi. |
| Lưới gaming từ S0906 | 60 fps, 8/30 Mbps, hạn 50 ms, 80 MHz/30 kHz, DDDSU, PF/MCS18, CV kích thước 0,105, RTT 6/20 ms | 33/121 ô thô và 2/22 ô đường mịn khả thi. Tải GPU sàn 1,0787. Cả đường radio tại GPU 0,60 bất khả thi. Đường GPU chỉ khả thi ở 1,08 và 1,10. |
| XR từ S0026/S0003 | 60 fps, 30/45 và 45/60 Mbps, PDB 10 ms trên clock gNB→UE | Hai cấu hình, bốn arm/cấu hình. Frame đã tới gNB là mẫu số. Ghi riêng loss UL, frame chưa tới gNB trước khi dừng và censor trong PDB. Thiếu clock render/display để chấm motion-to-photon. |

Tổng cộng 288 ID, gồm 147 khả thi và 141 yêu cầu tải GPU thấp hơn mức có thể tạo. Tải nền không âm. Trục lưới dùng tải offered danh định của near high. Với các ô đã chạy, tải riêng của cả bốn arm được lưu theo công thức D3. Đây là tải offered trên dung lượng quy ước, có thể khác lượng công việc thật đi vào GPU sau loss UL. Mỗi session có warm-up 1 s, 64 s phát frame và tối đa 5 s drain. Seed lấy từ SHA-256 theo vai trò grid_cov và ID, độc lập với máy. Phiên bootstrap theo session, bốn arm ghép cặp. [Thiết kế và ngưỡng](CHOICES.md) · [Bảng thiết kế](</home/vantai/papers/r2/p3disc/D3c/results/design_cov.csv>)

## 2. Kết quả đã công bố và phép đo bổ sung

- SMEC §§2.2–2.3, Hình 1–4 báo miss SLO và tail tăng khi tải radio hoặc compute tranh chấp. §4.1 dùng BSR làm tín hiệu backlog, §§7.2–7.3 minh họa tương tác giữa hai tầng, App. A.1–A.2 mô tả workload và stress GPU. D3c giữ các phân bố inference từ artifact và lượng hóa sai số gate mean cùng regret trên các mức tải có kiểm soát. [SMEC](https://www.usenix.org/system/files/nsdi26-zhang-xiao.pdf)
- Aljobory và Yazici §§3.1–3.2, (9), (11) cộng các kỳ vọng truyền và compute khi chọn edge server. Li và Zhou §4.1, (13)–(17) cộng trễ truyền với hàng đợi có service exponential. M-common là một dạng đại diện dùng rate trung bình, RTT, một hàng đợi M/M/1 và gate mean. Các tham số PHY, HARQ và RTT kế thừa D3. [Aljobory và Yazici](https://doi.org/10.3390/s25113443) · [Li và Zhou](https://doi.org/10.3390/app15084307) · [Nguồn D3](../D3/SOURCES.md)
- TR 38.838 V17.0.0 §5.1.1.3 và Bảng 5.3.1-1 đặt PDB baseline 10 ms cho VR DL single-stream ở 60 fps, 30/45 Mbps và 60 Mbps tùy chọn. D3c áp clock này cho giữa gNB và UE, xem một frame video như đơn vị hoàn tất trong mô phỏng. Mốc 20 ms của TR 26.928 §6.2.4.2 thuộc motion-to-photon. Giữ kết quả XR theo clock DL, với mẫu số công bố riêng. [TR 38.838](https://www.3gpp.org/ftp/Specs/archive/38_series/38.838/38838-h00.zip) · [TR 26.928](https://www.etsi.org/deliver/etsi_tr/126900_126999/126928/18.00.00_60/tr_126928v180000p.pdf#page=67)

## 3. Bản đồ regime

Sai số miss là dự báo M-common trừ R-slot, theo điểm phần trăm. Bản đồ dùng near high, còn regret lấy từ bốn arm. Site chọn near/far ở tier offered. Quality chọn tier ở near. Regret là số frame đúng hạn bị mất trên mỗi giây cohort so với arm tốt nhất trong cùng cặp xét. CI 95% là CI danh nghĩa theo ô, bootstrap theo session có Wilson guard cho miss. Rule dừng dùng khoảng cách lớn hơn từ ước lượng tới hai cận. Cận dưới regret dương được tính là có bằng chứng sai quyết định trong ô. Hai trục lưới là tải offered và CI trong từng ô thể hiện biến động giữa các seed.

### AR và gaming

| Ứng dụng và lát cắt | Đã chấm / thiết kế | Lạc quan / bi quan / sai số nhỏ | MAE miss (pp) | Site sai theo CI | Quality sai theo CI |
|---|---:|---:|---:|---:|---:|
| AR, lưới thô | 88 / 121 | 17 / 55 / 16 | 25,82 | 8 / 88 | 40 / 88 |
| AR, quét radio tại GPU 0,60 | 11 / 11 | 11 / 0 / 0 | 75,60 | 11 / 11 | 11 / 11 |
| AR, quét GPU tại radio 0,60 | 11 / 11 | 0 / 11 / 0 | 47,12 | 0 / 11 | 4 / 11 |
| Gaming, lưới thô | 33 / 121 | 0 / 0 / 33 | 0,098 | 0 / 33 | 0 / 33 |
| Gaming, quét radio tại GPU 0,60 | 0 / 11 | — | — | — | — |
| Gaming, quét GPU tại radio 0,60 | 2 / 11 | 0 / 0 / 2 | 0,355 | 0 / 2 | 0 / 2 |

MAE là trung bình không trọng số theo ô của trị tuyệt đối sai số near high. Trên lưới thô, miss quan sát của near high là 37,49–99,98% ở AR và 99,54–100% ở gaming. 40 ô AR và 15 ô gaming của lưới thô vượt trần tải nền 0,5 lần dung lượng D3. Toàn bộ 11 điểm đường radio mịn của AR cũng vượt trần này. Đường GPU mịn của AR giữ nguyên tải nền trong dải D3. Mọi arm khả thi đạt tiêu chí CI đã định, gồm 588/588 arm. Với AR/gaming, khoảng cách xa nhất từ ước lượng đến biên là 0,996 pp. Chênh tải thực hiện so với đích lớn nhất là 2,22×10⁻¹⁶. Các ô dùng 22.600 session, 90.400 arm-session và 187.699.160 lượt frame E2E cộng 11.796.492 lượt frame phát trong panel XR. Số session mỗi ô ở các mốc 20/40/80/160/320/384/640 lần lượt xuất hiện ở 44/19/24/11/36/10/3 ô. [Lưới hợp nhất](</home/vantai/papers/r2/p3disc/D3c/results/grid_cov.csv>) · [CI, tải và thành phần theo arm](</home/vantai/papers/r2/p3disc/D3c/results/arms_cov.csv>) · [Bản đồ](</home/vantai/papers/r2/p3disc/D3c/results/regime_maps.pdf>)

Trên lưới thô AR, 43/80 cặp ô radio kề nhau và 48/77 cặp GPU kề nhau có mức miss tăng với hai CI theo ô tách rời. Không có cặp giảm có hai CI tách rời. Đây là so sánh mô tả giữa các CI danh nghĩa. Ở đường radio (GPU 0,60), near high tăng 57,37→93,52% miss khi tải radio tăng 0,90→1,10. Ở đường GPU (radio 0,60), near high tăng 42,34→67,99% khi GPU tăng 0,90→1,10. Như vậy kiểm tra tăng miss đạt theo chiều chung của AR, nhưng vừa vượt 1 ở GPU chưa dẫn tới miss gần 100%. Ở góc AR 1,30/1,30, chỉ 6/38.400 frame near high đúng hạn. Gaming đã nằm sát bão hòa ngay tại đích GPU 1,10, với 6/22 cặp GPU kề nhau có CI tăng tách rời và 0/30 cặp radio như vậy. [So sánh ô kề nhau](</home/vantai/papers/r2/p3disc/D3c/results/adjacent_grid.csv>)

Trên đường radio AR, cả 11 điểm có cận dưới regret site và quality dương. Điểm đầu 0,90 đã có regret, nên chưa định vị được điểm bắt đầu từ đường này. Cả hai arm near high và far high dùng cùng radio, nên khi qua tải 1, hai site cùng đi qua ngưỡng tải radio. Site regret lớn nhất ở AR094, nơi M-common chọn far với mean 71,27 ms thay cho near 79,50 ms. Hai site đạt lần lượt 10,935 và 11,096 frame/s, chênh 0,161 [0,147–0,176] qua 320 session, tương đương 0,54% FPS. Trên đường GPU, quality regret quan sát bằng 0 từ 0,90 tới 1,02. Tại AU102 cận trên còn 0,194 frame/s. Điểm đầu có CI hoàn toàn dương là 1,04 với 0,997 [0,793–1,196] frame/s. Cả hai tier đã vượt tải GPU nominal 1 và gate mean đã trượt ở cả hai. Ảnh hưởng quan sát được xuất hiện sau lần vượt 1 trong đường cắt này. [Đường mịn đầy đủ](</home/vantai/papers/r2/p3disc/D3c/results/fine_lines.csv>)

### XR trên đường gNB→UE

Mỗi dòng có 384 session, trong đó 1.474.557 frame phát ở X0026 và 1.474.566 ở X0003 cho từng arm. Cột CI gồm bất định do censor khi frame tới gNB chưa đủ 10 ms trước khi dừng. Số đếm ngoài mẫu số gồm loss UL và những frame chưa vào DL.

| ID, arm | Đúng PDB / đến gNB | Chưa tới gNB | Censor chưa phân giải | R-slot miss CI 95% | M-common DL mean |
|---|---:|---:|---:|---:|---:|
| X0026 near, 30 Mbps | 19.275 / 1.240.370 | 234.187 | 185 | 98,399–98,476% | 15,04 ms |
| X0026 near, 45 Mbps | 0 / 1.240.370 | 234.187 | 185 | 99,983–100% | 22,55 ms |
| X0026 far, 30 Mbps | 2.616 / 1.391.967 | 82.590 | 0 | 99,789–99,834% | 15,04 ms |
| X0026 far, 45 Mbps | 0 / 1.391.967 | 82.590 | 0 | 99,010–100% | 22,55 ms |
| X0003 near, 45 Mbps | 42.036 / 819.781 | 654.785 | 121 | 94,800–94,929% | 9,61 ms |
| X0003 near, 60 Mbps | 1.858 / 819.781 | 654.785 | 125 | 99,746–99,784% | 12,81 ms |
| X0003 far, 45 Mbps | 47.145 / 1.474.560 | 6 | 0 | 96,737–96,867% | 9,61 ms |
| X0003 far, 60 Mbps | 0 / 1.474.560 | 6 | 0 | 99,010–100% | 12,81 ms |

X0003 far 45 Mbps có 47.145 frame đáp ứng PDB DL dù RTT 20 ms. D3 báo 0 frame XR đúng hạn trên clock release-to-reassembly 20 ms ở 342/342 regime. Khác clock và mẫu số khiến hai kết quả không đo cùng đại lượng. Ở X0003, 9,61 ms theo M-common dự báo mọi frame 45 Mbps đạt PDB, trong khi chỉ 5,13% ở near và 3,20% ở far đáp ứng. Chênh mẫu số tới gNB giữa hai site ở X0003 lớn đến mức không thể dùng phần trăm PDB để xếp hạng QoS đầu cuối. [R3, đối chiếu budget](../R3/REVIEW.md)

## 4. Mẫu hình bất thường đã kiểm

**Mô hình lạc quan ở tải thấp nhất khả thi của AR.** A030060 có tải radio/GPU 0,30/0,60. Mean 65,26 ms qua gate 100 ms, R-slot miss 14.526/38.400 frame, tức 37,83% [37,32–38,34%], qua 20 session. Có 14.034 loss UL, 488 loss DL và 4 miss trên frame hoàn tất. Đếm loss và kiểm clock giải thích cỡ sai số trong engine. R3 từng thấy độ lớn miss rất nhạy với BLER của D3 ở S0004. SMEC ghi nhận miss ở tải thấp và cạnh tranh UL, còn độ lớn từ luật HARQ này chưa có xác nhận thực địa. [R3](../R3/REVIEW.md) · [SMEC §§2.2–2.3](https://www.usenix.org/system/files/nsdi26-zhang-xiao.pdf)

**AR tăng bitrate có thể cho nhiều frame đúng hạn hơn khi GPU nominal quá tải.** AU110 ở tải radio 0,60 và GPU 1,10 cho mean vô hạn ở cả hai tier. Fallback 4 Mbps đạt 100.345/614.400 frame, còn 8 Mbps đạt 196.645/614.400. Regret 4,70 frame/s [4,56–4,86] qua 320 session, bằng 15,67% FPS danh định. Loss UL ở 4/8 Mbps lần lượt 136.246/221.600, không có censor ở hai arm. Từ số frame qua UL và tốc độ job nền 31,19/s, tải GPU tính theo job đã vào trong cohort xấp xỉ 0,980/0,905. Mean chờ GPU trên frame hoàn tất là 329,37/86,46 ms. Đây là dấu hiệu phù hợp với việc loss UL giảm số job vào FIFO ở 8 Mbps. Loại loss giữ trong mẫu số, và sự phụ thuộc vào HARQ/GPU proxy chưa được tách bằng can thiệp. SMEC §§7.2–7.3 mô tả tương tác giữa hai tầng. Số liệu D3c thuộc một cặp tier cụ thể của mô phỏng. [SMEC](https://www.usenix.org/system/files/nsdi26-zhang-xiao.pdf)

**Sai số đổi dấu khi gate mean bước qua deadline.** Giữ tải radio 0,60 và tăng tải GPU từ 0,70 lên 0,80. Ở A060070/A060080, dự báo mean near high tăng 84,05→114,02 ms và nhãn mô hình đổi từ 0% sang 100% miss. Miss quan sát tăng 39,55→40,00%, mỗi ô 20 session và 38.400 frame. Sai số đổi từ −39,55 pp [−40,21; −38,87] thành +60,00 pp [+59,32; +60,70]. Hai CI của miss R-slot giao nhau. Các điều kiện PHY, FPS, tier, RTT và deadline giữ cố định, chỉ số job đồng cư khác. R3 đã thấy hai dấu sai số ở các regime D3 có covariate khác nhau. Hai ô D3c cô lập được việc đổi dấu theo tải GPU trong mô hình. [R3](../R3/REVIEW.md)

**Quality regret AR tăng qua tải UL 1 khi gate còn cho 8 Mbps.** Trên đường radio với GPU 0,60, regret đã đạt 10,20 frame/s [9,97–10,43] ở tải 0,90 và lên 21,14 [20,86–21,40] ở 1,10. Ở AR110, tải UL của 8/4 Mbps là 1,10/0,959. M-common cho 92,80 ms ở 8 Mbps dưới hạn 100 ms. R-slot cho 19.907/307.200 frame đúng hạn ở 8 Mbps và 236.365/307.200 ở 4 Mbps, 160 session/arm. Regret bằng 70,46% FPS danh định. Trong 167.341 miss đã hoàn tất của 8 Mbps, 167.146 có UL là chặng dài nhất. Ngoài nhóm đó còn 111.835 loss UL, 3.611 loss DL và 4.506 censor. Đường radio mịn dùng tải nền vượt trần D3 cũ 0,5 lần dung lượng quy ước, nên độ lớn thuộc một phép thử độ nhạy. R3 quan sát một ca tương tự trên S0331 với cấu hình radio khác. [R3](../R3/REVIEW.md)

**So với D3 và R3.** Với các covariate cố định và cặp tải gần nhất theo khoảng cách Euclid, D3 S0468 (0,703/1,079) có miss near high 64,68% [63,46–65,82%] và quality regret 0,87 frame/s ở cohort 4 s. D3c A070110 (0,70/1,10) có 70,81% [70,32–71,29%] và 4,28 frame/s ở 64 s. D3 S0906 (0,486/1,079) có miss 93,02% [92,16–93,85%], còn G050110 (0,50/1,10) có 99,63% [99,29–99,84%]. Cả hai ca gaming đó có site/quality regret 0. Các cặp thay đồng thời cohort, tải và seed, nên chênh lệch mang tính mô tả. R3 giữ cùng regime và kéo dài từ 4 tới 64 s. S0331 giữ quality regret 17,27 frame/s [17,14–17,39], còn site regret S0798 giảm 5,10→0,51 frame/s [0,36–0,68]. S0331 giúp kiểm xem hiệu ứng ở AR có tồn tại ngoài 4 s. S0798 cho thấy cần dè dặt với regret gaming ở cửa sổ ngắn. [Đối chiếu D3](</home/vantai/papers/r2/p3disc/D3c/results/comparison_d3.csv>) · [Số đếm R3 theo cohort](../R3/transient.csv)

**Regret quality giảm về 0 khi tải radio tiếp tục tăng.** Trên lưới thô tại GPU 0,60, A110060 có regret 20,76 frame/s [20,52–21,00]. Ở A120060, mean 8 Mbps tăng lên 112,35 ms, M-common chuyển sang fallback 4 Mbps, và regret quality về 0. R-slot ở A120060 đạt 0,662 frame/s tại 8 Mbps và 23,128 tại 4 Mbps, trên 153.600 frame mỗi arm qua 80 session. Sai số miss 8 Mbps chuyển từ −92,43 pp ở A110060 sang +2,21 pp ở A120060 do gate đổi nhãn. Hai ô dùng tải nền ngoài miền D3 cũ. Đã kiểm luật fallback, clock, tải từng arm và số frame đúng hạn. D3/R3 có ca quality sai qua tải UL 1, chưa thấy khoảng giảm regret liền kề này trong các nguồn đã đọc. [Chi tiết bốn arm](</home/vantai/papers/r2/p3disc/D3c/results/arms_cov.csv>)

## 5. Vùng không thấy hiệu ứng và giới hạn đo

- Cả 35 ô gaming khả thi có site và quality regret quan sát bằng 0, gồm 33 ô thô và 2 ô GPU mịn. Độ phủ giới hạn ở GPU near từ 1,08. Regret bằng 0 vẫn có thể đi cùng kết quả chênh lớn giữa hai site. G030110 có M-common chọn đúng far ở tier 30 Mbps. Far đạt 44.650/76.797 frame (34,88 frame/s), near đạt 226/76.797 (0,18 frame/s). Ngay cả far có mean dự báo 165,76 ms vượt hạn 50 ms. Lưới D3 cũ có 81/81 regret null với 0 frame near offered đúng hạn, trong một cấu hình gaming khác.
- Trong 88 ô lưới AR khả thi, 45 có cả hai regret quan sát bằng 0. Còn một ô site và một ô quality có regret dương nhưng CI chạm 0. Trên đường GPU AR, cả 11 site regret quan sát bằng 0. Regret được tính trên chính mẫu dùng để chọn arm tốt nhất, nên giá trị không âm theo định nghĩa. Số chênh lệch ghép cặp trước khi chặn tại 0 vẫn có trong CSV.
- Ở 580 arm AR/gaming, không có cặp mean, p95 hoặc p99 end-to-end unconditional hữu hạn. R-slot gán ∞ cho loss và giữ cận ở frame censor. Tổng 132.334.591 frame hoàn tất, 43.588.270 loss UL, 7.823.243 loss DL và 3.953.056 censor trên 187.699.160 frame. Trên frame hoàn tất, 0/580 arm có p99 tổng vượt tổng p99 thành phần. Hiệu lớn nhất là −4,178 ms. Kết quả này chỉ bao trùm phần đã hoàn tất. [Bảng từng arm](</home/vantai/papers/r2/p3disc/D3c/results/arms_cov.csv>)
- Lưới kiểm một bộ covariate mỗi app. Tải GPU thấp hơn sàn chưa được đo. Khác biệt vô tuyến trong các ca PHY và HARQ của D3 phụ thuộc mô phỏng. GPU gaming/XR dùng phép thế inference AR và log có thể lặp vòng theo service sampler. Chưa xác nhận magnitude ở radio thật, lợi ích cảm nhận của bitrate, độ chính xác ứng dụng hay delay render. CI theo session là danh nghĩa, có dừng lặp và chưa điều chỉnh đa so sánh. Đối chiếu liên máy kiểm tính tái lập của mô phỏng. Rà soát độc lập cho các diễn giải D3c còn chờ.

## 6. Phép đo tiếp theo

Replay ghép cặp AR 4/8 Mbps ở 30 fps trên cùng UE và cell n78, tại điểm tải UL quanh 1,05 của tier 8 Mbps và tải GPU dưới 1. Đồng bộ frame ID với SR/BSR, PUSCH grant, HARQ/CRC, GPU enqueue và reassembly. So số loss UL với số frame sống nhưng đã chờ quá 100 ms. Một phép đo như vậy kiểm được nguồn của regret lớn nhất và phần loss đã xuất hiện ở tải thấp trong engine.

## Tái lập, thời gian và sự cố

| Máy | Ô chính + đối chiếu | Worker | CPU-s sweep + build | Wall sweep | Peak RSS tiến trình |
|---|---:|---:|---:|---:|---:|
| Laptop | 51 + 0 | 6 | 1.454,64 | 4:28,41 | 390.332 KiB |
| Kaggle CPU | 28 + 2 | 4 | 2.129,79 | 9:27,82 | 450.920 KiB |
| GCP | 48 + 2 | 28 | 1.755,76 | 2:37,57 | 451.436 KiB |
| Gemini C5, Colab V5E1 | 20 + 2 | 24 | 422,65 | 1:14,36 | 261.552 KiB |

Tổng sweep và build **5.762,84 CPU-s**. Thêm pilot laptop 29,47 CPU-s và 24,43 CPU-s cho các bước test, chuẩn bị gói GCP và tổng hợp cuối có timing, tổng các bước này **5.816,74 CPU-s**. Khoảng từ đầu shard laptop tới cuối shard Colab là **22 phút 07 giây**. GCP chạy ở load 2,59 tại thời điểm khởi chạy. Colab dùng 0,42 CU và C5 xác nhận phiên đã đóng. Manifest lưu thời điểm UTC, ID, worker count, CPU và wall theo shard. [Manifest](</home/vantai/papers/r2/p3disc/D3c/results/manifest.csv>) · [Tổng kết Colab](</home/vantai/papers/r2/p3disc/D3c/shards/colab/c4_logs/SUMMARY.md>)

Các lệnh chính:

    python3 -IB driver.py prepare_shards
    bash shards/laptop/run_shard.sh 6
    python3 -IB kaggle_slots.py
    kaggle kernels push -p shards/kaggle_delivery/kernel
    kaggle kernels output vantai13/p3-d3c-coverage-grid-cpu -p shards/kaggle_delivery/attempt2
    ssh dt4n-gcp uptime
    PYTHON_BIN=../.venv/bin/python3 bash run_shard.sh 28
    rsync -az dt4n-gcp:p3disc/D3c/grid/out/ shards/gcp/out/
    bash run_shard.sh
    OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -IB driver.py unittest -v tests.test_cov tests.test_d3
    OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -IB driver.py merge_cov
    MPLCONFIGDIR=/tmp/d3c-mpl python3 -IB driver.py read_cov --fig results/regime_maps.pdf
    python3 -IB driver.py inspect_cov
    python3 -IB driver.py phenomena_cov /home/vantai/brainstorm_idea/r2/reports/2026-12-11_p3_discovery/D3c/PHENOMENA.csv

GCP dùng Python 3.10.12 trong venv tạo với --without-pip, NumPy 2.2.6 và SciPy 1.15.3 được cài bằng wheel cp310 vào site-packages riêng của D3c. Cả bốn máy build lại slot.so từ slot.cc, mỗi máy lưu phiên bản compiler/Python/NumPy/SciPy trong versions.txt. Bảy test PASS, gồm parity 16 arm-session với cửa sổ D3, clock XR và các ngưỡng load/CI. Test radio tái lập 48,2696% so 48,1824% ở đối chiếu P3-math/ns-3 và khớp grant/served byte trên 18.000 UE-slot NR. P95 inference của Dallas ở stress 0/20/40/60 là 15,73/33,03/38,34/43,61 ms. [Log test](</home/vantai/papers/r2/p3disc/D3c/logs/tests_cov.log>)

SHA-256 của CHOICES và phụ lục khớp. Tất cả shard trả exit 0 và khớp checksum. Hai ô A030060/G030110 chạy trên cả bốn máy. Sáu lần đối chiếu về laptop khớp seed, mảng thống kê theo session và mọi số đếm. Sai khác lớn nhất là 7,11×10⁻¹⁵ ms ở mean latency của frame hoàn tất do làm tròn số thực. Mỗi ID có đúng một dòng kết quả và 147 ID có đúng một checkpoint chính. Checkpoint lưu số liệu theo session cùng thống kê latency trực tiếp, với mảng frame chi tiết ở pilot. Có thể dựng lại frame sweep từ code và seed. [Đối chiếu liên máy](</home/vantai/papers/r2/p3disc/D3c/results/cross_server.csv>) · [Log merge](</home/vantai/papers/r2/p3disc/D3c/logs/merge_cov.log>)

- GCP system Python báo “ModuleNotFoundError: No module named 'numpy'” và “/usr/bin/python3: No module named pip”. Lần gate load đầu dừng với “bash: line 1: $1: unbound variable”. Đã dùng gate bằng os.getloadavg và đóng gói wheel đúng interpreter. [Preflight](</home/vantai/papers/r2/p3disc/D3c/logs/gcp.preflight.log>) · [Lần lỗi](</home/vantai/papers/r2/p3disc/D3c/logs/gcp.launch.log>) · [Launch dùng thật](</home/vantai/papers/r2/p3disc/D3c/logs/gcp.launch.retry.log>)
- Kaggle precheck lần đầu lỗi “subprocess.CalledProcessError” ở lệnh status của p3-cpu-probe. Lần push tiếp lỗi “Connection to api.kaggle.com timed out. (connect timeout=None)”. Sau đó có lượt đợi vì bốn kernel D3b bận. Kernel v1 dừng trước build với “run_shard.sh: line 25: /usr/bin/time: No such file or directory”, mã 127. Kernel v2 dùng Python getrusage để thu timing, giữ nguyên đầu vào và code mô phỏng. [Lỗi precheck](</home/vantai/papers/r2/p3disc/D3c/logs/kaggle.prepush.log>) · [Lỗi kết nối](</home/vantai/papers/r2/p3disc/D3c/logs/kaggle.push.log>) · [Log kernel v1](</home/vantai/papers/r2/p3disc/D3c/shards/kaggle_delivery/attempt1/p3-d3c-coverage-grid-cpu.log>)
- C5 gặp “WebSocketConnectionClosedException: socket is already closed.” và “ConnectionError: [Errno 101] Network is unreachable” trong hai lượt đầu kết nối Colab. Kết nối lại thành công, cài GNU time trước khi chạy. Lần đóng phiên dùng tham số vị trí bị CLI từ chối, sau đó colab stop -s p3-d3c thành công. [Log C5](</home/vantai/papers/r2/p3disc/D3c/shards/colab/c4_logs/SUMMARY.md>)

Câu hỏi đọc lại: Vì sao ρ_GPU nominal 1,10 vẫn có thể đi cùng hàng đợi khác nhau giữa 4 và 8 Mbps? Tại sao đổi từ hạn E2E sang PDB DL làm thay mẫu số XR?
