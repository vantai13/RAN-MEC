# D3 · Mô hình trễ trung bình và tham chiếu mức slot cho RAN–MEC

Người phụ trách **Doan Van Tai**. Codex triển khai và tổng hợp theo briefs COMMON/D3 ngày 11/12/2026. Trạng thái **hoàn thành sweep khám phá**, có 128 regime chạm cap mà ít nhất một arm chưa đạt độ chính xác yêu cầu. Câu hỏi nghiên cứu của PLAN còn UNCONFIRMED. Kết quả sau đây thuộc mô phỏng.

Hai quyết định lệch mạnh nhất xuất hiện trong các vùng khác nhau. Ở ca AR S0331, chọn 8 Mbps theo M-common bỏ lỡ **17,23 frame đúng hạn/s** so với 4 Mbps. Ở ca gaming S0798, chọn site xa theo M-common bỏ lỡ **5,29 frame đúng hạn/s** so với site gần. Holdout giữ nguyên hai lựa chọn và cho chênh lệch tương ứng **17,43** và **5,10 frame/s**. Cả 342 regime XR và cả lưới gaming 81 ô có regret bằng 0, trong khi mọi frame ở cấu hình near offered đều trượt hạn.

## 1. Inventory và độ phủ

| Nguồn | Trường, đơn vị, clock | Số lượng và phần thiếu |
|---|---|---|
| SMEC Dallas AR, artifact ef885cf7 | Frame ID cục bộ, inference ms, số object trong log YOLO. Log processing/E2E có duration ms và frame ID. Tên tệp có timestamp, thiếu timestamp từng frame để join RAN và GPU | 48 log, mỗi mức stress 0/20/40/60 có 4 log cho mỗi loại. 28.800 dòng inference, 28.800 processing và 28.138 E2E. Dùng 28.784 inference sau khi bỏ 16 frame ID 0 theo rule warm-up. 16 cửa sổ inference, khoảng 960 giây theo 30 fps danh định. Không có mã UE/cell, trace grant/CRC hay utilization GPU gắn với từng frame. |
| P3-math M10_v23 và M2 | Slot, PRB/RBG, TBS B, MCS, TDD, BLER/HARQ và RR/PF. Bản sao 13 tệp Python khớp nguồn. Clock P3-math dùng ms/slot, D3 dùng 0,5 hoặc 1 ms/slot và clock sự kiện µs | M1 V5 có 20 episode LTE và một anchor ns-3/EPA. Đây là đối chiếu radio DL lưu lượng cạnh tranh. D3 bổ sung UL SR/BSR, PDU/reassembly, FIFO GPU và transport hai chiều. |
| Sweep D3 | Một cell n78 và một UE ứng dụng mỗi regime, 1–12 UE tính cả BE. Bốn arm near/far × low/high, cùng lịch release và nhiễu kênh theo seed trong từng session. 1 s warm-up, 4 s cohort và tối đa 5 s drain | 1.024 Sobol + 81 ô lưới. 638.800 regime-session, tương đương 2.555.200 arm-session. Có 539.135.204 frame offered qua bốn arm, 379.663.311 hoàn tất và 46.032.551 đúng hạn. Các arm chia sẻ cùng cohort, nên tổng bốn arm đếm lượt mô phỏng. |
| RTT và profile ứng dụng | RTT 6/10,25 ms ở near và 20/30,81/35,82 ms ở far. Deadline release-to-reassembly AR/XR/gaming 100/20/50 ms. Frame payload từ mức bitrate và FPS nguồn | RTT trộn mốc minh họa transport và thành phần Core+Internet đo trên mmWave. Thiếu cặp đo chung với n78/GPU. AR dùng 30 fps, XR và gaming 60 fps. Quality là tier payload đại diện cho mức chất lượng theo bitrate. Thiếu trace render/device và GPU service riêng cho XR/gaming. |

977/1.105 regime đạt CI 95% với sai lệch tối đa từ ước lượng miss đến hai cận dưới 1 pp ở cả bốn arm. Theo arm đạt 4.224/4.420. Còn 128 regime và 196 arm thiếu precision sau cap 640 session, có khoảng cách từ ước lượng đến cận xa nhất tối đa 2,36 pp. Giữ đủ trong bản đồ. Theo thứ tự 80/160/320/640 session có 37/76/35/957 regime. Bootstrap theo session, kèm Wilson guard ở biên theo CHOICES. CI là nominal trên thiết kế đã mô phỏng và được dùng tuần tự để dừng. [Quy ước](CHOICES.md) · [Audit](</home/vantai/papers/r2/p3disc/D3/logs/audit.log>) · [Số theo arm](</home/vantai/papers/r2/p3disc/D3/results/arms.csv>)

## 2. Kết quả đã công bố và phần bổ sung

- SMEC §2.2 Hình 1 báo 7%, 20% và 47% miss ở workload smart stadium tải thấp tại ba thành phố. §§2.3.1–2.3.2 Hình 2–4 cho thấy UL biến động hơn DL, backlog BSR khi tranh UL và đuôi trễ tăng với contention compute. App. A.1–A.2, Hình 22–27 mô tả AR và stress GPU. D3 dùng phân phối inference từ artifact và lượng hóa sai lệch quyết định site/quality đối với một mô hình mean trên cùng cohort. Hai witness regret chưa được xác nhận trong các mục SMEC đã kiểm. [Bài SMEC](https://www.usenix.org/system/files/nsdi26-zhang-xiao.pdf)
- Aljobory và Yazici §3.2 dùng số kỳ vọng của transmission và compute gồm queue khi chọn nơi offload. Li và Zhou §4.1 dùng tổng mean và phân phối service exponential. D3 kiểm hệ quả của một mô hình đại diện đúng dạng này khi chuyển mục tiêu sang số frame đúng hạn. Share PRB tĩnh, FIFO một server và mean deadline gate của D3 được ghi tường minh trong CHOICES. [Aljobory và Yazici](https://doi.org/10.3390/s25113443) · [Li và Zhou](https://doi.org/10.3390/app15084307)
- V5 trước đây ghi nhận byte hữu dụng trên dung lượng grant của UE đối thủ 48,27% ở P3-math và 48,18% ở ns-3. Tái lập ở đây cho đúng các mẫu số 1.038.800/2.152.080 B và 4.121.280/8.553.492 B. Vòng lặp tối ưu khớp PRB cấp và served bytes trên 18.000 UE-slot có cùng arrivals/MCS/HARQ với NR P3-math. Kết quả kiểm mã xác nhận các đại lượng đó trong ca đối chiếu. [Nguồn V5](</home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_math/M1_model/REPORT.md:34>) · [Log VM](</home/vantai/papers/r2/p3disc/D3/logs/gcp/tests.vm.log>)

P95 inference raw ở mức 0/20/40/60 là 15,730/33,025/38,343/43,610 ms trên 7.196 mẫu/mức. Trong ca replay là 15,720/33,263/38,340/43,670 ms trên 22.575 GPU service đã quan sát/mức. So với neo 15,731 ms từ hồ sơ trước, parser hiện tại trả 15,730 ms cho stress 0. Kiểm lại p50/p95/p99 đều cách raw dưới 1 ms. Đây là kiểm tái tạo phân phối service được nạp vào simulator. [Profile](</home/vantai/papers/r2/p3disc/D3/inputs/smec_profile.json>) · [Nguồn và locator](SOURCES.md)

## 3. Bản đồ regime

Bảng dùng arm near tại quality offered, trung bình bằng trọng số theo regime. Sai số miss là M-common trừ R-slot, tính theo điểm phần trăm. Hai cột regret dùng toàn bộ action set tương ứng, với mẫu số 4 giây/session. Mọi số 0 trong bảng là số đo trên thiết kế này.

| Sobol | Regime | Frame offered | R-slot miss, CI 95% bootstrap session | MAE miss, pp | Site regret dương, mean frame/s | Quality regret dương, mean frame/s |
|---|---:|---:|---:|---:|---:|---:|
| AR | 341 | 18.528.000 | 65,96% [65,91; 66,00] | 26,20 | 42/341, 0,025 | 193/341, 1,121 |
| XR | 342 | 52.531.175 | 100,00% | 0,00 | 0/342, 0 | 0/342, 0 |
| Gaming | 341 | 51.283.141 | 99,75% [99,74; 99,76] | 0,25 | 50/341, 0,085 | 0/341, 0 |

Trong Sobol, 60/1.024 regime lạc quan theo CI, 184 bi quan và 760 nằm trong vùng nhỏ ±1 pp. 20 regime còn lại chưa phân loại theo biên. Dùng trực tiếp phân phối M/M/1 dịch bởi mean radio+RTT giảm MAE miss toàn Sobol từ 8,806 xuống 4,744 pp và trong AR từ 26,197 xuống 13,998 pp. Cả hai cách chấm phân phối giữ nguyên quyết định theo mean.

Mean dự báo hữu hạn và mean R-slot unconditional hữu hạn không đồng thời xuất hiện ở arm near offered. Có 8 cặp p95 hữu hạn và 0 cặp p99 hữu hạn. R-slot gán +∞ cho frame mất hẳn, đánh dấu censor và lưu cận dưới nơi thích hợp. Ở 145 arm near offered có M-common mean hữu hạn và có frame hoàn tất, tất cả là AR. Trung bình theo regime của M-common là 171,25 ms. Trung bình theo regime của mean/p95/p99 R-slot **trên frame hoàn tất** là 77,90/136,43/190,12 ms. MAE khi đặt cạnh ba thống kê survivor này là 131,68/104,84/103,20 ms. Các số survivor và unconditional có quần thể khác nhau. Xem cả bốn arm và số đếm censor trong bảng đầy đủ.

| Nhóm ρ_gpu near offered, Sobol | Regime | R-slot miss | Sai số miss, pp và CI 95% | Site / quality regret, frame/s |
|---|---:|---:|---:|---:|
| [0,50; 0,75) | 60 | 27,70% | −27,70 [−27,80; −27,61] | 0,122 / 4,398 |
| [0,75; 1) | 85 | 33,98% | +66,02 [+65,93; +66,14] | 0,014 / 0,082 |
| [1; 1,25) | 115 | 86,47% | +13,53 [+13,43; +13,62] | 0,218 / 0,713 |
| [1,25; 1,5) | 137 | 98,88% | +1,12 [+1,09; +1,15] | 0,013 / 0,174 |
| [1,5; 2) | 366 | 99,91% | +0,09 [+0,088; +0,102] | 0,005 / 0,015 |
| [2; 3) | 205 | 99,9998% | +0,00017 | 0 / 0,00005 |
| ≥3 | 56 | 100% | 0 | 0 / 0 |

Tách theo lớp ứng dụng, UE, BE CBR/FTP, BW/SCS, TDD, MCS, scheduler, bitrate, CV, mức inference, RTT và các tỉ lệ đã ghi trong 316 dòng map. Lưới 9×9 giữ gaming 60 fps, quality offered 30 Mbps, 5 UE, 40 MHz/30 kHz, PF và mức stress 20. ρ_radio trải 0,921–1,477, ρ_gpu 1,079–2,157. Cả 144 đoạn liền kề ở hai trục có Δ miss = 0 pp. [Bản đồ theo biến](</home/vantai/papers/r2/p3disc/D3/results/covariates.csv>) · [Biểu đồ lưới](</home/vantai/papers/r2/p3disc/D3/results/grid.png>) · [Cặp ô kề](</home/vantai/papers/r2/p3disc/D3/results/grid_neighbors.csv>)

## 4. Các mẫu bất thường

**AR S0331.** Trong 640 session có 76.800 frame mỗi arm. M-common cho mean 65,92 ms ở 4 Mbps và 84,76 ms ở 8 Mbps, nên chọn 8 Mbps với deadline 100 ms. R-slot đạt 44.102/76.800, tức 17,23 frame/s ở 4 Mbps, và 0/76.800 ở 8 Mbps. Regret là **17,23 frame/s, 57,42% FPS danh định**, CI paired 95% [17,11; 17,35]. Holdout 80 session cho 17,43 so với 0 frame/s, chênh [17,11; 17,74]. Khi đổi payload, ρ_UL từ 0,792 lên 1,122 và ρ_gpu giữ 0,539. Ở 8 Mbps, UL là thành phần lớn nhất trong 32.371/32.371 miss đã hoàn tất và 43.714 frame bị mất ở UL. Khi tắt BLER trong probe sau sweep, 8 Mbps vẫn miss 19.192/19.200, còn 4 Mbps miss 6/19.200. Mô hình mean thiếu queue radio khi ρ_UL vượt 1. Kết quả về phụ thuộc UL phù hợp nội dung SMEC §2.3.1, cặp 4/8 Mbps và decision regret chưa thấy ở đó. [Các arm S0331](</home/vantai/papers/r2/p3disc/D3/results/arms.csv>) · [Holdout](</home/vantai/papers/r2/p3disc/D3/results/holdout_check.csv>)

**Gaming S0798.** Near RTT 6 ms và ρ_gpu=1,079, far RTT 35,82 ms và ρ_gpu=0,894, ρ_radio=0,383 ở cả hai. M-common chọn far vì near có mean dừng +∞ và far 178,28 ms, dù cả hai vượt ngưỡng 50 ms theo phép kiểm mean. Trong 640 session, far đạt 0/153.614 frame, near đạt 13.533/153.614. Regret **5,29 frame/s, 8,81% FPS danh định**, CI paired [4,62; 5,86]. Holdout 80 session cho 5,10 so với 0 frame/s, chênh [3,61; 6,98]. GPU queue là thành phần lớn nhất trong 120.329/121.579 miss đã hoàn tất ở near. Với far, RTT là thành phần lớn nhất trong 133.530/135.743 miss đã hoàn tất. Trong probe, trung bình 60 frame đầu và 60 frame cuối cohort ở near đạt 11,16 và 4,06 frame/s, cho thấy phụ thuộc vị trí cửa sổ. CI miss near của sweep cách ước lượng tối đa 1,15 pp, vượt mục tiêu 1 pp. Vai trò của RTT và contention đã có tiền lệ trong SMEC §2.3.2 và Fezeu §7.1, cặp quyết định này chưa được xác nhận trong hai bài. [Holdout](</home/vantai/papers/r2/p3disc/D3/results/holdout_check.csv>) · [Probe](</home/vantai/papers/r2/p3disc/D3/results/diagnostics.csv>)

**Sai số đổi dấu trong AR.** S0004 ở 40 MHz/DDDSU, RR, ρ_radio=0,795, ρ_gpu=0,539 có mean dự báo 75,87 ms và miss thực 85,84% [85,05; 86,62] trên 38.400 frame. S0583 ở 80 MHz/6DS3U, PF, ρ_radio=0,439, ρ_gpu=0,763 có mean dự báo 120,70 ms và miss thực 5,64% [4,90; 6,50] trên 19.200 frame. Cùng deadline 100 ms và RTT 10,25 ms, sai số lần lượt −85,84 và +94,36 pp. Hai cấu hình còn khác scheduler, PHY và kích thước frame, nên đây là hai đầu của bản đồ, chưa cô lập một nguyên nhân duy nhất. S0004 phụ thuộc HARQ mạnh: trong 160 session mới cùng input, tắt BLER giảm miss từ 85,11% xuống 0,20% [giảm 83,80; 86,10 pp]. SMEC Hình 2–4 đã báo hai nguồn trễ UL và compute, chưa thấy phép đối chiếu mean gate đổi dấu này. [Witness](</home/vantai/papers/r2/p3disc/D3/results/witnesses.csv>) · [Probe](</home/vantai/papers/r2/p3disc/D3/results/diagnostics.csv>)

**Lỗi radio và queue GPU có thể kéo theo hai hướng.** S0623 với ρ_radio=0,137 có 4.970/19.200 miss trong sweep, đúng bằng 4.313 loss UL + 657 loss DL, và 14.230/14.230 frame hoàn tất đúng hạn. Probe 160 session giảm 26,11% miss xuống 0% khi bỏ BLER. Ở near của S0798, cùng can thiệp lại tăng miss từ 89,96% lên 93,99% trên 38.398 frame, chênh +4,04 pp [2,70; 5,41]. Số frame vào GPU tăng 37.463→38.398 và mean queue trên frame đã vào GPU tăng 202,26→257,05 ms. Đây là phép kiểm độ nhạy hậu nghiệm của luật HARQ P3-math trong D3. SMEC §§7.2–7.3, Hình 11–16 đã mô tả khi ít request đi qua UL thì số miss ở compute có thể giảm. D3 đo sự đổi chiều của **miss đầu cuối** khi thay giả định lỗi PHY của mô phỏng. [Probe](</home/vantai/papers/r2/p3disc/D3/results/diagnostics.csv>)

**Tỉ lệ không thứ nguyên tóm tắt được sai số dễ hơn regret chọn site.** Binning bốn fold cố định trên 1.024 điểm Sobol, dùng mean mỗi bin trên ba fold để chấm fold còn lại. Với ρ_gpu riêng, R² ngoài fold của sai số miss là 0,835. Dùng cả ρ_radio và ρ_gpu cho R² 0,907, còn R² quality regret và site regret lần lượt 0,739 và 0,010. Khi chia thêm theo lớp, ba R² là 0,936/0,763/0,253, nhưng 14/1.024 lượt dự báo thiếu bin train và dùng mean train. M-common có ρ_gpu ngay trong công thức, nên phần lớn tương quan sai số phản ánh ngưỡng mô hình bước qua D. Không có bằng chứng cho một tỉ lệ chung giải thích tốt regret chọn site. Chưa thấy phép binning hai trục này trong các mục nguồn đã kiểm. [Đối chiếu ngoài fold](</home/vantai/papers/r2/p3disc/D3/results/collapse.csv>)

## 5. Vùng không thấy hiệu ứng và giới hạn đo

- Toàn bộ **342/342 XR** có 0 frame đúng hạn ở cả bốn arm. Site far có RTT ít nhất bằng deadline 20 ms trước khi cộng bất kỳ service nào. Near còn dùng service proxy AR và chu kỳ SR/BSR của engine. Do đó đây là vùng bão hòa deadline trong cấu hình mô phỏng, chưa kết luận về XR thực.
- **81/81 ô lưới gaming** có 0 regret site và quality, 0 frame near offered đúng hạn trên 12.441.485 frame. P99 trên frame hoàn tất vẫn tăng từ 1.859,63 ms ở G00 lên 5.364,43 ms ở G88. Lưới chỉ phủ ρ_gpu ≥1,079. Sobol phủ phía dưới 1 ở các trường hợp AR, còn khả năng tách độc lập hai trục quanh ρ_gpu=1 chưa có từ lưới này.
- 1.083/1.105 site regret và 964/1.105 quality regret nằm trong biên một phía 1% FPS danh định theo bootstrap paired. Site regret dương ở 92/1.105, quality regret dương ở 193/1.105 và tập trung ở AR. Các tie chính xác 596/1.105 cho site và 687/1.105 cho quality. Chênh thật giữa các site chưa xác định được ở nơi cả hai đều có rất ít frame đúng hạn.
- Trên mẫu frame **hoàn tất**, 0/1.105 regime có p99 của tổng vượt tổng các p99 thành phần. Giá trị sát 0 nhất là −14,927 ms ở S0623 trên 14.230 frame hoàn tất. Mẫu này loại phần latency không hữu hạn theo định nghĩa thống kê survivor, còn loss và censor vẫn nằm trong mẫu số miss. Trong bốn arm đầy đủ có 27.523.692 loss UL, 110.054.279 loss DL và 21.893.922 right-censor. Không dùng p99 survivor để suy ra đuôi của frame mất/hết drain.
- Với HARQ của P3-math, lần retry có thể thất bại nếu TBS tại MCS mới nhỏ hơn payload đã khóa. P3-math không mô phỏng đầy đủ link adaptation, combining, K2, PUCCH congestion hay endpoint decode. Thay BLER là kiểm độ nhạy mô hình, chưa xác thực độ lớn loss thực địa. Review độc lập của lane điều phối còn chờ.

## 6. Phép đo tiếp theo

Đo cặp phát lại 4/8 Mbps của AR trên **cùng UE và cell n78** có DDDSU ở mức tải gần S0331. Đồng bộ ID frame với SR/BSR, thời gian cấp PUSCH, HARQ/CRC, thời điểm vào GPU và đến UE. Giữ FPS, deadline 100 ms và cùng detector. Phép đo này phân biệt frame mất vì retry với frame sống nhưng chờ UL quá hạn khi tăng payload, hai nguồn cùng góp vào quality regret trong sweep.

## Tái lập và kiểm chứng

Các lệnh chính chạy trong lane code. Trình bao cô lập Python bằng -I, và -B tránh ghi cache vào bản sao p3m.

    python3 -I extract_smec_profile.py /home/vantai/papers/r2/sys5/smec --output inputs
    g++ -O3 -std=c++17 -fPIC -shared slot.cc -o slot.so
    python3 -IB driver.py unittest -v tests.test_d3
    python3 -IB driver.py run pilot --workers 4 --root raw/pilot
    bash sweep.sh 24 .venv/bin/python3
    rsync -az dt4n-gcp:p3disc/D3/raw/sweep/ raw/sweep/
    (cd raw/sweep && sha256sum -c SHA256SUMS)
    python3 -IB driver.py analyze raw/sweep results
    python3 -IB driver.py witnesses raw/sweep results
    python3 -IB driver.py verify raw/sweep results
    python3 -IB driver.py run holdout --workers 4 --root raw/holdout --ids results/holdout_ids.txt
    python3 -IB driver.py witnesses raw/sweep results --holdout raw/holdout
    python3 -IB driver.py probe

Pilot chính 10×8 session dùng 26,08 CPU-s gồm khởi tạo và tốn 94,49 s wall, riêng các worker báo 6,668 CPU-s. Sweep VM **22.093,09 CPU-s**, 15 phút 30,47 giây wall. Peak process RSS 139.680 KiB, khoảng 136,4 MiB. Peak mẫu tổng RSS cây process 3.189.028 KiB, khoảng 3,04 GiB và có thể đếm lặp trang chia sẻ. Tổng CPU VM ở các bước có đo, gồm build/test và lần khởi động lỗi cú pháp timeout, là **22.102,20 CPU-s**. Holdout local 18×80 session dùng 27,62 CPU-s, 7,84 s wall. Probe local 6 arm ×160 paired session dùng 10,95 CPU-s, 11,09 s wall. Tổng hợp chính dùng 33,27 CPU-s, 33,28 s wall.

Bốn test VM đạt, mọi regret cùng mẫu tính lại khớp và ≥0, 1.106/1.106 tệp checkpoint/design khớp SHA-256 giữa VM và local, 5/5 tệp code chạy trên VM khớp local. Các lỗi forkserver, pickle và dtype lúc dựng pilot, đơn vị timeout lúc launch, và lỗi trục/dtype JSON khi export audit đều đã sửa. Log gốc được giữ, sweep VM có mã thoát 0. Bản chạy hoàn chỉnh dùng seed Sobol 313303, pilot 232119, sweep 532119, holdout 831119, bootstrap 917023. Probe sau sweep dùng 637021. [Code](</home/vantai/papers/r2/p3disc/D3/run.py>) · [Log VM](</home/vantai/papers/r2/p3disc/D3/logs/gcp/sweep.vm.log>) · [Tài nguyên](</home/vantai/papers/r2/p3disc/D3/logs/gcp/sweep.time>) · [Audit](</home/vantai/papers/r2/p3disc/D3/logs/audit.log>) · [SHA-256 sweep](</home/vantai/papers/r2/p3disc/D3/raw/sweep/SHA256SUMS>) · [PHENOMENA](PHENOMENA.csv)

Đã kiểm tập manifest của toàn lane local. [SHA-256 toàn lane](</home/vantai/papers/r2/p3disc/D3/SHA256SUMS>)
