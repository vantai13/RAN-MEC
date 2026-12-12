# T0 · Thiếu dung lượng uplink và frame trễ theo chế độ di động

**Người thực hiện:** Doan Van Tai. Phân tích và triển khai có hỗ trợ của Codex, ngày 11/12/2026, theo briefs/COMMON.md và briefs/T0_premise.md.

**Trạng thái hoàn thành.** Đã xác minh 144/144 ô oracle và 288 ô baseline trên sáu trace uplink CellReplay. Đây là phép thăm dò E0 trên dữ liệu đo và replay theo trace.

## Kết quả chính

- Với cửa sổ 100 ms và nhu cầu 8 Mbps, T-Mobile thiếu UL ở **14,724%** thời gian của trace tín hiệu yếu, **4,207%** khi lái xe và **0,125%** khi đứng yên tín hiệu tốt. Các trace Verizon có tỷ lệ **0,001–0,002%**. Đợt dài nhất trong tín hiệu yếu là **6,671 s**, còn p50/p90 là **4/10 ms**.
- Ở **30 FPS, 8 Mbps, D = 100 ms**, T-Mobile tín hiệu yếu có **5.760/26.726 frame miss (21,552%)** với fixed rate, **2.403/26.726 (8,991%)** với bỏ frame quá tuổi và **153/26.726 (0,572%)** với oracle. B thu hồi **12,561 điểm phần trăm** so với A, C còn hơn B **8,419 điểm phần trăm**. Khi lái xe, ba mức là **3,495%, 3,076%, 1,274%**. Trace lái xe có floor bảo đảm **509/54.966 (0,926%)**, phần lớn do thiếu số byte PDO trong ngân sách.
- Ở cả 30 và 60 FPS, bốn trace đạt tiêu chí A < 2% tại mọi mức 2/4/8 Mbps gồm hai stationary-good, Verizon walking và Verizon crowded. T-Mobile driving và weak-signal vượt 2% ngay tại 2 Mbps. Mỗi ô operator × regime chỉ chứa một recording.
- Với trần 15 Mbps trên T-Mobile weak-signal ở 30 FPS và D = 100 ms, fixed rate miss **26.723/26.726 (99,989%)**, bỏ frame quá tuổi miss **26.476/26.726 (99,065%)** và oracle miss **153/26.726 (0,572%)**. Oracle dùng các rung thấp hơn và gửi trung bình **9,25 Mbps**. Mức miss của oracle ở trần 15 Mbps bằng mức ở trần 8 Mbps trong ô này, với bitrate gửi cao hơn.
- WebRTC uplink Vilnius có **53/2.392 (2,216%)** giây đủ điều kiện bị giảm ít nhất 50%, CI 95% **[0,919%, 3,833%]**. Remote Piloting ghi **3,111 HO/phút** khi bay, CI **[1,720; 5,787]**, và **0,368 HO/phút** ở mặt đất, CI **[0,109; 0,996]**. Tần suất dựa trên thời gian quan sát modem.

## Kiểm kê và cách đo

| Nguồn | Độ phủ và điều kiện | Giấy phép |
| --- | --- | --- |
| CellReplay | Sáu cặp 5G thu thật với hai hướng, một recording cho mỗi operator × regime. T-Mobile có driving, stationary-good và weak-signal. Verizon có crowded, stationary-good và walking. Toàn bộ 36 file dữ liệu trong ZIP qua CRC. | Repo GPL-3.0. Chưa thấy giấy phép riêng cho ZIP. [Repo và README](https://github.com/williamsentosa95/cellreplay/tree/2ca662cb01a222dd7fcc10f9ed79293803b4ef21) |
| Real-Time Uplink 4G/5G | CSV WebRTC tổng hợp theo giây trong các phiên lái xe ở Vilnius. Có bitrate theo tải ứng dụng và KPI PHY. | Release công khai qua footnote 5 của bài, giấy phép CSV chưa xác nhận. [IEEE Access, §IV-C](https://doi.org/10.1109/ACCESS.2025.3554340) |
| Wheels IMC23 | Sáu file XCAL đi kèm ứng dụng khi lái xe, gồm năm phiên AR và một phiên Steam. Nhịp có giá trị UL khoảng 0,5 s, đo throughput trên tải có sẵn. | Repo công khai, giấy phép dữ liệu chưa xác nhận. [Artifact](https://github.com/NUWiNS/imc2023-cellular-network-performance-on-wheels-data/tree/d2e04b4c1f9d5150afae3a2656b1c511dfa865f6) |
| Remote Piloting IMC22 | 2.457 sự kiện HO, 17 cặp modem × site-day với exposure từ bảng Fig. 4a/10b. SQLite test có 2.131 mẫu SCReAM trên một phiên. | CC BY 4.0 ở mục Lizenz. [mediaTUM](https://mediatum.ub.tum.de/1687221) · [Artifact](https://github.com/hendrikcech/imc22-remote-piloting/tree/7f114e40657343f19fd03a16ff5bf85080938a0b/figures) |
| G0P Lithuania | Tệp local là chính bài IEEE Access mô tả WebRTC trên. Các phiên được tính một lần. | PDF CC BY 4.0, p. 53996. [IEEE Access](https://doi.org/10.1109/ACCESS.2025.3554340) |

Heavy PDO là cơ hội nhận tối đa **1.400 byte/PDO** dưới tải bão hòa. Timestamp lặp vẫn là từng PDO riêng. Base delay và light PDO đến từ probe train riêng. Replay nội suy base delay ở mốc kích hoạt, giữ base trong epoch, nối light PDO tại t + base với heavy PDO từ ngay sau light PDO cuối, rồi áp offset nội suy theo kích thước packet. Hết hàng đợi đủ 5 ms thì quay về inactive. Mô phỏng dùng thuật toán mô tả trong paper với FIFO không giới hạn và nguồn frame cố định theo brief. Binary upstream xử lý light qua hàng riêng và mặc định timer CLI bằng 0. [CellReplay, §2.1, §4.2–4.4, Fig. 7, Appendix A.1–A.2, pp. 1171, 1174–1176, 1184](https://www.usenix.org/system/files/nsdi25-sentosa.pdf) · [README Usage](https://github.com/williamsentosa95/cellreplay/blob/2ca662cb01a222dd7fcc10f9ed79293803b4ef21/README.md#usage) · [Mã upstream](https://github.com/williamsentosa95/cellreplay/blob/2ca662cb01a222dd7fcc10f9ed79293803b4ef21/src/frontend/cellular_queue.cc).

Dùng **2/4/8/15 Mbps**, **30/60 FPS**, D **50/100/150 ms**, W **50/100/200/500/1000 ms** và bootstrap **5.000** lần với seed **20261211**. Oracle tối ưu lexicographic số frame đúng hạn rồi tổng bitrate danh định đúng hạn, với trần r của hàng tương ứng. Tập lịch gồm admission theo rung và bỏ từng frame, cộng hai lịch A/B nguyên vẹn. Nguồn cho từng tham số, điều kiện hợp lệ và quy tắc floor được khóa trước khi tính. Nguồn đối chiếu sau khóa cũng ghi cấu hình teleoperation thực nghiệm ở 4 Mbps và 30 FPS, khớp rung đã chọn. [CHOICES.md](CHOICES.md) · [CHOICES.sha256](CHOICES.sha256) · [Sensors 26(2) 571, §3.1.1](https://pmc.ncbi.nlm.nih.gov/articles/PMC12846244/#sec3dot1dot1-sensors-26-00571).

Bảng episode đo theo bước trượt 1 ms. Nhiều lần qua ngưỡng sinh nhiều episode ngắn. Cờ kiểm duyệt ở hai biên trace nằm trong CSV. Cửa sổ dung lượng dùng toàn bộ trace heavy. Replay dùng phần giao giữa heavy và probe delay/light, chừa 150 ms cuối để mọi frame được chấm đủ deadline. Các kết quả UL dùng sáu recording với 7.617,935 giây heavy và 7.144,649 giây replay hợp lệ, cho **120** tổ hợp trace × W × rate và **12.374** episode ở W = 100 ms. Các file DL được kiểm kê.

<!-- TABLES_START -->

## Dung lượng UL từ heavy PDO

Mỗi tỷ lệ chia cho số vị trí cửa sổ hợp lệ. Các thống kê episode ở 8 Mbps và cửa sổ 100 ms. Giá trị trong ngoặc vuông là CI 95% bootstrap theo trace. Mỗi ô riêng operator × regime chỉ có một trace, nên CI ở các ô đó là NA. Hàng gộp stationary-good có hai trace.

| Operator / regime | Trace | Cửa sổ | <2 (%) | <4 (%) | <8 (%) | <15 (%) | Dưới 8 | Episode | Episode/phút | p50 ms | p90 ms | Max ms | Depth TB Mbps |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| tmobile / driving | 1 | 1,964,014 | 3.107 | 3.434 | 4.207 | 6.257 | 82,627 | 301 | 9.20 | 130.00 | 670.00 | 4,166.00 | 6.60 |
| tmobile / stationary-good | 1 | 1,138,647 | 0.113 | 0.119 | 0.125 | 0.136 | 1,425 | 5 | 0.26 | 345.00 | 354.00 | 354.00 | 7.56 |
| tmobile / weak-signal | 1 | 893,743 | 2.129 | 4.591 | 14.724 | 99.008 | 131,593 | 9,734 | 653.48 | 4.00 | 10.00 | 6,671.00 | 2.68 |
| verizon / crowded | 1 | 1,120,784 | 0.000 | 0.001 | 0.001 | 0.003 | 16 | 1 | 0.05 | 16.00 | 16.00 | 16.00 | 4.01 |
| verizon / stationary-good | 1 | 1,124,911 | 0.001 | 0.001 | 0.002 | 0.009 | 21 | 2 | 0.11 | 10.50 | 15.70 | 17.00 | 3.57 |
| verizon / walking | 1 | 1,375,242 | 0.000 | 0.000 | 0.002 | 0.013 | 26 | 3 | 0.13 | 10.00 | 12.40 | 13.00 | 2.82 |
| pooled / stationary-good | 2 | 2,263,558 | 0.057 [0.001–0.113] | 0.060 [0.001–0.119] | 0.064 [0.002–0.125] | 0.073 [0.009–0.136] | 1,446 | 7 | 0.19 [0.11–0.26] | 335.00 [10.50–345.00] | 354.00 [17.00–354.00] | 354.00 [17.00–354.00] | 7.50 [3.57–7.56] |

### Độ nhạy theo độ rộng cửa sổ ở 8 Mbps

| Operator / regime | 50 ms (%) | 100 ms (%) | 200 ms (%) | 500 ms (%) | 1000 ms (%) |
| --- | --- | --- | --- | --- | --- |
| tmobile / driving | 4.928 | 4.207 | 3.700 | 2.583 | 2.173 |
| tmobile / stationary-good | 0.142 | 0.125 | 0.097 | 0.007 | 0.000 |
| tmobile / weak-signal | 22.362 | 14.724 | 10.310 | 9.402 | 9.032 |
| verizon / crowded | 0.017 | 0.001 | 0.000 | 0.000 | 0.000 |
| verizon / stationary-good | 0.098 | 0.002 | 0.000 | 0.000 | 0.000 |
| verizon / walking | 0.069 | 0.002 | 0.000 | 0.000 | 0.000 |
| pooled / stationary-good | 0.120 [0.098–0.142] | 0.064 [0.002–0.125] | 0.049 [0.000–0.097] | 0.003 [0.000–0.007] | 0.000 [0.000–0.000] |

## Frame replay FIFO

A là fixed rate, B bỏ frame quá hạn tại UE trước khi bắt đầu phục vụ, C là oracle. Frame bỏ và frame đuôi chưa hoàn tất đều tính miss. Bitrate là payload thực sự được phục vụ. N là số frame phát sinh chung cho từng nhóm.

### D = 100 ms và 30 FPS

| Operator / regime | N | A ở 2 Mbps (%) | A ở 4 Mbps (%) | A ở 8 Mbps (%) | A ở 15 Mbps (%) | Mốc 2% |
| --- | --- | --- | --- | --- | --- | --- |
| tmobile / driving | 54,966 | 2.158 | 2.500 | 3.495 | 5.986 | Không đạt |
| tmobile / stationary-good | 32,168 | 0.137 | 0.146 | 0.162 | 0.196 | Đạt |
| tmobile / weak-signal | 26,726 | 2.672 | 6.020 | 21.552 | 99.989 | Không đạt |
| verizon / crowded | 29,567 | 0.000 | 0.000 | 0.000 | 0.007 | Đạt |
| verizon / stationary-good | 33,444 | 0.033 | 0.006 | 0.018 | 0.024 | Đạt |
| verizon / walking | 37,445 | 0.003 | 0.005 | 0.005 | 0.016 | Đạt |
| pooled / stationary-good | 65,612 | 0.084 [0.033–0.137] | 0.075 [0.006–0.146] | 0.088 [0.018–0.162] | 0.108 [0.024–0.196] | Gộp |

Cùng nhóm ở 8 Mbps. Mỗi chính sách có tỷ lệ miss, tốc độ frame đúng hạn và bitrate đã gửi. Cột cuối là floor lạc quan ở rung 2 Mbps.

| Operator / regime | A % | A FPS | A Mbps | B % | B FPS | B Mbps | C % | C FPS | C Mbps | Floor % |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| tmobile / driving | 3.495 | 28.95 | 8.00 | 3.076 | 29.08 | 7.82 | 1.274 | 29.62 | 7.81 | 0.926 |
| tmobile / stationary-good | 0.162 | 29.95 | 8.00 | 0.140 | 29.96 | 7.99 | 0.090 | 29.97 | 7.98 | 0.071 |
| tmobile / weak-signal | 21.552 | 23.53 | 8.00 | 8.991 | 27.30 | 7.65 | 0.572 | 29.83 | 7.64 | 0.000 |
| verizon / crowded | 0.000 | 30.00 | 8.00 | 0.000 | 30.00 | 8.00 | 0.000 | 30.00 | 8.00 | 0.000 |
| verizon / stationary-good | 0.018 | 29.99 | 8.00 | 0.030 | 29.99 | 8.00 | 0.006 | 30.00 | 8.00 | 0.000 |
| verizon / walking | 0.005 | 30.00 | 8.00 | 0.005 | 30.00 | 8.00 | 0.003 | 30.00 | 8.00 | 0.000 |
| pooled / stationary-good | 0.088 [0.018–0.162] | 29.97 [29.95–29.99] | 8.00 [8.00–8.00] | 0.084 [0.030–0.140] | 29.97 [29.96–29.99] | 7.99 [7.99–8.00] | 0.047 [0.006–0.090] | 29.99 [29.97–30.00] | 7.99 [7.98–8.00] | 0.035 [0.000–0.071] |

### D = 100 ms và 60 FPS

| Operator / regime | N | A ở 2 Mbps (%) | A ở 4 Mbps (%) | A ở 8 Mbps (%) | A ở 15 Mbps (%) | Mốc 2% |
| --- | --- | --- | --- | --- | --- | --- |
| tmobile / driving | 109,931 | 2.069 | 2.382 | 3.304 | 5.713 | Không đạt |
| tmobile / stationary-good | 64,336 | 0.132 | 0.135 | 0.154 | 0.185 | Đạt |
| tmobile / weak-signal | 53,452 | 2.499 | 5.710 | 21.404 | 99.987 | Không đạt |
| verizon / crowded | 59,133 | 0.000 | 0.000 | 0.000 | 0.002 | Đạt |
| verizon / stationary-good | 66,888 | 0.000 | 0.000 | 0.004 | 0.007 | Đạt |
| verizon / walking | 74,889 | 0.001 | 0.001 | 0.001 | 0.005 | Đạt |
| pooled / stationary-good | 131,224 | 0.065 [0.000–0.132] | 0.066 [0.000–0.135] | 0.078 [0.004–0.154] | 0.094 [0.007–0.185] | Gộp |

Cùng nhóm ở 8 Mbps. Mỗi chính sách có tỷ lệ miss, tốc độ frame đúng hạn và bitrate đã gửi. Cột cuối là floor lạc quan ở rung 2 Mbps.

| Operator / regime | A % | A FPS | A Mbps | B % | B FPS | B Mbps | C % | C FPS | C Mbps | Floor % |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| tmobile / driving | 3.304 | 58.02 | 8.00 | 2.929 | 58.24 | 7.80 | 1.549 | 59.07 | 7.84 | 0.922 |
| tmobile / stationary-good | 0.154 | 59.91 | 8.00 | 0.132 | 59.92 | 7.99 | 0.106 | 59.94 | 7.99 | 0.070 |
| tmobile / weak-signal | 21.404 | 47.16 | 8.00 | 8.475 | 54.92 | 7.65 | 0.649 | 59.61 | 7.65 | 0.000 |
| verizon / crowded | 0.000 | 60.00 | 8.00 | 0.000 | 60.00 | 8.00 | 0.000 | 60.00 | 8.00 | 0.000 |
| verizon / stationary-good | 0.004 | 60.00 | 8.00 | 0.004 | 60.00 | 8.00 | 0.000 | 60.00 | 8.00 | 0.000 |
| verizon / walking | 0.001 | 60.00 | 8.00 | 0.001 | 60.00 | 8.00 | 0.001 | 60.00 | 8.00 | 0.000 |
| pooled / stationary-good | 0.078 [0.004–0.154] | 59.95 [59.91–60.00] | 8.00 [8.00–8.00] | 0.067 [0.004–0.132] | 59.96 [59.92–60.00] | 7.99 [7.99–8.00] | 0.052 [0.000–0.106] | 59.97 [59.94–60.00] | 7.99 [7.99–8.00] | 0.034 [0.000–0.070] |

### T-Mobile weak-signal, trần 15 Mbps

Oracle được phép dùng mọi rung đến 15 Mbps. N là số frame nguồn cho mỗi chính sách.

| FPS | D ms | N | A % | B % | C miss (%) | C FPS | C Mbps | Floor % |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 30 | 50 | 26,726 | 100.000 | 99.630 | 624 (2.335) | 29.30 | 5.63 | 0.180 |
| 30 | 100 | 26,726 | 99.989 | 99.065 | 153 (0.572) | 29.83 | 9.25 | 0.000 |
| 30 | 150 | 26,726 | 99.978 | 99.042 | 132 (0.494) | 29.85 | 9.25 | 0.000 |
| 60 | 50 | 53,452 | 100.000 | 98.174 | 640 (1.197) | 59.28 | 9.16 | 0.004 |
| 60 | 100 | 53,452 | 99.987 | 97.699 | 347 (0.649) | 59.61 | 9.25 | 0.000 |
| 60 | 150 | 53,452 | 99.976 | 97.615 | 309 (0.578) | 59.65 | 9.25 | 0.000 |

### Floor theo nguyên nhân ở 30 FPS

Ba cột nguyên nhân cộng thành floor bảo đảm. Cột frame cô lập tính lại tại mỗi frame khi bắt đầu epoch mới, để thấy độ nhạy với base delay và light PDO khi vừa kích hoạt.

| Trace | D ms | N | Delay | Không có PDO | Thiếu byte | Floor | Frame cô lập |
| --- | --- | --- | --- | --- | --- | --- | --- |
| tmobile/driving | 100 | 54,966 | 0 | 2 | 507 | 509 | 727 |
| tmobile/driving | 150 | 54,966 | 0 | 0 | 424 | 424 | 544 |
| tmobile/driving | 50 | 54,966 | 0 | 13 | 777 | 790 | 1539 |
| tmobile/stationary-good | 100 | 32,168 | 0 | 0 | 23 | 23 | 23 |
| tmobile/stationary-good | 150 | 32,168 | 0 | 0 | 18 | 18 | 18 |
| tmobile/stationary-good | 50 | 32,168 | 0 | 0 | 26 | 26 | 26 |
| tmobile/weak-signal | 100 | 26,726 | 0 | 0 | 0 | 0 | 146 |
| tmobile/weak-signal | 150 | 26,726 | 0 | 0 | 0 | 0 | 44 |
| tmobile/weak-signal | 50 | 26,726 | 0 | 0 | 48 | 48 | 1291 |
| verizon/crowded | 100 | 29,567 | 0 | 0 | 0 | 0 | 7 |
| verizon/crowded | 150 | 29,567 | 0 | 0 | 0 | 0 | 0 |
| verizon/crowded | 50 | 29,567 | 0 | 0 | 0 | 0 | 40 |
| verizon/stationary-good | 100 | 33,444 | 0 | 0 | 0 | 0 | 0 |
| verizon/stationary-good | 150 | 33,444 | 0 | 0 | 0 | 0 | 0 |
| verizon/stationary-good | 50 | 33,444 | 0 | 0 | 0 | 0 | 123 |
| verizon/walking | 100 | 37,445 | 0 | 0 | 0 | 0 | 9 |
| verizon/walking | 150 | 37,445 | 0 | 0 | 0 | 0 | 3 |
| verizon/walking | 50 | 37,445 | 0 | 0 | 0 | 0 | 415 |

## Phiên ứng dụng và handover

WebRTC Vilnius có **53/2,392** giây đủ điều kiện bị collapse, tức **2.216 [0.919–3.833]%**. Độ phủ 2,432/2,444 giây ở 40 phiên lái xe. Tỷ lệ throughput ứng dụng dưới 2/4/8/15 Mbps lần lượt là 27.590%, 67.969%, 100.000%, 100.000%.

LTE có 22/2,321 cặp đổi PCI, tương ứng 0.569 lần đổi/phút có cặp quan sát (CI 95% [0.328–0.843]).
NR có 19/2,386 cặp đổi PCI, tương ứng 0.478 lần đổi/phút có cặp quan sát (CI 95% [0.250–0.761]).
CSV thiếu mốc RRC để xác nhận sự kiện HO và đo thời lượng.

Remote Piloting dùng exposure công bố của Fig. 4a theo modem, altitude và site-day. CI 95% bootstrap theo site-day. HET là thời lượng sự kiện RRC theo trace.

| Regime | Nhóm | Site-day | Modem-phút | HO | HO/phút | HET p50 ms | HET p90 ms | HET max ms |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ground | all | 6 | 898.5 | 331 | 0.37 [0.11–1.00] | 1.641 [0.513–1.857] | 3.442 [1.583–3.998] | 2,858.203 [197.413–2,858.203] |
| ground | Urban | 3 | 475.1 | 52 | 0.11 [0.01–0.39] | 1.850 [0.329–1.942] | 4.670 [0.428–5.280] | 203.138 [0.428–203.138] |
| ground | Rural | 3 | 423.4 | 279 | 0.66 [0.25–4.86] | 1.578 [0.499–1.855] | 3.225 [0.574–3.624] | 2,858.203 [2.553–2,858.203] |
| ground | P1 | 5 | 525.8 | 78 | 0.15 [0.03–0.36] | 1.362 [0.264–1.599] | 2.358 [0.847–4.073] | 173.914 [2.553–173.914] |
| ground | P2 | 5 | 372.7 | 253 | 0.68 [0.09–1.98] | 1.706 [0.505–1.942] | 3.592 [0.585–5.280] | 2,858.203 [197.413–2,858.203] |
| aerial | all | 6 | 683.4 | 2126 | 3.11 [1.72–5.79] | 1.768 [0.400–1.875] | 3.614 [1.874–3.846] | 4,480.632 [246.693–4,480.632] |
| aerial | Urban | 3 | 430.1 | 1007 | 2.34 [1.79–2.97] | 1.675 [0.263–1.895] | 3.564 [1.050–3.915] | 4,480.632 [207.524–4,480.632] |
| aerial | Rural | 3 | 253.2 | 1119 | 4.42 [1.38–12.09] | 1.800 [0.259–1.906] | 3.685 [0.297–4.007] | 3,776.104 [17.481–3,776.104] |
| aerial | P1 | 5 | 355.7 | 538 | 1.51 [0.77–1.94] | 1.331 [0.268–1.788] | 3.466 [1.227–3.959] | 652.898 [212.357–652.898] |
| aerial | P2 | 5 | 327.7 | 1588 | 4.85 [2.37–8.89] | 1.827 [1.044–1.899] | 3.672 [2.261–3.929] | 4,480.632 [207.524–4,480.632] |

SCReAM SQLite chứa một phiên P2 uplink, với 0/421 giây liên tiếp đủ chuẩn bị collapse. RTT p50/p90/max 56/61/228 ms trên 2,130 mẫu. Queue p50/p90/max 18/29/216 ms trên 2,131 mẫu. Nhãn ground/air của phiên test chưa được xác nhận, CI theo phiên là NA.

Wheels có 6 XCAL và 8 file ứng dụng. UL throughput có 892 giá trị trên 4,192 dòng XCAL. Nhịp trung vị giữa các timestamp UL có giá trị là 0.5 giây ở mỗi file. Độ phủ này mô tả mẫu của luồng đang chạy.

<!-- TABLES_END -->

## Sanity và phạm vi kết luận

- T-Mobile có dung lượng mean **52,767 Mbps** khi đứng yên tín hiệu tốt và **43,453 Mbps** khi lái xe. Bộ Verizon thiếu cặp driving tương ứng.
- Tải thưa một MTU/frame, 30 FPS, D = 100 ms, miss **43/32.168 (0,134%)** và **10/33.444 (0,030%)** ở hai stationary-good. Khi lái xe T-Mobile vẫn có **1.054/54.966 (1,918%)**. Trace weak-signal có **20/26.726 (0,075%)** ở tải thưa. Số đo tải thưa giúp kiểm tác động của base delay và các khoảng thiếu PDO dù tải nguồn rất nhẹ.
- **720** ca oracle nhỏ khớp vét cạn. Đếm lại timestamp heavy từ ZIP gốc khớp **30.060** cửa sổ. Replay FIFO theo từng packet trên tiền tố 5 s của từng trace khớp **216** ô baseline với replay theo con trỏ byte. Kiểm số frame, tổng độ dài và depth của episode, và số đếm dữ liệu ứng dụng được lưu trong log. Điểm oracle theo thứ tự ưu tiên đã khóa luôn bằng hoặc cao hơn cả A và B trên **144/144** ô. Tại Verizon stationary-good, 30 FPS, 4 Mbps và 100 ms, admission DP và A đều có 33.442 frame đúng hạn, còn A hơn 2 đơn vị tổng rung đúng hạn vì hạ rung ít hơn. Oracle chọn lịch A.
- CI trong mỗi ô operator × regime là NA do singleton. CI hai stationary-good gộp chỉ phản ánh hai recording. Gộp WebRTC theo phiên và Remote Piloting theo site-day. Tần suất bay dùng exposure công bố cho các modem có mặt trong bảng sự kiện. Với WebRTC chỉ có proxy đổi PCI theo giây. CSV thiếu mốc RRC start/end để xác định loại và thời lượng HO.
- Dung lượng bão hòa, throughput ứng dụng và thời lượng RRC được quan sát trong các bộ dữ liệu khác nhau. Nhãn aerial hiện có đo HO, thiếu chuỗi PDO UL để chấm deadline. Wheels thiếu cặp service bão hòa và delay/light ở độ phân giải replay. Base delay CellReplay xuất phát từ probe tới server của phép đo. Việc đối chiếu replay với timestamp frame thu thực và tổng quát hóa giữa các site/phiên còn chờ dữ liệu đồng bộ.
- Trên cả lưới 144 ô, B giảm miss ở 77 ô, bằng A ở 46 ô và tăng miss ở 21 ô. Ở Verizon stationary-good, 30 FPS, 8 Mbps và 100 ms, B có **10** miss so với **6** của A trên **33.444** frame. Việc bỏ frame có thể làm đổi thời điểm inactive/active và lịch light của các frame sau.
- **Độ nhạy ngoài bản khóa.** Table 2 của CellReplay ghi F = 5 ms cho T-Mobile và 7 ms cho Verizon. Bảng chính dùng F = 5 ms theo `CHOICES.md`. Chạy riêng fixed rate trên ba trace Verizon ở F = 7 ms, D = 100 ms, 30/60 FPS và 2/4/8 Mbps cho **3/18** ô đổi số miss. Thay đổi tuyệt đối lớn nhất là **0,042 điểm phần trăm** ở stationary-good, 30 FPS, 4 Mbps, từ **2 lên 16/33.444 frame**. Cả 18 ô vẫn dưới 2%. Đối chiếu này chỉ kiểm tiêu chí ổn định của fixed rate. [CellReplay, Appendix C, Table 2, p. 1185](https://www.usenix.org/system/files/nsdi25-sentosa.pdf#page=18) · [Kết quả đối chiếu F = 5/7 ms](/home/vantai/papers/r2/p3tr/T0/resume_verify/verizon_f7/fixed_sensitivity.csv).

**Phép đo tiếp theo:** Thu đồng thời trên cùng đường UE–edge một chuỗi UL PDO bão hòa, probe base/light và timestamp phát–nhận của video 8 Mbps, 30 FPS trong nhiều phiên lái xe có vùng tín hiệu yếu. Phép đo cặp này cho biết bao nhiêu frame trễ thật ở D = 100 ms và sai số của replay trong vùng đang có tác động lớn nhất.

<!-- EXECUTION_START -->

## Hoàn tất replay và kiểm chứng

Lượt oracle forward trên GCP hoàn thành 5 shard và dừng 4 shard T-Mobile weak-signal ở 15 Mbps với exit 143 (`Command terminated by signal 15`, `one or more shard jobs failed`). Bốn shard dừng đều có A/B nhưng chưa có hàng oracle. Lượt interval DP trên GCP hoàn thành **144/144** shard. Interval DP ghi giá trị tốt nhất của phần trace còn lại theo các khoảng con trỏ byte có cùng điểm số, với trạng thái light xử lý bằng chuyển trạng thái FIFO gốc. Miền lịch và thứ tự ưu tiên của oracle theo nguyên bản khóa.

Đã dùng `rsync` lấy hai lượt GCP, rồi chạy `sha256sum -c` trên VM và local. Kết quả khớp **465/465** mục, gồm mã nguồn của lượt interval. Lần kiểm local đầu báo `sha256sum: ../pilot/replay.intervals.cpp: No such file or directory` và `sha256sum: ../pilot/interval_oracle.inc: No such file or directory`. Lấy thêm hai tệp nguồn trong danh sách và kiểm lại thành công. [DONE_GCP](DONE_GCP) · [Log kiểm GCP](/home/vantai/papers/r2/p3tr/T0/resume_gcp/local_sha256_verified.log).

Replay từ mã hiện tại với 6 worker local cho **438/438** dòng khớp từng byte với lượt interval GCP, gồm **432** dòng của lưới và **6** dòng sanity tải thưa. Mã forward khớp **434/434** dòng có kết quả gồm **140** oracle đủ trace, khi bỏ trường chẩn đoán `oracle_states`. Trên đoạn đầu 3 giây của bốn ô còn lại, cả hai mã khớp **12/12** dòng kết quả. Lần so sánh đoạn 3 giây ban đầu trả exit 1 vì giữ cả `oracle_states`. Đã đọc lại header và đối chiếu theo các trường kết quả. Bốn ô đủ trace dùng kết quả exact interval đã đối chiếu qua hai máy. [Đối chiếu đủ trace](/home/vantai/papers/r2/p3tr/T0/resume_verify/compare_replay.log) · [Đối chiếu đoạn 3 s](/home/vantai/papers/r2/p3tr/T0/resume_verify/weak_prefix_compare.log).

| Bước | CPU-s | Wall s | Trạng thái |
| --- | ---: | ---: | --- |
| GCP forward, lượt trước | 7.510,32 | 1.606,09 | 5 hoàn thành, 4 exit 143 |
| GCP interval, lượt trước | 129,40 | 36,22 | 144/144 hoàn thành |
| Tải và kiểm SHA-256 hai lượt | 0,20 | 5,88 | Khớp 465 mục sau khi lấy bổ sung hai tệp nguồn |
| Local interval, 6 worker | 106,60 | 30,92 | 144/144 hoàn thành |
| Local forward/interval, 4 tiền tố 3 s | 22,61 | 13,95 | Replay xong, diff đầu so cả trường chẩn đoán |
| Đọc lại dữ liệu, `python3 -I cell.py` và `python3 -I apps.py` | 12,29 | 11,14 | Đủ nguồn và mẫu số hợp lệ |
| Kiểm ZIP, mẫu số và FIFO độc lập, `python3 -I verify.py` và `python3 -I verify_packet_reference.py` | 4,20 | 2,81 | 30.060 cửa sổ và 216 ô baseline khớp |
| Bootstrap và dựng bảng | 4,45 | 3,08 | `python3 -I summarize.py` và `python3 -I report_tables.py` exit 0 |
| Độ nhạy F = 7 ms, chỉ tính replay và gộp | 1,97 | 1,98 | 18/18 ô fixed rate Verizon |

Pilot forward tại 15 Mbps trước đó dừng với `Command exited with non-zero status 124` sau **55,03 CPU-s / 55,03 s**, và lần tiếp tục cũ kết thúc với `ERROR: Your workspace is out of credits. Ask your workspace owner to refill in order to continue.` Các bản CSV và báo cáo partial được lưu để đối chiếu. [Pilot](/home/vantai/papers/r2/p3tr/T0/pilot/weak-hard.time) · [Báo cáo partial](REPORT.partial.md) · [Replay partial](replay.partial.csv).

<!-- EXECUTION_END -->

## Artifact và tái lập

- [episodes.csv](episodes.csv), [replay.csv](replay.csv), [SHA256SUMS](SHA256SUMS).
- [Capacity summary](/home/vantai/papers/r2/p3tr/T0/raw/capacity_summary.csv), [replay summary](/home/vantai/papers/r2/p3tr/T0/raw/replay_summary.csv), [inventory](/home/vantai/papers/r2/p3tr/T0/raw/cell_inventory.csv), [WebRTC](/home/vantai/papers/r2/p3tr/T0/raw/webrtc_summary.csv), [Remote](/home/vantai/papers/r2/p3tr/T0/raw/remote_summary.csv), [Wheels](/home/vantai/papers/r2/p3tr/T0/raw/wheels_inventory.csv).
- [Mã replay](/home/vantai/papers/r2/p3tr/T0/replay.cpp), [interval DP](/home/vantai/papers/r2/p3tr/T0/interval_oracle.inc), [parser CellReplay](/home/vantai/papers/r2/p3tr/T0/cell.py), [parser app](/home/vantai/papers/r2/p3tr/T0/apps.py), [chấm điểm](/home/vantai/papers/r2/p3tr/T0/summarize.py), [hướng dẫn chạy](/home/vantai/papers/r2/p3tr/T0/REPRODUCE.md).
- [Log và thời gian local](/home/vantai/papers/r2/p3tr/T0/resume_verify), [log và thời gian GCP](/home/vantai/papers/r2/p3tr/T0/resume_gcp), [SHA256SUMS của mã và output](/home/vantai/papers/r2/p3tr/T0/SHA256SUMS). Bảng và CSV là đầu ra hiển thị của lượt này.

### Câu hỏi đọc lại

1. Vì sao một trace có dung lượng UL trung bình cao hơn 8 Mbps vẫn có thể làm frame trễ ở nguồn 8 Mbps?
2. Trong trace tín hiệu yếu, bỏ frame quá hạn và oracle còn cách nhau bao nhiêu điểm phần trăm ở 100 ms?
