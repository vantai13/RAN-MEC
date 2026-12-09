# R2 · Admission theo chi phí kênh uplink cho RAN–MEC

Doan Van Tai · 08/12/2026 · Audit, triển khai và pilot có hỗ trợ Codex, theo briefs/R2_weakchannel.md.

## Kết luận

**Chưa đủ dữ liệu để áp dụng KEEP / NEEDS-WORK / KILL.** Full-run preflight đạt **0/40 kịch bản**. Hai nguồn có số đo uplink thật ở độ phân giải phù hợp cho pilot, nhưng thiếu đoạn kênh yếu độc lập đủ dài để tune và đánh giá. Pilot danh định cho mức tăng tối đa **+0,00 điểm phần trăm** ở P5 và P6 so với baseline tốt nhất trong các ô có UE yếu. Khoảng cách oracle lớn nhất là **+4,17 điểm** với EDAF và **+8,33 điểm** với RANalyzer. Mỗi ô danh định có một seed nên chưa có CI bootstrap. [Preflight](preflight.log) · [Audit kết quả](results/audit.json)

Ở sensitivity RANalyzer −3 dB, rank 1, SS có contention, P5 đạt **36/48** so với P3 **33/48** và oracle **39/48**. Chênh lệch lần lượt **+6,25** và **+12,50 điểm**, trên hai seed. Offset cũng làm đổi phân loại và lựa chọn đoạn kênh yếu. Kết quả mô tả tác động của cả mapping và cohort. [Pilot sensitivity](results/pilot_offset_-3_rank_1.summary.json)

## 1. SMEC và tham số đầu vào

Đã shallow-clone và ghim cả hai repo. SMEC xếp UE theo budget của request đầu hàng. Điểm request quá hạn tăng theo mức trễ. MAC ưu tiên pending SR trước điểm deadline, xử lý HARQ retransmission trước newTx và dùng PF cho BE. MAC so giá trị số, vì thế PF có thể cạnh tranh với điểm deadline. Từ YAML và defaults của fork, cell dùng **80 MHz, n78, 30 kHz, 217 PRB, slot 0,5 ms và TDD 6 DL + 1 special + 3 UL**. Cấu hình có hai anten thu và hai anten phát, PUSCH qam64 và PDSCH qam256. Rank từng PUSCH chưa có. [Công thức, commit và file:dòng](SMEC_RULES.md)

Replay dùng rank 1 danh định và rank 2 sensitivity. TBS theo TS 38.214 §6.1.4.2, Table 5.1.3.1-1 và 5.1.3.2-1, khớp **256/256** vector độc lập sinh bằng MATLAB trong fixture srsRAN. Giả định 14 symbol, 12 RE DM-RS/PRB và zero xOverhead mỗi grant. [ETSI, §6.1.4.2](https://www.etsi.org/deliver/etsi_ts/138200_138299/138214/18.06.00_60/ts_138214v180600p.pdf) · [Log test TBS](nr_tests.log)

Table 1 cho AR và SS cùng SLO **100 ms**. §7.1 cho AR **30 fps, 8 Mbps** và SS **60 fps, 20 Mbps**. **Calculation.** Kích thước trung bình dùng trong replay là **33.333,33 B** và **41.666,67 B**, làm tròn theo tổng byte lũy kế. Pha đến ngẫu nhiên theo UE. Static workload trong bài có 2 SS, 2 AR, 2 VC và 6 BE. Pilot dùng 2 UE cùng app AR hoặc SS và 6 BE. Ma trận dự kiến thêm 6 LC cùng app để có đúng tỷ lệ 1/6 và 1/3. Với 2 LC, chỉ dùng mức thực hiện được là 0/2 và 1/2. BE full-buffer xấp xỉ workload gửi lặp file 3 MB, bỏ khoảng nghỉ TCP giữa file. Cố định MCS BE bằng 19 là giả định. [SMEC Table 1 và §7.1](https://www.usenix.org/system/files/nsdi26-zhang-xiao.pdf#page=10) · [Config](config.json)

Edge timing rút mẫu từ log thương mại Dallas của cùng app, bỏ frame đầu mỗi file compute. AR dùng results-process-nostress và results-process-sm-20. SS dùng result-process-nostress và result-process-cpu-10. DL là cột total_ms của UDP probe, dùng proxy 5.000 B cho AR và 20.000 B cho SS. Compute và DL được rút độc lập và chia sẻ giữa các policy cùng seed. Kích thước response thật và tương quan radio–compute theo request chưa có. [Artifact, measurements](https://github.com/smec-project/auto-evaluation/tree/ef885cf7ff5bc6d81555131c03fb09b16f6eb1f4/measurements) · [Số mẫu và median](results/timings.json)

| App và chế độ | Compute n | Compute median (ms) | DL n | DL median (ms) |
|---|---:|---:|---:|---:|
| AR không stress | 7.196 | 18,07 | 399 | 13,61 |
| AR SM-20 | 7.196 | 19,06 | 399 | 13,61 |
| SS không stress | 9.588 | 17,92 | 399 | 17,15 |
| SS CPU-10 | 9.573 | 22,39 | 399 | 17,15 |

## 2. Nguồn kênh, mapping và độ phủ

| Nguồn | Calculation từ raw | Cách dùng và giới hạn |
|---|---|---|
| EDAF / OAI | **4.112** tuple timestamp/MCS từ UL MAC demux, HARQ round 0. Median gap **5,04 ms**, không gap >100 ms, chuỗi liên tục **28,173 s**, MCS **9–21**. **4.071** match duy nhất theo frame.slot và lệch timestamp <5 ms sang PHY TX, cùng RNTI 8b19. | Các match Qm phù hợp qam64, gồm Qm 4 tại MCS 11–16, nơi qam256 cho Qm 6. Dùng MCS đo làm proxy cho PUSCH mới. MCS thấp tập trung đầu capture, có thể phản ánh link adaptation khi khởi động. Demux thiên về TB giải mã được. [EDAF, §II–III](https://arxiv.org/pdf/2401.09856) · [Parquet ghim](https://github.com/samiemostafavi/edaf/blob/a15e812157fcd86dc507b5fe2451cf9d9d3095ff/res.parquet) |
| RANalyzer / srsRAN | **374** PUSCH SINR có timestamp, **4** RNTI, từ một log srsRAN 40 MHz n78. Miền **−44,0 đến 32,3 dB**, **145** CRC OK và **229** CRC KO. Đoạn dài nhất có gap ≤100 ms là **1,460 s**. | Chuyển UL SINR qua ngưỡng UL SNR qam64 của fork SMEC, vốn hiệu chỉnh SISO 20 MHz AWGN. Áp ngưỡng này cho SINR của cell 40 MHz trong replay 80 MHz là giả định, đã kiểm offset −3, 0, +3 dB. Mapper vẫn cấp MCS0 khi dưới ngưỡng đầu tiên. Khi kênh rất yếu, replay có thể cấp payload dương dù truyền thật thất bại. [Log ghim](https://github.com/wineslab/RANalyzer-Dataset/blob/32253c890fd05761c7fa205428c2571554f8bd6c/cicd-dataset/20241114/182712/nr-gnb.log#L41345) · [Mapper, dòng 59–83 và 120–147](https://github.com/smec-project/srsRAN_Project/blob/5b94d2b8a09ea06c3d4255ad613cef41f95fba92/lib/scheduler/support/mcs_calculator.cpp#L59) |

Giữ mẫu gần nhất trên các đoạn có gap ≤100 ms. Hai nguồn độc lập theo testbed và đường thu. Các UE mô phỏng nhận các đoạn thời gian không giao nhau trong seed và kịch bản, thiếu tương quan RF của nhiều UE đo cùng lúc. Calculation dùng MCS trung bình theo slot ≤13 để xếp đoạn “yếu”. Ô all-good chỉ yêu cầu trung bình của mỗi đoạn vượt 13. Không suy UL từ DL. ULR-MC5G yêu cầu đăng nhập để lấy CSV; các request tải POWDER và OAI trên Zenodo trả 403. [Nhật ký tìm kiếm và truy cập](SEARCH_LOG.md) · [Audit dữ liệu](channel_audit.json)

Với pilot (100 ms history + 200 ms arrivals + 100 ms drain), EDAF có **69 good / 1 weak**, RANalyzer **9 good / 1 weak**. Với history 2 s của full, EDAF còn **12 good / 0 weak**, RANalyzer **0 good / 0 weak**. Riêng 20 seed evaluation ở kịch bản 6 LC, 2 weak cần **80 good + 40 weak** với partition tune riêng. [Preflight history 100 ms](preflight_iteration1.log) · [Preflight full](preflight.log)

## 3. Replay, policy và oracle

Scheduler cấp một TB ghép hàng theo UE trên mỗi PUSCH slot. Payload bị chặn bởi TBS theo MCS quan sát lúc grant và theo MCS ở slot truyền. Các arm chia sẻ trace, arrivals, compute, DL và thời gian quan sát channel có độ trễ K2. P1 mô phỏng comparator deadline, pending SR, PF và tick controller 2 ms. Budget dùng arrival thật cùng cơ hội SR theo pha vì không có BSR thật ghép với app. Replay bỏ classifier BSR, RLC, HARQ, giới hạn PDCCH/PUCCH, ngắt kết nối và tác động nhân quả của drop lên queue CPU/GPU. Early drop tại edge được xấp xỉ bằng bỏ compute nếu UL completion cộng DL đã quá hạn, cùng quy tắc cho các arm. [Mô hình slot](code/model.py)

| Policy | Hành vi trong replay | Grid cố định cho full |
|---|---|---|
| P0 | PF hệ số 2, EMA 0,01 sau warm-start, pending SR đứng trước điểm PF. | Mặc định |
| P1 | SMEC, gồm điểm cao cho budget âm. | Nguồn SMEC |
| P2 | Budget âm quay về PF. | Cố định |
| P3 | P2 + feasibility drop dựa vào thời gian truyền theo rate W và median của 10 compute sample đã hoàn tất gần nhất. | W ∈ {10, 20, 50, 100} ms |
| P4 | P2 + suspend LC khi trung bình MCS dưới ngưỡng, frame trong thời gian suspend tính miss. Zipper dùng median SNR tại lúc app vào và kiểm khả năng phục vụ của slice. | T ∈ {1, 2} s, θ ∈ {8, 14} MCS |
| P5 | P2 + tìm prefix EDF đầu tiên vượt ngân sách PRB-time đến hạn UL ước tính, loại request đắt nhất trong prefix rồi xét lại. | W ∈ {10, 20, 50, 100} ms |
| P6 | Prefix như P5 kích hoạt tín hiệu xuống UE. Frame đã encode tiếp tục giữ nguyên kích thước. Giả định tín hiệu đến UE trước frame mới. Giảm payload của k frame tới tiếp theo. | W ∈ {20, 50} ms, k ∈ {1, 3} |
| O | Optimum admission của mô hình nới lỏng với channel, compute và DL tương lai, giữ full-size. O_half cho phép nửa size ở mọi frame để chặn trên P6. | Tối ưu riêng từng window |

[Seed, grid và ngưỡng](config.json) · [Zipper §4.2–4.3](https://www.usenix.org/system/files/nsdi24-balasingam.pdf)

Pilot dùng phần tử đầu grid, riêng P4 dùng T = 50 ms, θ = 8 vì history ngắn. Seed 8201 và 8202 cho một weak và một all-good trong các cặp app/compute danh định. Full runner dành một partition theo dataset cho hai seed tune và một partition riêng cho 20 seed đánh giá. Các policy cần tune có bốn ứng viên mỗi policy. Các policy cố định giữ mặc định nguồn. Kết quả pilot chưa qua bước tune. [Config](config.json) · [Runner](code/experiment.py)

Oracle dùng deadline UL bằng SLO trừ thời gian compute và DL mẫu. MILP có admission nhị phân và biến PRB liên tục cho từng cặp request–slot. Mỗi PRB được tính tối đa theo envelope max trên mọi grant size của ceil(TBS/grant PRB), nên kể cả TB chứa nhiều frame cũng có phép ánh xạ sang mô hình nới lỏng. Oracle bỏ tải BE và FIFO, tận dụng lịch khả thi tốt nhất qua các UL slot. Chứng nhận optimum bằng lịch greedy đạt trần từng request, hoặc HiGHS đạt optimum với MIP gap bằng 0. Khoảng cách tới upper bound có thể lớn hơn lợi ích của một lịch NR thực hiện được. [Mã oracle](code/oracle.py) · [Bài test MILP](replay_tests.log)

Giảm 50% byte là giả định do brief quy định, tương ứng target bitrate AR 8 → 4 Mbps và SS 20 → 10 Mbps nếu giữ FPS. FFmpeg/libx264 hỗ trợ thay bitrate target, còn byte từng frame và chất lượng phụ thuộc nội dung. Chưa đo mAP/accuracy AR hay VMAF/PSNR SS ở các bitrate này trên video SMEC. Báo cáo riêng số frame downshift, số frame downshift đúng hạn và byte tiết kiệm. [FFmpeg, libx264](https://www.ffmpeg.org/ffmpeg-codecs.html#libx264_002c-libx264rgb) · [Chameleon §2.2 và Fig. 3](https://sidsen.azurewebsites.net/papers/chameleon-sigcomm18.pdf#page=4)

## 4. Kết quả pilot

**Calculation.** Mỗi số là số frame đúng hạn trên N, drop tính miss. Rank 1, offset 0 dB, một seed mỗi hàng. Yếu là số UE yếu trong 2 LC UE. Tất cả rank và offset, kể cả ô chênh lệch âm, cùng tỷ lệ từng UE và số PRB nằm trong CSV. [CSV thước đo](results/pilot_metrics.csv) · [JSON danh định](results/pilot_offset_0_rank_1.summary.json)

| Dataset | App | Compute | Yếu | N | P0 | P1 | P2 | P3 | P4 | P5 | P6 | O | O_half |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| EDAF | AR | Không stress | 0 | 12 | 12 | 12 | 12 | 12 | 12 | 12 | 12 | 12 | 12 |
| EDAF | AR | Không stress | 1 | 12 | 7 | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 |
| EDAF | AR | SM-20 | 0 | 12 | 12 | 12 | 12 | 12 | 12 | 12 | 12 | 12 | 12 |
| EDAF | AR | SM-20 | 1 | 12 | 7 | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 |
| EDAF | SS | Không stress | 0 | 24 | 2 | 22 | 22 | 22 | 22 | 22 | 22 | 22 | 22 |
| EDAF | SS | Không stress | 1 | 24 | 2 | 21 | 21 | 21 | 21 | 21 | 21 | 22 | 22 |
| EDAF | SS | CPU-10 | 0 | 24 | 1 | 21 | 21 | 21 | 21 | 21 | 21 | 21 | 21 |
| EDAF | SS | CPU-10 | 1 | 24 | 1 | 19 | 19 | 19 | 19 | 19 | 19 | 19 | 19 |
| RANalyzer | AR | Không stress | 0 | 12 | 12 | 12 | 12 | 12 | 9 | 12 | 12 | 12 | 12 |
| RANalyzer | AR | Không stress | 1 | 12 | 9 | 9 | 9 | 9 | 7 | 9 | 9 | 9 | 9 |
| RANalyzer | AR | SM-20 | 0 | 12 | 12 | 12 | 12 | 12 | 9 | 12 | 12 | 12 | 12 |
| RANalyzer | AR | SM-20 | 1 | 12 | 9 | 9 | 9 | 9 | 7 | 9 | 9 | 9 | 9 |
| RANalyzer | SS | Không stress | 0 | 24 | 5 | 21 | 21 | 21 | 17 | 19 | 21 | 22 | 22 |
| RANalyzer | SS | Không stress | 1 | 24 | 2 | 20 | 20 | 19 | 17 | 19 | 20 | 21 | 21 |
| RANalyzer | SS | CPU-10 | 0 | 24 | 2 | 20 | 20 | 18 | 16 | 18 | 20 | 20 | 20 |
| RANalyzer | SS | CPU-10 | 1 | 24 | 1 | 17 | 17 | 17 | 14 | 17 | 17 | 19 | 19 |

- **Fairness và PRB.** Ở RANalyzer SS CPU-10 có 1 UE yếu, P1, P3, P5 và P6 đều đạt 7/12 ở UE thứ nhất và 10/12 ở UE thứ hai, Jain 0,970. P0 đạt 0/12 và 1/12, Jain 0,500. Tỷ lệ PRB toàn cell đã cấp cho frame LC trễ là P0 **8.015/39.060 = 20,52%**, P1 **5.810/39.060 = 14,87%**, P3/P5 **3.849/39.060 = 9,85%**, P6 **5.320/39.060 = 13,62%**. P5 bằng P3 về cả PRB lãng phí và số frame đúng hạn. [CSV](results/pilot_metrics.csv)
- **Downshift danh định.** EDAF 0/144 frame đổi kích thước. RANalyzer đổi 6/144, trong đó 4/6 đúng hạn và tiết kiệm 124.998 B uplink. P6 có cùng số frame đúng hạn như P1 tại mọi ô danh định. [Audit](results/audit.json)
- **Sanity.** PASS 672/672 cặp policy/oracle, gồm P6 so với O_half. P1 vượt P0 ở 10/16 ô danh định, hòa 6/16. Trong 48 cửa sổ all-good tính cả sensitivity, P1–P3 cùng số đúng hạn ở 47/48, P3 drop 6/864. Ô ngoại lệ là RANalyzer SS CPU-10 danh định, P3 18/24 và P1/P2 20/24. Reviewer read-only chạy lại 8 test và chấm độc lập 96 raw row với 720 entry tổng hợp. [Audit](results/audit.json) · [Test replay](replay_tests.log)

## 5. Compute, tiêu chí và tái lập

Đã chạy ./reproduce.sh. PASS 8/8 test, pilot ra 96 dòng seed–kịch bản–sensitivity. Benchmark CPU dùng 6 LC, 2 weak, SS contention và đủ grid, trên hai seed mỗi nguồn. Chỉ benchmark CPU tái sử dụng và padding đoạn đo. File dự toán chiếu 40 kịch bản danh định từ max CPU-s quan sát ở tune/eval. Chi phí có thể cao hơn với MILP khó hơn. Preflight dừng full do thiếu dữ liệu. [Log pilot](pilot.log) · [Benchmark](benchmark.log) · [Dự toán có CPU-s từng seed](results/compute_projection.json)

KEEP yêu cầu P5/P6 tăng ít nhất +10 điểm và cận dưới CI 95% trên +5 điểm trong ít nhất một ô có ≥1/6 UE yếu ở mỗi nguồn. NEEDS-WORK cần headroom oracle +10 điểm khi policy chưa đạt điều kiện giữ. KILL áp dụng sau khi chấm các ô yêu cầu. Với 0/40 kịch bản đủ dữ liệu, chưa áp dụng được ba nhãn. Sensitivity có oracle +12,50 điểm từ hai seed nên chưa đủ để chốt. [Brief](../briefs/R2_weakchannel.md) · [Preflight](preflight.log)

Tái tạo số đo, CSV/JSON và log pilot từ thư mục job với hai clone đã ghim, raw trace đã tải và SMEC artifact đã có.

    ./reproduce.sh

Dependencies đã chạy là NumPy 2.5.5, SciPy 1.18.1 và PyArrow 26.0.1. Data nằm trong /home/vantai/papers/r2/ranmec/datasets/r2_channel/ cùng hai CSV edaf_ul.csv và ranalyzer_ul.csv. Lượt triển khai đầu trong results_iteration1/ lưu trước khi sửa P6 chỉ tác động frame tương lai và đổi history full cho P4. Số liệu báo cáo lấy từ results/. [Script](reproduce.sh) · [Checksum code](experiment.sha256) · [Checksum raw](raw_data.sha256) · [Version](versions.log)

Khi có đủ trace, chạy full sau khi preflight đạt 40/40. Chuyển cả log timing SMEC và CSV channel sang đường dẫn đọc của runner. Calculation theo lượt benchmark cuối cho khoảng **418 CPU-s** ở full danh định và **116 s** nếu 4 worker giữ mức sử dụng 90% trong phần tính toán. Dữ liệu hiện chưa qua preflight. Runner ghi full.jsonl theo seed, tuning.jsonl và full.summary.json. Lượt này chưa sinh các file full.

    .venv/bin/python3 -B code/experiment.py preflight
    .venv/bin/python3 -B code/experiment.py full --workers 4

