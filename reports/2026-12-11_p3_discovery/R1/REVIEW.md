# R1 · Kiểm độc lập D1 và kiểm mẫu G1

**Người phụ trách Doan Van Tai** · 11/12/2026 · Codex, theo [brief R1](../briefs/R1_review_D1_G1.md). Phạm vi E0–E1 theo câu hỏi dự thảo trong [PLAN.md](../PLAN.md).

## A. D1

`sha256sum -c` đạt **76/76** mục trong `SHA256SUMS`, 0 sai và 0 thiếu. Kiểm thêm 28/28 mục `INPUTS.sha256` và cả hai hash khóa. `python3 -I -B recompute.py` chạy trên laptop, đọc dữ liệu nguồn và SQLite ở chế độ read-only, lặp lại cho cùng stdout. [Mã tái tính](recompute.py) · [Log](recompute.log) · [Cấu hình D1](/home/vantai/papers/r2/p3disc/D1/config.json)

| Claim | Giá trị D1 | R1 tính từ dữ liệu nguồn | Nhãn |
|---|---|---|---|
| SMEC AR Dallas-Busy >100 ms | 8.861/9.012 frame, chuỗi 737 | 8.861/9.012, ID 5.327–6.063. Thiếu ID liền kề cả hai đầu | MATCH |
| Cùng phiên, >200 ms | 8.534/9.012 frame, chuỗi 563 | 8.534/9.012, ID 5.501–6.063. Đầu trái có frame đạt, đầu phải thiếu ID | MATCH |
| SMEC SS Seoul, số công bố 47% | 46,21% ở ≥100 ms | 4.365/9.447 = 46,205144%, thấp hơn 47% khoảng 0,79 pp. Có 49 dòng bằng 100 ms, dùng >100 ms cho 45,686461% | MATCH với D1, MISMATCH với số công bố |
| Wheels AR >200 ms | 120,31× ở +100 ms, 0/5 ca đủ ở clock gốc | 234 ms / 1,945 ms = 120,30848×, 1/5 ở +100 ms, 0/5 ở cả 0 và −100 ms | MATCH |
| Remote Piloting SCReAM | 30 HO, median RRC 0,252 ms, cadence RTT 200 ms | 30 HO, median 0,252500 ms (0,252 khi làm tròn nửa về số chẵn), cadence median 200,000 ms trên 2.130 mẫu RTT sau startup. Tỷ số bổ sung 2.321,53× trên 3/30 ca cũng khớp | MATCH |
| WebRTC Vilnius, nấc RSRP mạnh trừ yếu | −30,65 điểm VMAF gộp, dương khi speed >0 | −30,65058 điểm (400/963 bin). `GPS Speed` >0 cho +2,13144 điểm (369/49 bin), speed =0 cho −1,99933. Nếu “rate” là UL app throughput >0, chênh vẫn −30,65058 | MATCH |
| SMEC AR Nanjing, sm-20 so với no stress | +0,67 pp, CI 95% [−2,87, +3,49] pp | 303/7.357 so với 244/7.081, +0,672686 pp, CI [−2,872728, +3,491878] pp. Seed 20261211, 296/299 draw hợp lệ trên stratum 18 phiên | MATCH |
| Steam AT&T, bitrate và frame drop | 0/189 bước cắt ≥30%, 16/192 s có drop | 0/189 và 16/192, chuỗi drop dài nhất 6 bin 1 s | MATCH |

Mốc 47% ở §2.2/Hình 1. [PDF SMEC](https://www.usenix.org/system/files/nsdi26-zhang-xiao.pdf#page=3)

### Thời điểm khóa và rủi ro artifact

- **Quy tắc ban đầu.** Hash `CHOICES.md` có lúc 08:20:15 (+07), trước ingest 08:24/08:27, log phân tích 08:37 và diagnostics 08:41. Tệp đã ghi lọc dữ liệu thiếu/không hợp lệ, dedup, thresholds, bootstrap, censor và lưới offset Wheels. Kết quả công bố, L1/V1 đã được xem trước. So riêng hai nấc RSRP theo speed và tail overlap là hậu nghiệm, ngoài các giao cố định của sweep. Mốc giờ và hash phản ánh bằng chứng trên máy. [CHOICES](../D1/CHOICES.md) · [Log phân tích đầu](/home/vantai/papers/r2/p3disc/D1/analyze.initial.log) · [Diagnostics](/home/vantai/papers/r2/p3disc/D1/diagnostics.log)
- **Khóa ghép Remote.** Log ban đầu tạo 2.663 event, chưa ghép transport. Nhật ký D1 đã in **30 HO trùng cửa sổ** trong phép dò ±5 s trước khi ghi và hash `CHOICES_REMOTE_JOIN.md` lúc 08:46:08. Khóa này ghi recording đã nhận diện, yêu cầu hai đầu HO trong span, một nhãn flight và đặt RTT >100 ms, queue >50 ms. Log `before_pilot_join` có mtime 08:46:41 vì được sao lưu, nội dung vẫn 2.663 event. Lượt có join giữ ở 08:48 ghi thêm 60 event proxy (30 HO × 2 metric) và lộ lỗi precision, bản sửa 08:49 giữ 2.723 event và dùng duration gốc. Vì vậy khóa ghép **hậu nghiệm đối với việc tìm ra overlap**, **trước kết quả harm có căn mốc trong log**. SQLite flight `1` và CSV `FLY536` được suy ghép qua ngày/Pi/provider/span và tính duy nhất, với hai hệ nhãn khác nhau. [Log D1 dòng 7326](../logs/D1.log#L7326) · [Khóa ghép](../D1/CHOICES_REMOTE_JOIN.md) · [Log trước ghép](/home/vantai/papers/r2/p3disc/D1/analyze.before_pilot_join.log) · [Lượt 08:48](/home/vantai/papers/r2/p3disc/D1/audit_attempts/pilot_duration/verify.log)
- **Clock và mẫu nhỏ.** Offset +100 ms đã nằm trong lưới kiểm trước. Con số 120,31× là kết quả độ nhạy **post hoc**, vì đây là offset duy nhất cho một ca đủ điều kiện. Log và code cho thấy quét cả ba offset, với bằng chứng về việc chọn ca để báo sau khi thấy kết quả. Đoạn bad 234 ms giữ nguyên và chỉ cờ baseline đổi. Ở Remote, cadence 200 ms lớn gấp khoảng 792 lần median báo hiệu 0,2525 ms, mẫu số đo thời gian báo hiệu và phần ghép chỉ có transport. Hai tỷ số đều thiếu bằng chứng về độ dài gián đoạn dịch vụ radio. [CHOICES](../D1/CHOICES.md) · [Kết quả Wheels và Remote](../D1/REPORT.md#4-mẫu-bất-thường-và-sự-kiện-đồng-bộ)
- **Tie, tải và mặc định app.** Seoul nhạy với tie tại 100 ms. Cắt ở ID thiếu cho độ dài quan sát theo frame và phép đổi sang giây dùng FPS danh định. Nấc RSRP/gốc speed, nội dung video và lộ trình gây trộn nhóm Vilnius. Steam theo một controller và bin 1 s, DASH theo một trace BOLA được chọn để minh họa. Cửa sổ fetch dài có thêm cơ hội chứa marker. Các hàng là phép đo hoặc proxy từ trace, với số cell vật lý còn thiếu ở nhiều nguồn. [Kiểm kê D1](../D1/REPORT.md#1-kiểm-kê-và-độ-phủ)

### Đối chiếu đủ 17 dòng CSV với báo cáo

`n` là số phiên, recording, cụm hoặc file theo đúng đơn vị ghi bên dưới. D1-01 và D1-02 cùng một phiên. D1-07, D1-09, D1-13 và D1-17 mỗi kết luận dựa trên một phiên. D1-16 chỉ một file cho mỗi hướng. Các đối chiếu GPU D1-03/04/05/14 mỗi mục giới hạn ở một site, còn D1-05 dùng một regime. Việc đếm lặp qua các cell RAN vật lý chưa xác nhận được từ các mẫu số này. [PHENOMENA.csv](../D1/PHENOMENA.csv) · [REPORT.md](../D1/REPORT.md)

| Dòng | Độ phủ và đối chiếu giá trị, đơn vị, mẫu số | Nhãn R1 |
|---|---|---|
| D1-01 | n=1, §3–4 khớp 737 frame và 8.861/9.012 | likely real, burst theo ID trong trace |
| D1-02 | n=1, §3–4 nêu 563 frame, 94,70% và 9.012 frame. Tử số 8.534 chỉ ghi trực tiếp ở CSV, log R1 xác nhận | likely real, cùng trace D1-01 |
| D1-03 | n=4+4, §3 khớp +40,80 pp, 3.110/7.103 so với 212/7.104 qua bảng QoS và phân rã | likely real trong thí nghiệm stress |
| D1-04 | n=4+5, §4 khớp −9,49 ms từ P95 91,35−100,84, 7.076/8.706 frame theo hai nhóm | unresolved, độ nhạy theo phiên và site |
| D1-05 | n=4, §4 khớp +4,73 ms / 7.081 frame ghép. CI 95% [−12,95, +9,85] ms | unresolved, dấu chưa ổn định |
| D1-06 | n=5+5, §4 khớp 10.506/9.447 frame theo hai site. **+5,17 pp** là hiệu hai tỷ lệ đã làm tròn (9,57−4,40). Từ 1.005/10.506 và 416/9.447 được **+5,16 pp**. Tại 100 ms là −25,85 pp | likely real, đảo hạng mô tả trong hai site |
| D1-07 | n=1 ca đủ, 5 HO qua 2 phiên. §4 khớp 120,31×, một ca đủ ở +100 ms | likely artifact, clock và mẫu số nhỏ |
| D1-08 | n=5 tổng, gần HO chỉ 2 phiên. §5 khớp 0 pp, 15/15 và 454/454 offload | likely artifact, ngưỡng 100 ms bão hòa trên mẫu offload |
| D1-09 | n=1, §3/5 khớp 6 bin 1 s, 16/192 giây drop và 0/189 bước bitrate | likely real trong trace, giới hạn app default |
| D1-10 | n=40 hợp hai nấc (17 mạnh, 26 yếu), §4 khớp −30,65 điểm và 400/963 bin. Số 17 trong đoạn báo cáo là riêng nấc mạnh, CSV dùng hợp hai nhóm | likely artifact nếu đọc như hiệu ứng RSRP, do gộp tốc độ/lộ trình |
| D1-11 | n=6, §4 khớp −10,33 điểm và 7 trigger. **REPORT thiếu số 6 phiên**, có trong event summary. Bốn harm bị censor | unresolved, tiny n và bin 1 s |
| D1-12 | n=18 cụm, §2–3 nêu 2.457 HO, max 4,481 s và P50 1,75 ms. Độ chính xác CSV 4,480632 s và 1,754 ms khớp raw | likely real đối với duration báo hiệu |
| D1-13 | n=1, §3 khớp 9/91 fetch theo nhóm và +1.564 ms suy từ hai median | likely artifact nếu quy độ dài cho stall, do chọn theo marker trong cửa sổ có độ dài khác nhau |
| D1-14 | n=6+4, §5 khớp +0,67 pp và 303/7.357 so với 244/7.081 | likely real là chênh nhỏ trong mẫu, CI theo phiên còn hạn chế |
| D1-15 | n=5, §2 khớp 46,2051% làm tròn thành 46,21%, 4.365/9.447 dòng ở ≥100 ms | unresolved về nguồn gốc sai lệch 47%, kiểm tie vẫn lệch |
| D1-16 | n=2 file, một UL và một DL. §3 khớp +113,02 ms từ 142,25−29,23, mẫu số 300/399 | likely real trong hai file probe, chưa ghép với Dallas-Busy |
| D1-17 | n=1 recording, §4 khớp median của 3 tỷ số là 2.321,53×, 3/30 ca ghép. Median RRC 0,2525 ms và cadence 200 ms | likely artifact, clock/lấy mẫu, mẫu số báo hiệu rất nhỏ và tiny n |

## B. G1

Lấy `random.seed(20261211)` và `random.sample(rows, 10)` trên **31** dòng hiện tượng §1, theo thứ tự xuất hiện trong tệp. Bảng dưới theo thứ tự rút. [KNOWN.md](/home/vantai/papers/r2/p3disc/G1_ws/out/KNOWN.md) · [Log lấy mẫu](recompute.log)

| Dòng G1 | Đối chiếu locator và số | Nhãn |
|---|---|---|
| TC-1 (dòng 66) | QCON §3.2/Hình 4 có hai spike khoảng 595 và 655 s, đỉnh ~2 s, FPS gần 0 và mất khoảng 16 s từ spike đầu để trở về gần 60 FPS theo đồ thị, Hình 1 minh họa hồi bitrate nhiều phút, Bảng 2–3 khớp P01 và Hình 19(a) khớp giảm 18% bitrate. Hai nhánh deadline dùng backup 4G 23% và 8%. Domino §5.1.2/Hình 14 cho điểm sender xuống dưới capacity ở **t≈2,5 s** với cross traffic bắt đầu **t≈0,8 s**, tức trễ khoảng **1,7 s**. Hình 21 khớp 1,8 s. Fezeu §7/Hình 17 khớp ~10 s và 40→15 Mbps. RemoteUAV §4.2.1/Hình 7(a) khớp ~3% GCC và ~1,5% SCReAM dưới 10 FPS trong đô thị. [QCON](https://www.usenix.org/system/files/nsdi26-lee.pdf) · [Domino](https://olivermichel.github.io/doc/domino-imc25.pdf) · [Fezeu v1](https://arxiv.org/html/2507.20438v1#S7) · [RemoteUAV](https://www.nitindermohan.com/documents/2022/pubs/drone_imc.pdf#page=8) | WRONG NUMBER |
| RS-5 (40) | StreamGuard §4.2/§4.3 và §6.2 Hình 10(d) xác nhận QoE 0–100, gain 15–30 điểm ở TCP throughput tương đương trong single-Zoom UL. Enhancement layer bị drop khi chỉ audio/base được ưu tiên, theo §4.2.5. [StreamGuard](https://arxiv.org/html/2604.26223#S6.SS2) | VERIFIED |
| RS-4 (39) | EdgeRIC §7.4/Hình 13(c) nêu khoảng 1/3 số stall trong OTA 30 s, một streamer và một UE tải nền, ngưỡng buffer <2 s. 32,6 và 18,0 ở Bảng 3 là throughput của benchmark khác. [EdgeRIC](https://www.usenix.org/system/files/nsdi24-ko.pdf#page=13) | VERIFIED |
| UL-2 (50) | Teleop5G §5.1/Hình 6–7 khớp 29,2% và 11,4% trong nhóm trượt, 0,487% >100 ms và 17% >45 ms cho H.265/RTSP. Nguồn camera base là MJPEG. ShinVLM §III.C/Hình 2(a) khớp P99 2,0–2,5 s và 13–16% trượt 300 ms cho pose estimation ở RSRP yếu. RemoteDriving §3.2.1/Bảng 3 khớp các P95/max 26,0/499,9 ms và 38,5/398,7 ms. PortGauging §IV.B/Hình 5 có 0,006/0,009/0,004% in trong bài. [Teleop5G](https://arxiv.org/html/2507.20438v1#S5.SS1) · [ShinVLM](https://arxiv.org/html/2611.37337#S3.SS3) · [RemoteDriving](https://doi.org/10.3389/ffutr.2021.801567) · [PortGauging](https://biblio.ugent.be/publication/01J7G66676FN68Z0W5CQNFKDRV) | VERIFIED |
| XL-1 (93) | 15,1/17,7/9,6/7,8% và các mẫu số nằm trong L1 §5, là phân rã theo median. SMEC §7.2–7.3/Hình 11–12, 15–16 có backlog và lọc request trước edge. §7.6.3/Hình 21 có >20 pp ở tải động. ARMA §2.3/Hình 2 phân tách network và compute. [L1](../../2026-12-10_rediscovery/L1_smec/REPORT.md#5-đợt-trượt-trong-log-thương-mại) · [SMEC](https://www.usenix.org/system/files/nsdi26-zhang-xiao.pdf#page=11) · [ARMA](https://doi.org/10.1145/3711875.3729139) | VERIFIED |
| EB-4 (79) | AsyncAR §4.3/Hình 5(a) khớp 5,6–309 s và đối chiếu 3,8–7,1 s. §4.1/Hình 2(b) có outlier 1,4 s ở pha host upload. DOI in trên bản PDF tác giả trỏ sang bài khác, DOI ACM chính thức xác minh bên dưới. [PDF tác giả](https://ece.northeastern.edu/fac-ece/dkoutsonikolas/publications/ems23.pdf#page=5) | VERIFIED |
| HO-1 (58) | RemoteUAV §4.1–4.2/Hình 4, 8–9 khớp 4 s, 900 ms, sớm ~0,5 s và hai dải đạt 300 ms. TARMM §2.2/Hình 4 có RTT từ <50 ms lên >1,5 s. P90 giảm ~35% so với 3GPP ở **§5.6/Hình 21**. Mức **61%** ở phần mở đầu và kết quả freeze ở **§5.6/Hình 22**. §6 mà G1 dẫn là Related Work trong cả v1 và v2. CrossLayer §6.2/Hình 24 khớp ~50% và mốc 20–30 ms. [RemoteUAV](https://www.nitindermohan.com/documents/2022/pubs/drone_imc.pdf#page=9) · [TARMM](https://arxiv.org/html/2604.24501#S5.SS6) · [CrossLayer](https://fangmingliu.github.io/files/5G_Measurement.pdf#page=11) | WRONG LOCATOR |
| EB-1 (76) | Domino §6.1/Hình 21 khớp 280 ms, 2,8 s và 4,6 s. Chưa tìm thấy dải buffer **150–400 ms** hoặc việc vượt 150 ms gần cả cuộc gọi trong bài gốc. Hồ sơ tổng hợp đặt hai ý này trong giả thuyết H-JB. [Domino](https://olivermichel.github.io/doc/domino-imc25.pdf#page=11) · [H-JB](../../2026-12-10_rediscovery/SYNTHESIS_PHASE2.md) | NOT FOUND |
| HO-2 (59) | TokyoRTC §5.2–5.3/Hình 8–9 xác nhận P90 trở lên và mô tả overhead khi ra/vào vùng 5G. Fezeu §6.2/Hình 16 xác nhận tăng delay 56–85%, **15 s là cửa sổ nhận dạng ping-pong**. PortLessons §IV/Bảng I–II khớp 40,47/39,07 ms, Antwerp 27,23/33,35 ms và P95 interruption 109,0 ms ở Zelzate. [TokyoRTC](https://link.springer.com/article/10.1007/s10922-023-09778-5) · [Fezeu v1](https://arxiv.org/html/2507.20438v1#S6.SS2) · [PortLessons](https://biblio.ugent.be/publication/01J7G68P48TNS36CCKJR4ABYHC) | WRONG NUMBER |
| XL-3 (95) | ShinVLM §III.C/Hình 2(b) khớp 62/105 và ~330 ms cho PE, ~300 ms cho VLM-S. §VII/Bảng V khớp 47,1%→1,4% ở MAXN. Trạng thái RRC là suy luận vì modem thiếu field này. [ShinVLM](https://arxiv.org/html/2611.37337) | VERIFIED |

Các bài và venue được viện dẫn trong mẫu đều xác định được qua trang chính thức, metadata hoặc bản PDF. Một số redirect ACM/IEEE bị chặn khi mở trực tiếp. Riêng **EB-4**, DOI đúng là **10.1145/3609395.3610598**. DOI **10.1145/3538394.3546042** trên PDF tác giả có đăng ký nhưng trỏ sang bài về 5G mmWave. Teleop5G và Fezeu v1 là hai bản của cùng công trình. [Crossref AsyncAR](https://api.crossref.org/works/10.1145/3609395.3610598) · [Crossref DOI in nhầm](https://api.crossref.org/works/10.1145/3538394.3546042) · [Hồ sơ IEEE ToN](https://experts.umn.edu/en/publications/teleoperating-autonomous-vehicles-over-commercial-5g-networks-are/) · [Fezeu v1](https://arxiv.org/abs/2507.20438v1)

## Đưa vào danh sách gộp

Giữ các chuỗi Dallas-Busy như hai ngưỡng của **cùng một phiên**, chênh stress mạnh Dallas và stress nhẹ Nanjing theo từng điều kiện đo, đảo hạng SS theo budget với số đã sửa +5,16 pp, phân bố thời gian báo hiệu Remote, bất đối xứng probe UL/DL theo hai file và kết quả Steam theo một recording. Giữ Seoul như chênh lệch tái lập với số công bố. Chỉ dùng Vilnius để minh họa đảo dấu khi phân tầng speed. Để P95 Seoul, P99 Nanjing, NR shock và DASH trong ghi chú khám phá với phạm vi và bất định kèm theo. Loại hai tỷ số Wheels/SCReAM khỏi bằng chứng khuếch đại vật lý. D1 chưa định danh được bottleneck UL trong phiên Dallas-Busy hoặc thời gian mất dịch vụ app do HO.
