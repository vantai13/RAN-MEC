# R14 · Kiểm tra độc lập P2 về ảnh hưởng giữa hai UE dùng chung GPU

**Doan Van Tai · 11/12/2026**

R14 dùng lại các recording và cấu hình P2. Phạm vi tính lại GPU là 16 tile T-Mobile driving, tổng 1.832,322 s, tải danh định ρ_GPU = 0,8, 26,836 FPS cho mỗi UE, deadline E2E 100 ms và một GPU serial. UL được tái dựng trên tile 0 và 15, cho hai UE với cả send-all (A) và drop-stale (B). Kiểm tra C-load bao phủ cả driving và weak-signal, đủ 72 cấu hình tile × tải và 864 ô sau khi kết hợp ba model UL và bốn policy UE. Hồ sơ SMEC giữ 7.196/7.200 mẫu sau bỏ mẫu đầu của bốn log, mean 14,905571 ms. Seed service draw 20261212. CI percentile 95% dùng 5.000 bootstrap ghép theo tile với seed 20261213, phản ánh biến thiên giữa tile trong một recording. Giấy phép repo CellReplay là GPL-3.0 và SMEC artifact là Apache-2.0. Giấy phép riêng của ZIP trace và hồ sơ inference chưa được P2 xác nhận. [Cấu hình R14](CHOICES.md) · [Cấu hình và nguồn tham số P2](../P2/CHOICES.md) · [P1 Part B](../P1/REPORT.md#part-b--một-gpu-hai-ue)

## 1. Toàn vẹn và thứ tự khóa

| Claim | P2 | R14 | Nhãn |
|---|---|---|---|
| SHA-256 của khóa và các manifest | Khớp khóa, input, mã, log và raw | 705/705 mục khớp qua 5 lệnh `sha256sum -c`, tính cả mục lặp giữa manifest. Bản sao khóa trong input trùng từng byte | MATCH |
| CHOICES có trước outcome | Khóa trước replay | `CHOICES.md` và `CHOICES.sha256` có mtime 17:53:30.088, bản sao hash trong input có lúc 17:53:50.696. Test sớm nhất sinh log lúc 17:57:35.056. Replay mở log lúc 17:57:52.856. Raw đầu tiên là service profile sinh lúc 17:57:53.036. Batch UL đầu xuất hiện lúc 17:57:53.280 | MATCH |

Mốc đều theo UTC+7 ngày 11/12/2026. Log tiến trình P2 ghi lệnh khóa ở dòng 5691 và chạy replay ở dòng 6677. `inputs.log` ghi `CHOICES.md: OK`, `uplink.log` liệt kê các file UL được sinh. Đây là bằng chứng thứ tự trên hệ thống tệp và log lưu tại chỗ. [Log kiểm tra R14](/home/vantai/papers/r2/p3tr/R14/logs/integrity.log) · [Log tiến trình P2](../logs/P2.log)

## 2. U1 và kiểm delivery từng frame

| Claim | P2 | R14 | Nhãn |
|---|---|---|---|
| Chuỗi base động | Timestamp và UL base ms từ hai cột đầu của `inputs/<recording>.light.txt` | Cùng chuỗi light probe của recording riêng cho từng UE. Nội suy tuyến tính giữa hai mẫu kề, làm tròn ms theo `std::lround`, giữ mẫu biên ngoài miền | MATCH |
| Chọn light và heavy | Đóng băng lịch U0 theo từng UE, policy, tile và tải | Tại frame U0 có `epoch == frame`, lấy light train của hàng probe tại hoặc ngay trước release. Dời train tới release cộng base nội suy tại release. Mỗi PDO có 1.400 B. Từ tick sau PDO light cuối dùng số PDO heavy theo timestamp tuyệt đối, đến restart U0 kế tiếp. Trước epoch đầu có 0 PDO | MATCH |
| FIFO và delivery | Chỉ nhận PDO tại tick đủ điều kiện theo release, base động và offset | Tại tick t, head cần t ≥ release và t ≥ release + base(t) + offset hữu hiệu. Tail dùng chặn lớn nhất giữa offset head và offset tail. Head chưa đủ điều kiện chặn phần sau. Byte dư của cùng tick có thể phục vụ frame kế tiếp. Arrival là tick hoàn tất payload | MATCH |
| Hai tile, A và B, cả hai UE | 16.320 frame nguồn, 16.299 giao, 21 thiếu | Khớp trạng thái của 16.320/16.320 frame. Chênh >1 ms là 0/16.299 (0%), max 0 ms. Mốc byte đầu, số byte, byte light và epoch cũng khớp | MATCH |

**U1 giữ một phần cơ chế epoch.** Restart trong U0 cần khoảng trống từ 5 ms theo nhánh replay áp dụng. Với B/B2 fixed, restart chỉ được ghi khi lần gửi được chấp nhận. U1 vẫn lấy light train mới tại các restart đã ghi của U0, dùng base tại restart để đặt vị trí splice, thay profile tại restart kế tiếp và giữ lịch giữa các restart cả khi idle. Hàng đợi U1 tự vận hành trên lịch đã đóng băng. Với fixed B/B2, frame chưa bắt đầu khi đã quá tuổi 100 ms bị bỏ qua với FIFO barrier. Với R1-1000+B, nhánh online trên cùng grid bỏ stale ở đầu hàng, và feedback có thể đổi rung. R14 đọc mã cả hai nhánh và kiểm delivery độc lập cho A/B. [Splice và fixed-grid P2](/home/vantai/papers/r2/p3tr/P2/p2.cpp:5) · [Base và profile P2](/home/vantai/papers/r2/p3tr/P2/replay.cpp:199) · [Nhánh online P2](/home/vantai/papers/r2/p3tr/P2/p1.cpp:356) · [Mã tái dựng R14](/home/vantai/papers/r2/p3tr/R14/audit_ul.py) · [Ledger từng frame](/home/vantai/papers/r2/p3tr/R14/raw/uplink_frames.csv) · [Tóm tắt theo UE và tile](/home/vantai/papers/r2/p3tr/R14/raw/uplink_summary.csv)

## 3. Headline tính lại từ raw UL

Scheduler độc lập nhận raw UL theo (tile, model, UE, frame), tái tạo service draws chung và DL, chạy lịch non-preemptive, rồi chấm từ release gốc. Good có **49.105** frame trong mỗi arm, mobile paired có **49.109**, và UE bản sao trong C-load có **49.105**. Q là tổng rung danh định của các frame đúng hạn chia toàn bộ frame nguồn của UE, đơn vị Mbps. Kết quả gồm **688** lượt GPU theo tile và arm, trong đó 672 lượt có tham chiếu P2 và 16 lượt là biến thể C-smooth mới. Khớp **9.408/9.408** giá trị theo tile và **1.216/1.216** giá trị gộp, gồm cả CI.

Sáu hàng U1 ghi theo thứ tự **miss good alone / paired / C-load** (số frame) · **externality và remainder** (pp [CI 95%]) · **miss mobile paired** (số frame, tỷ lệ và Q) · **tổng frame đúng hạn alone / paired / C-load**. Alone có một UE. C-load dùng bản sao good thay cho mobile.

| Claim | P2 | R14 | Nhãn |
|---|---|---|---|
| U1 · A + FIFO | 485 / 1.925 / 619 · +2,932 [0,997; 5,527], +2,660 [0,766; 5,191] · 4.809 (9,79%, 7,217 Mbps) · 48.620 / 91.480 / 96.931 | 485 / 1.925 / 619 · +2,932 [0,997; 5,527], +2,660 [0,766; 5,191] · 4.809 (9,79%, 7,217 Mbps) · 48.620 / 91.480 / 96.931 | MATCH |
| U1 · A + expired-drop | 476 / 621 / 524 · +0,295 [0,185; 0,411], +0,198 [0,082; 0,316] · 4.085 (8,32%, 7,335 Mbps) · 48.629 / 93.508 / 97.117 | 476 / 621 / 524 · +0,295 [0,185; 0,411], +0,198 [0,082; 0,316] · 4.085 (8,32%, 7,335 Mbps) · 48.629 / 93.508 / 97.117 | MATCH |
| U1 · A + SMEC-EDF | 640 / 753 / 655 · +0,230 [0,116; 0,354], +0,200 [0,086; 0,323] · 4.111 (8,37%, 7,330 Mbps) · 48.465 / 93.350 / 96.863 | 640 / 753 / 655 · +0,230 [0,116; 0,354], +0,200 [0,086; 0,323] · 4.111 (8,37%, 7,330 Mbps) · 48.465 / 93.350 / 96.863 | MATCH |
| U1 · A + priority | 485 / 585 / 498 · +0,204 [0,108; 0,316], +0,177 [0,086; 0,284] · 5.165 (10,52%, 7,159 Mbps) · 48.620 / 92.464 / 96.702 | 485 / 585 / 498 · +0,204 [0,108; 0,316], +0,177 [0,086; 0,284] · 5.165 (10,52%, 7,159 Mbps) · 48.620 / 92.464 / 96.702 | MATCH |
| U1 · A + round-robin | 485 / 671 / 585 · +0,379 [0,268; 0,511], +0,175 [0,016; 0,320] · 5.001 (10,18%, 7,185 Mbps) · 48.620 / 92.542 / 96.687 | 485 / 671 / 585 · +0,379 [0,268; 0,511], +0,175 [0,016; 0,320] · 5.001 (10,18%, 7,185 Mbps) · 48.620 / 92.542 / 96.687 | MATCH |
| U1 · B + FIFO | 479 / 711 / 564 · +0,472 [0,301; 0,663], +0,299 [0,126; 0,486] · 4.023 (8,19%, 7,345 Mbps) · 48.626 / 93.480 / 97.035 | 479 / 711 / 564 · +0,472 [0,301; 0,663], +0,299 [0,126; 0,486] · 4.023 (8,19%, 7,345 Mbps) · 48.626 / 93.480 / 97.035 | MATCH |
| A + FIFO · remainder U0 / U1 / U2, pp | +3,560 [1,307; 6,753] / +2,660 [0,766; 5,191] / +2,570 [0,690; 5,083] | +3,560 [1,307; 6,753] / +2,660 [0,766; 5,191] / +2,570 [0,690; 5,083] | MATCH |
| A + SMEC-EDF · remainder U0 / U1 / U2, pp | +0,947 [0,238; 1,920] / +0,200 [0,086; 0,323] / +0,063 [0,019; 0,122] | +0,947 [0,238; 1,920] / +0,200 [0,086; 0,323] / +0,063 [0,019; 0,122] | MATCH |

Các CSV giữ tỷ lệ và CI theo arm, cả miss và Q của UE bản sao ở C-load. Với A + FIFO U1, miss good lần lượt là **0,988% / 3,920% / 1,261%**. Với A + priority và A + round-robin, miss mobile tăng từ **9,79%** lên **10,52%** và **10,18%**. Expired-drop và EDF giảm miss mobile xuống **8,32%** và **8,37%**. [Arm và CI](/home/vantai/papers/r2/p3tr/R14/raw/gpu_arms.csv) · [Externality và remainder](/home/vantai/papers/r2/p3tr/R14/raw/gpu_contrasts.csv) · [Đối chiếu headline](/home/vantai/papers/r2/p3tr/R14/raw/headline_comparisons.csv) · [Đối chiếu từng tile](/home/vantai/papers/r2/p3tr/R14/raw/gpu_tile_comparisons.csv)

## 4. Ba đối chứng

| Claim | P2 | R14 | Nhãn |
|---|---|---|---|
| C-smooth gốc · A + FIFO, U1 | 1.886 arrival qua hạn UL được dời về trước hạn, gỡ 100,0% remainder | 1.886/49.099 arrival qua hạn được dời về trước hạn. Good miss 619/49.105, mobile miss 517/49.109 (1,05%), Q 7,916 Mbps, tổng đúng hạn 97.078, gỡ 100,0% | MATCH |
| C-smooth giữ arrival trễ · A + FIFO, U1 | Chưa chạy biến thể này | Giữ cả 1.886 arrival trễ. Good miss 1.849/49.105 (3,765%), mobile miss 2.991/49.109 (6,09%), Q 7,513 Mbps, tổng đúng hạn 93.374. Gỡ 5,82% [1,90%; 19,66%], còn +2,505 pp [0,632; 5,039] trên C-load | BỔ SUNG |
| C-respace gốc · A + FIFO, U1 | Dời 2.919/49.099 arrival, gỡ 11,3%, còn +2,358 pp | Dời 2.919/49.099, gỡ 11,33%, good miss 1.777/49.105, còn +2,358 pp [0,607; 4,728] | MATCH |
| C-respace · thao tác và load trên tile 0 | 52 frame mobile dời. Paired và C-respace có cùng số arrival và tổng service | 52 frame dời, gồm ID 8 từ 346,000 lên 359,905571 ms. Mỗi arm có 3.216 mobile và 3.216 good, tổng service 95,821710 s trên 120 s, offered load 0,79851425 | MATCH |
| C-load · bằng tải offered trên từng tile | Cùng tải danh định. P2 có số offered theo tile, ghi nhận có thể lệch | Tái tính đúng số P2 ở 864/864 ô. Offered load bằng chính xác ở 0/864 ô. C-load cao hơn paired ở 618 ô và thấp hơn ở 246 ô, chênh C-load − paired từ −0,189 đến +7,660 pp của tải GPU | MATCH số P2, bác bỏ giả định bằng tải thực từng tile |
| C-load · A và B, driving U1 | A có paired/C-load 0,798708 / 0,798633. B có offered load theo arm trong CSV | A có 0,798708 / 0,798633, chênh mỗi tile −0,145 đến +0,090 pp, 8 tile mỗi dấu. B có 0,789101 / 0,798377, C-load cao hơn ở 16/16 tile, từ +0,031 đến +6,672 pp | MATCH |

C-smooth giữ **số job, service draws và offered load 0,798708** ở cả hai biến thể. So với giữ arrival trễ, việc dời các arrival này về trước hạn làm UE good giảm thêm **1.230 miss**, tương đương **2,505 pp** hay **94,18%** remainder gốc (CI 95% **[78,46%; 100,84%]**, tỷ lệ bootstrap có dấu và không cắt ngưỡng). Phép thay đổi trên nhóm frame trễ vừa đổi thời điểm job chiếm GPU vừa đổi khả năng mobile kịp deadline. Do đó con số 94,18% là độ nhạy đối với phép dời nhóm arrival này. Phần chênh phản ánh cả hai cơ chế trong cùng can thiệp. [GPU theo arm](/home/vantai/papers/r2/p3tr/R14/raw/gpu_arms.csv) · [CI của hai biến thể](/home/vantai/papers/r2/p3tr/R14/raw/gpu_contrasts.csv) · [Số arrival qua hạn theo tile](/home/vantai/papers/r2/p3tr/R14/raw/moves_by_tile.csv)

Kiểm tay C-respace trên tile 0 với mốc tương đối của tile. Frame 7 đến lúc 345,000 ms. Frame 8 đến lúc 346,000 ms, cách 1,000 ms. Theo quy tắc max, arrival mới của frame 8 là max(346,000, 345,000 + 14,905571) = **359,905571 ms**. Frame 9 đến 386,000 ms, sau 359,905571 + 14,905571 = 374,811142 ms, nên giữ 386,000 ms. Cả ba frame giữ lần lượt 15,140, 15,320 và 15,160 ms service. Tổng work trên cả tile bằng nhau, gồm 47,907140 s mobile và 47,914570 s good. Gap đúng mean vẫn nằm trong tiêu chí burst inclusive. [Mốc từng frame](/home/vantai/papers/r2/p3tr/R14/raw/respace_witness.csv) · [Work theo arm và tile](/home/vantai/papers/r2/p3tr/R14/raw/gpu_by_tile.csv)

Ở cấu hình chính, C-load nhân bản UE good với cùng service draw của good rồi dịch **18,632 ms**. Vì arrival mobile và service demand đã giao của UE mobile khác bản sao, tổng service thực có thể lệch dù số FPS được đặt như nhau. Ví dụ B trên tile 9, U1, ρ = 0,8, mobile paired có 2.679 job đến GPU, bản sao có 3.217 job. C-load đạt 0,799513 còn paired đạt 0,732793. Remainder của B vì vậy cần được đọc cùng sai khác tải thực. [864 ô kiểm offered load](/home/vantai/papers/r2/p3tr/R14/raw/cload_by_tile.csv)

## 5. Nguồn burst

Burst là nhóm không chồng lấn có ít nhất hai arrival mobile trong **14,905571 ms** từ onset, tính cả biên. Nhãn gap dùng khoảng heavy PDO bằng 0 kéo dài ít nhất 50 ms, kết thúc chậm nhất khi frame đầu hoàn tất UL và có tick rỗng từ release của frame đó trở đi. Nhãn held-high dùng base >100 ms ở U0. Với U1, high splice và base động cao được đếm riêng. R14 khớp **32/32** tổ hợp tile × model và **3.231/3.231** sự kiện. [Số đếm theo tile](/home/vantai/papers/r2/p3tr/R14/raw/burst_by_tile.csv) · [So sánh từng sự kiện](/home/vantai/papers/r2/p3tr/R14/raw/burst_event_comparisons.csv)

Mười mẫu neither lấy không hoàn lại từ 1.964 sự kiện U0/U1 bằng Python Random seed **20261214**. Với mỗi mẫu, ba số R14 lần lượt là khoảng từ arrival mobile liền trước đến onset, khoảng heavy không PDO dài nhất từ release của frame đầu tới onset (ms), và số frame cũ chưa giao tại release của frame đầu.

| Claim | P2 | R14 | Nhãn |
|---|---|---|---|
| U0 · burst / gap / held-high / cả hai / neither | 1.556 / 638 / 0 / 0 / 918 | 1.556 / 638 / 0 / 0 / 918. Gap 41,00% [20,53%; 59,48%] | MATCH |
| U1 · burst / gap / held-high / cả hai / neither | 1.675 / 629 / 0 / 0 / 1.046 | 1.675 / 629 / 0 / 0 / 1.046. Gap 37,55% [17,46%; 56,06%] | MATCH |
| Base >100 ms tại burst · U0 và U1 | High splice 0/0. U1 dynamic high ở byte đầu/cuối 7/8 | High splice 0/0. U1 dynamic high ở byte đầu/cuối 7/8. U0 có 11.824 epoch mobile, max base 81 ms | MATCH |
| U0 · tile 6 · frame 1456 | neither | 55 ms / 23 ms / 1 frame | MATCH |
| U0 · tile 10 · frame 761 | neither | 10 ms / 9 ms / 6 frame | MATCH |
| U0 · tile 14 · frame 961 | neither | 81 ms / 48 ms / 0 frame, frame đầu có 14.000 B light | MATCH |
| U0 · tile 6 · frame 254 | neither | 109 ms / 24 ms / 0 frame, frame đầu có 14.000 B light | MATCH |
| U1 · tile 14 · frame 1468 | neither | 60 ms / 24 ms / 0 frame, frame đầu có 12.600 B light | MATCH |
| U0 · tile 5 · frame 603 | neither | 65 ms / 35 ms / 0 frame | MATCH |
| U0 · tile 9 · frame 2828 | neither | 71 ms / 49 ms / 1 frame | MATCH |
| U0 · tile 7 · frame 1980 | neither | 63 ms / 23 ms / 1 frame | MATCH |
| U1 · tile 14 · frame 1848 | neither | 54 ms / 26 ms / 1 frame | MATCH |
| U1 · tile 8 · frame 559 | neither | 50 ms / 24 ms / 0 frame | MATCH |

Trong mẫu, hai frame của mỗi burst phát cách nhau **37–38 ms** và đến cách nhau **1–13 ms**. Có **5/10** burst với frame cũ chưa giao ở release của frame đầu, gồm tile 10 có 6 frame đang chờ và 25 heavy PDO trong 10 ms trước onset. Ba burst có byte light ở frame đầu. Tất cả mười ca đều có đoạn heavy rỗng ngắn hơn 50 ms trong cửa sổ đã kiểm. Nhãn neither cho biết hai điều kiện gắn cờ vắng mặt. Mẫu cho thấy arrival vẫn có thể dồn sau đoạn rỗng ngắn, tích hàng và splice light, với các cơ chế có thể đồng thời xuất hiện. [Mẫu neither và PDO trước onset](/home/vantai/papers/r2/p3tr/R14/raw/neither_sample.csv) · [CI và số đếm gộp](/home/vantai/papers/r2/p3tr/R14/raw/burst_summary.csv)

Hai epoch R11 nêu xuất phát từ **cùng recording driving**. Release mở epoch N100 tại **309.133 ms** (base 392 ms) và R4-proxy+B tại **335.866 ms** (263 ms) đều nằm trong **tile 2 của P2**, đoạn 240.000–360.000 ms. Cả hai base cao vẫn xuất hiện khi nội suy probe tại đúng timestamp đó. Quanh hai mốc, send-all U0 của P2 đang dùng epoch mở tại **308.342 ms (31 ms)** và **326.415 ms (46 ms)**. Khác biệt là lịch và thời điểm mở epoch, với R11 Part A chạy 30 FPS liên tục còn P2 Part B chạy 26,836 FPS, riêng từng tile và có phase. Kiểm thêm ngay trên lượt chạy toàn trace của R11, A-online có **0/54.966** frame dùng base >100 ms (max 30 ms), N100 có **22.623/54.966** và R4-proxy+B có **44.900/54.966**. Tất cả **44.900** frame R4-proxy+B trong nhóm base cao đều không có UL delivery để vào mẫu burst. Dữ liệu này cho thấy các epoch dài của hai policy R11 là hiện tượng có thật trong replay đã chạy, còn mẫu burst P2 send-all có lịch admission và splice khác. [Epoch R11 §3](../R11/REVIEW.md#3-vì-sao-các-lịch-cố-giữ-rung-cao-mất-frame) · [Đối chiếu đúng timestamp](/home/vantai/papers/r2/p3tr/R14/raw/epoch_witness.csv) · [Đếm trên raw full-trace R11](/home/vantai/papers/r2/p3tr/R14/raw/r11_epoch_context.csv) · [Epoch P2 theo tile](/home/vantai/papers/r2/p3tr/R14/raw/epochs_by_tile.csv)

## 6. Kết luận

| Claim | P2 | R14 | Nhãn |
|---|---|---|---|
| Remainder tồn tại khi thay cơ chế epoch. Một quy tắc đơn giản giảm phần lớn remainder ở driving ρ = 0,8 | U0/U1/U2 A + FIFO còn +3,560/+2,660/+2,570 pp. Các escape U1 đưa remainder về khoảng 0,2–0,3 pp | Khớp cả ba remainder và CI. B + FIFO còn +0,299 pp. Bốn server escape cho +0,175 đến +0,200 pp, tức giảm khoảng 89–93% remainder theo điểm ước lượng khi tính cả B. C-smooth giữ arrival trễ chỉ gỡ 5,82% | MATCH về kết quả trong replay, cần thu hẹp diễn giải về cơ chế |

P2 ủng hộ rằng **remainder của send-all + FIFO vẫn dương khi bỏ giữ base cố định theo epoch** trong driving replay ở ρ = 0,8. U1 còn dùng splice của U0, và U2 thay bằng lịch heavy từ đầu với một base đầu kỳ. Bằng chứng hiện tại chỉ ra rằng base giữ theo epoch không đủ để giải thích toàn bộ hiệu ứng. Drop-stale hoặc một trong bốn lịch server đơn giản giảm phần lớn remainder U1, còn **+0,175–0,299 pp**. Priority và round-robin đổi lại bằng miss mobile cao hơn, còn khi dùng B, C-load cao tải hơn paired trên mọi tile của cấu hình này. **Điểm cần sửa nhất trong P2 là cách đặt kết quả “C-smooth gỡ 100%” ở headline.** Khi giữ nguyên 1.886 arrival UL vốn đã trễ, cải thiện giảm còn **5,82%**, trong khi phép giãn gap C-respace gỡ **11,33%**. Nên mô tả C-smooth là phép thay cả lịch arrival và thời gian UL theo deadline. Tỷ trọng nhân quả riêng của burst, outage vật lý và độ khái quát qua recording mới vẫn chưa được xác nhận.

**Phép đo tiếp theo duy nhất.** Trên nhiều phiên driving độc lập, đo đồng bộ release, trạng thái grant/backlog UL, GPU enqueue/start/end và deadline của hai UE, rồi A/B phát lại nguyên tập job đã giao bằng hai lịch enqueue original và giãn gap, giữ trạng thái UL đến sau deadline, service demand và deadline. Dùng miss good ghép theo phiên để ước lượng phần riêng do dạng arrival.

## Tái lập và thời gian

Chạy local từ thư mục mã R14. Các lệnh Python dùng `python3 -I -B` với `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1`. Mỗi script dùng một tiến trình tính, tối đa ba bước độc lập chạy đồng thời. CPU-s bằng user + sys. Tổng wall-s dưới đây cộng thời gian từng bước, kể cả khi các bước chạy đồng thời.

| Lệnh thực tế | CPU-s | Wall-s | Kết quả |
|---|---:|---:|---|
| `bash integrity.sh` | 1,02 | 1,22 | PASS, 5 manifest |
| `python3 -I -B test_review.py` lần đầu và lần có test đọc DL gốc | 0,33 | 0,34 | PASS, 6 tests mỗi lượt |
| `python3 -I -B review.py ul` lần đầu | 0,29 | 0,30 | FAIL, `IndexError: tuple index out of range` |
| `python3 -I -B review.py burst` lần đầu | 0,64 | 0,64 | FAIL, `IndexError: tuple index out of range` |
| `python3 -I -B review.py gpu` lần đầu | 45,26 | 45,27 | FAIL đối chiếu, `GPU aggregate comparisons: Counter({'MISMATCH': 871, 'MATCH': 345})` |
| `python3 -I -B review.py ul` sau sửa | 1,09 | 1,10 | PASS, 16.320 frame |
| `python3 -I -B review.py burst` sau sửa | 2,97 | 2,98 | PASS, 3.231 burst |
| `python3 -I -B review.py gpu` sau sửa | 47,11 | 47,12 | PASS, khớp 9.408 giá trị theo tile và 1.216 giá trị gộp |

Chuỗi dùng kết quả cuối gồm **52,37 CPU-s / 52,60 wall-s**. Tất cả lượt tính và kiểm có log thời gian, kể cả lượt lỗi, cộng **98,71 CPU-s / 98,97 wall-s**. Hai lỗi UL và burst do dùng index 11 cho cột thứ 11 của tuple. Lượt GPU đầu đưa timestamp DL theo ms vào hàm đọc µs. Sau sửa, test kiểm hai timestamp DL thật và kết quả GPU khớp. Raw và log của lượt GPU sai được giữ riêng. Khi dò tệp, shell báo `rg: command not found`, sau đó dùng `find` và `grep`. Phép đọc mẫu đầu với `gzip -cd ... | head` báo `gzip: stdout: Broken pipe`; toàn bộ file gzip được kiểm bằng manifest và đọc lại qua Python trong các bước tương ứng.

Mã, test, log và CSV đều nằm trong lane R14. Báo cáo dùng bảng Markdown. Không tạo biểu đồ. [Mã chính](/home/vantai/papers/r2/p3tr/R14/review.py) · [Scheduler độc lập](/home/vantai/papers/r2/p3tr/R14/audit_gpu.py) · [Test](/home/vantai/papers/r2/p3tr/R14/test_review.py) · [Log](/home/vantai/papers/r2/p3tr/R14/logs) · [Raw CSV](/home/vantai/papers/r2/p3tr/R14/raw) · [Raw lượt lỗi](/home/vantai/papers/r2/p3tr/R14/raw/gpu_attempt1) · [Manifest mã và hiện vật](/home/vantai/papers/r2/p3tr/R14/SHA256SUMS) · [Manifest raw](/home/vantai/papers/r2/p3tr/R14/raw/SHA256SUMS) · [Manifest báo cáo](SHA256SUMS)
