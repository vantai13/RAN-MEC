# A1 · Hiệu ứng Paper 3 có chỉ xuất hiện khi nghẽn hoặc có sự cố?

**Người phụ trách Doan Van Tai · 11/12/2026.** Audit hồi cứu có hỗ trợ Codex theo brief A1. Phạm vi 07–11/12 theo INDEX, bổ sung các vòng có kết quả riêng, raw và bản thảo Paper 3. P3-TR dùng T0, T1, K2 và các review được chỉ định. Quy tắc được khóa trước khi trích outcome chi tiết. HANDOFF bắt buộc đã chứa một số kết quả lịch sử. [Brief](../briefs/A1_audit.md) · [INDEX](../../INDEX.md) · [Quy tắc](CHOICES.md) · [SHA-256](CHOICES.sha256)

## Kết luận

**NOT SUPPORTED cho mệnh đề tuyệt đối trên các lần chạy Paper 3.** Tại bốn điểm tải bình thường của mô hình AR đã sửa HARQ, 4 Mbps giảm **1,23–6,07 điểm phần trăm** frame miss so với 8 Mbps. Hai điểm qua SLO 1% theo cả quy tắc điểm và quy tắc bảo thủ của X2. Cả bốn dùng cùng một thao tác đơn giản là hạ tier. **Vế thực địa và sự cần thiết của một hệ thống bổ sung vẫn chưa xác nhận.** [Raw chấm lại](ar_tier_checks.csv) · [X2, dòng 265–272](../../2026-12-11_p3_e2/X2/REPORT.md#các-ca-m1-m2-m3-và-m5)

Hiệu ứng lớn tập trung ở **UL gần/quá vách tải** hoặc **UL có sức phục vụ biến động**. Trong AR sau sửa ở tải UL 0,90 và 1,10, hạ tier giảm **56,05** và **96,26 pp**. Trên trace T-Mobile tín hiệu yếu, tải UL trung bình ở 8 Mbps khoảng **0,863** nhưng **14,724%** cửa sổ 100 ms vẫn thiếu dung lượng, và **9,032%** cửa sổ 1 s vẫn thiếu. Oracle biết trước trace và được hạ tier, còn hơn bỏ stale **8,419 pp** trên cùng recording. [AR](ar_tier_checks.csv) · [T0, dòng 63–85](../../2026-12-11_p3_transient/T0/REPORT.md#frame-replay-fifo) · [Tỷ phần cửa sổ](trace_frequency.csv)

## Hiệu ứng theo lớp

Inventory có **144 dòng stage × họ kịch bản**, cùng **18 mục skip** cho viết, prior, review chỉ tái chấm, hoặc phần ngoài brief. Các dòng lưu câu hỏi, instrument, tải từng tài nguyên, nguồn tham số, transient, đối chứng, oracle, metric gốc, gate và verdict. Các họ lặp có liên hệ, chẳng hạn D3/D3b/X1 dùng chung thiết kế, P5/P6 dùng chung FIFO, một phần SYS4 chấm lại v07. Số đếm là mô tả audit. Các gate về coverage certificate và các phép so điều kiện đo được ghi theo endpoint gốc. [Inventory](inventory.csv) · [Quy tắc](CHOICES.md) · [Log](check.log)

| Lớp | Có ý nghĩa | Dưới ngưỡng hoặc trượt gate | Chưa chấm được | Tổng |
|---|---:|---:|---:|---:|
| N | 4 | 8 | 0 | 12 |
| H | 1 | 0 | 2 | 3 |
| O | 5 | 2 | 0 | 7 |
| F | 8 | 52 | 13 | 73 |
| F+H | 1 | 1 | 0 | 2 |
| F+O | 3 | 2 | 0 | 5 |
| A | 8 | 4 | 2 | 14 |
| U | 0 | 13 | 15 | 28 |

Hợp H/O/F có **18/90** họ vượt ngưỡng, hoặc **18/75** trên các họ chấm được. Bốn điểm N có hiệu ứng đều thuộc AR. Tám đối chứng N còn lại là hai recording stationary-good T0 tại bốn bitrate mỗi trace. Nhãn N của T0 dùng tải UL trung bình, môi trường đứng yên tín hiệu tốt và không có fault được gắn nhãn. Bảng tần suất giữ tỷ phần cửa sổ vượt dung lượng trong chính các recording đó. P3-TR dùng điểm chính 30 FPS, D=100 ms để chấm gap, và giữ độ nhạy theo FPS/deadline ở từng dòng. Mốc 2% của T0 là tiêu chí ổn định tuyệt đối. Ngưỡng trên 1 pp của A1 dùng cho chênh giữa policy. [Inventory, cột class, meaningful, threshold](inventory.csv) · [T0 CHOICES](../../2026-12-11_p3_transient/T0/CHOICES.md)

Trong **110 ô AR D3c** có chấm ghép raw, có **4 N, 48 H, 58 O**. Với tham chiếu H đã sửa HARQ, hạ tier giảm hơn 1 pp ở **4/4 N, 47/48 H, 20/58 O**. Q0 chọn 8 Mbps trong khi chỉ 4 Mbps qua q=1% theo cách chấm bảo thủ ở **2/4 N, 10/48 H, 6/58 O**. Phép tính làm tròn sai số float ở sát biên 0,7 và 1,0. O gồm quá tải UL hoặc GPU, nên hiệu ứng của hạ bitrate phụ thuộc tài nguyên đang nghẽn. Đây là mẫu số bổ sung trong một thiết kế, với cùng ID giữa các biến thể. [CSV kiểm từng ô](ar_tier_checks.csv) · [Log](check.log)

## Phản ví dụ ở N

Bốn điểm AR dùng 30 FPS, deadline E2E 100 ms, **20 phiên × 64 s và 38.400 frame mỗi tier**. Profile inference SMEC SM-20 được dùng cố định, không có sự kiện surge, cutover, handover hay outage được chèn. Site RTT là ngoại sinh, không có bottleneck BH mô hình hóa. Q0 chọn 8 Mbps ở cả bốn điểm. [D3c CHOICES, dòng 7–21](../../2026-12-11_p3_discovery/D3c/CHOICES.md) · [CSV lưu tử số, mẫu số và tải](ar_tier_checks.csv)

| Điểm | Tải UL / DL / GPU của 8 Mbps | Miss 8 Mbps | Miss 4 Mbps | Giảm (pp) | 4 Mbps qua q=1% bảo thủ |
|---|---:|---:|---:|---:|---|
| A030060 | 0,300 / 0,034 / 0,600 | 811/38.400 · 2,112% | 338/38.400 · 0,880% | 1,232 | Có |
| A040060 | 0,400 / 0,134 / 0,600 | 925/38.400 · 2,409% | 340/38.400 · 0,885% | 1,523 | Chưa qua |
| A050060 | 0,500 / 0,234 / 0,600 | 1.470/38.400 · 3,828% | 323/38.400 · 0,841% | 2,987 | Có |
| A060060 | 0,600 / 0,334 / 0,600 | 2.678/38.400 · 6,974% | 349/38.400 · 0,909% | 6,065 | Chưa qua |

Ở A030060, bản cũ có **37,83%** miss tại 8 Mbps. Sau sửa còn **2,112%**, CI 95% **1,95–2,28%** theo phiên. Cận trên của 4 Mbps là **0,9948%**. H+S giữ hai witness bảo thủ ở N. Với q=5% hoặc 10%, cả hai tier của A030060 qua. Chưa có đo cặp 4/8 Mbps trên radio thật ở operating point này và chưa đo chi phí chất lượng của việc giảm tier. [X2, dòng 265–272](../../2026-12-11_p3_e2/X2/REPORT.md#các-ca-m1-m2-m3-và-m5) · [CSV](ar_tier_checks.csv)

Hai quan sát thực địa giữ lại ngoài nhóm N xác định được. Domino T-Mobile 100 MHz có median jitter buffer **412,1 ms**, **16.201/16.611** giây E2E trên 150 ms và jitter frame DL P95 **6,68 ms** trong phép đo đã ghép. Testbed static VC có gain **17,65 pp** của SMEC so baseline non-SMEC mạnh nhất trong bảng. Thiếu offered/capacity đồng bộ để gọi hai ca này là N. Domino còn thiếu can thiệp đối chứng vào jitter buffer. [G0-JB, dòng 9–39](../../2026-12-10_rediscovery/G0_JB/REPORT.md) · [SMEC A, dòng 45–69](../../2026-12-08_ranmec_lever/A_smec/REPORT.md)

## Lối thoát trong H, O và F

Trong **18 họ có hiệu ứng**, **9/14** phép so định lượng được thu hồi ít nhất 70% gap và **5/14** dưới mốc. Hai họ KV-cache có lối thoát có điều kiện và hai họ thiếu đối chứng phù hợp. Với T0, mẫu số là fixed→oracle để đo mức bỏ stale thu hồi headroom. [Inventory, cột escape và escape_ge_70](inventory.csv) · [Log](check.log)

- **LTE quá tải.** Ở 1,1, đúng hạn **78,52% → 99,50%** với EDF-drop và **99,95%** với MPC. EDF-drop thu hồi **97,90%** của gain khả thi, oracle **100%**. Ở 1,2, **67,91% → 91,05%** với EDF-drop, MPC thêm **0 pp**, oracle **95,26%**. EDF-drop thu hồi **100%** gain khả thi hoặc **84,61%** gap oracle. M5 dùng I0 mạnh hơn nên gap ở 1,1 còn **0,59 pp** (99,41% → 100%) và ở 1,2 còn **4,13 pp** (89,28% → 93,41%), với I1 và I2 cùng điểm. Ở 1,2, protected đạt **8.261/8.261** và rival **2.173/2.909** với I1/I2. Trong M9 control ở 1,1, pacing đưa protected met **98 → 132/160** so **135/160** của I1 tốt nhất, tức **91,89%**. Competitor met giảm **470 → 458/644** trong phép so pacing cùng scheduler. [P3-math M1, dòng 77–92](../../2026-12-08_p3_math/M1_model/results/REPORT.md) · [M5, dòng 37–58](../../2026-12-08_p3_math/M5_v2/REPORT.md) · [M9, dòng 34](../../2026-12-08_p3_math/REPORT_part2.md)
- **AR gần vách UL.** AR090 8 Mbps miss **349.742/614.400 (56,924%)**, 4 Mbps miss **5.384/614.400 (0,876%)**. AR110 là **298.457/307.200 (97,154%)** và **2.754/307.200 (0,896%)**. Tier thấp bằng oracle chọn tier ở q=1% ở hai điểm. Q1 thêm hàng đợi radio giảm lỗi quyết định **25 → 10/147** ở D3c và **40 → 30/1.024** ở Sobol tại q=5%, mức thu hồi lỗi **60%** và **25%** trên endpoint quyết định. [Raw AR](ar_tier_checks.csv) · [E2, dòng 62–77](../../2026-12-11_p3_e2/REPORT.md)
- **T0 T-Mobile.** Weak 8 Mbps có **5.760 → 2.403 → 153/26.726** miss theo fixed, drop và oracle. Drop thu hồi **59,87%** gap. Tại weak 4 Mbps, drop thu hồi **34,46%**; driving 15 Mbps **35,00%**. Weak 15 Mbps có **99,989% → 99,065% → 0,572%** miss, drop lấy **0,93%** headroom. Fixed 4 Mbps kéo còn **6,020%**, thu hồi **94,52%** gap tới oracle trần 15 Mbps tính trên miss với tier thấp hơn. Khi lái xe ở 8 Mbps, drop giảm **0,418 pp**, oracle hơn fixed **2,221 pp**. [T0, dòng 63–85, 111–123](../../2026-12-11_p3_transient/T0/REPORT.md) · [Inventory T0](inventory.csv)
- **Handover và bảo trì.** Trên 25 cell long-copy, static S_WAIT_P đạt **69,17** frame/event, M_HOLD **67,94**, incumbent cũ **59,70**, oracle **72,00**. Static lấy **76,99%** gap incumbent cũ→oracle. Ở CarMap v5b, cấu hình công bố chọn hậu kiểm chỉ lấy **23,42%**. Trong mô hình KV-cache, ở lại đạt **21.600/21.600** lượt UE sourced khi detour giả định **5–15 ms**. Trong SYS5, oracle và baseline cùng **30/72** đạt SLA, nên không có gap SLA. [Loop R3, dòng 19–51](../../2026-12-08_p3_loop/ROUND_3.md) · [Ladder v5b, dòng 16–47](../../2026-12-09_p3_restart/ladder/REPORT_FIX4B.md) · [KV-cache, dòng 5–23, 43–58](../../2026-12-09_p3_restart/E_premise/REPORT.md) · [SYS5, dòng 11–25](../../2026-12-08_huong3_sys5/SYS5_REPORT.md)

## Artifact và hiệu ứng còn lại

- **ns-3 RR bỏ PRB và không xét buffer.** Review v07 ghi “Stock RR dùng 48/50 PRB do chia nguyên 50/3.” Tái dựng slot ở 4 gói/ms với rival ổn định, stock đạt **3.620/4.980**, lending **4.980/4.980** và RR sửa đạt **4.980/4.980**. Ở rate 5, stock **2.427/5.940**, lending và RR sửa cùng **5.940/5.940**. Với rival burst, RR sửa và lending cùng **5.750/5.940** protected ở rate 5. Gain native được giữ, vì không có cặp re-run native sửa cả hai yếu tố trên mọi panel. Ledger v07 xác nhận receiver và expiry đều **159/324** episode đạt, miss **21.969/69.984** và **21.978/69.984**, chênh **0,01286 pp**. [Audit, dòng 25–35](../../2026-12-08_ranmec_lever/AUDIT_paper3/AUDIT_REPORT.md) · [Tái dựng, dòng 46–75](../../2026-12-08_p3_math/M1_model/results/REPORT.md) · [Ledger v07](/home/vantai/RAN-MEC/paper_v07/long_system_v07/ledger/receiver_rows.tex:2)
- **HARQ ở slot S.** Review G2 ghi “it is dropped” khi giữ PRB cũ và TB không vừa slot có 4 UL symbols. A030060 giảm mất UL **14.034 → 2/38.400**. Hai flip quality S0599/S0959 ở tải GPU **1,079** biến mất. AR110 và phần chênh tier nhỏ hơn ở N còn lại. [G2, dòng 5–8](../../2026-12-11_p3_e2/G2/CLAUDE_CHECK.md) · [E2, dòng 45–60](../../2026-12-11_p3_e2/REPORT.md)
- **Clock, baseline và capture.** S0798 co từ **5,286 xuống 0,565 frame/s** khi dài phiên **4 → 64 s**. R2A đính chính “Phần lớn gain 6,4 tới 19,9 frame […] là do luật chọn này.” B2 sẵn có đạt **+13,18** so **+13,0 frame/event** của M_SAFE, với trade-off competitor khoảng **1 pp**. M10 có **2/592** cờ H_fixed đều do control G1 bất khả thi theo release clock và **0/592** H_switch. G4 còn tối đa **0,67 frame/event** ở arrival clock, dưới gate riêng. D2 sửa ghép RNTI ở Amarisoft 0421, gap **1.713,9 s** về **0 UL** và tối đa **0,1 s DL**. [D3b, dòng 78–89](../../2026-12-11_p3_discovery/D3b/REPORT.md) · [R2A, dòng 63–64](../../2026-12-08_p3_loop/ROUND_2.md) · [M10, dòng 26–45](../../2026-12-08_p3_math/REPORT_part2.md) · [D2, dòng 96–108](../../2026-12-11_p3_discovery/D2/REPORT.md)

## Tần suất trong dữ liệu thật

Các release có exposure khác nhau. Mỗi tỷ phần dưới đây ghi đúng đại lượng quan sát được. [CSV tần suất](trace_frequency.csv) · [K2 và review](../../2026-12-11_p3_transient/R10/REVIEW.md)

| Nguồn | Tỷ phần hoặc tần suất quan sát | Coverage và giấy phép |
|---|---|---|
| CellReplay T0 | 8 Mbps, W=100 ms. T-Mobile weak: H **76,950%**, >1 **14,724% (131.593/893.743)**. Driving: H **0,862%**, >1 **4,207% (82.627/1.964.014)**. Stationary-good T-Mobile: H **0,0048%**, >1 **0,125% (1.425/1.138.647)**. Ba trace Verizon >1 **0,001–0,002%**. W=1 s: weak H **87,351%**, >1 **9,032%**; driving H **1,415%**, >1 **2,173%**. | Một recording mỗi operator × regime. Tải UL được chèn và tỷ phần tính theo cửa sổ trượt. Tỷ phần F của quần thể không truy hồi được vì trace chọn theo regime. Trần 15 Mbps weak có **99,008%** cửa sổ 100 ms thiếu dung lượng. Repo GPL-3.0, giấy phép riêng ZIP chưa xác nhận. [T0, dòng 17–44](../../2026-12-11_p3_transient/T0/REPORT.md) · [CSV](trace_frequency.csv) |
| SMEC logs | Hai phiên Dallas busy trong **129** phiên E2E có chủ đích (**1,55%** danh mục). AR busy **8.861/9.012** và SS **3.983/3.983** trễ 100 ms. | H/O/F thực tế chưa truy hồi được vì thiếu capacity và clock frame–RAN–GPU. Stress là điều kiện thí nghiệm. Repo Apache 2.0, điều khoản riêng của tệp measurement chưa xác nhận. [D1, dòng 35–58](../../2026-12-11_p3_discovery/D1/REPORT.md) · [LICENSE](/home/vantai/papers/r2/ranmec/smec_full/LICENSE:1) |
| Domino | FDD 15 MHz có GCC thấp trên 30 s ở **7/8** phiên mỗi hướng. TDD 100 MHz **0/6 DL**, **2/6 UL**. Proxy DCI sau haircut 50% thiếu mốc bitrate tĩnh **25/2.887 s DL**, **204/2.897 s UL**. | H/O/F vật lý chưa truy hồi được. T1 thiếu byte log **7.083/15.549 s** held-out, vượt TBS capture không xác định overload. Domino PDC CC BY 4.0, mã mẫu repo MIT. [D2, dòng 98](../../2026-12-11_p3_discovery/D2/REPORT.md) · [G0, dòng 22–26](../../2026-12-10_rediscovery/G0/REPORT.md) · [T1, dòng 52–56](../../2026-12-11_p3_transient/T1/REPORT.md) · [PDC README](/home/vantai/papers/r2/rediscovery/datasets/G0P_Domino_PDC/Domino-IMC-Data_readme.txt:44) |
| Real-Time Uplink / Lithuania | **53/2.392 s (2,216%)** giảm throughput ≥50% so giây liền trước, CI 95% **0,919–3,833%**. LTE **22/2.321**, NR **19/2.386** cặp đổi PCI. | Cùng 40 phiên Vilnius, tính một lần. Thiếu capacity bão hòa và RRC start/end nên các đếm là proxy. PDF IEEE Access CC BY 4.0, giấy phép CSV chưa xác nhận. [T0, dòng 19–23, 149–155](../../2026-12-11_p3_transient/T0/REPORT.md) |
| Remote Piloting | Ground **331/898,5 modem-phút**, **0,368 HO/phút**. Aerial **2.126/683,4**, **3,111 HO/phút**. Hợp các khoảng RRC theo modem và site-day, **4,271 s/53.910 s (0,00792%)** ground và **31,595 s/41.002 s (0,07706%)** aerial. | F đo theo mốc RRC, thiếu thời gian video bị ảnh hưởng và cặp capacity/app arrival để tính H/O. CI tần suất ground **0,109–0,996**, aerial **1,720–5,787 HO/phút**, lấy mẫu theo site-day. Release CC BY 4.0. [T0, dòng 157–184](../../2026-12-11_p3_transient/T0/REPORT.md) · [CSV tính lại](trace_frequency.csv) |

## Hệ quả cho việc chọn kịch bản

Giữ cùng ứng dụng và deadline khi thay đổi operating point. Đối chiếu N đo đủ tài nguyên, H gần vách có capacity dao động, O bền và F có mốc sự kiện. Giữ đối chứng đơn giản và báo chất lượng bị mất khi hạ tier. Với LTE v07, benchmark RBG cũ chưa đại diện triển khai. Với T0, phần cần phân biệt là replay headroom và frame trễ trên cùng phiên có offered UL, service bão hòa và timestamp frame. Prevalence đồng thời UL/DL/BH/GPU chưa truy hồi được từ các release đã dùng.

[Hình](effect_vs_load.png) và [CSV hình](effect_vs_load.csv) có **40/144** điểm. Hai panel lần lượt dùng pp miss và frame/event. CSV giữ metric gốc của mọi họ, kể cả khi thiếu max load/capacity ghép đúng phạm vi hoặc endpoint có đơn vị khác. Đường chấm biểu thị ngưỡng mặc định. Một số stage có gate riêng ghi trong inventory. Trục pp dùng symlog để hiển thị các điểm gần 0 và các điểm lớn.

## Kiểm chứng và tái lập

Chấm raw trên workspace local bằng Python isolated, không chạy lại simulator. Kiểm locator ban đầu bắt số dòng vượt độ dài file, và một lỗi dấu phân cách khi bổ sung nguồn. Cả hai đã sửa và chấm lại. Log cuối PASS đối chiếu locator, cỡ cohort, oracle không thua fixed/drop, đếm shortfall PDO và kiểm từng cặp tier AR. Timing lưu CPU-s và wall time. [Mã tính](/home/vantai/papers/r2/p3audit/A1/build_audit.py) · [Bảng trích nguồn](/home/vantai/papers/r2/p3audit/A1/panels.psv) · [Log](check.log) · [Timing](timing.log) · [Manifest](SHA256SUMS)

    MPLCONFIGDIR=/home/vantai/papers/r2/p3audit/A1/mpl OPENBLAS_NUM_THREADS=1 /usr/bin/time -f 'user_cpu_s=%U system_cpu_s=%S wall_s=%e exit=%x' -o A1/timing.log python3 -I -B /home/vantai/papers/r2/p3audit/A1/build_audit.py > A1/check.log 2>&1
    sha256sum -c A1/CHOICES.sha256
    sha256sum -c A1/SHA256SUMS

## Ba câu hỏi đọc lại

1. Vì sao tải dưới 0,7 vẫn có thể đổi tier đạt SLO trong bốn ô AR, và điểm nào qua cách chấm bảo thủ?
2. Trong trace T-Mobile weak, fixed, drop stale và oracle khác nhau bao nhiêu ở 8 Mbps, và giảm tier thay đổi đối chứng chất lượng thế nào?
3. Dataset nào đo được thời gian thiếu dung lượng ở một mức tải giả định, và dataset nào trực tiếp cho thời lượng RRC handover?
