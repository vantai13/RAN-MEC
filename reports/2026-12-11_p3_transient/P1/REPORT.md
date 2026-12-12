# P1 · Khoảng cách tới lịch hindsight và ảnh hưởng giữa các UE dùng chung GPU

**Người thực hiện** Doan Van Tai. Triển khai và phân tích có hỗ trợ của Codex, ngày 11/12/2026. Đã hoàn thành Part A và Part B. Đây là phép thăm dò dùng replay CellReplay và hồ sơ inference SMEC. [Brief P1](../briefs/P1_policies_gap.md) · [CHOICES.md](CHOICES.md) · [CHOICES.sha256](CHOICES.sha256) · [Ghi chú tiếp tục](CLAUDE_NOTE.md) · [Hồ sơ lần chạy lại](RESUME.md)

## Kết quả chính

| Recording | A fixed rate | B bỏ frame quá tuổi | Policy hiện có dẫn đầu | C | C+ | Gap miss B→C thu hồi [CI 30 s] |
| --- | --- | --- | --- | --- | --- | --- |
| T-Mobile driving, 54.966 frame | 1.921 (3,495%) | 1.691 (3,076%) | R1-1000+B, 1.128 (2,052%) | 700 (1,274%) | 690 (1,255%) | 56,81% [33,46%, 85,48%] |
| T-Mobile weak-signal, 26.726 frame | 5.760 (21,552%) | 2.403 (8,991%) | R1-1000, 716 (2,679%) | 153 (0,572%) | 153 (0,572%) | 74,98% [56,51%, 92,84%] |
| T-Mobile stationary-good, 32.168 frame | 52 (0,162%) | 45 (0,140%) | R2+B, 43 (0,134%) | 29 (0,090%) | 29 (0,090%) | 12,50% [0,00%, 25,00%] |
| Verizon stationary-good, 33.444 frame | 6 (0,018%) | 10 (0,030%) | R1-1000, 1 (0,003%) | 2 (0,006%) | 1 (0,003%) | 112,50% [100,00%, 200,00%] |

Tại 30 FPS, 8 Mbps và D = 100 ms, policy dẫn đầu giảm miss so với B ở hai recording test. Quality goodput Q cũng giảm, từ **7,754 xuống 1,961 Mbps** ở driving và **7,281 xuống 1,948 Mbps** ở weak-signal. Hai đối chứng cũng giảm Q, từ **7,989 xuống 2,723 Mbps** ở T-Mobile và **7,998 xuống 2,056 Mbps** ở Verizon, dù miss giảm. Bốn biến thể R1 ở Verizon đạt ít hơn C một miss. C+ bằng các biến thể này về số miss và đạt Q cao hơn. C là *the hindsight benchmark in T0's declared domain*. [Số đo Part A](/home/vantai/papers/r2/p3tr/P1/raw/a_metrics.csv) · [Các trường hợp hơn C](/home/vantai/papers/r2/p3tr/P1/raw/a_beats_c.csv)

Part B cho thấy externality dương trong **60/60** tổ hợp, với CI 95% theo tile nằm trên 0. Ở driving, ρ = 0,8 và gửi toàn bộ, FIFO cho **+4,165 pp [1,674; 7,622]**, còn SMEC-style EDF cho **+1,100 pp [0,355; 2,120]**. Tổ hợp policy R1 dẫn đầu và SMEC-style EDF còn **+0,788 pp [0,272; 1,458]** ở ρ = 0,8 và **+0,746 pp [0,147; 1,643]** ở ρ = 0,9. Chênh lệch khi thêm UE gồm cả phần tăng tải GPU. Tỷ lệ miss quanh burst mô tả sự trùng thời gian. [Số đo Part B](/home/vantai/papers/r2/p3tr/P1/raw/b_metrics.csv)

## Dữ liệu, độ phủ và cách đọc

- **CellReplay** gồm sáu recording trong ZIP, giữ bốn recording chỉ định cho P1. Dùng phần giao UL heavy PDO và probe light, kèm DL base-delay từ cùng recording. CRC qua đủ 36 tệp, 12 tệp UL khớp từng byte với T0 và bốn tệp DL khớp ZIP. Grid gồm 104 ô primary và 112 ô sensitivity. Mỗi regime có một recording. CI mô tả biến thiên trong recording. 5G-MeMU có bin 100 ms, thiếu độ phân giải cho replay ở D = 100 ms. Repo CellReplay có GPL-3.0, giấy phép riêng của ZIP chưa xác nhận. [CellReplay §4.2–4.4 và Appendix A](https://www.usenix.org/system/files/nsdi25-sentosa.pdf) · [Repo và trace](https://github.com/williamsentosa95/cellreplay/tree/2ca662cb01a222dd7fcc10f9ed79293803b4ef21) · [R10 về 5G-MeMU](../R10/REVIEW.md)
- **Part A** giữ frame source, ladder và ngữ nghĩa T0 với PDO 1.400 byte, F = 5 ms, guard cuối 150 ms, bốn rung 2/4/8/15 Mbps theo cap. D là ngân sách UL. Sensitivity đổi riêng từng yếu tố gồm 60 FPS, trần 4 Mbps, D = 50 ms và D = 150 ms. Hai policy thích nghi dẫn đầu và N tốt nhất được lấy từ primary của từng recording, theo thứ tự ít miss, Q cao rồi tên. Bootstrap percentile 95% ghép cặp theo block 30 s và 120 s, 5.000 lượt seed 20261211. [Nguồn tham số và thông tin ACK](CHOICES.md)
- **Thước đo.** Q là tổng rung danh định của các frame đúng hạn chia tổng frame nguồn, theo Mbps. Rung trung bình chỉ chia cho số frame đúng hạn. Q là proxy bitrate cho chất lượng. Gap miss = (miss_B−miss_P)/(miss_B−miss_C), gap Q = (Q_P−Q_B)/(Q_C−Q_B). Các bảng giữ dấu âm và giá trị vượt 100%. Khi mẫu số ≤ 0, gap là NA. Ở T-Mobile stationary-good, C tăng số frame đúng hạn nhưng Q giảm nhẹ so với B, nên gap Q ở primary là NA. Số mẫu bootstrap hợp lệ và CI 120 s cho các metric đều có trong CSV. Light-only, heavy-only và mixed chia cho số frame đúng hạn. [CI đầy đủ](/home/vantai/papers/r2/p3tr/P1/raw/a_metrics.csv)

### Các policy và giới hạn triển khai

| Arm | Hiện thực trong replay | Nguồn |
| --- | --- | --- |
| A, B, L | A và B dùng nguyên lịch T0. B xác định stale theo tick byte đầu tiên có thể được phục vụ và FIFO barrier. Biến thể R+B dùng timer causal, bỏ frame chưa phát byte khi quá tuổi. L overwrite frame chưa phát byte khi frame mới tới, giữ frame đã bắt đầu. Teleop5G nói đến adaptive frame dropping, còn quy tắc overwrite lấy từ brief. | [T0 §FIFO](../T0/CHOICES.md) · [Teleop5G v1 §7, Hình 17–18 và §9](https://arxiv.org/pdf/2507.20438v1) |
| R1 | Trung bình byte đã ACK theo cửa sổ thời gian liền mạch 100/500/1.000 ms và mẫu số tick có backlog, nhân 0,9 rồi áp ladder. Tick stall vẫn vào mẫu số khi backlog còn. | [ThroughputRule](https://dashif.org/dash.js/pages/usage/abr/throughput-rule.html) · [dash.js v4.7.4 Settings](https://github.com/Dash-Industry-Forum/dash.js/blob/v4.7.4/src/core/Settings.js) |
| R2 | GCC delay-based với group 5 ms, Kalman, adaptive threshold, detector và AIMD sau ACK. Báo target liên tục trước ánh xạ ladder. Adapter không có probing/pacer WebRTC hay loss mạng. | [GCC-02 §§5.1–5.6](https://datatracker.ietf.org/doc/html/draft-ietf-rmcat-gcc-02#section-5) · [Carlucci et al. §3.2–3.3](https://mmsys2016.itec.aau.at/papers/MMSYS/a13-carlucci.pdf) |
| R3 | EWMA packet spacing trừ source grace, số packet đang bay và budget 100 ms. Rung lớn nhất vừa budget hoặc skip theo brief. Clock 1 ms, ladder thay codec VP8, startup rung 2 đến khi có ước lượng spacing. | [Salsify §3.2, Algorithms 1–2](https://www.usenix.org/system/files/conference/nsdi18/nsdi18-fouladi.pdf#page=4) · [Sửa sau outcome](RESUME.md) |
| R4-proxy (optimistic) | Vòng trong 5 ms, byte PDO đã phục vụ chia backlog đầu chu kỳ, gain sigmoid và GCC vòng ngoài. Lấy mẫu khi có backlog đầu chu kỳ và có service. Pause frame mới khi mất tín hiệu và còn backlog, cho packet đã xếp hàng drain. Khi backlog rỗng, release sau có thể tiếp tục. Tín hiệu service đến tức thời. Thiếu BSR, grant chưa dùng, grant delay, HARQ, thông báo scheduler, codec và pacer. | [Wu et al. §4.1.2, §4.2 và Hình 10](https://qiangwu769.github.io/papers/sigcomm26-gbr-cc.pdf#page=8) |
| R5 | SCReAM delay-only dùng mã Ericsson thời RFC, cwnd self-clocked, queue delay target, pacing, media rate và discard RTP queue. Feedback gộp 20 ms hoặc flush sớm, cộng DL base delay. Tắt ECN/L4S, tách RTP queue và link queue, clock pacer 1 ms. | [RFC 8298 §§4.1.2.2, 4.1.2.6, 4.1.3, 4.2.1–4.2.2](https://www.rfc-editor.org/rfc/rfc8298.html#section-4.1.2) · [Mã Ericsson, BSD 3-Clause](https://github.com/EricssonResearch/scream/tree/d881890be783e8d652cd06e60425c5d919e812c0) |
| N10/N50/N100/N500 | Heavy PDO trong cửa sổ quá khứ đã hoàn tất, backlog hiện tại và phép thử byte trong D. Mọi cửa sổ đều có kết quả. | [Thông tin now-cast đã khóa](CHOICES.md) |
| C, C+ | C là *the hindsight benchmark in T0's declared domain*. C+ cho phép DP nhận frame hoàn tất trễ để giữ epoch active. Cả hai ưu tiên số frame đúng hạn, tổng rung đúng hạn rồi ít byte gửi. | [R9 §3](../R9/REVIEW.md#3-oracle) · [Ghi chú tiếp tục](CLAUDE_NOTE.md) |

R1, R2 và R4-proxy (optimistic) chạy đủ biến thể +L/+B. R3 và R5 tự quyết định skip hoặc discard. Khi stall, controller thông thường chỉ có trạng thái cục bộ và ACK đã về. Now-cast và R4-proxy (optimistic) dùng thông tin ưu tiên do brief quy định. [Quy ước adapter](IMPLEMENTATION.md)

### R3 trước và sau sửa estimator

| Recording | Trước sửa, miss/N (%) [CI 30 s] | Sau sửa, miss/N (%) [CI 30 s] | Q trước → sau, Mbps |
| --- | --- | --- | --- |
| T-Mobile driving | 5.089/54.966 (9,258%) [4,616; 14,787] | 17.285/54.966 (31,447%) [21,289; 42,583] | 7,254 → 5,475 |
| T-Mobile weak-signal | 6.659/26.726 (24,916%) [12,285; 39,150] | 6.158/26.726 (23,041%) [10,818; 36,792] | 5,992 → 5,982 |
| T-Mobile stationary-good | 53/32.168 (0,165%) [0,040; 0,330] | 55/32.168 (0,171%) [0,040; 0,341] | 7,986 → 7,986 |
| Verizon stationary-good | 13/33.444 (0,039%) [0,015; 0,069] | 13/33.444 (0,039%) [0,015; 0,069] | 7,996 → 7,996 |

Sửa sau outcome theo ghi chú tiếp tục. Sau khi trừ grace, sample spacing được chặn ở 0 trước EWMA như bộ thu Salsify. Giữ cả bốn kết quả trước sửa. Phép cmp xác nhận selection JSON giống từng byte, do đó sensitivity và Part B dùng raw cũ. R5 được instrument để đếm restart trực tiếp ở cấp packet vì một frame có thể bắc qua nhiều epoch. Các CSV R5 giải nén vẫn giống từng byte. Số restart ở driving, weak-signal, T-Mobile stationary-good và Verizon stationary-good lần lượt **97, 14, 18, 42**. [R3 trước sửa](/home/vantai/papers/r2/p3tr/P1/raw/r3_before_correction) · [R3 sau sửa](/home/vantai/papers/r2/p3tr/P1/raw/r3_corrected) · [Log so R5](/home/vantai/papers/r2/p3tr/P1/logs/r5_epoch.log)

### Phân rã khoảng cách, quyết định hindsight và epoch

- **C+ so với C.** Driving tăng 10 frame đúng hạn, giảm **0,0182 pp** miss, Q tăng **0,000692 Mbps**, với **7** late send. Verizon stationary-good tăng một frame đúng hạn, giảm **0,0030 pp** miss, Q tăng **0,000239 Mbps**, với **1** late send. Cả 8 frame trễ có frame đúng hạn tới sau trong cùng epoch. Weak-signal và T-Mobile stationary-good giữ cùng số miss và Q, với 0 late send. Các frame gửi trễ do DP của C+ chọn. [Số đếm C+](/home/vantai/papers/r2/p3tr/P1/raw/a_cplus_counts.csv) · [Chi tiết late send](/home/vantai/papers/r2/p3tr/P1/raw/a_metrics.csv)
- **Now-cast.** N500 ít miss nhất ở driving và Verizon stationary-good, N100 ở weak-signal và N50 ở T-Mobile stationary-good. So với B có 11/16 ô N miss nhiều hơn, một ô bằng và bốn ô ít hơn. Ở driving, R1-1000+B→N500 là **−1,241 pp [−1,912; −0,699]**, rồi N500→C+ **+2,038 pp [0,933; 3,583]**. Ở weak-signal, hai phần là **−1,141 pp [−2,530; 0,074]** và **+3,248 pp [1,203; 5,646]**. N dẫn đầu của mỗi test chọn rung cao hơn R1. Phần thứ nhất đối chiếu với thông tin mới hơn, phần thứ hai đối chiếu với lịch có thông tin tương lai. Các arm còn khác về rung, skip, backlog và epoch, nên lag và bất định tương lai chưa được xác định riêng như hiệu ứng nhân quả. [Phân rã mọi w và CI đủ hai nhịp](/home/vantai/papers/r2/p3tr/P1/raw/a_decomposition.csv)
- **Residual.** Ở W = 100 ms, driving có **1.087/1.128** miss trong dip, trong đó **918** trùng zero PDO, weak-signal có **697/716** trong dip và **6** trùng zero PDO. Dip dài hơn slack và ngắn hơn reaction time chiếm **651/1.128 (57,71%)** ở W10 và **659/1.128 (58,42%)** ở W100 trong driving. Weak-signal là **128/716 (17,88%)** và **77/716 (10,75%)**. Tất cả miss ở hai best R1 xảy ra sau khi rung của frame trước đã hạ dưới trần. Base spike dùng base tại release vượt P95 của recording. Outage dùng zero heavy PDO trong cửa sổ. Bảng A4 ghi p50/p90/max của duration, depth và tuổi dip. [Phân lớp từng frame](/home/vantai/papers/r2/p3tr/P1/raw/a_residual.csv.gz) · [Tổng hợp residual](/home/vantai/papers/r2/p3tr/P1/raw/a_residual_summary.csv)
- **Các frame best đã mất.** C+ cứu **443/1.128** ở driving và **569/716** ở weak-signal. Trong số cứu được, C+ dùng rung thấp hơn ở **0/443** và **3/569**, skip frame đã gửi ở ít nhất một trong ba release trước ở **284/443** và **257/569**, và có epoch start khác ở **443/443** và **569/569**. Các chỉ dấu có thể cùng xuất hiện. Phép can thiệp tại release giữ nguyên epoch và trạng thái FIFO tại tick đó, rồi hạ xuống rung 2 hoặc bỏ backlog trước frame. Trong nhóm benchmark cứu, hạ rung riêng giúp **0/443** và **0/569**. Bỏ backlog giúp **57/443** và **465/569**. Phép thử cơ học giữ service của epoch và dừng xét các lần drop sau release. [Đối chiếu quyết định C và C+](/home/vantai/papers/r2/p3tr/P1/raw/a_decisions.csv) · [Counterfactual theo frame](/home/vantai/papers/r2/p3tr/P1/raw/residual_counterfactual)
- **Phụ thuộc epoch.** Khi giữ một epoch, heavy PDO từ đầu và base của epoch đầu, mức giảm miss so với A của best chuyển từ **1,443 xuống 1,406 pp** ở driving và **18,873 lên 18,903 pp** ở weak-signal. Mức giảm miss lớn tồn tại dưới cả hai lịch service. Phép thử thay đồng thời splice light và resample base, trong khi việc so epoch theo ID chỉ mô tả lịch admission đã khác. [Ablation và CI](/home/vantai/papers/r2/p3tr/P1/raw/a_epoch_diagnostic.csv)

## Part B · Một GPU, hai UE

Dùng 16 tile driving và 8 tile weak-signal, mỗi tile 120 s hoặc phần cuối trace, với guard 150 ms và một tile stationary-good ghép theo offset và phase seed PCG64 **20261212**. Mỗi tổ hợp có một UE mobile và một UE good, với UL riêng. Baseline giữ đúng UE good, service draws, offset và phase khi loại UE mobile. D = 100 ms từ release qua UL, GPU và DL. GPU serial, không batching hay preemption, không mô hình tranh RAN. Bootstrap ghép theo tile, 5.000 lượt seed **20261213**. Các tile của một case thuộc cùng recording. [Cấu hình tile](/home/vantai/papers/r2/p3tr/P1/raw/b_config.csv) · [Quy trình ghép và chấm](CHOICES.md)

Hồ sơ Dallas/SMEC có 7.200 mẫu inference từ bốn log. Loại index 0 mỗi log theo khóa, tương ứng **4 mẫu 226,36/173,13/172,05/172,38 ms**. Dùng **7.196 mẫu**, mean **14,906 ms**, p50/p95/p99 **14,790/15,730/16,201 ms**. Tại ρ = 0,7/0,8/0,9, FPS mỗi UE là **23,481/26,836/30,190**. Hai UE 30 FPS đã đưa tải danh định lên khoảng **0,894**. Tải thực ở GPU phụ thuộc arrival sau UL. SMEC §7.1 dùng hai AR UE 30 FPS ở workload tĩnh hỗn hợp và 0–2 UE AR ở workload động, với L4/MPS. ARMA §8.1–8.2.2 dùng 8 RTX 2080 Ti, OTA 4 UE và sweep tới 8 UE. Tải tương đương trên một GPU serial ở hai bài là **not sourced**. Apache-2.0 áp cho artifact SMEC. Giấy phép riêng của hồ sơ thời gian inference chưa xác nhận. [Hồ sơ đã lọc](/home/vantai/papers/r2/p3tr/P1/raw/b_service_profile.json) · [SMEC §7.1](https://www.usenix.org/system/files/nsdi26-zhang-xiao.pdf#page=10) · [SMEC artifact](https://github.com/NUWiNS/smec) · [ARMA §8](https://doi.org/10.1145/3711875.3729139)

Server chạy FIFO, FIFO bỏ tại dequeue nếu job đã qua hạn E2E, hoặc SMEC-style EDF. EDF gắn deadline GPU trừ DL đã biết tại enqueue và bỏ nếu ngân sách còn lại tại dequeue không đủ service dự báo. P1 giữ trung bình tối đa 10 job hoàn tất theo khóa, với mean profile lúc startup. SMEC §5.2 dùng median của R request gần nhất, và §5.3 phân tier ưu tiên CUDA. Bản đầy đủ có CUDA tiers và dự báo median có trạng thái NOT RUN trong P1. Kết quả DL của replay dùng base nội suy tại GPU finish. [SMEC §4.2 và §5.1–5.3](https://www.usenix.org/system/files/nsdi26-zhang-xiao.pdf#page=7) · [Triton Queue Policy](https://docs.nvidia.com/deeplearning/triton-inference-server/user-guide/docs/user_guide/batcher.html#queue-policy)

- **Đến dồn.** Tại ρ = 0,8, send-all tạo **1.556 burst/49.099 arrival mobile** ở driving, tối đa 7 frame/burst, và **247/23.836** ở weak-signal, tối đa 4. Burst là nhóm không chồng lấn từ 2 arrival trong một mean service. Driving send-all + FIFO có **902/2.608** miss good phát trong 200 ms sau onset, còn SMEC-style EDF có **148/1.411**. Ở weak-signal, tương ứng **259/1.292** và **12/229**. Dung lượng thấp khi lấy trung bình 100 ms vẫn có thể xen các PDO tập trung trong cửa sổ ngắn hơn. [Các onset và frame ID](/home/vantai/papers/r2/p3tr/P1/raw/b_bursts.csv)
- **Đánh đổi giữa tổ hợp.** Tất cả CI externality theo tile trong grid đều dương. L cho chênh lệch nhỏ, song UE good đã miss **18.258/49.105 (37,182%)** khi chạy một mình với FIFO ở driving ρ = 0,8. R1 trong cùng điều kiện miss **353/49.105 (0,719%)**. Khi có mobile và dùng R1 ở ρ = 0,8, EDF giảm externality so với FIFO. Good miss tuyệt đối là **933/49.105** với EDF và **771/49.105** với expired-drop, do baseline của từng server khác nhau. [Mọi tổ hợp và CI](/home/vantai/papers/r2/p3tr/P1/raw/b_metrics.csv)
- **Priority inversion.** Với R1 ở driving, EDF chạy mobile burst trước job good đang đợi **43 lần** tại ρ = 0,8 và **127 lần** tại ρ = 0,9. Đếm **1** và **0** job good trễ dù có thể kịp nếu chạy ngay ở thời điểm đó. Dùng ngưỡng urgency 10 ms của SMEC §5.3 để hậu kiểm slack dư sau dự báo service, có **5/43** và **7/127** lượt mobile burst dưới ngưỡng. Với B ở driving ρ = 0,9, ghi **156** lượt ưu tiên, gồm **25** lượt dưới ngưỡng, và **5** job good trễ theo phép kiểm. Với R1 ở weak-signal, có **2** và **27** lượt ưu tiên ở ρ = 0,8 và 0,9, tương ứng **0** và **3** lượt dưới ngưỡng và **0** và **1** good job trễ. Bảng B gồm mọi tổ hợp, kể cả số 0. [Số đếm theo tile và arm](/home/vantai/papers/r2/p3tr/P1/raw/b_cells.csv) · [Phân loại slack](/home/vantai/papers/r2/p3tr/P1/raw/b_priority_slack.csv)

## Sanity checks, lịch sử và thời gian

- Gate giữ nguyên. R9 đối chiếu miss **16/16** cấu hình và DP **100/100** trong miền công bố. Ghi chú sau R9 cho phép tiếp tục vì hai MISMATCH ở phần 3 thuộc cách diễn giải miền C. Khóa P1 có trước outcome đầu theo mtime lưu và digest còn khớp. Bản báo cáo gate đổi tên, checksum lịch sử của REPORT.md được đối chiếu với REPORT.gate_stop.md. [Bản dừng gate](REPORT.gate_stop.md) · [Manifest gate](SHA256SUMS.gate_stop) · [R9 §2–3](../R9/REVIEW.md#2-hai-hiện-thực-replay-và-độ-nhạy-f)
- **PASS** bash build.sh, ./test_t0 với 720 ô exhaustive oracle/floor, ./test_p1 inputs/test.down.txt với 200 phép so C/C+ vét cạn, ca R9 C = 0 và C+ = 1, fixture spacing R3, các policy/now-cast trên link hằng, và hai phép can thiệp residual. **PASS** python3 -I edge.py --test với ba identity bỏ UE mobile và hai quy tắc discard. Đối chiếu A/B/C với T0 đạt **60/60** ô theo histogram rung và byte phục vụ. C có số đúng hạn ít nhất bằng A/B/L ở **20/20** cấu hình. C+ khớp hoặc hơn C theo objective lexicographic ở **4/4** primary. [Log test P1](/home/vantai/papers/r2/p3tr/P1/logs/test_p1.final.log) · [Log test T0](/home/vantai/papers/r2/p3tr/P1/logs/test_t0.final.log) · [Log test GPU](/home/vantai/papers/r2/p3tr/P1/logs/test_edge.final.log)
- **PASS** python3 -I verify.py dùng bộ đếm riêng đọc **4.379.127 dòng frame GPU**, đối chiếu **720** ô ghép cặp và **72** cấu hình tile × tải. Kiểm miss từ timestamp, ngưỡng 200 ms, drop ở GPU và số đếm priority. Đây là tự kiểm từ artifact. Review độc lập của bản P1 hoàn chỉnh còn chờ. [Mã kiểm](/home/vantai/papers/r2/p3tr/P1/verify.py) · [Log kiểm](/home/vantai/papers/r2/p3tr/P1/logs/verify.final.log)

| Lệnh hoặc lượt chạy | CPU-s | Wall-s | Kết quả |
| --- | --- | --- | --- |
| python3 -I run_a.py primary --workers 4, lượt đầu | 37,99 | 14,22 | PASS, giữ raw trừ bốn ô R3 có bản sửa riêng |
| python3 -I run_a.py cplus --workers 4 | 81,15 | 81,10 | PASS 4/4, RSS tối đa 1.382.880 KiB |
| python3 -I run_a.py sensitivity --workers 4, lượt đầu | 90,08 | 34,20 | FAIL dispatch ablation, giữ log và grid đã xuất |
| python3 -I run_a.py sensitivity --workers 4, sau sửa dispatch | 18,61 | 16,45 | PASS, hoàn tất grid và 12 chẩn đoán epoch |
| python3 -I edge.py --workers 4 | 134,20 | 71,79 | PASS, tái dùng raw |
| Chạy bốn ô R3 bằng python3 -I -c gọi run_many | 1,44 | 0,67 | PASS |
| python3 -I run_a.py primary --workers 4 rồi cmp selection | 12,46 | 11,65 | PASS, đếm lại từ raw |
| python3 -I run_a.py residual --workers 4 | 0,79 | 0,30 | PASS |
| python3 -I run_a.py r5-epochs --workers 4 | 1,01 | 0,43 | PASS, 4/4 CSV giải nén cùng byte |
| python3 -I analyze.py, lần cuối | 26,49 | 22,91 | PASS |
| python3 -I verify.py, lần cuối | 18,01 | 18,02 | PASS |

Cộng các log thời gian cấp bước có số đo, lượt trước **431,88 CPU-s / 287,17 wall-s** và lượt tiếp tục **162,35 CPU-s / 152,41 wall-s**, tổng **594,23 CPU-s / 439,58 wall-s**. Wall-s cộng từng bước đã ghi, gồm thử, build và chấm lặp. Thời gian worker nằm trong log bước cha. Pilot DP có log và thiếu phép đo cấp bước riêng. Mọi bước thực nghiệm dưới ngưỡng 20 phút, chạy local với tối đa bốn worker. [Log và thời gian](/home/vantai/papers/r2/p3tr/P1/logs)

Các lỗi lịch sử được giữ nguyên văn. Gate ghi **R9/REVIEW.md: FAILED** và **sha256sum: WARNING: 1 computed checksum did NOT match** khi R9 cập nhật tệp. Fixture cũ báo **what():  heavy or light trace has insufficient support**, sau đó bổ sung đủ probe. Sensitivity cũ báo **RuntimeError: tmobile-driving__30-8-100__A-online@heavy: exit 1: unknown policy: A-online@heavy**, sau khi thêm dispatch, chẩn đoán chạy đủ. Lượt dừng lúc 15:31:47 do yêu cầu tắt laptop. [Log gate](gate.log) · [Log fixture](/home/vantai/papers/r2/p3tr/P1/logs/test_p1.fixture_fail.log) · [Log dispatch](/home/vantai/papers/r2/p3tr/P1/logs/sensitivity.epoch_dispatch_fail.log)

Mã, dữ liệu, log và báo cáo có manifest SHA-256. [Mã replay P1](/home/vantai/papers/r2/p3tr/P1/p1.cpp) · [Lịch GPU](/home/vantai/papers/r2/p3tr/P1/edge.py) · [Lệnh tái lập](RESUME.md) · [Manifest báo cáo](SHA256SUMS) · [Manifest mã, input và log](/home/vantai/papers/r2/p3tr/P1/SHA256SUMS) · [Manifest raw](/home/vantai/papers/r2/p3tr/P1/raw/SHA256SUMS)

## Kết luận và phép đo tiếp theo

Ở hai recording test, R1 giảm miss UL với rung thấp, còn cách C+ **438 frame** ở driving và **563 frame** ở weak-signal. Sau khi ghép GPU, deadline-aware dequeue giảm externality ở một số tổ hợp, và externality dương còn tồn tại trong dải tải thử. Phép đo hiện có chưa cho tần suất ngoài thực địa, tác động riêng do burst ở cùng tải GPU, hay QoE sau đổi rung. CellReplay thiếu mốc HO, BSR và hàng GPU đồng bộ.

**Phép đo tiếp theo** là ghi đồng bộ timestamp từng frame, UL grant/backlog, mốc HO hoặc fade và GPU enqueue/start/end trong nhiều phiên một UE mobile và một UE good dùng chung GPU. Ghép lượt recovery với lượt mobile có mức arrival trung bình và GPU load tương đương nhưng trải đều arrival. Chênh miss của UE good giữa hai lượt kiểm phần externality gắn với dạng burst.

**Câu hỏi đọc lại.** R1 giảm miss với mức rung nào? Bao nhiêu miss good xuất hiện gần burst và bao nhiêu good job trễ trong phép kiểm ưu tiên EDF?

## Bảng A1 · Primary tại 30 FPS, trần 8 Mbps, D = 100 ms

### T-Mobile driving

54,966 frame, 62 block 30 s và 16 block 120 s. Policy dẫn đầu R1-1000+B, now-cast dẫn đầu N500.

| Policy | Miss | Miss % [30 s] | CI miss % 120 s | FPS đúng hạn | Rung TB Mbps | Q Mbps | % gap miss B→C | % gap Q B→C | Restart | % light / heavy / mixed | Target TB Mbps |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| A | 1921 | 3.495 [1.152, 6.927] | [1.017, 6.968] | 28.952 [27.922, 29.655] | 8.000 [8.000, 8.000] | 7.720 [7.446, 7.908] | -23.2 [-54.4, 19.5] | -57.6 [-213.2, 40.1] | 892 | 0.0 / 98.3 / 1.7 | 8.000 |
| B | 1691 | 3.076 [1.210, 5.760] | [1.052, 5.749] | 29.077 [28.272, 29.637] | 8.000 [8.000, 8.000] | 7.754 [7.539, 7.903] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 5463 | 0.0 / 89.9 / 10.1 | 8.000 |
| L | 17066 | 31.048 [27.363, 34.894] | [25.422, 36.634] | 20.686 [19.532, 21.791] | 8.000 [8.000, 8.000] | 5.516 [5.208, 5.811] | -1551.5 [-3019.4, -954.5] | -3851.0 [-10893.5, -2225.1] | 892 | 0.0 / 97.6 / 2.4 | 8.000 |
| N10 | 20253 | 36.846 [26.500, 47.600] | [20.443, 55.396] | 18.946 [15.720, 22.050] | 7.981 [7.974, 7.987] | 5.040 [4.180, 5.866] | -1873.1 [-4065.6, -984.1] | -4670.1 [-14160.4, -2266.0] | 10781 | 0.0 / 69.1 / 30.9 | 43.987 |
| N100 | 25781 | 46.904 [34.582, 59.291] | [24.133, 69.631] | 15.929 [12.213, 19.626] | 7.995 [7.991, 7.999] | 4.245 [3.254, 5.230] | -2430.9 [-4774.7, -1435.2] | -6038.1 [-16608.8, -3376.0] | 3451 | 0.0 / 88.2 / 11.8 | 44.150 |
| N50 | 3100 | 5.640 [1.812, 10.403] | [1.344, 11.689] | 28.308 [26.879, 29.456] | 7.987 [7.979, 7.993] | 7.536 [7.155, 7.843] | -142.2 [-425.8, 7.1] | -374.8 [-1390.4, -6.2] | 6580 | 0.0 / 87.4 / 12.6 | 44.167 |
| **N500** | 1810 | 3.293 [1.118, 6.526] | [0.915, 6.464] | 29.012 [28.042, 29.665] | 7.989 [7.979, 7.996] | 7.726 [7.467, 7.904] | -12.0 [-41.5, 20.8] | -48.1 [-192.1, 25.8] | 2671 | 0.0 / 95.0 / 5.0 | 44.147 |
| R1-100 | 1201 | 2.185 [0.384, 4.988] | [0.326, 4.901] | 29.345 [28.504, 29.885] | 2.019 [2.003, 2.043] | 1.975 [1.941, 1.996] | 49.4 [21.4, 82.7] | -9945.6 [-28894.0, -5597.8] | 496 | 0.2 / 99.1 / 0.7 | 1.874 |
| R1-100+B | 1134 | 2.063 [0.355, 4.700] | [0.307, 4.627] | 29.381 [28.590, 29.894] | 2.002 [2.001, 2.005] | 1.961 [1.909, 1.994] | 56.2 [33.1, 85.0] | -9969.1 [-28950.8, -5624.4] | 496 | 0.2 / 99.1 / 0.7 | 1.822 |
| R1-100+L | 11837 | 21.535 [18.277, 25.243] | [16.672, 26.386] | 23.539 [22.427, 24.517] | 2.001 [2.000, 2.002] | 1.570 [1.496, 1.635] | -1023.8 [-2044.4, -610.7] | -10642.2 [-30837.6, -6009.8] | 496 | 0.2 / 98.8 / 0.9 | 1.457 |
| R1-1000 | 1186 | 2.158 [0.375, 4.925] | [0.318, 4.849] | 29.353 [28.522, 29.888] | 2.004 [2.000, 2.010] | 1.961 [1.907, 1.996] | 51.0 [23.5, 83.4] | -9969.9 [-28953.6, -5625.8] | 474 | 0.2 / 99.1 / 0.7 | 1.857 |
| **R1-1000+B** | 1128 | 2.052 [0.351, 4.683] | [0.300, 4.613] | 29.384 [28.595, 29.895] | 2.003 [2.000, 2.008] | 1.961 [1.909, 1.996] | 56.8 [33.5, 85.5] | -9968.3 [-28947.5, -5624.6] | 474 | 0.2 / 99.1 / 0.7 | 1.824 |
| R1-1000+L | 11838 | 21.537 [18.278, 25.245] | [16.675, 26.386] | 23.539 [22.427, 24.517] | 2.002 [2.000, 2.005] | 1.571 [1.496, 1.636] | -1023.9 [-2044.6, -610.8] | -10641.0 [-30831.7, -6008.5] | 490 | 0.2 / 98.9 / 0.9 | 1.458 |
| R1-500 | 1193 | 2.170 [0.375, 4.959] | [0.318, 4.880] | 29.349 [28.512, 29.888] | 2.007 [2.000, 2.019] | 1.964 [1.917, 1.995] | 50.3 [22.0, 83.4] | -9964.4 [-28951.6, -5615.9] | 478 | 0.2 / 99.1 / 0.7 | 1.864 |
| R1-500+B | 1128 | 2.052 [0.351, 4.683] | [0.300, 4.613] | 29.384 [28.595, 29.895] | 2.002 [2.000, 2.007] | 1.961 [1.908, 1.996] | 56.8 [33.5, 85.5] | -9968.8 [-28948.7, -5624.7] | 478 | 0.2 / 99.1 / 0.7 | 1.823 |
| R1-500+L | 11838 | 21.537 [18.278, 25.245] | [16.675, 26.386] | 23.539 [22.427, 24.517] | 2.002 [2.000, 2.005] | 1.570 [1.496, 1.636] | -1023.9 [-2044.6, -610.8] | -10641.1 [-30832.3, -6008.6] | 490 | 0.2 / 98.9 / 0.9 | 1.458 |
| R2 | 1188 | 2.161 [0.376, 4.932] | [0.324, 4.849] | 29.352 [28.520, 29.887] | 2.208 [2.000, 2.510] | 2.160 [1.940, 2.458] | 50.8 [23.3, 83.3] | -9626.7 [-27717.6, -5476.0] | 884 | 0.0 / 98.4 / 1.6 | 2.706 |
| R2+B | 1130 | 2.056 [0.355, 4.687] | [0.304, 4.613] | 29.383 [28.594, 29.894] | 2.207 [2.000, 2.510] | 2.162 [1.944, 2.460] | 56.6 [33.2, 85.3] | -9623.1 [-27706.7, -5472.9] | 884 | 0.0 / 98.4 / 1.6 | 2.708 |
| R2+L | 11765 | 21.404 [18.102, 25.163] | [16.461, 26.323] | 23.579 [22.451, 24.569] | 2.254 [2.000, 2.618] | 1.771 [1.533, 2.085] | -1016.5 [-2036.5, -605.9] | -10295.6 [-29651.4, -5844.0] | 884 | 0.0 / 98.0 / 2.0 | 1.837 |
| R3 | 17285 | 31.447 [21.289, 42.583] | [13.630, 51.066] | 20.566 [17.225, 23.613] | 7.986 [7.978, 7.992] | 5.475 [4.585, 6.288] | -1573.6 [-3387.5, -797.7] | -3922.6 [-11673.3, -1867.2] | 3719 | 0.0 / 90.2 / 9.8 | 7.787 |
| R4-proxy (optimistic) | 7855 | 14.291 [11.653, 17.520] | [11.055, 17.796] | 25.713 [24.744, 26.504] | 7.437 [7.275, 7.576] | 6.375 [6.043, 6.657] | -622.0 [-1225.9, -377.2] | -2373.6 [-6536.3, -1419.7] | 25471 | 1.3 / 46.1 / 52.5 | 7.568 |
| R4-proxy (optimistic)+B | 45731 | 83.199 [73.871, 92.068] | [64.915, 100.000] | 5.040 [2.379, 7.839] | 7.460 [6.993, 7.771] | 1.253 [0.598, 1.945] | -4444.0 [-8754.0, -2673.9] | -11186.9 [-32011.7, -6364.7] | 5425 | 0.7 / 41.4 / 57.9 | 4.907 |
| R4-proxy (optimistic)+L | 53046 | 96.507 [91.877, 99.998] | [88.995, 100.000] | 1.048 [0.001, 2.437] | 7.539 [5.144, 8.000] | 0.263 [0.000, 0.626] | -5182.1 [-10197.3, -3151.6] | -12890.6 [-37095.7, -7331.3] | 954 | 0.3 / 50.3 / 49.4 | 7.993 |
| R5 | 21638 | 39.366 [27.779, 50.766] | [20.271, 59.941] | 18.190 [14.770, 21.666] | 6.415 [5.831, 6.970] | 3.890 [3.077, 4.703] | -2012.8 [-4235.4, -1057.6] | -6649.9 [-19542.9, -3612.5] | 97 | 0.0 / 99.9 / 0.1 | 6.995 |
| C | 700 | 1.274 [0.164, 2.996] | [0.166, 2.917] | 29.618 [29.101, 29.951] | 7.913 [7.852, 7.956] | 7.812 [7.623, 7.940] | 100.0 [100.0, 100.0] | 100.0 [100.0, 100.0] | 11556 | 0.7 / 78.7 / 20.6 | 7.812 |
| C+ | 690 | 1.255 [0.159, 2.965] | [0.158, 2.893] | 29.623 [29.110, 29.952] | 7.912 [7.850, 7.956] | 7.813 [7.622, 7.941] | 101.0 [100.2, 102.3] | 101.2 [98.9, 105.6] | 11556 | 0.7 / 78.7 / 20.6 | 7.813 |

### T-Mobile weak-signal

26,726 frame, 30 block 30 s và 8 block 120 s. Policy dẫn đầu R1-1000, now-cast dẫn đầu N100.

| Policy | Miss | Miss % [30 s] | CI miss % 120 s | FPS đúng hạn | Rung TB Mbps | Q Mbps | % gap miss B→C | % gap Q B→C | Restart | % light / heavy / mixed | Target TB Mbps |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| A | 5760 | 21.552 [9.032, 35.341] | [1.276, 46.264] | 23.534 [19.398, 27.290] | 8.000 [8.000, 8.000] | 6.276 [5.173, 7.277] | -149.2 [-315.6, -71.3] | -276.0 [-560.5, -146.6] | 1 | 0.0 / 100.0 / 0.0 | 8.000 |
| B | 2403 | 8.991 [3.251, 15.639] | [0.882, 18.997] | 27.303 [25.308, 29.025] | 8.000 [8.000, 8.000] | 7.281 [6.749, 7.740] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 2 | 0.0 / 100.0 / 0.0 | 8.000 |
| L | 7604 | 28.452 [24.687, 32.082] | [22.312, 33.021] | 21.464 [20.375, 22.594] | 8.000 [8.000, 8.000] | 5.724 [5.433, 6.025] | -231.2 [-752.4, -99.4] | -427.6 [-1384.3, -187.3] | 4 | 0.0 / 100.0 / 0.0 | 8.000 |
| N10 | 4164 | 15.580 [12.904, 18.852] | [12.108, 19.438] | 25.326 [24.344, 26.129] | 7.637 [7.526, 7.727] | 6.447 [6.112, 6.723] | -78.3 [-321.5, -18.7] | -228.9 [-766.6, -95.3] | 2210 | 0.4 / 90.3 / 9.3 | 9.273 |
| **N100** | 1021 | 3.820 [1.342, 6.839] | [0.351, 8.031] | 28.854 [27.948, 29.597] | 7.796 [7.623, 7.933] | 7.498 [7.106, 7.819] | 61.4 [50.8, 69.4] | 59.8 [42.9, 69.4] | 47 | 0.1 / 99.8 / 0.1 | 9.269 |
| N50 | 1110 | 4.153 [1.511, 7.375] | [0.442, 8.501] | 28.754 [27.787, 29.547] | 7.803 [7.644, 7.928] | 7.479 [7.083, 7.804] | 57.5 [46.3, 65.8] | 54.5 [34.6, 64.0] | 58 | 0.1 / 99.8 / 0.1 | 9.274 |
| N500 | 1177 | 4.404 [1.571, 7.779] | [0.353, 9.264] | 28.679 [27.666, 29.529] | 7.805 [7.634, 7.936] | 7.461 [7.046, 7.808] | 54.5 [46.5, 60.7] | 49.5 [38.6, 55.9] | 37 | 0.1 / 99.9 / 0.0 | 9.269 |
| R1-100 | 771 | 2.885 [0.463, 6.456] | [0.410, 6.059] | 29.135 [28.063, 29.861] | 2.006 [2.001, 2.011] | 1.948 [1.881, 1.993] | 72.5 [51.5, 92.6] | -1464.8 [-4251.7, -776.3] | 34 | 0.1 / 99.9 / 0.0 | 1.823 |
| R1-100+B | 764 | 2.859 [0.463, 6.378] | [0.410, 5.986] | 29.142 [28.087, 29.861] | 2.004 [2.001, 2.008] | 1.947 [1.878, 1.993] | 72.8 [52.3, 92.6] | -1465.1 [-4251.7, -776.7] | 34 | 0.1 / 99.9 / 0.0 | 1.820 |
| R1-100+L | 12985 | 48.586 [44.755, 52.036] | [42.198, 53.702] | 15.424 [14.389, 16.573] | 2.001 [2.000, 2.004] | 1.029 [0.960, 1.105] | -470.3 [-1579.4, -204.8] | -1717.2 [-5008.5, -904.2] | 34 | 0.2 / 99.7 / 0.0 | 0.937 |
| **R1-1000** | 716 | 2.679 [0.455, 5.923] | [0.403, 5.583] | 29.196 [28.223, 29.863] | 2.001 [2.000, 2.004] | 1.948 [1.882, 1.992] | 75.0 [56.5, 92.8] | -1464.9 [-4252.4, -775.9] | 39 | 0.1 / 99.8 / 0.0 | 1.816 |
| R1-1000+B | 716 | 2.679 [0.455, 5.923] | [0.403, 5.583] | 29.196 [28.223, 29.863] | 2.001 [2.000, 2.004] | 1.948 [1.882, 1.992] | 75.0 [56.5, 92.8] | -1464.9 [-4252.4, -775.9] | 39 | 0.1 / 99.8 / 0.0 | 1.816 |
| R1-1000+L | 12980 | 48.567 [44.741, 52.030] | [42.180, 53.684] | 15.430 [14.391, 16.578] | 2.002 [2.000, 2.005] | 1.030 [0.960, 1.106] | -470.1 [-1578.8, -204.8] | -1717.0 [-5008.5, -904.1] | 39 | 0.3 / 99.7 / 0.0 | 0.936 |
| R1-500 | 755 | 2.825 [0.455, 6.359] | [0.403, 5.990] | 29.153 [28.092, 29.863] | 2.005 [2.001, 2.010] | 1.949 [1.881, 1.993] | 73.2 [51.9, 92.8] | -1464.6 [-4251.0, -776.1] | 39 | 0.1 / 99.8 / 0.0 | 1.821 |
| R1-500+B | 755 | 2.825 [0.455, 6.359] | [0.403, 5.990] | 29.153 [28.092, 29.863] | 2.005 [2.001, 2.010] | 1.949 [1.881, 1.993] | 73.2 [51.9, 92.8] | -1464.6 [-4251.0, -776.1] | 39 | 0.1 / 99.8 / 0.0 | 1.821 |
| R1-500+L | 12980 | 48.567 [44.741, 52.030] | [42.180, 53.684] | 15.430 [14.391, 16.578] | 2.002 [2.000, 2.005] | 1.030 [0.960, 1.106] | -470.1 [-1578.8, -204.8] | -1717.0 [-5008.5, -904.1] | 39 | 0.3 / 99.7 / 0.0 | 0.936 |
| R2 | 734 | 2.746 [0.525, 5.974] | [0.471, 5.562] | 29.176 [28.208, 29.842] | 2.806 [2.187, 3.604] | 2.729 [2.113, 3.528] | 74.2 [55.5, 91.2] | -1250.2 [-3628.2, -652.1] | 16 | 0.1 / 99.9 / 0.0 | 3.731 |
| R2+B | 734 | 2.746 [0.525, 5.974] | [0.471, 5.562] | 29.176 [28.208, 29.842] | 2.806 [2.187, 3.604] | 2.729 [2.113, 3.528] | 74.2 [55.5, 91.2] | -1250.2 [-3628.2, -652.1] | 16 | 0.1 / 99.9 / 0.0 | 3.731 |
| R2+L | 12839 | 48.039 [44.007, 51.695] | [41.653, 53.191] | 15.588 [14.491, 16.798] | 2.178 [2.000, 2.542] | 1.132 [0.972, 1.379] | -463.8 [-1559.2, -200.8] | -1688.9 [-4904.4, -885.3] | 14 | 0.1 / 99.9 / 0.0 | 0.708 |
| R3 | 6158 | 23.041 [10.818, 36.792] | [3.625, 51.533] | 23.088 [18.962, 26.755] | 7.773 [7.595, 7.898] | 5.982 [4.870, 6.979] | -166.9 [-579.4, -29.2] | -356.8 [-1157.4, -108.0] | 102 | 0.0 / 99.6 / 0.4 | 6.132 |
| R4-proxy (optimistic) | 7718 | 28.878 [27.269, 30.802] | [28.190, 29.649] | 21.337 [20.760, 21.819] | 6.486 [5.925, 6.957] | 4.613 [4.159, 4.997] | -236.2 [-816.6, -97.0] | -732.8 [-2066.8, -405.2] | 6198 | 2.7 / 67.4 / 29.9 | 7.186 |
| R4-proxy (optimistic)+B | 7723 | 28.897 [27.310, 30.826] | [28.198, 29.675] | 21.331 [20.752, 21.807] | 6.495 [5.948, 6.959] | 4.618 [4.170, 4.999] | -236.4 [-816.1, -97.5] | -731.3 [-2059.1, -404.0] | 6198 | 2.6 / 67.5 / 29.9 | 7.206 |
| R4-proxy (optimistic)+L | 26261 | 98.260 [94.798, 100.000] | [94.788, 100.000] | 0.522 [0.000, 1.561] | 6.770 [6.667, 8.000] | 0.118 [0.000, 0.352] | -1060.4 [-3078.7, -565.7] | -1967.5 [-5625.5, -1058.0] | 139 | 0.0 / 70.1 / 29.9 | 8.000 |
| R5 | 8231 | 30.798 [16.134, 47.299] | [5.946, 63.134] | 20.761 [15.810, 25.160] | 6.469 [5.527, 7.320] | 4.477 [3.226, 5.684] | -259.0 [-735.6, -93.0] | -770.1 [-2005.2, -414.4] | 14 | 0.0 / 100.0 / 0.0 | 6.432 |
| C | 153 | 0.572 [0.090, 1.276] | [0.066, 1.194] | 29.828 [29.617, 29.973] | 7.689 [7.431, 7.898] | 7.645 [7.342, 7.890] | 100.0 [100.0, 100.0] | 100.0 [100.0, 100.0] | 209 | 0.5 / 99.2 / 0.3 | 7.645 |
| C+ | 153 | 0.572 [0.090, 1.276] | [0.066, 1.194] | 29.828 [29.617, 29.973] | 7.689 [7.431, 7.898] | 7.645 [7.342, 7.890] | 100.0 [100.0, 100.0] | 100.0 [100.0, 100.0] | 209 | 0.5 / 99.2 / 0.3 | 7.645 |

### T-Mobile stationary-good

32,168 frame, 36 block 30 s và 9 block 120 s. Policy dẫn đầu R2+B, now-cast dẫn đầu N50.

| Policy | Miss | Miss % [30 s] | CI miss % 120 s | FPS đúng hạn | Rung TB Mbps | Q Mbps | % gap miss B→C | % gap Q B→C | Restart | % light / heavy / mixed | Target TB Mbps |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| A | 52 | 0.162 [0.038, 0.323] | [0.040, 0.284] | 29.952 [29.903, 29.989] | 8.000 [8.000, 8.000] | 7.987 [7.974, 7.997] | -43.8 [-66.7, -16.7] | NA | 33 | 0.0 / 99.9 / 0.1 | 8.000 |
| B | 45 | 0.140 [0.034, 0.280] | [0.034, 0.246] | 29.958 [29.916, 29.990] | 8.000 [8.000, 8.000] | 7.989 [7.978, 7.997] | 0.0 [0.0, 0.0] | NA | 1965 | 0.0 / 93.9 / 6.1 | 8.000 |
| L | 14156 | 44.006 [42.349, 45.701] | [41.659, 46.364] | 16.798 [16.290, 17.295] | 8.000 [8.000, 8.000] | 4.479 [4.344, 4.612] | -88193.8 [-462670.8, -42787.6] | NA | 33 | 0.0 / 99.8 / 0.2 | 8.000 |
| N10 | 140 | 0.435 [0.275, 0.622] | [0.299, 0.581] | 29.869 [29.813, 29.918] | 7.999 [7.998, 8.000] | 7.964 [7.949, 7.977] | -593.8 [-2566.7, -312.4] | NA | 8467 | 0.0 / 73.6 / 26.4 | 52.790 |
| N100 | 60 | 0.187 [0.046, 0.370] | [0.052, 0.324] | 29.944 [29.889, 29.986] | 8.000 [7.999, 8.000] | 7.985 [7.970, 7.996] | -93.8 [-157.1, -61.9] | NA | 1667 | 0.0 / 94.8 / 5.2 | 52.707 |
| **N50** | 60 | 0.187 [0.044, 0.369] | [0.050, 0.323] | 29.944 [29.889, 29.987] | 8.000 [8.000, 8.000] | 7.985 [7.970, 7.996] | -93.8 [-150.0, -60.0] | NA | 690 | 0.0 / 97.8 / 2.2 | 52.738 |
| N500 | 62 | 0.193 [0.047, 0.382] | [0.052, 0.334] | 29.942 [29.885, 29.986] | 8.000 [8.000, 8.000] | 7.985 [7.969, 7.996] | -106.3 [-166.7, -77.5] | NA | 688 | 0.0 / 97.9 / 2.1 | 52.707 |
| R1-100 | 44 | 0.137 [0.031, 0.274] | [0.034, 0.241] | 29.959 [29.918, 29.991] | 2.003 [2.001, 2.007] | 2.001 [1.999, 2.003] | 6.2 [-33.3, 25.0] | NA | 32 | 0.0 / 99.9 / 0.1 | 1.807 |
| R1-100+B | 43 | 0.134 [0.031, 0.267] | [0.034, 0.235] | 29.960 [29.920, 29.991] | 2.001 [2.000, 2.002] | 1.998 [1.995, 2.001] | 12.5 [0.0, 25.0] | NA | 32 | 0.0 / 99.9 / 0.1 | 1.802 |
| R1-100+L | 14156 | 44.006 [42.349, 45.701] | [41.659, 46.364] | 16.798 [16.290, 17.295] | 2.001 [2.000, 2.004] | 1.121 [1.087, 1.153] | -88193.8 [-462670.8, -42787.6] | NA | 32 | 0.0 / 99.8 / 0.1 | 1.011 |
| R1-1000 | 44 | 0.137 [0.031, 0.274] | [0.034, 0.241] | 29.959 [29.918, 29.991] | 2.002 [2.000, 2.007] | 2.000 [1.995, 2.006] | 6.2 [-33.3, 25.0] | NA | 30 | 0.0 / 99.9 / 0.1 | 1.807 |
| R1-1000+B | 43 | 0.134 [0.031, 0.267] | [0.034, 0.235] | 29.960 [29.920, 29.991] | 2.002 [2.000, 2.007] | 2.000 [1.995, 2.006] | 12.5 [0.0, 25.0] | NA | 30 | 0.0 / 99.9 / 0.1 | 1.805 |
| R1-1000+L | 14156 | 44.006 [42.349, 45.701] | [41.659, 46.364] | 16.798 [16.290, 17.295] | 2.002 [2.000, 2.006] | 1.121 [1.088, 1.154] | -88193.8 [-462670.8, -42787.6] | NA | 31 | 0.0 / 99.8 / 0.1 | 1.013 |
| R1-500 | 44 | 0.137 [0.031, 0.274] | [0.034, 0.241] | 29.959 [29.918, 29.991] | 2.001 [2.000, 2.004] | 1.999 [1.995, 2.003] | 6.2 [-33.3, 25.0] | NA | 31 | 0.0 / 99.9 / 0.1 | 1.806 |
| R1-500+B | 43 | 0.134 [0.031, 0.267] | [0.034, 0.235] | 29.960 [29.920, 29.991] | 2.001 [2.000, 2.004] | 1.999 [1.995, 2.003] | 12.5 [0.0, 25.0] | NA | 31 | 0.0 / 99.9 / 0.1 | 1.803 |
| R1-500+L | 14156 | 44.006 [42.349, 45.701] | [41.659, 46.364] | 16.798 [16.290, 17.295] | 2.002 [2.000, 2.006] | 1.121 [1.088, 1.154] | -88193.8 [-462670.8, -42787.6] | NA | 31 | 0.0 / 99.8 / 0.1 | 1.012 |
| R2 | 46 | 0.143 [0.031, 0.281] | [0.037, 0.252] | 29.957 [29.916, 29.991] | 2.727 [2.169, 3.389] | 2.723 [2.167, 3.384] | -6.2 [-66.7, 25.0] | NA | 33 | 0.0 / 99.9 / 0.1 | 3.679 |
| **R2+B** | 43 | 0.134 [0.031, 0.267] | [0.034, 0.235] | 29.960 [29.920, 29.991] | 2.727 [2.169, 3.389] | 2.723 [2.167, 3.385] | 12.5 [0.0, 25.0] | NA | 33 | 0.0 / 99.9 / 0.1 | 3.768 |
| R2+L | 14156 | 44.006 [42.349, 45.701] | [41.659, 46.364] | 16.798 [16.290, 17.295] | 2.020 [2.000, 2.061] | 1.131 [1.094, 1.166] | -88193.8 [-462670.8, -42787.6] | NA | 33 | 0.0 / 99.8 / 0.2 | 1.078 |
| R3 | 55 | 0.171 [0.040, 0.341] | [0.043, 0.301] | 29.949 [29.898, 29.988] | 7.999 [7.999, 8.000] | 7.986 [7.972, 7.997] | -62.5 [-100.0, -33.3] | NA | 1156 | 0.0 / 96.4 / 3.6 | 7.999 |
| R4-proxy (optimistic) | 3559 | 11.064 [10.292, 11.878] | [9.898, 12.276] | 26.681 [26.437, 26.912] | 7.809 [7.758, 7.850] | 6.945 [6.856, 7.026] | -21962.5 [-112629.2, -10807.5] | NA | 17495 | 0.0 / 38.9 / 61.1 | 7.975 |
| R4-proxy (optimistic)+B | 3558 | 11.061 [10.288, 11.872] | [9.898, 12.273] | 26.682 [26.438, 26.913] | 7.809 [7.758, 7.850] | 6.945 [6.857, 7.026] | -21956.3 [-112629.2, -10805.1] | NA | 17495 | 0.0 / 38.9 / 61.1 | 7.975 |
| R4-proxy (optimistic)+L | 28346 | 88.119 [79.042, 95.844] | [70.579, 98.546] | 3.564 [1.247, 6.287] | 7.309 [6.205, 7.808] | 0.868 [0.268, 1.573] | -176881.3 [-885495.8, -86584.3] | NA | 1160 | 0.0 / 69.6 / 30.4 | 7.998 |
| R5 | 114 | 0.354 [0.162, 0.579] | [0.139, 0.582] | 29.894 [29.826, 29.952] | 6.818 [6.147, 7.425] | 6.794 [6.117, 7.409] | -431.3 [-1800.0, -183.3] | NA | 18 | 0.0 / 100.0 / 0.0 | 7.251 |
| C | 29 | 0.090 [0.016, 0.179] | [0.025, 0.157] | 29.973 [29.946, 29.995] | 7.988 [7.978, 7.996] | 7.981 [7.965, 7.993] | 100.0 [100.0, 100.0] | NA | 8442 | 0.0 / 73.7 / 26.2 | 7.981 |
| C+ | 29 | 0.090 [0.016, 0.179] | [0.025, 0.157] | 29.973 [29.946, 29.995] | 7.988 [7.978, 7.996] | 7.981 [7.965, 7.993] | 100.0 [100.0, 100.0] | NA | 8442 | 0.0 / 73.7 / 26.2 | 7.981 |

### Verizon stationary-good

33,444 frame, 38 block 30 s và 10 block 120 s. Policy dẫn đầu R1-1000, now-cast dẫn đầu N500.

| Policy | Miss | Miss % [30 s] | CI miss % 120 s | FPS đúng hạn | Rung TB Mbps | Q Mbps | % gap miss B→C | % gap Q B→C | Restart | % light / heavy / mixed | Target TB Mbps |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| A | 6 | 0.018 [0.006, 0.035] | [0.004, 0.033] | 29.995 [29.989, 29.998] | 8.000 [8.000, 8.000] | 7.999 [7.997, 8.000] | 50.0 [20.0, 100.0] | 76.2 [40.0, 200.0] | 643 | 0.0 / 98.1 / 1.9 | 8.000 |
| B | 10 | 0.030 [0.009, 0.056] | [0.006, 0.057] | 29.991 [29.983, 29.997] | 8.000 [8.000, 8.000] | 7.998 [7.996, 7.999] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 863 | 0.0 / 97.4 / 2.6 | 8.000 |
| L | 2653 | 7.933 [7.168, 8.697] | [6.824, 8.913] | 27.620 [27.391, 27.850] | 8.000 [8.000, 8.000] | 7.365 [7.304, 7.427] | -33037.5 [-141966.2, -15983.2] | -50342.9 [-274890.0, -23420.6] | 643 | 0.0 / 97.9 / 2.1 | 8.000 |
| N10 | 291 | 0.870 [0.649, 1.100] | [0.562, 1.190] | 29.739 [29.670, 29.805] | 7.996 [7.992, 7.998] | 7.926 [7.907, 7.944] | -3512.5 [-16898.7, -1673.9] | -5700.0 [-32717.6, -2635.8] | 8782 | 0.0 / 73.5 / 26.5 | 66.511 |
| N100 | 10 | 0.030 [0.012, 0.054] | [0.011, 0.056] | 29.991 [29.984, 29.996] | 8.000 [8.000, 8.000] | 7.998 [7.996, 7.999] | 0.0 [-100.0, 50.0] | 0.0 [-200.0, 80.0] | 760 | 0.0 / 97.7 / 2.3 | 66.458 |
| N50 | 41 | 0.123 [0.073, 0.181] | [0.050, 0.203] | 29.963 [29.946, 29.978] | 8.000 [7.999, 8.000] | 7.990 [7.985, 7.994] | -387.5 [-1700.0, -210.3] | -614.3 [-3200.0, -314.9] | 1809 | 0.0 / 94.6 / 5.4 | 66.503 |
| **N500** | 7 | 0.021 [0.006, 0.038] | [0.008, 0.036] | 29.994 [29.989, 29.998] | 8.000 [8.000, 8.000] | 7.998 [7.997, 8.000] | 37.5 [-25.0, 100.0] | 57.1 [-40.0, 153.8] | 642 | 0.0 / 98.1 / 1.9 | 66.458 |
| R1-100 | 11 | 0.033 [0.015, 0.052] | [0.016, 0.052] | 29.990 [29.984, 29.996] | 2.012 [2.000, 2.037] | 2.011 [1.999, 2.037] | -12.5 [-233.3, 37.5] | -476671.4 [-2562412.5, -217541.3] | 411 | 0.8 / 98.8 / 0.4 | 1.809 |
| R1-100+B | 11 | 0.033 [0.015, 0.052] | [0.016, 0.052] | 29.990 [29.984, 29.996] | 2.012 [2.000, 2.037] | 2.011 [1.999, 2.037] | -12.5 [-233.3, 37.5] | -476671.4 [-2562412.5, -217541.3] | 411 | 0.8 / 98.8 / 0.4 | 1.809 |
| R1-100+L | 32939 | 98.490 [95.368, 100.000] | [95.476, 100.000] | 0.453 [0.000, 1.390] | 2.800 [2.000, 2.802] | 0.042 [0.000, 0.130] | -411612.5 [-1709700.0, -196623.5] | -633471.4 [-3411838.8, -289110.2] | 411 | 51.9 / 18.6 / 29.5 | 0.049 |
| **R1-1000** | 1 | 0.003 [0.000, 0.009] | [0.000, 0.009] | 29.999 [29.997, 30.000] | 2.056 [2.000, 2.168] | 2.056 [2.000, 2.167] | 112.5 [100.0, 200.0] | -473157.1 [-2554030.6, -215953.6] | 666 | 0.0 / 98.0 / 2.0 | 1.941 |
| R1-1000+B | 1 | 0.003 [0.000, 0.009] | [0.000, 0.009] | 29.999 [29.997, 30.000] | 2.056 [2.000, 2.168] | 2.056 [2.000, 2.167] | 112.5 [100.0, 200.0] | -473157.1 [-2554030.6, -215953.6] | 666 | 0.0 / 98.0 / 2.0 | 1.941 |
| R1-1000+L | 2652 | 7.930 [7.167, 8.689] | [6.844, 8.890] | 27.621 [27.393, 27.850] | 2.060 [2.000, 2.181] | 1.897 [1.828, 2.023] | -33025.0 [-141848.7, -15948.2] | -485790.5 [-2621693.1, -221838.0] | 666 | 0.0 / 97.8 / 2.2 | 1.793 |
| R1-500 | 1 | 0.003 [0.000, 0.009] | [0.000, 0.009] | 29.999 [29.997, 30.000] | 2.055 [2.000, 2.167] | 2.055 [2.000, 2.167] | 112.5 [100.0, 200.0] | -473185.7 [-2554289.4, -215961.1] | 666 | 0.0 / 98.0 / 2.0 | 1.940 |
| R1-500+B | 1 | 0.003 [0.000, 0.009] | [0.000, 0.009] | 29.999 [29.997, 30.000] | 2.055 [2.000, 2.167] | 2.055 [2.000, 2.167] | 112.5 [100.0, 200.0] | -473185.7 [-2554289.4, -215961.1] | 666 | 0.0 / 98.0 / 2.0 | 1.939 |
| R1-500+L | 2652 | 7.930 [7.167, 8.689] | [6.844, 8.890] | 27.621 [27.393, 27.850] | 2.049 [2.000, 2.150] | 1.887 [1.827, 1.994] | -33025.0 [-141848.7, -15948.2] | -486614.3 [-2624832.5, -222191.5] | 684 | 0.4 / 97.8 / 1.8 | 1.782 |
| R2 | 2 | 0.006 [0.000, 0.015] | [0.000, 0.014] | 29.998 [29.996, 30.000] | 4.588 [4.158, 5.082] | 4.587 [4.158, 5.082] | 100.0 [71.4, 200.0] | -271557.1 [-1557633.8, -123438.6] | 643 | 0.0 / 98.1 / 1.9 | 6.436 |
| R2+B | 2 | 0.006 [0.000, 0.015] | [0.000, 0.014] | 29.998 [29.996, 30.000] | 4.588 [4.158, 5.082] | 4.587 [4.158, 5.082] | 100.0 [71.4, 200.0] | -271557.1 [-1557633.8, -123438.6] | 643 | 0.0 / 98.1 / 1.9 | 6.436 |
| R2+L | 2647 | 7.915 [7.155, 8.684] | [6.811, 8.889] | 27.626 [27.395, 27.854] | 2.505 [2.080, 3.060] | 2.307 [1.911, 2.829] | -32962.5 [-141655.0, -15941.6] | -453128.6 [-2478636.2, -207881.6] | 643 | 0.0 / 97.9 / 2.1 | 2.897 |
| R3 | 13 | 0.039 [0.015, 0.069] | [0.018, 0.063] | 29.988 [29.979, 29.996] | 7.999 [7.998, 8.000] | 7.996 [7.994, 7.998] | -37.5 [-233.3, 25.0] | -119.0 [-700.0, -18.2] | 949 | 0.0 / 97.2 / 2.8 | 7.998 |
| R4-proxy (optimistic) | 2786 | 8.330 [7.738, 8.934] | [7.418, 9.246] | 27.501 [27.320, 27.679] | 7.675 [7.657, 7.693] | 7.035 [6.980, 7.089] | -34700.0 [-147221.2, -16836.6] | -76619.0 [-413446.2, -35447.2] | 18071 | 0.0 / 41.1 / 58.9 | 7.992 |
| R4-proxy (optimistic)+B | 2786 | 8.330 [7.738, 8.934] | [7.418, 9.246] | 27.501 [27.320, 27.679] | 7.675 [7.657, 7.693] | 7.035 [6.980, 7.089] | -34700.0 [-147221.2, -16836.6] | -76619.0 [-413446.2, -35447.2] | 18071 | 0.0 / 41.1 / 58.9 | 7.992 |
| R4-proxy (optimistic)+L | 27882 | 83.369 [77.353, 88.719] | [73.898, 92.316] | 4.989 [3.384, 6.794] | 7.611 [7.535, 7.677] | 1.266 [0.854, 1.732] | -348400.0 [-1486385.0, -168123.1] | -536047.6 [-2920356.2, -248679.5] | 697 | 0.0 / 87.5 / 12.5 | 7.999 |
| R5 | 36 | 0.108 [0.034, 0.221] | [0.036, 0.204] | 29.968 [29.934, 29.990] | 7.818 [7.494, 8.000] | 7.809 [7.478, 7.996] | -325.0 [-1800.0, -55.6] | -15004.8 [-107030.6, -121.1] | 42 | 0.0 / 99.9 / 0.1 | 7.909 |
| C | 2 | 0.006 [0.000, 0.018] | [0.000, 0.018] | 29.998 [29.994, 30.000] | 7.999 [7.999, 8.000] | 7.999 [7.998, 8.000] | 100.0 [100.0, 100.0] | 100.0 [100.0, 100.0] | 678 | 0.0 / 98.0 / 2.0 | 7.999 |
| C+ | 1 | 0.003 [0.000, 0.009] | [0.000, 0.009] | 29.999 [29.997, 30.000] | 7.999 [7.999, 8.000] | 7.999 [7.998, 8.000] | 112.5 [100.0, 200.0] | 119.0 [100.0, 300.0] | 643 | 0.0 / 98.1 / 1.9 | 7.999 |

## Bảng A2 · Sensitivity tại từng recording

| Recording | FPS/trần/D | N | A | B | L | Top 1 | Top 2 | Best N | C |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| T-Mobile driving | 60/8/100 | 109931 | 3.304 [1.016, 6.695] | 2.929 [0.969, 5.669] | 99.999 [99.997, 100.000] | R1-1000+B 1.966 [0.301, 4.543] | R1-500+B 1.966 [0.301, 4.543] | N500 2.871 [0.772, 5.978] | 1.549 [0.213, 3.636] |
| T-Mobile driving | 30/4/100 | 54966 | 2.500 [0.550, 5.434] | 2.327 [0.591, 4.916] | 16.789 [13.779, 20.309] | R1-1000+B 2.052 [0.351, 4.683] | R1-500+B 2.052 [0.351, 4.683] | N500 2.516 [0.517, 5.593] | 1.286 [0.171, 3.020] |
| T-Mobile driving | 30/8/50 | 54966 | 9.766 [6.559, 13.671] | 7.619 [5.143, 10.721] | 33.064 [29.090, 37.163] | R1-1000+B 4.969 [2.783, 7.980] | R1-500+B 4.969 [2.783, 7.980] | N500 18.815 [11.863, 26.923] | 2.462 [1.127, 4.378] |
| T-Mobile driving | 30/8/150 | 54966 | 2.967 [0.816, 6.192] | 2.358 [0.717, 4.790] | 30.999 [27.324, 34.853] | R1-1000+B 1.690 [0.184, 4.065] | R1-500+B 1.690 [0.184, 4.065] | N500 2.667 [0.641, 5.740] | 1.053 [0.081, 2.601] |
| T-Mobile weak-signal | 60/8/100 | 53452 | 21.404 [8.868, 35.212] | 8.475 [2.987, 14.939] | 99.998 [99.994, 100.000] | R1-1000 2.518 [0.409, 5.702] | R1-1000+B 2.518 [0.409, 5.702] | N100 4.099 [1.442, 7.397] | 0.649 [0.095, 1.469] |
| T-Mobile weak-signal | 30/4/100 | 26726 | 6.020 [1.350, 12.133] | 4.150 [0.922, 8.348] | 48.646 [45.018, 52.004] | R1-1000 2.679 [0.455, 5.923] | R1-1000+B 2.679 [0.455, 5.923] | N100 2.410 [0.617, 4.826] | 0.591 [0.102, 1.295] |
| T-Mobile weak-signal | 30/8/50 | 26726 | 75.963 [71.668, 80.390] | 67.025 [63.574, 70.355] | 74.343 [71.204, 77.085] | R1-1000 5.074 [1.961, 9.152] | R1-1000+B 5.025 [1.934, 9.093] | N100 54.105 [51.729, 56.785] | 2.335 [0.801, 4.152] |
| T-Mobile weak-signal | 30/8/150 | 26726 | 21.200 [8.702, 34.956] | 8.336 [2.918, 14.746] | 27.894 [24.410, 31.174] | R1-1000 2.383 [0.322, 5.482] | R1-1000+B 2.383 [0.322, 5.482] | N100 3.828 [1.268, 7.023] | 0.498 [0.068, 1.122] |
| T-Mobile stationary-good | 60/8/100 | 64336 | 0.154 [0.036, 0.307] | 0.132 [0.031, 0.264] | 99.998 [99.995, 100.000] | R2+B 0.129 [0.031, 0.258] | R1-1000+B 0.129 [0.031, 0.258] | N50 0.177 [0.042, 0.351] | 0.106 [0.022, 0.210] |
| T-Mobile stationary-good | 30/4/100 | 32168 | 0.146 [0.031, 0.291] | 0.134 [0.031, 0.267] | 9.628 [8.910, 10.330] | R2+B 0.137 [0.031, 0.274] | R1-1000+B 0.134 [0.031, 0.267] | N50 0.183 [0.044, 0.364] | 0.093 [0.016, 0.185] |
| T-Mobile stationary-good | 30/8/50 | 32168 | 0.218 [0.071, 0.401] | 0.199 [0.065, 0.361] | 44.010 [42.350, 45.707] | R2+B 0.174 [0.050, 0.326] | R1-1000+B 0.174 [0.050, 0.326] | N50 0.230 [0.078, 0.416] | 0.106 [0.019, 0.208] |
| T-Mobile stationary-good | 30/8/150 | 32168 | 0.137 [0.031, 0.272] | 0.115 [0.028, 0.230] | 44.006 [42.349, 45.701] | R2+B 0.112 [0.025, 0.224] | R1-1000+B 0.112 [0.025, 0.224] | N50 0.180 [0.044, 0.357] | 0.075 [0.013, 0.149] |
| Verizon stationary-good | 60/8/100 | 66888 | 0.004 [0.000, 0.012] | 0.004 [0.000, 0.012] | 99.999 [99.995, 100.000] | R1-1000 0.000 [0.000, 0.000] | R1-1000+B 0.000 [0.000, 0.000] | N500 0.007 [0.001, 0.015] | 0.000 [0.000, 0.000] |
| Verizon stationary-good | 30/4/100 | 33444 | 0.006 [0.000, 0.015] | 0.015 [0.003, 0.032] | 7.933 [7.171, 8.692] | R1-1000 0.033 [0.015, 0.052] | R1-1000+B 0.033 [0.015, 0.052] | N500 0.009 [0.000, 0.020] | 0.006 [0.000, 0.015] |
| Verizon stationary-good | 30/8/50 | 33444 | 0.547 [0.382, 0.728] | 0.753 [0.523, 1.035] | 8.121 [7.344, 8.918] | R1-1000 0.287 [0.200, 0.376] | R1-1000+B 0.275 [0.191, 0.360] | N500 0.550 [0.386, 0.731] | 0.206 [0.147, 0.266] |
| Verizon stationary-good | 30/8/150 | 33444 | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 7.927 [7.165, 8.690] | R1-1000 0.000 [0.000, 0.000] | R1-1000+B 0.000 [0.000, 0.000] | N500 0.003 [0.000, 0.009] | 0.000 [0.000, 0.000] |

## Bảng A3 · Phân rã theo cả bốn cửa sổ now-cast

| Recording | Policy | N | Hindsight | Policy→N pp | N→hindsight pp | Policy→N ΔQ Mbps | N→hindsight ΔQ Mbps |
| --- | --- | --- | --- | --- | --- | --- | --- |
| T-Mobile driving | R1-1000+B | N10 | C+ | -34.794 [-45.386, -24.330] | 35.591 [25.265, 46.221] | 3.079 [2.227, 3.905] | 2.773 [1.939, 3.621] |
| T-Mobile driving | R1-1000+B | N50 | C+ | -3.588 [-7.362, -0.890] | 4.385 [1.295, 8.300] | 5.575 [5.228, 5.858] | 0.277 [0.056, 0.581] |
| T-Mobile driving | R1-1000+B | N100 | C+ | -44.851 [-56.816, -32.795] | 45.648 [33.494, 57.800] | 2.284 [1.313, 3.265] | 3.567 [2.602, 4.524] |
| T-Mobile driving | R1-1000+B | N500 | C+ | -1.241 [-1.912, -0.699] | 2.038 [0.933, 3.583] | 5.765 [5.557, 5.909] | 0.087 [0.031, 0.157] |
| T-Mobile weak-signal | R1-1000 | N10 | C+ | -12.901 [-14.376, -11.629] | 15.008 [12.774, 17.700] | 4.500 [4.217, 4.736] | 1.197 [1.137, 1.262] |
| T-Mobile weak-signal | R1-1000 | N50 | C+ | -1.474 [-2.919, -0.273] | 3.581 [1.360, 6.207] | 5.531 [5.193, 5.816] | 0.166 [0.076, 0.266] |
| T-Mobile weak-signal | R1-1000 | N100 | C+ | -1.141 [-2.530, 0.074] | 3.248 [1.203, 5.646] | 5.551 [5.217, 5.833] | 0.146 [0.059, 0.246] |
| T-Mobile weak-signal | R1-1000 | N500 | C+ | -1.725 [-3.453, -0.218] | 3.831 [1.411, 6.623] | 5.514 [5.156, 5.822] | 0.184 [0.073, 0.310] |
| T-Mobile stationary-good | R2+B | N10 | C+ | -0.302 [-0.379, -0.231] | 0.345 [0.250, 0.454] | 5.241 [4.579, 5.797] | 0.016 [0.007, 0.026] |
| T-Mobile stationary-good | R2+B | N50 | C+ | -0.053 [-0.106, -0.012] | 0.096 [0.022, 0.190] | 5.262 [4.599, 5.818] | -0.004 [-0.013, 0.003] |
| T-Mobile stationary-good | R2+B | N100 | C+ | -0.053 [-0.103, -0.012] | 0.096 [0.022, 0.190] | 5.261 [4.599, 5.818] | -0.004 [-0.013, 0.003] |
| T-Mobile stationary-good | R2+B | N500 | C+ | -0.059 [-0.114, -0.015] | 0.103 [0.025, 0.202] | 5.261 [4.599, 5.818] | -0.004 [-0.012, 0.003] |
| Verizon stationary-good | R1-1000 | N10 | C+ | -0.867 [-1.094, -0.646] | 0.867 [0.646, 1.094] | 5.870 [5.755, 5.937] | 0.073 [0.055, 0.092] |
| Verizon stationary-good | R1-1000 | N50 | C+ | -0.120 [-0.178, -0.071] | 0.120 [0.071, 0.178] | 5.934 [5.822, 5.992] | 0.009 [0.006, 0.014] |
| Verizon stationary-good | R1-1000 | N100 | C+ | -0.027 [-0.051, -0.009] | 0.027 [0.009, 0.051] | 5.942 [5.830, 5.999] | 0.001 [0.000, 0.003] |
| Verizon stationary-good | R1-1000 | N500 | C+ | -0.018 [-0.035, -0.003] | 0.018 [0.003, 0.035] | 5.943 [5.830, 5.999] | 0.001 [0.000, 0.002] |

## Bảng A4 · Phân loại các frame miss

| Recording | Policy | W ms | Miss | Trong dip | Zero PDO | Base spike | Đã hạ rung | Duration ms | Depth Mbps | Tuổi dip ms | Slack < dip < reaction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| T-Mobile driving | R1-1000+B | 10 | 1128 | 1025 | 961 | 56 | 1128 | 565.00 / 1729.00 / 2065.00 | 8.00 / 8.00 / 8.00 | 240.00 / 991.00 / 1948.00 | 651 (57.71%) |
| T-Mobile driving | R1-1000+B | 100 | 1128 | 1087 | 918 | 56 | 1128 | 530.00 / 2023.00 / 3742.00 | 8.00 / 8.00 / 8.00 | 265.00 / 1136.40 / 3724.00 | 659 (58.42%) |
| T-Mobile driving | N10 | 10 | 20253 | 3877 | 3459 | 885 | 237 | 40.00 / 1005.00 / 2065.00 | 8.00 / 8.00 / 8.00 | 19.00 / 423.00 / 2048.00 | 0 (0.00%) |
| T-Mobile driving | N10 | 100 | 20253 | 1393 | 921 | 885 | 237 | 504.00 / 2023.00 / 3742.00 | 8.00 / 8.00 / 8.00 | 245.00 / 1116.00 / 3724.00 | 0 (0.00%) |
| T-Mobile driving | N50 | 10 | 3100 | 1855 | 1675 | 146 | 102 | 349.00 / 1590.00 / 2065.00 | 8.00 / 8.00 / 8.00 | 118.00 / 782.80 / 2048.00 | 6 (0.19%) |
| T-Mobile driving | N50 | 100 | 3100 | 1333 | 921 | 146 | 102 | 504.00 / 2023.00 / 3742.00 | 8.00 / 8.00 / 8.00 | 237.00 / 1102.20 / 3724.00 | 0 (0.00%) |
| T-Mobile driving | N100 | 10 | 25781 | 4175 | 3636 | 1192 | 1205 | 20.00 / 1005.00 / 2065.00 | 8.00 / 8.00 / 8.00 | 12.00 / 396.00 / 2048.00 | 61 (0.24%) |
| T-Mobile driving | N100 | 100 | 25781 | 1475 | 921 | 1192 | 1205 | 500.00 / 2023.00 / 3742.00 | 8.00 / 8.00 / 8.00 | 236.00 / 1147.00 / 3724.00 | 24 (0.09%) |
| T-Mobile driving | N500 | 10 | 1810 | 1458 | 1252 | 108 | 164 | 484.00 / 1687.00 / 2065.00 | 8.00 / 8.00 / 8.00 | 195.50 / 914.00 / 2048.00 | 633 (34.97%) |
| T-Mobile driving | N500 | 100 | 1810 | 1392 | 921 | 108 | 164 | 500.00 / 1664.00 / 3742.00 | 8.00 / 8.00 / 8.00 | 226.50 / 1023.90 / 3724.00 | 651 (35.97%) |
| T-Mobile weak-signal | R1-1000 | 10 | 716 | 696 | 159 | 48 | 716 | 2570.00 / 4254.00 / 4922.00 | 6.88 / 8.00 / 8.00 | 1277.50 / 3358.00 / 4890.00 | 128 (17.88%) |
| T-Mobile weak-signal | R1-1000 | 100 | 716 | 697 | 6 | 48 | 716 | 4744.00 / 5416.00 / 6671.00 | 6.54 / 7.44 / 8.00 | 2171.00 / 4951.40 / 6637.00 | 77 (10.75%) |
| T-Mobile weak-signal | N10 | 10 | 4164 | 1768 | 321 | 296 | 545 | 453.00 / 4254.00 / 4922.00 | 4.64 / 8.00 / 8.00 | 130.00 / 2348.80 / 4756.00 | 1 (0.02%) |
| T-Mobile weak-signal | N10 | 100 | 4164 | 1442 | 6 | 296 | 545 | 3067.00 / 5416.00 / 6671.00 | 5.09 / 7.10 / 8.00 | 922.50 / 4020.80 / 6537.00 | 0 (0.00%) |
| T-Mobile weak-signal | N50 | 10 | 1110 | 1039 | 190 | 116 | 427 | 1012.00 / 4254.00 / 4922.00 | 5.76 / 8.00 / 8.00 | 199.00 / 2630.80 / 4756.00 | 0 (0.00%) |
| T-Mobile weak-signal | N50 | 100 | 1110 | 1052 | 6 | 116 | 427 | 2755.00 / 5416.00 / 6671.00 | 5.54 / 7.22 / 8.00 | 734.50 / 3917.20 / 6537.00 | 0 (0.00%) |
| T-Mobile weak-signal | N100 | 10 | 1021 | 960 | 181 | 108 | 376 | 887.00 / 4013.00 / 4922.00 | 5.76 / 8.00 / 8.00 | 191.00 / 2528.90 / 4590.00 | 47 (4.60%) |
| T-Mobile weak-signal | N100 | 100 | 1021 | 984 | 6 | 108 | 376 | 2156.00 / 5416.00 / 6671.00 | 5.54 / 7.33 / 8.00 | 632.00 / 3870.10 / 6371.00 | 7 (0.69%) |
| T-Mobile weak-signal | N500 | 10 | 1177 | 1122 | 193 | 142 | 553 | 610.00 / 4013.00 / 4922.00 | 5.76 / 8.00 / 8.00 | 195.00 / 2237.10 / 4290.00 | 357 (30.33%) |
| T-Mobile weak-signal | N500 | 100 | 1177 | 1169 | 6 | 142 | 553 | 1826.00 / 5416.00 / 6671.00 | 5.31 / 7.22 / 8.00 | 452.00 / 3593.20 / 6071.00 | 163 (13.85%) |
| T-Mobile stationary-good | R2+B | 10 | 43 | 39 | 38 | 0 | 32 | 410.00 / 420.00 / 420.00 | 8.00 / 8.00 / 8.00 | 161.00 / 286.00 / 318.00 | 0 (0.00%) |
| T-Mobile stationary-good | R2+B | 100 | 43 | 40 | 38 | 0 | 32 | 349.50 / 354.00 / 354.00 | 8.00 / 8.00 / 8.00 | 169.00 / 299.60 / 333.00 | 0 (0.00%) |
| T-Mobile stationary-good | N10 | 10 | 140 | 60 | 58 | 4 | 0 | 405.00 / 420.00 / 420.00 | 8.00 / 8.00 / 8.00 | 156.00 / 352.00 / 404.00 | 0 (0.00%) |
| T-Mobile stationary-good | N10 | 100 | 140 | 43 | 38 | 4 | 0 | 345.00 / 354.00 / 354.00 | 8.00 / 8.00 / 8.00 | 172.00 / 311.40 / 347.00 | 0 (0.00%) |
| T-Mobile stationary-good | N50 | 10 | 60 | 52 | 51 | 1 | 0 | 405.00 / 420.00 / 420.00 | 8.00 / 8.00 / 8.00 | 189.00 / 360.00 / 404.00 | 0 (0.00%) |
| T-Mobile stationary-good | N50 | 100 | 60 | 43 | 38 | 1 | 0 | 345.00 / 354.00 / 354.00 | 8.00 / 8.00 / 8.00 | 172.00 / 311.40 / 347.00 | 0 (0.00%) |
| T-Mobile stationary-good | N100 | 10 | 60 | 51 | 50 | 0 | 1 | 405.00 / 420.00 / 420.00 | 8.00 / 8.00 / 8.00 | 194.00 / 361.00 / 404.00 | 1 (1.67%) |
| T-Mobile stationary-good | N100 | 100 | 60 | 43 | 38 | 0 | 1 | 345.00 / 354.00 / 354.00 | 8.00 / 8.00 / 8.00 | 172.00 / 311.40 / 347.00 | 0 (0.00%) |
| T-Mobile stationary-good | N500 | 10 | 62 | 50 | 49 | 0 | 1 | 407.50 / 420.00 / 420.00 | 8.00 / 8.00 / 8.00 | 198.50 / 361.90 / 404.00 | 50 (80.65%) |
| T-Mobile stationary-good | N500 | 100 | 62 | 43 | 38 | 0 | 1 | 345.00 / 354.00 / 354.00 | 8.00 / 8.00 / 8.00 | 172.00 / 311.40 / 347.00 | 42 (67.74%) |
| Verizon stationary-good | R1-1000 | 10 | 1 | 0 | 0 | 0 | 1 | NA / NA / NA | NA / NA / NA | NA / NA / NA | 0 (0.00%) |
| Verizon stationary-good | R1-1000 | 100 | 1 | 0 | 0 | 0 | 1 | NA / NA / NA | NA / NA / NA | NA / NA / NA | 0 (0.00%) |
| Verizon stationary-good | N10 | 10 | 291 | 106 | 99 | 20 | 0 | 36.50 / 65.00 / 84.00 | 8.00 / 8.00 / 8.00 | 20.00 / 41.50 / 67.00 | 0 (0.00%) |
| Verizon stationary-good | N10 | 100 | 291 | 1 | 0 | 20 | 0 | 17.00 / 17.00 / 17.00 | 6.21 / 6.21 / 6.21 | 9.00 / 9.00 / 9.00 | 0 (0.00%) |
| Verizon stationary-good | N50 | 10 | 41 | 10 | 8 | 3 | 1 | 62.50 / 75.90 / 84.00 | 8.00 / 8.00 / 8.00 | 52.00 / 67.20 / 69.00 | 0 (0.00%) |
| Verizon stationary-good | N50 | 100 | 41 | 1 | 0 | 3 | 1 | 17.00 / 17.00 / 17.00 | 6.21 / 6.21 / 6.21 | 9.00 / 9.00 / 9.00 | 0 (0.00%) |
| Verizon stationary-good | N100 | 10 | 10 | 1 | 1 | 1 | 0 | 74.00 / 74.00 / 74.00 | 8.00 / 8.00 / 8.00 | 1.00 / 1.00 / 1.00 | 0 (0.00%) |
| Verizon stationary-good | N100 | 100 | 10 | 1 | 0 | 1 | 0 | 17.00 / 17.00 / 17.00 | 6.21 / 6.21 / 6.21 | 9.00 / 9.00 / 9.00 | 0 (0.00%) |
| Verizon stationary-good | N500 | 10 | 7 | 1 | 1 | 1 | 0 | 74.00 / 74.00 / 74.00 | 8.00 / 8.00 / 8.00 | 1.00 / 1.00 / 1.00 | 0 (0.00%) |
| Verizon stationary-good | N500 | 100 | 7 | 1 | 0 | 1 | 0 | 17.00 / 17.00 / 17.00 | 6.21 / 6.21 / 6.21 | 9.00 / 9.00 / 9.00 | 0 (0.00%) |

## Bảng B · Kết quả đầy đủ theo tải GPU

### ρ = 0.7 · 23.481 FPS mỗi UE

| Case | Tile | UE | Server | Good miss vắng / có / N | Externality pp | Mobile miss / N · % | Burst / max k | Good miss sau burst / tổng · % | Ưu tiên / slack <10 ms / good bị trễ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| T-Mobile driving | 16 | L | FIFO | 9026 / 9073 / 42967 | 0.109 [0.044, 0.193] | 27440/42971 · 63.857 [49.128, 77.394] | 236 / 2 | 21/9073 · 0.231 [0.016, 0.727] | 0 / 0 / 0 |
| T-Mobile driving | 16 | L | expired-drop | 9026 / 9067 / 42967 | 0.095 [0.036, 0.177] | 27435/42971 · 63.845 [49.123, 77.385] | 236 / 2 | 21/9067 · 0.232 [0.016, 0.730] | 0 / 0 / 0 |
| T-Mobile driving | 16 | L | SMEC-EDF | 9141 / 9193 / 42967 | 0.121 [0.060, 0.187] | 27479/42971 · 63.948 [49.258, 77.473] | 236 / 2 | 26/9193 · 0.283 [0.062, 0.927] | 6 / 1 / 0 |
| T-Mobile driving | 16 | B | FIFO | 670 / 1337 / 42967 | 1.552 [0.657, 2.564] | 10877/42971 · 25.312 [18.496, 33.559] | 711 / 3 | 114/1337 · 8.527 [2.278, 16.444] | 0 / 0 / 0 |
| T-Mobile driving | 16 | B | expired-drop | 667 / 1275 / 42967 | 1.415 [0.565, 2.367] | 10808/42971 · 25.152 [18.365, 33.397] | 711 / 3 | 93/1275 · 7.294 [1.419, 14.445] | 0 / 0 / 0 |
| T-Mobile driving | 16 | B | SMEC-EDF | 1043 / 1577 / 42967 | 1.243 [0.486, 2.097] | 11204/42971 · 26.073 [19.232, 34.359] | 711 / 3 | 94/1577 · 5.961 [1.453, 12.316] | 9 / 3 / 0 |
| T-Mobile driving | 16 | R1-1000+B | FIFO | 322 / 775 / 42967 | 1.054 [0.415, 2.062] | 8173/42971 · 19.020 [9.298, 31.597] | 385 / 14 | 107/775 · 13.806 [3.461, 24.102] | 0 / 0 / 0 |
| T-Mobile driving | 16 | R1-1000+B | expired-drop | 315 / 554 / 42967 | 0.556 [0.260, 0.910] | 7969/42971 · 18.545 [9.094, 30.924] | 385 / 14 | 20/554 · 3.610 [0.400, 7.601] | 0 / 0 / 0 |
| T-Mobile driving | 16 | R1-1000+B | SMEC-EDF | 546 / 772 / 42967 | 0.526 [0.222, 0.902] | 8708/42971 · 20.265 [10.470, 32.792] | 385 / 14 | 25/772 · 3.238 [0.000, 6.897] | 10 / 0 / 0 |
| T-Mobile weak-signal | 8 | L | FIFO | 3943 / 4040 / 20893 | 0.464 [0.040, 1.206] | 16898/20894 · 80.875 [77.272, 84.245] | 26 / 2 | 19/4040 · 0.470 [0.000, 0.524] | 0 / 0 / 0 |
| T-Mobile weak-signal | 8 | L | expired-drop | 3943 / 4038 / 20893 | 0.455 [0.040, 1.177] | 16897/20894 · 80.870 [77.263, 84.242] | 26 / 2 | 19/4038 · 0.471 [0.000, 0.524] | 0 / 0 / 0 |
| T-Mobile weak-signal | 8 | L | SMEC-EDF | 4018 / 4025 / 20893 | 0.034 [0.004, 0.081] | 17418/20894 · 83.364 [80.060, 86.636] | 26 / 2 | 19/4025 · 0.472 [0.000, 0.538] | 1 / 0 / 1 |
| T-Mobile weak-signal | 8 | B | FIFO | 271 / 826 / 20893 | 2.656 [0.062, 6.695] | 17118/20894 · 81.928 [77.777, 86.110] | 44 / 3 | 7/826 · 0.847 [0.000, 1.106] | 0 / 0 / 0 |
| T-Mobile weak-signal | 8 | B | expired-drop | 270 / 799 / 20893 | 2.532 [0.058, 6.389] | 17116/20894 · 81.918 [77.773, 86.101] | 44 / 3 | 7/799 · 0.876 [0.000, 1.149] | 0 / 0 / 0 |
| T-Mobile weak-signal | 8 | B | SMEC-EDF | 433 / 577 / 20893 | 0.689 [0.019, 1.981] | 17572/20894 · 84.101 [80.442, 88.021] | 44 / 3 | 5/577 · 0.867 [0.000, 1.284] | 1 / 0 / 1 |
| T-Mobile weak-signal | 8 | R1-1000 | FIFO | 723 / 1805 / 20893 | 5.179 [0.316, 13.909] | 5091/20894 · 24.366 [2.249, 53.079] | 134 / 4 | 117/1805 · 6.482 [3.621, 46.019] | 0 / 0 / 0 |
| T-Mobile weak-signal | 8 | R1-1000 | expired-drop | 723 / 1668 / 20893 | 4.523 [0.134, 12.544] | 5052/20894 · 24.179 [2.216, 52.838] | 134 / 4 | 23/1668 · 1.379 [0.000, 1.526] | 0 / 0 / 0 |
| T-Mobile weak-signal | 8 | R1-1000 | SMEC-EDF | 1021 / 1245 / 20893 | 1.072 [0.186, 2.115] | 5254/20894 · 25.146 [2.717, 54.019] | 134 / 4 | 13/1245 · 1.044 [0.000, 1.282] | 0 / 0 / 0 |

### ρ = 0.8 · 26.836 FPS mỗi UE

| Case | Tile | UE | Server | Good miss vắng / có / N | Externality pp | Mobile miss / N · % | Burst / max k | Good miss sau burst / tổng · % | Ưu tiên / slack <10 ms / good bị trễ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| T-Mobile driving | 16 | A | FIFO | 563 / 2608 / 49105 | 4.165 [1.674, 7.622] | 12762/49109 · 25.987 [15.732, 37.815] | 1556 / 7 | 902/2608 · 34.586 [21.287, 43.229] | 0 / 0 / 0 |
| T-Mobile driving | 16 | A | expired-drop | 549 / 1231 / 49105 | 1.389 [0.421, 2.659] | 12089/49109 · 24.617 [14.537, 36.566] | 1556 / 7 | 186/1231 · 15.110 [5.609, 23.108] | 0 / 0 / 0 |
| T-Mobile driving | 16 | A | SMEC-EDF | 871 / 1411 / 49105 | 1.100 [0.355, 2.120] | 12228/49109 · 24.900 [14.957, 36.461] | 1556 / 7 | 148/1411 · 10.489 [3.784, 15.127] | 55 / 2 / 0 |
| T-Mobile driving | 16 | L | FIFO | 18258 / 18279 / 49105 | 0.043 [0.017, 0.070] | 26225/49109 · 53.402 [37.682, 68.851] | 309 / 2 | 229/18279 · 1.253 [0.170, 2.795] | 0 / 0 / 0 |
| T-Mobile driving | 16 | L | expired-drop | 18258 / 18279 / 49105 | 0.043 [0.017, 0.070] | 26221/49109 · 53.393 [37.666, 68.841] | 309 / 2 | 229/18279 · 1.253 [0.170, 2.795] | 0 / 0 / 0 |
| T-Mobile driving | 16 | L | SMEC-EDF | 18297 / 18318 / 49105 | 0.043 [0.016, 0.079] | 26271/49109 · 53.495 [37.787, 68.925] | 309 / 2 | 229/18318 · 1.250 [0.170, 2.785] | 37 / 0 / 0 |
| T-Mobile driving | 16 | B | FIFO | 427 / 1102 / 49105 | 1.375 [0.564, 2.614] | 11204/49109 · 22.815 [13.822, 33.312] | 1105 / 4 | 205/1102 · 18.603 [7.313, 27.563] | 0 / 0 / 0 |
| T-Mobile driving | 16 | B | expired-drop | 422 / 967 / 49105 | 1.110 [0.393, 2.197] | 11115/49109 · 22.633 [13.649, 33.123] | 1105 / 4 | 128/967 · 13.237 [3.825, 20.916] | 0 / 0 / 0 |
| T-Mobile driving | 16 | B | SMEC-EDF | 678 / 1125 / 49105 | 0.910 [0.277, 1.861] | 11232/49109 · 22.872 [13.690, 33.251] | 1105 / 4 | 87/1125 · 7.733 [2.108, 12.315] | 66 / 0 / 0 |
| T-Mobile driving | 16 | R1-1000+B | FIFO | 353 / 958 / 49105 | 1.232 [0.599, 1.957] | 9046/49109 · 18.420 [9.857, 29.432] | 579 / 10 | 155/958 · 16.180 [9.740, 24.281] | 0 / 0 / 0 |
| T-Mobile driving | 16 | R1-1000+B | expired-drop | 340 / 771 / 49105 | 0.878 [0.344, 1.520] | 8926/49109 · 18.176 [9.613, 29.168] | 579 / 10 | 68/771 · 8.820 [2.659, 13.147] | 0 / 0 / 0 |
| T-Mobile driving | 16 | R1-1000+B | SMEC-EDF | 546 / 933 / 49105 | 0.788 [0.272, 1.458] | 9438/49109 · 19.218 [10.348, 30.551] | 579 / 10 | 58/933 · 6.217 [1.439, 10.277] | 43 / 5 / 1 |
| T-Mobile weak-signal | 8 | A | FIFO | 113 / 1292 / 23878 | 4.938 [1.057, 9.316] | 17665/23878 · 73.980 [64.332, 84.340] | 247 / 4 | 259/1292 · 20.046 [12.012, 24.003] | 0 / 0 / 0 |
| T-Mobile weak-signal | 8 | A | expired-drop | 112 / 263 / 23878 | 0.632 [0.101, 1.244] | 17632/23878 · 73.842 [64.235, 84.217] | 247 / 4 | 12/263 · 4.563 [1.231, 9.677] | 0 / 0 / 0 |
| T-Mobile weak-signal | 8 | A | SMEC-EDF | 182 / 229 / 23878 | 0.197 [0.034, 0.400] | 17887/23878 · 74.910 [66.057, 84.737] | 247 / 4 | 12/229 · 5.240 [0.000, 8.187] | 4 / 1 / 0 |
| T-Mobile weak-signal | 8 | L | FIFO | 6673 / 6699 / 23878 | 0.109 [0.015, 0.260] | 16161/23878 · 67.682 [62.048, 72.686] | 55 / 2 | 77/6699 · 1.149 [0.548, 2.021] | 0 / 0 / 0 |
| T-Mobile weak-signal | 8 | L | expired-drop | 6673 / 6699 / 23878 | 0.109 [0.015, 0.260] | 16160/23878 · 67.677 [62.048, 72.686] | 55 / 2 | 77/6699 · 1.149 [0.548, 2.021] | 0 / 0 / 0 |
| T-Mobile weak-signal | 8 | L | SMEC-EDF | 6701 / 6707 / 23878 | 0.025 [0.008, 0.050] | 16791/23878 · 70.320 [64.900, 75.073] | 55 / 2 | 77/6707 · 1.148 [0.548, 2.016] | 3 / 0 / 0 |
| T-Mobile weak-signal | 8 | B | FIFO | 98 / 260 / 23878 | 0.678 [0.136, 1.344] | 16933/23878 · 70.915 [63.963, 77.268] | 105 / 4 | 8/260 · 3.077 [1.198, 6.061] | 0 / 0 / 0 |
| T-Mobile weak-signal | 8 | B | expired-drop | 98 / 252 / 23878 | 0.645 [0.104, 1.302] | 16915/23878 · 70.839 [63.900, 77.180] | 105 / 4 | 7/252 · 2.778 [0.000, 4.211] | 0 / 0 / 0 |
| T-Mobile weak-signal | 8 | B | SMEC-EDF | 165 / 202 / 23878 | 0.155 [0.046, 0.285] | 17260/23878 · 72.284 [65.692, 78.272] | 105 / 4 | 8/202 · 3.960 [0.000, 5.172] | 4 / 1 / 0 |
| T-Mobile weak-signal | 8 | R1-1000 | FIFO | 61 / 427 / 23878 | 1.533 [0.339, 3.153] | 2287/23878 · 9.578 [3.078, 17.109] | 191 / 4 | 131/427 · 30.679 [7.895, 39.573] | 0 / 0 / 0 |
| T-Mobile weak-signal | 8 | R1-1000 | expired-drop | 61 / 131 / 23878 | 0.293 [0.082, 0.523] | 2091/23878 · 8.757 [2.895, 15.604] | 191 / 4 | 2/131 · 1.527 [0.000, 4.255] | 0 / 0 / 0 |
| T-Mobile weak-signal | 8 | R1-1000 | SMEC-EDF | 108 / 193 / 23878 | 0.356 [0.095, 0.690] | 2285/23878 · 9.569 [3.475, 16.707] | 191 / 4 | 3/193 · 1.554 [0.000, 3.226] | 2 / 0 / 0 |

### ρ = 0.9 · 30.190 FPS mỗi UE

| Case | Tile | UE | Server | Good miss vắng / có / N | Externality pp | Mobile miss / N · % | Burst / max k | Good miss sau burst / tổng · % | Ưu tiên / slack <10 ms / good bị trễ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| T-Mobile driving | 16 | L | FIFO | 27219 / 27238 / 55245 | 0.034 [0.020, 0.052] | 28582/55248 · 51.734 [39.580, 64.538] | 252 / 2 | 527/27238 · 1.935 [0.537, 3.941] | 0 / 0 / 0 |
| T-Mobile driving | 16 | L | expired-drop | 27219 / 27238 / 55245 | 0.034 [0.020, 0.052] | 28582/55248 · 51.734 [39.580, 64.538] | 252 / 2 | 527/27238 · 1.935 [0.537, 3.941] | 0 / 0 / 0 |
| T-Mobile driving | 16 | L | SMEC-EDF | 27235 / 27257 / 55245 | 0.040 [0.021, 0.060] | 28678/55248 · 51.908 [39.746, 64.687] | 252 / 2 | 528/27257 · 1.937 [0.546, 3.935] | 35 / 4 / 0 |
| T-Mobile driving | 16 | B | FIFO | 287 / 1364 / 55245 | 1.949 [1.186, 2.858] | 6521/55248 · 11.803 [8.031, 16.237] | 1634 / 4 | 566/1364 · 41.496 [29.831, 56.077] | 0 / 0 / 0 |
| T-Mobile driving | 16 | B | expired-drop | 283 / 1076 / 55245 | 1.435 [0.789, 2.249] | 6238/55248 · 11.291 [7.686, 15.514] | 1634 / 4 | 348/1076 · 32.342 [22.848, 45.362] | 0 / 0 / 0 |
| T-Mobile driving | 16 | B | SMEC-EDF | 449 / 883 / 55245 | 0.786 [0.329, 1.401] | 6120/55248 · 11.077 [7.656, 15.068] | 1634 / 4 | 162/883 · 18.347 [10.276, 30.000] | 156 / 25 / 5 |
| T-Mobile driving | 16 | R1-1000+B | FIFO | 206 / 1415 / 55245 | 2.188 [0.572, 4.928] | 7362/55248 · 13.325 [5.054, 25.869] | 1146 / 13 | 585/1415 · 41.343 [29.836, 50.002] | 0 / 0 / 0 |
| T-Mobile driving | 16 | R1-1000+B | expired-drop | 205 / 925 / 55245 | 1.303 [0.365, 2.938] | 7084/55248 · 12.822 [4.706, 25.347] | 1146 / 13 | 364/925 · 39.351 [20.998, 46.737] | 0 / 0 / 0 |
| T-Mobile driving | 16 | R1-1000+B | SMEC-EDF | 326 / 738 / 55245 | 0.746 [0.147, 1.643] | 7171/55248 · 12.980 [4.698, 25.984] | 1146 / 13 | 127/738 · 17.209 [6.533, 22.760] | 127 / 7 / 0 |
| T-Mobile weak-signal | 8 | L | FIFO | 11213 / 11232 / 26862 | 0.071 [0.024, 0.124] | 16740/26863 · 62.316 [53.300, 69.726] | 124 / 2 | 278/11232 · 2.475 [1.610, 3.680] | 0 / 0 / 0 |
| T-Mobile weak-signal | 8 | L | expired-drop | 11213 / 11232 / 26862 | 0.071 [0.024, 0.124] | 16739/26863 · 62.312 [53.300, 69.722] | 124 / 2 | 278/11232 · 2.475 [1.610, 3.680] | 0 / 0 / 0 |
| T-Mobile weak-signal | 8 | L | SMEC-EDF | 11224 / 11245 / 26862 | 0.078 [0.019, 0.169] | 17230/26863 · 64.140 [55.212, 71.262] | 124 / 2 | 278/11245 · 2.472 [1.607, 3.674] | 6 / 1 / 1 |
| T-Mobile weak-signal | 8 | B | FIFO | 62 / 247 / 26862 | 0.689 [0.295, 1.176] | 16556/26863 · 61.631 [50.405, 71.301] | 371 / 4 | 53/247 · 21.457 [13.720, 37.975] | 0 / 0 / 0 |
| T-Mobile weak-signal | 8 | B | expired-drop | 60 / 202 / 26862 | 0.529 [0.153, 1.046] | 16502/26863 · 61.430 [50.357, 70.945] | 371 / 4 | 29/202 · 14.356 [6.667, 25.000] | 0 / 0 / 0 |
| T-Mobile weak-signal | 8 | B | SMEC-EDF | 108 / 180 / 26862 | 0.268 [0.065, 0.494] | 15875/26863 · 59.096 [48.236, 68.786] | 371 / 4 | 19/180 · 10.556 [0.000, 18.182] | 14 / 4 / 1 |
| T-Mobile weak-signal | 8 | R1-1000 | FIFO | 42 / 815 / 26862 | 2.878 [0.380, 6.287] | 2424/26863 · 9.024 [1.775, 17.317] | 283 / 5 | 205/815 · 25.153 [18.537, 28.431] | 0 / 0 / 0 |
| T-Mobile weak-signal | 8 | R1-1000 | expired-drop | 42 / 97 / 26862 | 0.205 [0.061, 0.417] | 1874/26863 · 6.976 [1.614, 13.281] | 283 / 5 | 11/97 · 11.340 [5.389, 25.000] | 0 / 0 / 0 |
| T-Mobile weak-signal | 8 | R1-1000 | SMEC-EDF | 64 / 119 / 26862 | 0.205 [0.053, 0.415] | 1877/26863 · 6.987 [1.884, 12.917] | 283 / 5 | 8/119 · 6.723 [0.000, 13.793] | 27 / 3 / 1 |

