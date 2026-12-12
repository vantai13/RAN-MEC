# D1. Suy giảm QoS phía ứng dụng trên mạng di động

**Người phụ trách Doan Van Tai** · 11/12/2026 · Codex thực hiện theo brief D1 và COMMON. Phân tích khám phá E0–E1 trên dữ liệu đo đã công bố. Câu hỏi là app mất QoS ở chế độ nào, thành phần nào quan sát được và sự cố kéo dài bao lâu. Phạm vi sử dụng câu hỏi dự thảo trong PLAN.md.

## 1. Kiểm kê và độ phủ

| Nguồn và đơn vị | Clock và trường QoS | Covariate và giới hạn |
| --- | --- | --- |
| **SMEC**, frame AR/SS, dòng xử lý và request probe UL/DL | Frame ID trong từng file, tên file có timestamp. E2E, processing, inference, decode/encode và thời gian probe đều ms. Có frame thiếu ID và ID trùng. Khoảng thời gian theo frame ID quy đổi 30/60 FPS danh định. | App, thành phố Dallas/Nanjing/Seoul, tải thương mại busy hoặc ít tải, GPU/CPU stress, số object, hướng và payload của probe. Thiếu timestamp frame, cell ID, PRB, MCS, RSRP, tốc độ và số UE độc lập theo log. |
| **Wheels**, frame AR H.264, giây Steam và XCAL không đều | `avail/enc_fin/offload/recv` epoch ms, `inf` ms. Steam ghi FPS danh định, frame drop, bitrate, latency từng stage mỗi giây. Clock XCAL ghép cùng phiên, Steam dùng offset −2 h từ cặp archive và kiểm overlap. | T-Mobile AR và AT&T Steam trong hai workload khác nhau. XCAL có tần số, PCI, MCS, BLER, RSRP, băng thông, thông lượng MAC/app, sự kiện, vị trí. Speed suy từ GPS. App AR ghi frame đã offload. Trường hợp thiếu slot capture/render giữ nguyên. Nhãn RAT dựa trên telemetry báo cáo. |
| **Real-Time Uplink**, WebRTC VBR theo giây | `Folder Name × Interval`, VMAF và app UL/DL kbit/s. Một cấu hình Vilnius unlocked 720p, target 5.000 kbit/s theo tên CSV release. | Tọa độ, GPS speed theo đơn vị exporter, LTE/NR PCI/band/ARFCN, RSRP/SINR, grant, PRB, HARQ, MCS, công suất và KPI chi tiết. NR presence lấy theo serving PCI. Thiếu mốc RRC, render, per-frame latency, jitter buffer, operator xác thực và ID thiết bị phục vụ đếm UE. |
| **Remote Piloting**, RRC event và mẫu SCReAM | RRC start/end đến µs, duration s. SQLite SCReAM UTC, RTT ms, queue delay nguồn theo s. Hai file có vùng giao UTC trên một recording SCReAM. | LTE, P1/P2, rural/urban, flight label, Pi, vận tốc/độ cao từ flight log nếu có, PCI đích và tần số lưu dưới mã nguồn. SQLite là một recording có RTT, queue, bitrate/ACK transport. SQLite thiếu FPS/playback. Phần giao dùng để đo RTT và queue delay quanh HO. |
| **Midband**, DASH event, giây throughput và mẫu PHY | Client timestamp đến ms, buffer s, level BOLA 0–6. Thông lượng Mbps ở trục giây. PHY có MCS/layers theo thứ tự hàng. | Vodafone Spain trong trace Hình 16. Notebook dùng ba trục độc lập và thiếu mapping hàng PHY/throughput → client clock. Thiếu timestamp PHY, cell/PCI, mốc RRC và sự kiện BUFFER_LOADED. File `bitrate_kbps` có level chất lượng. |

Tidy table giữ đơn vị ở cột `unit`, nguồn ở `source_file/source_row`, phiên và đồng hồ ở các cột riêng. Bảng field coverage đếm presence theo nguồn và đơn vị. Số UE vật lý và số cell toàn chiến dịch thiếu trong subset. PCI báo cáo phân biệt theo nguồn, tần số hoặc RAT ở bản đồ, có thể tái sử dụng giữa cell. Wheels có 6 PCI LTE và 4 PCI NR phân biệt trong XCAL. WebRTC có 25 PCI LTE và 17 PCI NR phục vụ. Remote ghi 75 PCI đích, 6 nhãn Pi và 50 nhãn flight trên 2.318 sự kiện có nhãn. Đã đọc tay năm hàng mỗi nguồn và đối chiếu clock, đơn vị. [Kiểm tay](/home/vantai/papers/r2/p3disc/D1/evidence/RAW_ROWS.md) · [Kiểm kê CSV](/home/vantai/papers/r2/p3disc/D1/raw/inventory.csv) · [Trường và dữ liệu vắng](/home/vantai/papers/r2/p3disc/D1/raw/field_coverage.csv) · [Độ phủ định danh radio](/home/vantai/papers/r2/p3disc/D1/raw/identifier_coverage.csv)

## 2. Kết quả đã công bố và phần mở rộng

| Bài gốc | Kết quả gốc và phép tính D1 |
| --- | --- |
| **Enabling SLO-Aware 5G Multi-Access Edge Computing with SMEC**, NSDI 2026 | §2.2, Hình 1 báo SS trượt 100 ms khoảng 7/20/47% ở Dallas/Nanjing/Seoul. §2.3, Hình 2–4 và Phụ lục A tách probe UL/DL và varied compute. §A.1, Hình 22 báo AR Dallas-Busy trên 98%. D1 dùng manifest, parser E2E và join audit L1, mở rộng sang 50/100/150/200 ms, CI theo phiên, attribution ở bốn ngân sách và đối chiếu p99 theo từng tập ghép. [Bản NSDI](https://www.usenix.org/system/files/nsdi26-zhang-xiao.pdf#page=3) · [L1](../../2026-12-10_rediscovery/L1_smec/REPORT.md) |
| **Performance of Cellular Networks on the Wheels**, IMC 2023 | §7.1, Hình 13–14 và Bảng 4 cho E2E, offload, kích thước và thời gian inference, §7.3, Hình 16 cho network delay và frame drop Steam. Phụ lục B.2 mô tả khó khăn đồng bộ, C.3/E có các operator khác. D1 xem từng offload đã ghi, từng giây Steam, các burst và thời gian đáp ứng quanh cặp attempt/success có thể xác nhận. [Bản IMC 2023](https://ece.northeastern.edu/fac-ece/dkoutsonikolas/publications/imc23.pdf#page=12) |
| **Evaluation of Uplink Video Streaming QoE in 4G and 5G Cellular Networks Using Real-World Measurements**, IEEE Access 2025 | §V, Bảng 4 và Hình 12 có screen-to-screen delay và frame duration từ video/PCAP riêng. §VI, Hình 16–19 đo quan hệ RF–VMAF và mô tả VMAF/throughput hồi chậm quanh cell switch. D1 chỉ chấm CSV WebRTC một giây, quét nấc RSRP, MCS, PRB, tải, tốc độ và các episode theo VMAF. [Bài IEEE Access](https://doi.org/10.1109/ACCESS.2025.3554340) |
| **Analyzing Real-time Video Delivery over Cellular Networks for Remote Piloting Aerial Vehicles**, IMC 2022 | §4.1, Hình 4 mô tả HO trên không và mặt đất, phần dài hiếm tới cỡ 4 s. §4.2, Hình 8–9 cho ví dụ playback tăng quanh HO với clock chung. D1 tính phân bố RRC, RTT/queue SCReAM và phần giao theo khóa recording đã kiểm. CSV ghi label Hình 4a/10b, do đó phép đối chiếu với 4b có giới hạn subset. [Bản IMC](https://www.nitindermohan.com/documents/2022/pubs/drone_imc.pdf#page=7) |
| **Unveiling the 5G Mid-Band Landscape: From Network Deployment to Performance and Application QoE**, SIGCOMM 2024 | §6, PDF tr. 9–11, Hình 15–17 báo biến động kênh, BOLA, quality bình quân 5,41 và stall time 9,96% trong ví dụ Hình 16. D1 kiểm lại cột quality, cặp tải fragment và buffer-empty, cùng giới hạn clock khi ghép throughput. [Bản SIGCOMM](https://feng-qian.github.io/paper/midband_sigcomm24.pdf#page=10) · [Notebook Hình 16](https://github.com/SIGCOMM24-5GinMidBands/artifacts/blob/2e0034b62a808bf430e2965d448d88913c5938cb/Sec6-Mid-Band-VideoSteaming/fig16.ipynb) |

Đối chiếu ba số SMEC được in trong bài, theo quy ước dòng dữ liệu có E2E ≥100 ms. Dallas 612/9.165 = **6,68%**, khớp 7% khi làm tròn. Nanjing 2.104/10.506 = **20,03%**, khớp 20%. Seoul 4.365/9.447 = **46,21%**, lệch −0,79 pp so với 47%, vẫn lệch khi xét các dòng đúng ngưỡng. AR Dallas-Busy đạt 8.875/9.018 = **98,41%**, khớp phát biểu >98%. Ở phân tích frame chính dùng latency phản hồi đầu tiên và điều kiện >100 ms. [Đối chiếu số công bố](/home/vantai/papers/r2/p3disc/D1/raw/source_checks.csv)

Đối chiếu thêm ở Remote Piloting cho 2.384/2.457 sự kiện dưới 49,5 ms và max 4,481 s, phù hợp phát biểu “đa số” và cực trị cỡ 4 s ở §4.1. Chưa có tập raw của đúng Hình 4b để so từng điểm. Trong Midband, mean quality là 5,506 trên 247 snapshot hoặc 5,398 trên 83 điểm theo stride notebook, so với 5,41 trong Hình 16. Cách lấy trọng số của annotation còn chưa xác nhận. Tỷ lệ stall time 9,96% cần timestamp kết thúc stall. [Đối chiếu chi tiết](/home/vantai/papers/r2/p3disc/D1/raw/source_checks.csv)

## 3. Bản đồ regime, QoS và phân rã

CI là percentile 95% bootstrap theo toàn bộ phiên, seed 20261211, 1.000 lần cho summary và 299 cho map rộng. Mean và tỷ lệ gộp theo số frame, request hoặc bin. Chênh trong bản đồ dùng chung draw cho phiên có mặt ở cả hai mức. Số phiên dưới năm cho độ phân giải thấp. Regime một phiên để CI trống. `regime_summary.csv` giữ P50/P90/P95/P99, tỷ lệ miss và CI. `regime_map.csv` giữ các mức đã quan sát theo app, load/condition, thời gian, RAT, band, PCI, operator, speed, RSRP/SINR/MCS, LTE/NR và các KPI có dữ liệu, độ phủ mỗi mức và chênh với mức tham chiếu. `bursts.csv` giữ từng đoạn và loại biên. [Quy ước](CHOICES.md) · [Khóa ghép bổ sung](CHOICES_REMOTE_JOIN.md) · [Summary](/home/vantai/papers/r2/p3disc/D1/raw/regime_summary.csv) · [Map](/home/vantai/papers/r2/p3disc/D1/raw/regime_map.csv) · [Burst](/home/vantai/papers/r2/p3disc/D1/raw/burst_summary.csv)

| Nguồn | Độ phủ thực tế |
| --- | --- |
| SMEC | 48 file trong thư mục brief khớp SHA với bộ đầy đủ dùng trong L1. Bộ đầy đủ 421 file. Có 129 phiên E2E theo SHA, 240.995 frame duy nhất theo phiên và ID. Bảng theo membership giữ 289.451 frame ở 35 regime, gồm alias giữa hai study. Tổng span danh định 6.412,1 s tính một lần mỗi SHA. Có 228.000 frame ghép processing và 81.352 frame ghép cả inference trên tập duy nhất. 12.363 probe qua 36 file. |
| Wheels | 469 frame AR qua 5 phiên, tổng 98,359 s span theo capture. Steam có 192 bin của 1 phiên. XCAL có 4.192 dòng qua 6 phiên, tổng 443 s span. 377/469 frame AR và 192/192 bin Steam nằm trong span XCAL ghép. Phiên AR 004 có 92 frame ngoài span XCAL, giữ khi tính QoS. |
| Real-Time Uplink | 2.444 bin, 40 recording, span cộng theo phiên 2.404 s từ mốc đầu tới cuối, tương ứng 2.444 bin 1 s. 2.432 bin có đồng thời app UL/DL. |
| Remote Piloting | 2.457 sự kiện RRC thuộc 18 cụm `flight_ts × pi`, 2 operator. Có 2.131 mẫu SCReAM trong 1 recording dài 431,206 s. Thời gian bao của các cụm RRC gồm khoảng nghỉ giữa sự kiện. Dữ liệu không xác định tổng thời gian active toàn chiến dịch để tính tần suất HO. 30 HO RRC ghép được với SCReAM trên UTC, theo ngày, Pi 5, P2 và nhóm FLY536. |
| Midband | 470 sự kiện DASH trong 246,927 s, 527 mẫu PHY và 248 bin throughput, một ví dụ Hình 16. 100 cặp fetch start–complete theo thứ tự. Ba trục được giữ theo gốc. |

### SMEC

| Điều kiện | Frame / phiên | P50 / P95 / P99 E2E (ms) | Miss 50 / 100 / 150 / 200 ms (%) |
| --- | ---: | ---: | ---: |
| AR Dallas ít tải, study tải mạng | 3.551 / 2 | 71,74 / 98,66 / 187,49 | 99,72 / 4,79 / 1,94 / 0,73 |
| AR Dallas-Busy | 9.012 / 1 | 1.964 / 2.877,45 / 3.372,89 | 100 / 98,32 / 95,91 / 94,70 |
| SS Dallas ít tải, study tải mạng | 9.165 / 4 | 70 / 108 / 158 | 99,93 / 6,44 / 1,22 / 0,27 |
| SS Dallas-Busy | 3.983 / 1 | 2.383 / 4.561,90 / 4.955,70 | 100 / 100 / 100 / 100 |
| AR Dallas GPU no stress | 7.104 / 4 | 71,23 / 90,97 / 153,53 | 99,63 / 2,98 / 1,08 / 0,38 |
| AR Dallas GPU sm-60 | 7.103 / 4 | 96,11 / 238,88 / 327,36 | 99,97 / 43,78 / 15,63 / 8,21 |
| AR Nanjing GPU sm-60 | 7.118 / 4 | 106,02 / 481,39 / 740,77 | 99,94 / 54,92 / 31,55 / 23,18 |
| SS Dallas CPU cpu-40 | 7.987 / 4 | 156 / 673 / 848,14 | 100 / 76,04 / 51,88 / 37,99 |

Ở AR Dallas, sm-60 so với no stress tăng tỷ lệ miss 100 ms **40,80 pp** (CI 95% 29,17–52,45 pp). P95 tăng từ 90,97 (86,95–105,76) lên 238,88 ms (169,66–282,91). Với SS Dallas, cpu-40 tăng 69,60 pp (65,95–76,57) so no stress. Dải CI theo bốn phiên mỗi mức có độ phân giải thấp. [Map SMEC](/home/vantai/papers/r2/p3disc/D1/raw/regime_map.csv)

Phân rã dùng network residual = E2E − processing. Nó bao gồm phần endpoint còn lại. Trên AR, processing − inference là residual bên trong processing, có thể chứa queue, xử lý CPU hoặc đồng bộ GPU. Bốn nhóm ở bảng dưới mô tả việc thay median cùng study/app/site và giữ phần còn lại của request. Các case ghép được được đếm đúng một lần trong bảng bốn nhóm. Bảng CSV có CI, mỗi thành phần tự vượt ngưỡng, và bốn ngân sách. Dữ liệu Dallas-Busy thiếu join đủ căn cứ cho cả 8.861 miss AR và 3.983 miss SS ở 100 ms. Probe UL/DL có phiên riêng và nhóm payload. Ở 100.000 B, P95 UL/DL lần lượt 142,25/29,23 ms ở Dallas (300/399 request), 76,36/13,72 ms ở Nanjing (382/400) và 134,52/29,32 ms ở Seoul (300/300). Mỗi city × direction × payload có một file. [Phân rã](/home/vantai/papers/r2/p3disc/D1/raw/decomposition.csv) · [Probe](/home/vantai/papers/r2/p3disc/D1/raw/regime_summary.csv)

| AR Dallas, 100 ms | Miss ghép | Chỉ thay network đủ | Chỉ thay compute đủ | Từng thay riêng đều đủ | Từng thay riêng đều thiếu |
| --- | ---: | ---: | ---: | ---: | ---: |
| GPU no stress | 212/212 | 51,42% | 24,06% | 9,43% | 15,09% |
| GPU sm-20 | 644/644 | 25,00% | 31,83% | 30,12% | 13,04% |
| GPU sm-40 | 1.034/1.034 | 13,25% | 44,97% | 36,65% | 5,13% |
| GPU sm-60 | 3.110/3.110 | 1,67% | 82,60% | 13,31% | 2,41% |

### Wheels

AR có E2E P50/P95/P99 **179/323,4/477,56 ms**. Miss 50 và 100 ms là 469/469, miss 150 ms là 360/469 (**76,76%**, CI 50,97–95,49), miss 200 ms là 171/469 (**36,46%**, CI 12,03–65,64). Network residual của cả đường offload có P95 290 ms. Inference có P95 26 ms và pre-offload queue P95 2 ms. Ở 100 ms, network residual tự vượt ngân sách trên **387/469** miss và tổng bốn phần cần để vượt ở 82/469. Ở 200 ms là **84/171** và 87/171. Encode, inference và pre-offload queue riêng lẻ không vượt ở bốn budget. Clock gộp chiều gửi/nhận nên chưa tách được UL, DL và backhaul. ID offload nhảy cóc, chuỗi ID dài nhất chỉ 1 frame. Theo các offload liên tiếp với khoảng capture ≤1 s, chuỗi miss 200 ms dài nhất có 27 offload trong 9,799 s. Tốc độ trả kết quả đếm trong cửa sổ một giây tại mỗi lần trả, mean 5,34 kết quả/s (CI 4,45–6,18). [Summary Wheels](/home/vantai/papers/r2/p3disc/D1/raw/regime_summary.csv) · [Burst theo ID và theo clock](/home/vantai/papers/r2/p3disc/D1/raw/burst_summary.csv)

Steam có 16/192 bin bị drop, tám đoạn, dài nhất sáu bin. Tổng 315 frame drop theo cột đếm. FPS danh định 60, proxy FPS còn lại trung bình **58,36**. Có 0/189 bước bitrate giảm ≥30%. Network P95 42,34 ms và tổng timing stage P95 99,44 ms trên 183 bin đầy đủ. Tổng stage ở bin là proxy, có cột display trùng giá trị network ở một số hàng. Trace này có một phiên và thiếu per-frame input-to-display. [Summary Steam](/home/vantai/papers/r2/p3disc/D1/raw/regime_summary.csv) · [Clock XCAL](/home/vantai/papers/r2/p3disc/D1/raw/wheels_clock_audit.csv)

### Real-Time Uplink, Remote Piloting và Midband

| Nguồn | Độ trễ, tỷ lệ hoặc burst có thể đo |
| --- | --- |
| Real-Time Uplink | VMAF trung bình **76,09** (CI 69,44–82,22), median 89,53. VMAF <80 ở **674/2.444 bin**, 27,58% (CI 17,53–39,13), qua 29 phiên có ít nhất một bin xấu. Có 70 đoạn, max 61 bin. Giảm ≥10 điểm ở 112/2.404 bước. UL giảm ≥30% ở 110/2.392 bước, max ba bước liền. Hai độ dài dùng hai định nghĩa outcome và chưa ghép thành tỷ số sự kiện. |
| Remote Piloting | RRC duration P50/P95/P99 **1,75/5,16/204,97 ms**, mean 14,60 ms (CI 5,69–23,87). SCReAM RTT P50/P95/P99 **56/67/121 ms** trên 2.130 mẫu. Queue P50/P95/P99 **18/32/55,7 ms** trên 2.131 mẫu. Có phần giao thời gian giữa RRC và SCReAM transport ở Pi 5, P2, 23/03/2022 UTC. SQLite thiếu outcome playback/FPS. |
| Midband | Throughput median **604,40 Mbps**, MCS median 17, quality median 6. Có 15 marker BUFFER_EMPTY, một ở startup, và 8/246 bước giảm level. Median khoảng từ marker tới buffer dương tiếp theo 0,384 s, max 0,914 s, là độ phân giải lấy mẫu của phục hồi chứ chưa xác nhận thời gian stall. 100 fragment ghép có P50/P95/P99 tải là **1.164/3.246,2/4.769,2 ms**. Fetch trượt 50/100/150/200 ms ở 73/73/73/72 trên 100 request. Chuỗi dài nhất 39 request ghép. Ở 9 fetch có marker BUFFER_EMPTY, P50 là 2.631 ms. 91 fetch còn lại có P50 1.067 ms, cùng phiên. |

Biến hạn chế kết luận giữa ba nguồn gồm VMAF theo bin thay đổi theo nội dung, ước lượng bitrate còn ngoài app ở throughput, RTT của SCReAM đo đường feedback, clock của Midband thiếu mapping và thiếu thời điểm stall kết thúc. [Run lengths](/home/vantai/papers/r2/p3disc/D1/raw/burst_summary.csv) · [Fragments](/home/vantai/papers/r2/p3disc/D1/raw/midband_fragments.csv)

## 4. Mẫu bất thường và sự kiện đồng bộ

1. **Độ nhạy clock chi phối một tỷ số handover trong Wheels.** Có 5 cặp attempt–success qua 2 phiên, trung vị **52,68 ms**. Với ngưỡng AR 200 ms và clock gốc, ba sự kiện thiếu mẫu app ở gần sau HO, một bị right-censor, một có hồi phục. Sự kiện hồi phục dài **1,945 ms** và có đoạn trễ 0,234 s, nhưng app đã xấu ngay trước đó. Dịch mốc radio +100 ms giữ cùng đoạn trễ và tạo tỷ số **120,31×** do đổi cờ pre-bad. Hiệu `post−pre` trung bình đảo dấu từ +97,02 ms ở −100 ms sang −28,97 ms ở clock gốc và −25,92 ms ở +100 ms. Kết luận chất lượng app suy giảm được quan sát quanh một số HO, còn tỷ số định danh được ở clock gốc là **0 ca**. Các kiểm bổ sung gồm cặp tiếp theo cắt cửa sổ, một phiên thiếu XCAL overlap, và chạy lại với ngưỡng 150 ms. Nguồn có số HO/latency ở §6, §7.1, chưa xác nhận trong nguồn con số khuếch đại này. [Clock và độ nhạy](/home/vantai/papers/r2/p3disc/D1/raw/event_summary.csv) · [Wheels §7.1](https://ece.northeastern.edu/fac-ece/dkoutsonikolas/publications/imc23.pdf#page=12)
2. **Cùng GPU stress, đuôi AR đổi theo site và ngưỡng.** Tại Seoul, từ no stress (8.706 frame, 5 phiên) lên sm-20 (7.076 frame, 4 phiên), P50 tăng **53,90 → 62,19 ms** nhưng P95 giảm **100,84 → 91,35 ms**. Chênh miss 100 ms là −1,49 pp (CI −6,38 đến +2,52). Tại mức sm-60, Dallas P95 238,88 ms và Nanjing 481,39 ms, mỗi mức bốn phiên. Điều kiện stress, parser, clock file và alias study đã đối chiếu. Kênh/tải nền và cấu hình site cùng thay đổi, nên mô tả đảo hướng tại Seoul và khác biệt giữa site. Đồ thị theo mức stress đã có ở SMEC Phụ lục A.2. Tỷ lệ miss và CI của D1 là phép tính bổ sung. [Regime summary](/home/vantai/papers/r2/p3disc/D1/raw/regime_summary.csv) · [SMEC A.2](https://www.usenix.org/system/files/nsdi26-zhang-xiao.pdf#page=18)
3. **Đuôi E2E vượt tổng P99 thành phần ở một chế độ AR.** Nanjing no stress, đúng 7.081 frame ghép từ 4 phiên, P99 E2E **156,39 ms**, tổng P99 processing và network residual **151,66 ms**, chênh +4,73 ms. So trên cùng tập row và kiểm cộng từng frame. Ngược lại SS Nanjing cpu-40, 13.036 frame/8 phiên, có chênh −419,28 ms. Hai đuôi thành phần cùng vượt P99 ở 32 frame trong AR, so với 0 frame trong SS, với 71/71 và 131/131 frame trên ngưỡng ở từng thành phần tương ứng. Bootstrap cùng draw cho chênh P99 AR cho CI −12,95 đến +9,85 ms, còn SS −524,63 đến −289,11 ms. Kết quả AR chưa phân giải về dấu ở mức phiên. Hai study chứa cùng file no stress tại Nanjing. Chưa xác nhận phép so P99 này trong bài SMEC. [Các chế độ và dấu chênh](/home/vantai/papers/r2/p3disc/D1/raw/tail_additivity.csv) · [Đuôi trùng và CI](/home/vantai/papers/r2/p3disc/D1/raw/tail_overlap_audit.csv)
4. **Tín hiệu LTE mạnh hơn đi cùng VMAF thấp hơn trong một số bin Vilnius.** Với RSRP LTE (−110, −100] dBm, VMAF trung bình **86,84** ở 963 bin. Với (−90, −80] dBm, VMAF **56,19** ở 400 bin / 17 phiên, chênh −30,65 điểm (CI −42,73 đến −20,43). Ở nhóm >−80 dBm mean hồi lên **68,10**. Nhóm GPS speed 0 có mean 88,50, nhóm có số đo trên 14,638 theo đơn vị exporter có mean 52,36. Kiểm hậu nghiệm theo speed báo cáo cho cùng hai bin RSRP. Nhóm speed = 0 có mean 88,91 (909 bin) và 86,91 (26 bin). Nhóm speed >0 có 51,73 (49 bin) và 53,86 (369 bin), đảo dấu giữa hai bin so với gộp. Chênh gộp chịu ảnh hưởng của tỷ trọng bin di chuyển. VMAF của cả bin còn phụ thuộc nội dung, lộ trình và cấu hình LTE/NR. Giữ các bin thiếu và mức PHY theo RAT. Bài đã mô tả độ phân tán ở Hình 18–19, chưa xác nhận phép chia nấc RSRP này. [Map WebRTC](/home/vantai/papers/r2/p3disc/D1/raw/regime_map.csv) · [Kiểm speed × RSRP](/home/vantai/papers/r2/p3disc/D1/raw/vmaf_speed_rsrp_audit.csv) · [IEEE Access, §VI](https://doi.org/10.1109/ACCESS.2025.3554340)
5. **Thứ hạng site đảo theo budget, đồng thời đuôi kéo dài trong một phiên bận.** SMEC SS no stress ở Nanjing và Seoul có dấu hiệu đảo thứ hạng giữa miss 100 ms và miss 200 ms. Seoul có 4.316/9.447 miss ở 100 ms so với 2.084/10.506 tại Nanjing, nhưng ở 200 ms tương ứng 4,40% và 9,57%. AR Dallas-Busy lại có đoạn 737 frame ở 100 ms, **24,57 s danh định**, và 563 frame ở 200 ms, **18,77 s danh định**. Có 46/759 đoạn ở 100 ms được chặn bởi frame đạt ở cả hai đầu, đoạn max bị cắt bởi ID thiếu. Threshold dùng > ở cả hai site, ID trùng lấy phản hồi đầu, không nội suy ID thiếu. Hình 1/22 báo tỷ lệ/CDF, chuỗi 100 ms đã được L1 tính và chuỗi 200 ms là phần mở rộng. [Các burst](/home/vantai/papers/r2/p3disc/D1/raw/burst_summary.csv) · [L1](../../2026-12-10_rediscovery/L1_smec/REPORT.md)

6. **Khoảng báo hiệu ngắn làm tỷ số transport/HO rất lớn trong Remote Piloting.** 30 HO ghép từ một recording P2/Pi 5, FLY536, có median RRC **0,252 ms** trong khi cadence SCReAM là **200 ms**. Với RTT >100 ms, 22 ca không có harm sát sự kiện, 3 ca censor và 5 ca có hồi phục với median harm **0,400 s**. Ba ca có baseline đạt và đủ mốc cho median ratio **2.321,53×**. Queue delay >50 ms có 7 ca đủ ratio, median harm **0,201 s** và ratio **1.148,22×**. Đã kiểm ngày, UTC, overlap, thiết bị và độ chính xác cột duration. Cả hai tỷ số lấy khoảng báo hiệu làm mẫu số, còn phép đo transport chỉ lấy mẫu mỗi 200 ms. Chưa nối được thời gian gián đoạn dịch vụ radio với thời gian FPS/playback suy giảm. Bài đã mô tả network/playback latency quanh HO tại §4.2 Hình 8–9, chưa xác nhận tỷ số SCReAM này trong bài. [Audit ghép](/home/vantai/papers/r2/p3disc/D1/raw/pilot_clock_audit.csv) · [Event summary](/home/vantai/papers/r2/p3disc/D1/raw/event_summary.csv) · [Remote Piloting §4.2](https://www.nitindermohan.com/documents/2022/pubs/drone_imc.pdf#page=9)

### Event-aligned theo nguồn

| Nguồn | Trigger, thời gian harm và tỷ số đọc được |
| --- | --- |
| SMEC | 1 phiên AR và 1 phiên SS Dallas-Busy so với ít tải. Có burst dài theo ID, thiếu mốc đầu/cuối radio trong file. |
| Wheels | 5 HO AR, 23 cú giảm ngưỡng throughput UL/DL AR và 16 ở Steam. Một cú DL AR có đủ mốc và baseline good, ratio 0,466. Event Steam DL median 2 s ở 12/13 có end và hai ca quan sát hồi app, median harm 3,5 s, nhưng chưa có ratio đạt quy tắc onset. Ba offset clock cho HO trình bày ở trên. Không ghi HO ở phiên Steam. |
| Real-Time Uplink | 22 đổi LTE PCI và 19 đổi NR PCI ở hai bin liên tiếp, thiếu cặp start/end RRC. Có 7 cú giảm RSRP NR, 11 LTE. NR có bốn event thấy mốc hồi tín hiệu, bốn harm bị censor, mean VMAF post–pre −10,33 (CI −17,92 đến −1,79). Với 21 cú giảm app UL throughput, 15 có end, 4 có hồi app, một ca đủ baseline và end có ratio 0,231. LTE RSRP có một ca đủ các mốc và ratio 0,100. Đây là tỷ số theo mẫu bin, với ngưỡng phục hồi định trước. |
| Remote Piloting | 2.457/2.457 RRC có hai mốc. 30/2.457 HO ghép được với SCReAM từ một recording P2/Pi 5. Có 5 lần hồi sau RTT >100 ms và 7 lần hồi sau queue delay >50 ms. Playback latency và FPS chưa có. Hai phép liệt kê WebDAV công khai của release tổng 73 GB trả HTTP 401. |
| Midband | 15 BUFFER_EMPTY, thiếu BUFFER_LOADED. Không quan sát cú giảm throughput ≥50% trong một giây theo threshold D1 ở trace curated. Clock throughput, app và PHY không có mapping trong notebook. |

[Event summary và cutoff](/home/vantai/papers/r2/p3disc/D1/raw/event_summary.csv) · [Audit ghép Remote](/home/vantai/papers/r2/p3disc/D1/raw/pilot_clock_audit.csv) · [Từng event](/home/vantai/papers/r2/p3disc/D1/raw/events.csv) · [Truy cập Remote Piloting](/home/vantai/papers/r2/p3disc/D1/evidence/pilot_access.log)

## 5. Vùng ít hiệu ứng và các giả thuyết chưa phân giải

- **Một vùng GPU stress nhẹ.** AR Nanjing sm-20 có 303/7.357 miss 100 ms, so với 244/7.081 ở no stress. Chênh +0,67 pp (CI −2,87 đến +3,49), nằm trong dải tham chiếu ±5 pp theo quy ước. Bốn phiên no stress và sáu phiên sm-20 cho độ phân giải thấp. Ở mức sm-60, cùng site chênh +51,47 pp (45,23–61,03). [Map SMEC](/home/vantai/papers/r2/p3disc/D1/raw/regime_map.csv)
- **Hai ngưỡng bão hòa trong Wheels AR.** Gần HO và ngoài HO đều có 100% miss ở 50/100 ms (15/15 và 454/454 frame). Ngưỡng 200 ms tách được 53,33% và 35,90%, nhưng CI chênh −11,18 đến +74,86 pp rộng qua hai phiên có mẫu gần HO. Kết quả encode thay đổi +0,064 ms (CI −0,100 đến +0,361) và inference thay đổi −0,002 ms theo bảng. [Map Wheels](/home/vantai/papers/r2/p3disc/D1/raw/regime_map.csv)
- **Không thấy drop bitrate mạnh trong Steam.** Có 0/189 bước bitrate giảm ≥30% dù 16/192 bin bị drop frame. Đây là một recording có bitrate controller và mẫu lấy giây cụ thể. [Summary Wheels](/home/vantai/papers/r2/p3disc/D1/raw/regime_summary.csv)
- **Chênh trung bình urban–rural ở Remote Piloting chưa phân giải.** Chênh HET +0,47 ms nhưng CI −16,51 đến +20,91 ms, 1.059/1.398 sự kiện theo hai môi trường. Phần đuôi hiếm chi phối mean. [Map Remote Piloting](/home/vantai/papers/r2/p3disc/D1/raw/regime_map.csv)

| Hiện tượng trong tổng hợp 10/12 | Bằng chứng D1 |
| --- | --- |
| **H-AMP** | Chưa xác nhận amplification 3–10× của sự kiện radio. Ba tỷ số theo cú giảm signal/throughput có baseline và recovery là 0,100, 0,231, 0,466. Tỷ số HO Wheels 120,31× chỉ xuất hiện khi dịch clock +100 ms. Tỷ số SCReAM/HO rất lớn khi chia cho khoảng báo hiệu cỡ 0,2 ms, trong khi SCReAM lấy mẫu mỗi 0,2 s và thiếu playback cùng phiên. VMAF và bitrate-proxy có burst khác thang thời gian, nhưng cần cặp sự kiện độc lập và capacity sau sự kiện để quy cho vòng GCC. |
| **H-HO** | Có HO RRC tới 4,481 s trong Remote Piloting, năm HO Wheel từ 1,945 đến 76,342 ms. Remote Piloting thiếu playback/FPS trong phần ghép SCReAM. Wheels ít event đủ app sau HO. Mất app 0,5–4 s và recurrence 1,4–4 lần/phút chưa được xác nhận bởi hai subset. |
| **H-JB** | Chưa đo jitter buffer theo thời gian trong WebRTC CSV, cũng thiếu mouth-to-ear. Remote Piloting mô tả buffer RTP 150 ms cấu hình sẵn trong §3.3, và đó là một pipeline khác với gọi thoại WebRTC. |
| **H-ULBUSY** | Hỗ trợ vế AR trượt liên tiếp khi bận ở Dallas, kể cả ngưỡng 200 ms. Phần “do uplink” còn thiếu grant/BSR và join theo hướng ở đúng phiên bận. Probe độc lập theo chiều trong SMEC chỉ hỗ trợ tính bất đối xứng của các ca probe. |
| **H-GPU** | Hỗ trợ contention edge đi cùng đuôi E2E và tỷ phần miss nhạy với xử lý, cùng sự khác nhau theo site. Số object và thời gian inference quan sát được. Thiếu phép đổi riêng nội dung và phép đo queue GPU để tách cơ chế theo frame. |
| **DRX, ngủ cell, đồng lưu trú vRAN và GPU** | Không có DRX state, mốc sleep/cell activation hoặc GPU trace đồng lưu trú vRAN trong năm subset, nên chưa thể kiểm. |

Các chênh trên là mô tả khám phá. Vai trò RAN, transport và endpoint trong một event vẫn phụ thuộc clock và telemetry cùng phiên. Các trace này cũng chưa chứa decision log để chấm một mô hình latency hoặc quyết định RAN–MEC. [Synthesis ngày 10/12](../../2026-12-10_rediscovery/SYNTHESIS_PHASE2.md) · [Khảo sát L3](../../2026-12-10_rediscovery/L3_survey/REPORT.md) · [Kết quả theo hiện tượng](PHENOMENA.csv)

## 6. Một phép đo tiếp theo

Đo **cùng một phiên WebRTC thương mại tại cả RAN và hai đầu ứng dụng trên một đồng hồ đã hiệu chuẩn**. Với mỗi gián đoạn ngắn, lấy thời điểm grant và dịch vụ radio hồi, throughput có thể phục vụ sau sự cố, target bitrate và FPS render thực tế, rồi so thời điểm ứng dụng hồi với thời điểm radio hồi. Đối chiếu với các cửa sổ ổn định trong cùng phiên và giữ sự kiện chồng lấn có cờ censor. Phép đo này trả lời trực tiếp phần còn thiếu của H-AMP, về một đuôi QoS ở app khi năng lực radio đã trở lại. Có thể kiểm trên cùng trace bằng các log WebRTC, gNB/DCI đồng bộ của Domino nếu một cell có cả hai đầu đo trong release. [Domino §3 và §6.1](https://doi.org/10.1145/3730567.3764434)

## Tái lập và kiểm tra

Thư mục code và raw `/home/vantai/papers/r2/p3disc/D1`. Các lệnh chính chạy tại thư mục này, với Python isolated và không ghi bytecode.

```bash
/usr/bin/time -f 'wall_s=%e user_s=%U sys_s=%S max_rss_kb=%M exit=%x' -o build.time python3 -I -B build.py > build.log 2>&1
/usr/bin/time -f 'wall_s=%e user_s=%U sys_s=%S max_rss_kb=%M exit=%x' -o analyze.time python3 -I -B analyze.py > analyze.log 2>&1
/usr/bin/time -f 'wall_s=%e user_s=%U sys_s=%S max_rss_kb=%M exit=%x' -o verify.time python3 -I -B verify.py > verify.log 2>&1
/usr/bin/time -f 'wall_s=%e user_s=%U sys_s=%S max_rss_kb=%M exit=%x' -o diagnostics.time python3 -I -B diagnostics.py > diagnostics.log 2>&1
sha256sum -c SHA256SUMS
```

Bộ kiểm chính PASS 9/9, gồm clock µs, bootstrap theo phiên đối chiếu với ghép mẫu trực tiếp, parse HO/episode và censor, mẫu số năm nguồn, phép tính 100 ms trên 35 regime SMEC và các đếm/phân rã tương ứng với L1. Hồ sơ điều kiện được khóa trước khi lấy outcome. Lượt ingest đầu đã phát hiện sai cách quy epoch µs trong Pandas 3 và được tính lại trước lượt phân tích. Lượt phân tích đầu giữ log và số đếm. Sau đó đã tối ưu bootstrap/aggregation, bổ sung deadline fetch Midband và kiểm lại phần giao UTC Remote Piloting. Test tỷ số Remote bắt sai lệch tới 0,108% do trừ epoch float cho khoảng báo hiệu dưới ms. Đã dùng duration gốc sau kiểm tra chênh timestamp, giữ log FAIL cũ và chạy lại. Kết quả là mô tả khám phá và kiểm nội bộ, chờ review độc lập trước khi dùng làm claim của paper. [Config](/home/vantai/papers/r2/p3disc/D1/config.json) · [Test log](/home/vantai/papers/r2/p3disc/D1/verify.log) · [Lượt test precision trước sửa](/home/vantai/papers/r2/p3disc/D1/audit_attempts/pilot_duration/verify.log) · [Mã](/home/vantai/papers/r2/p3disc/D1/analyze.py)

| Lượt đã đo | CPU-s (user + sys) | Wall s | Trạng thái |
| --- | ---: | ---: | --- |
| Ingest cuối | 46,11 | 62,48 | Exit 0 |
| Phân tích cuối | 54,12 | 53,50 | Exit 0, 75.314 dòng map, 693 dòng summary, 2.723 dòng event gồm độ nhạy, transport và censor |
| Bộ test cuối | 3,74 | 3,07 | PASS 9/9 |
| Kiểm hậu nghiệm tail, RSRP/speed, định danh | 5,82 | 5,18 | Exit 0 |
| Ingest và phân tích thử ban đầu | 439,82 | 629,75 | Exit 0, giữ log thời gian |
| Hai vòng phân tích và test trước sửa duration | 187,17 | 195,88 | Một test precision FAIL ở vòng có join. |
| Tổng bước chính | **109,79** | **124,23** | Một worker trên laptop. |

Tổng bước có đồng hồ kể cả các lượt thử **736,78 CPU-s**. Đầu ra gồm năm tidy CSV nén, 34.590 dòng burst và các bảng kiểm định nghĩa. Không chạy simulation theo phạm vi discovery. [SHA256SUMS](/home/vantai/papers/r2/p3disc/D1/SHA256SUMS) · [Build log](/home/vantai/papers/r2/p3disc/D1/build.log) · [Analysis log](/home/vantai/papers/r2/p3disc/D1/analyze.log) · [Diagnostic log](/home/vantai/papers/r2/p3disc/D1/diagnostics.log)
