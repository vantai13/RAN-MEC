# X1 · Ảnh hưởng của HARQ và bỏ request quá hạn lên tham chiếu R-slot

**Người phụ trách** Doan Van Tai. Codex triển khai và báo cáo ngày 11/12/2026 theo [brief X1](../briefs/X1_reference_v2.md) và [CHOICES](CHOICES.md). Bằng chứng E2 khám phá trên chính các regime và seed đã chọn ở discovery. Phiếu bài toán giai đoạn đang UNCONFIRMED. R6 kiểm độc lập trước khi dùng kết quả làm claim.

## 1. Đã chạy và độ phủ

V0 là R-slot gốc. H dùng 16 process UL và 8 process DL, phát lại thích nghi theo MCS với tối đa 4 retry và BLER Bernoulli 0,1 mỗi lượt. S giữ FIFO, bỏ frame đã quá deadline lúc dequeue. H+S bật cả hai. Hai ô XR của D3c chấm PDB 10 ms từ gNB tới UE. Sobol 16 s giữ ngân sách và clock của D3b để ghép cặp. [TS 38.331 §6.3.2](https://www.etsi.org/deliver/etsi_ts/138300_138399/138331/17.01.00_60/ts_138331v170100p.pdf) · [Triton Queue Policy](https://docs.nvidia.com/deeplearning/triton-inference-server/archives/triton-inference-server-2440/user-guide/docs/user_guide/model_configuration.html#queue-policy)

- Grid 64 s gồm 147/288 ô khả thi mỗi biến thể H và H+S, chia thành 88 AR lưới thô, 22 AR lưới mịn, 33 gaming thô, 2 gaming mịn và 2 XR. Giữ 141 ô gpu_below_floor trong bảng regime. V0 dùng lại toàn bộ đầu ra D3c. S có ba ô witness AR110, AR094 và A030060.
- Flip có 2 ca × 3 độ dài × 6 mức tải gồm gốc × 4 biến thể = 144 panel. Độ nhạy H3/H3+S và S_pred/H+S_pred có 24 panel flip ở tải gốc và 24 panel witness ngoài flip. Sobol 16 s H đủ 1.024/1.024 ID, kể cả các ID đã dùng ở witness và flip.
- Bảng hợp nhất có 10.752 dòng arm, 2.688 panel đã chấm và 20.472 tương phản ghép seed. Mỗi panel có bốn arm near/far và low/high. Cohort sau warm-up 1 s, drain tối đa 5 s. CI 95% danh nghĩa ghép phiên, 600 lượt bootstrap như D3c. Phần trăm miss tuyệt đối dùng Wilson guard. Regret dùng đúng objective D3c theo frame đúng hạn mỗi giây.

## 2. Kết quả theo ứng viên

- **M1 giữ và tăng ở hai witness.** Tại AR110, H tăng regret 7,739 frame/s [7,524, 7,982]. Near 4 Mbps đạt 29,73 frame/s, còn 8 Mbps ở ρ_UL 1,10 đạt 0,85 frame/s. Ở toàn lưới AR, số ô regret dương giảm từ 56 xuống 28 giữa V0 và H. Ở arm 8 Mbps, 296.081/307.200 frame trễ ngay trên UL và 13 frame mất UL. H tập trung hiệu ứng ở ít ô hơn.
- **M2 mất flip tại tải gốc.** H và S riêng lẻ đều chuyển chênh 64 s sang dương ở cả hai ca. S cho hiệu ứng lớn hơn H. Dấu dưới H, S và H+S dương trong cả 90/90 tổ hợp ca, tải và thời lượng của lát đã khoá. V0 có 29/30 dương, ô còn lại chưa phân giải. Tải gốc là ρ_GPU 1,079 ở cả hai ca, cao hơn mốc 1,05 của lát.
- **M3 giữ.** Gate báo 100% miss ở S0583 near 4 Mbps, trong khi tỷ lệ đo sau H+S là 2,04% ở 4 s và 2,30% ở 16 s. H giảm miss mạnh hơn S trong cả hai cửa sổ xét cặp so V0, làm tăng tính bi quan của gate.
- **M5 co mạnh do H.** Miss 37,83% xuống 2,11%, tương đương −35,72 pp [−36,19, −35,22]. UL loss giảm từ 14.034 xuống 2 trên 38.400 frame. Bật riêng S giữ nguyên tổng miss của V0.
- **Site regret tại AR094 mất dưới H và trở lại dưới S.** Cực đại cả lưới H nằm ở A060060 với 0,130 frame/s. H+S đạt cực đại 0,285 frame/s ở A080060.

### M1 · Quality regret tại AR110 và S0331

| Ô | Variant | Phiên | M-common → R-slot | FPS đúng hạn thấp / cao | Regret frame/s | Δ regret so V0 | So với V0 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| AR110 | V0 | 160 | near_high → near_low | 23,08 / 1,94 | 21,138 [20,857, 21,396] | — | mốc |
| AR110 | H | 160 | near_high → near_low | 29,73 / 0,85 | 28,877 [28,741, 29,024] | 7,739 [7,524, 7,982] | giữ, tăng |
| AR110 | S | 160 | near_high → near_low | 23,08 / 1,96 | 21,123 [20,841, 21,377] | -0,015 [-0,019, -0,011] | co lại |
| AR110 | H+S | 160 | near_high → near_low | 29,73 / 0,91 | 28,825 [28,682, 28,976] | 7,687 [7,478, 7,932] | giữ, tăng |
| S0331 | V0 | 160 | near_high → near_low | 17,19 / 0,00 | 17,187 [17,064, 17,323] | — | mốc |
| S0331 | H | 160 | near_high → near_low | 25,91 / 0,00 | 25,914 [25,624, 26,217] | 8,727 [8,447, 8,998] | giữ, tăng |
| S0331 | S | 160 | near_high → near_low | 17,19 / 0,00 | 17,187 [17,064, 17,323] | 0,000 [0,000, 0,000] | giữ |
| S0331 | H+S | 160 | near_high → near_low | 25,95 / 0,00 | 25,948 [25,661, 26,247] | 8,761 [8,483, 9,035] | giữ, tăng |

Trong 110 ô AR thô và mịn, H có 28 regret dương theo điểm và 28 có CI dưới lớn hơn 0. Các điểm dương trải từ ρ_UL 0,300 đến 1,100.

| ρ_UL near/high | Ô khả thi | Regret dương | CI dưới >0 |
| --- | --- | --- | --- |
| <0,7 | 43 | 8 | 8 |
| 0,7–<0,9 | 16 | 4 | 4 |
| 0,9–1,0 | 22 | 10 | 10 |
| >1,0 | 29 | 6 | 6 |

Bản đồ trên lưới thô và chi tiết cả hai đường mịn trong CSV. Các ô ở từng dải ρ_UL chỉ định nơi đã quan sát, độ phủ dưới điểm thấp nhất còn bỏ ngỏ. [Bản đồ H](quality_map_H.pdf) · [Bảng theo ô](/home/vantai/papers/r2/p3e2/X1/results/regret_v2.csv)

### M2 · Đảo chiều 4−8 Mbps theo độ dài và tải GPU

Giá trị là chênh lệch FPS đúng hạn chia cho 30 FPS danh định, tính bằng pp. Dấu dương nghiêng về 4 Mbps. Ký hiệu ? cho CI phủ 0.

Số seed 4/16/64 s là 640/160/40 cho S0599 và 640/160/40 cho S0959.

| Ca | Variant | 4 s | 16 s | 64 s | Flip 4→64 s |
| --- | --- | --- | --- | --- | --- |
| S0599 | V0 | 6,59 [5,37, 7,96] | 2,57 [1,16, 4,11] | -2,83 [-4,53, -1,08] | giữ |
| S0599 | H | 6,68 [5,76, 7,68] | 2,69 [2,03, 3,53] | 0,61 [0,26, 1,09] | biến mất trong panel |
| S0599 | S | 19,89 [18,78, 20,91] | 21,20 [20,15, 22,33] | 21,47 [20,02, 22,87] | biến mất trong panel |
| S0599 | H+S | 25,40 [24,01, 26,82] | 29,15 [27,68, 30,61] | 31,04 [29,07, 32,89] | biến mất trong panel |
| S0959 | V0 | 3,16 [2,07, 4,47] | 0,25 [-1,19, 1,68] | -5,46 [-7,28, -3,58] | giữ |
| S0959 | H | 5,33 [4,58, 6,13] | 1,67 [1,21, 2,20] | 0,69 [0,35, 1,11] | biến mất trong panel |
| S0959 | S | 17,57 [16,50, 18,69] | 21,30 [19,85, 22,79] | 21,15 [19,79, 22,63] | biến mất trong panel |
| S0959 | H+S | 17,82 [16,54, 19,01] | 22,10 [20,27, 23,79] | 22,28 [20,67, 23,88] | biến mất trong panel |

| Ca | Variant | Δ chênh 64 s so V0, pp | Frame qua UL thấp / cao | Chờ GPU thấp / cao, ms | GPU drop thấp / cao |
| --- | --- | --- | --- | --- | --- |
| S0599 | V0 | — | 62129 / 53111 | 294,64 / 98,30 | 0 / 0 |
| S0599 | H | 3,44 [1,69, 5,27] | 76796 / 76797 | 2731,53 / 2651,93 | 0 / 0 |
| S0599 | S | 24,30 [22,82, 25,76] | 62129 / 53111 | 40,47 / 25,31 | 8344 / 18191 |
| S0599 | H+S | 33,88 [32,24, 35,45] | 76796 / 76797 | 51,08 / 26,33 | 15596 / 46952 |
| S0959 | V0 | — | 66202 / 55326 | 710,52 / 199,72 | 0 / 0 |
| S0959 | H | 6,15 [4,44, 7,78] | 76793 / 76784 | 2702,11 / 2683,09 | 0 / 0 |
| S0959 | S | 26,61 [25,31, 27,95] | 66202 / 55326 | 43,82 / 28,98 | 10058 / 20105 |
| S0959 | H+S | 27,74 [26,33, 29,24] | 76793 / 76784 | 50,63 / 32,05 | 15640 / 37265 |

Với H và FIFO, số frame qua UL giữa hai tier gần bằng nhau trong cả hai ca. H loại phần giảm đầu vào GPU do UL loss ở tier 8 Mbps, còn GPU chờ khoảng 2,65–2,73 s. S riêng giữ nguyên số frame qua UL và giảm chờ GPU bằng cách loại frame đã quá hạn. Chênh 64 s của H dương theo CI ở cả hai ca, với ước lượng điểm dưới 1 pp.

Bảng dấu phân theo tải dưới đây dùng đúng năm mức nominal ρ_gpu của arm 4 Mbps. Mỗi dấu được quyết định bởi CI ghép cặp của 4−8 Mbps.

| Ca | Variant | s | 0,85 | 0,90 | 0,95 | 1,00 | 1,05 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| S0599 | V0 | 4 | + | + | + | + | + |
| S0599 | V0 | 16 | + | + | + | + | + |
| S0599 | V0 | 64 | + | + | + | + | + |
| S0599 | H | 4 | + | + | + | + | + |
| S0599 | H | 16 | + | + | + | + | + |
| S0599 | H | 64 | + | + | + | + | + |
| S0599 | S | 4 | + | + | + | + | + |
| S0599 | S | 16 | + | + | + | + | + |
| S0599 | S | 64 | + | + | + | + | + |
| S0599 | H+S | 4 | + | + | + | + | + |
| S0599 | H+S | 16 | + | + | + | + | + |
| S0599 | H+S | 64 | + | + | + | + | + |
| S0959 | V0 | 4 | + | + | + | + | + |
| S0959 | V0 | 16 | + | + | + | + | + |
| S0959 | V0 | 64 | + | + | + | + | ? |
| S0959 | H | 4 | + | + | + | + | + |
| S0959 | H | 16 | + | + | + | + | + |
| S0959 | H | 64 | + | + | + | + | + |
| S0959 | S | 4 | + | + | + | + | + |
| S0959 | S | 16 | + | + | + | + | + |
| S0959 | S | 64 | + | + | + | + | + |
| S0959 | H+S | 4 | + | + | + | + | + |
| S0959 | H+S | 16 | + | + | + | + | + |
| S0959 | H+S | 64 | + | + | + | + | + |

[Đồ thị và CI](flip_gpu_slice.pdf) · [Từng lát và đối chứng prefix R4](/home/vantai/papers/r2/p3e2/X1/results/flip_v2.csv)

### M3 · Gate bi quan tại S0583

Near/offered là 4 Mbps, deadline 100 ms. M-common dự báo 100% miss.

| s | Variant | Phiên | Frame | Miss % | Sai lệch gate pp | Δ sai lệch so V0 pp |
| --- | --- | --- | --- | --- | --- | --- |
| 4 | V0 | 160 | 19200 | 5,64 [4,90, 6,50] | 94,36 [93,50, 95,10] | — |
| 4 | H | 160 | 19200 | 2,40 [1,53, 3,56] | 97,60 [96,44, 98,47] | 3,24 [2,82, 3,66] |
| 4 | S | 160 | 19200 | 5,44 [4,80, 6,17] | 94,56 [93,83, 95,20] | 0,20 [0,06, 0,40] |
| 4 | H+S | 160 | 19200 | 2,04 [1,35, 3,00] | 97,96 [97,00, 98,65] | 3,60 [3,20, 4,00] |
| 16 | V0 | 40 | 19200 | 6,84 [5,76, 8,11] | 93,16 [91,89, 94,24] | — |
| 16 | H | 40 | 19200 | 3,19 [1,99, 4,86] | 96,81 [95,14, 98,01] | 3,65 [3,21, 4,08] |
| 16 | S | 40 | 19200 | 6,32 [5,47, 7,28] | 93,68 [92,72, 94,53] | 0,53 [0,21, 0,86] |
| 16 | H+S | 40 | 19200 | 2,30 [1,47, 3,47] | 97,70 [96,53, 98,53] | 4,55 [4,02, 5,02] |

M3 được xem là giữ nếu gate vẫn dự báo toàn bộ miss và đa số frame vẫn đúng hạn theo cận CI. Δ sai lệch xác định H hoặc S làm mạnh hay yếu hiện tượng này.

### M5 · Miss tại tải thấp A030060

AR 8 Mbps near, ρ_UL = 0,30 và ρ_GPU = 0,60. Bốn biến thể dùng cùng 20 phiên, 38.400 frame mỗi arm.

| Variant | Miss % | Δ miss so V0 pp | UL loss | UL late | GPU miss | DL miss | GPU drop |
| --- | --- | --- | --- | --- | --- | --- | --- |
| V0 | 37,83 [37,32, 38,34] | — | 14034 | — | — | — | 0 |
| H | 2,11 [1,95, 2,28] | -35,72 [-36,19, -35,22] | 2 | 455 | 240 | 114 | 0 |
| S | 37,83 [37,32, 38,34] | 0,00 [0,00, 0,00] | 14034 | 0 | 1 | 491 | 0 |
| H+S | 2,09 [1,93, 2,26] | -35,74 [-36,21, -35,24] | 2 | 455 | 238 | 108 | 558 |

Dòng V0 dùng lại dữ liệu D3c. Ba nhóm phân rã mới chưa lưu trong checkpoint cũ. D3c đã lưu 488 frame mất DL và 4 frame hoàn tất trễ.

### Site regret · witness AR094 và cực đại lưới

| Variant | Phiên | M-common → R-slot | AR094 frame/s | Δ AR094 so V0 | So với V0 | Cực đại quan sát frame/s | Phạm vi |
| --- | --- | --- | --- | --- | --- | --- | --- |
| V0 | 320 | far_high → near_high | 0,161 [0,147, 0,176] | — | mốc | AR094 · 0,161 [0,147, 0,176] | 145 ô AR/gaming |
| H | 320 | far_high → far_high | 0,000 [0,000, 0,000] | -0,161 [-0,176, -0,147] | đảo dấu chênh lệch có dấu | A060060 · 0,130 [0,083, 0,184] | 145 ô AR/gaming |
| S | 320 | far_high → near_high | 0,204 [0,189, 0,218] | 0,042 [0,038, 0,047] | giữ, tăng | AR094 · 0,204 [0,189, 0,218] | 3 witness |
| H+S | 320 | far_high → near_high | 0,207 [0,191, 0,221] | 0,045 [0,025, 0,065] | giữ, tăng | A080060 · 0,285 [0,254, 0,313] | 145 ô AR/gaming |

CI cực đại là CI theo ô được báo, chưa hiệu chỉnh việc chọn cực đại từ lưới.

## 3. Hiệu ứng của từng toggle và độ nhạy

| Ứng viên | Đơn vị | H−V0 | S−V0 | H+S−S | H+S−H |
| --- | --- | --- | --- | --- | --- |
| M1 AR110 | frame/s | 7,739 [7,524, 7,982] | -0,015 [-0,019, -0,011] | 7,702 [7,494, 7,947] | -0,052 [-0,072, -0,035] |
| M1 S0331 | frame/s | 8,727 [8,447, 8,998] | 0,000 [0,000, 0,000] | 8,761 [8,483, 9,035] | 0,034 [0,026, 0,042] |
| M2 S0599 @64s | pp | 3,44 [1,69, 5,27] | 24,30 [22,82, 25,76] | 9,58 [8,48, 10,67] | 30,44 [28,36, 32,37] |
| M2 S0959 @64s | pp | 6,15 [4,44, 7,78] | 26,61 [25,31, 27,95] | 1,13 [0,37, 1,86] | 21,59 [20,09, 23,06] |
| M3 S0583 @4s | pp | 3,24 [2,82, 3,66] | 0,20 [0,06, 0,40] | 3,40 [3,00, 3,78] | 0,35 [0,15, 0,63] |
| M5 A030060 | pp | -35,72 [-36,19, -35,22] | 0,00 [0,00, 0,00] | -35,74 [-36,21, -35,24] | -0,02 [-0,03, -0,01] |
| Site AR094 | frame/s | -0,161 [-0,176, -0,147] | 0,042 [0,038, 0,047] | 0,003 [-0,017, 0,021] | 0,207 [0,191, 0,221] |

Đối chiếu GPU cho thấy 240/240 cặp bật/tắt S giữ nguyên offered cohort và mất UL theo từng session. Kiểm lại 18/18 CI bootstrap cho các witness. Các chênh lệch dùng cùng session ở cả hai biến thể. Với M2 đây là điều chỉnh chênh 4−8 Mbps tại 64 s. Kết quả theo thời lượng đầy đủ ở bảng M2.

| Variant độ nhạy | M1 AR110 frame/s | M2 S0599 64 s pp | M2 S0959 64 s pp | M3 miss 4 s % | M5 miss % | Site AR094 frame/s |
| --- | --- | --- | --- | --- | --- | --- |
| H3 | 28,867 [28,733, 29,010] | 0,61 [0,26, 1,09] | 0,70 [0,35, 1,13] | 2,43 [1,55, 3,59] | 2,17 [2,00, 2,34] | 0,000 [0,000, 0,000] |
| H3+S | 28,812 [28,672, 28,959] | 30,96 [28,96, 32,86] | 22,23 [20,66, 23,76] | 2,07 [1,38, 3,02] | 2,15 [1,99, 2,32] | 0,208 [0,193, 0,221] |
| S_pred | 21,119 [20,836, 21,374] | 25,66 [24,23, 27,09] | 25,85 [24,49, 27,17] | 5,12 [4,62, 5,71] | 37,83 [37,32, 38,34] | 0,218 [0,204, 0,233] |
| H+S_pred | 28,821 [28,677, 28,974] | 39,93 [37,48, 42,25] | 28,52 [26,68, 30,42] | 1,51 [1,00, 2,18] | 2,08 [1,92, 2,25] | 0,242 [0,225, 0,257] |

S_pred dùng mean service của profile và chỉ được chấm như độ nhạy. SMEC §5.2 thực tế dự báo thời gian xử lý với median của các yêu cầu gần đây. Luật S và quy tắc độ nhạy còn giữ FIFO của benchmark. [SMEC](https://www.usenix.org/system/files/nsdi26-zhang-xiao.pdf#page=8)

## 4. Sanity, giới hạn và phép đo tiếp theo

- V0 khớp bit từng vector D3c ở A030060 80/80, AR110 640/640 và G030110 80/80. S0599 64 s khớp 160/160 vector của replay R4. Bảy test D3/D3c qua. Từng byte khung và TB telemetry khớp liên máy trên 12/12 digest từ ba ID × bốn biến thể.
- HARQ unit 4 retry mất 50/5.000.000 TB, trong khoảng prediction [28,75]. Ba retry mất 497/5.000.000, trong [428,575]. Zero mất vì MCS, peak test lần lượt 3/2 trên giới hạn 8. Tại A030060 near/high H, residual TB loss UE app UL/DL là 8.9802076e-06/0, mean transmissions 1,11057/1,11120 mỗi TB resolved.
- Cả 145 ô có đích tải D3c đạt sai số tuyệt đối tối đa 2,22×10⁻¹⁶ cho mỗi trục, nhỏ hơn ±0,01. Tải là nominal offered theo D3c. Kiểm toàn bộ lát GPU theo mean service của arm 4 Mbps. Tính độc lập bằng số nguyên xác nhận regret và cận regret không âm trên các panel có quyết định.

| Variant | Ứng dụng | max(ρ_radio,ρ_GPU) | Ô lưới thô | Median miss % | Min–max miss % | Miss ≥99% |
| --- | --- | --- | --- | --- | --- | --- |
| V0 | AR | ≤1 | 40 | 46,14 | 37,49–83,90 | 0 |
| V0 | AR | >1 | 48 | 98,39 | 66,84–99,98 | 19 |
| V0 | gaming | >1 | 33 | 99,98 | 99,54–100,00 | 33 |
| H | AR | ≤1 | 40 | 38,52 | 2,11–98,93 | 0 |
| H | AR | >1 | 48 | 99,88 | 96,40–100,00 | 41 |
| H | gaming | >1 | 33 | 99,99 | 99,76–100,00 | 33 |
| H+S | AR | ≤1 | 40 | 27,90 | 2,09–90,30 | 0 |
| H+S | AR | >1 | 48 | 96,51 | 48,93–99,92 | 12 |
| H+S | gaming | >1 | 33 | 90,39 | 76,69–96,07 | 0 |

Diag tải dùng arm near/high và cửa sổ hữu hạn 64 s. Vùng tải >1 có thể gồm một mức vượt tải nhỏ hoặc tài nguyên đã được giảm tải bởi UL/GPU policy, nên không suy ra mọi ô trên 1 phải tiệm cận 100% trong cohort.

- H giữ lỗi Bernoulli độc lập và clock RTT 4 ms của mô phỏng, thiếu soft combining, RLC AM và hiệu chỉnh từ log thương mại. Residual TB loss có mẫu số TB resolved, còn miss có mẫu số frame. Chất lượng hình ảnh chưa được định giá trong thước đo FPS. X2 xử lý câu hỏi này.
- R-slot H chỉ minh họa các thành phần đã bật cùng lúc. Ablation H không tách riêng số process, cấp PRB thích nghi và cap retry thành ba hiệu ứng nhân quả.
- Dữ liệu legacy V0 thiếu TB counters trên toàn lưới và thiếu ba nhóm nguyên nhân mới. Slot telemetry trong phiên S/V0 chạy mới và cột phù hợp của bản legacy dùng các mẫu số đã khai báo.
- **Phép đo tiếp theo duy nhất** thu một trace 64 s ghép cặp 4/8 Mbps gần ρ_GPU = 1 với timestamp UL reassembly, GPU enqueue/dequeue/drop và UE nhận frame trên cùng đồng hồ. Đo theo thời lượng thu được để định lượng trực tiếp tác động giảm đầu vào UL lên GPU.

## 5. Thời gian, lỗi vận hành và tái lập

| Máy | CPU-s đã đo | Tổng wall các bước, s |
| --- | --- | --- |
| laptop | 303,57 | 224,39 |
| gcp | 38804,32 | 1309,39 |

Pilot 5 ô H dự kiến 29478,6 CPU-s cho phần chạy chính. GCP n2-highcpu-32 dùng 30 worker đồng thời. Trường nproc=1 trong log ghi sau OMP_NUM_THREADS=1 là ảnh hưởng của biến môi trường lên nproc. nproc --all và nproc trước override cùng trả 32. Biên dịch lại g++ 11.4.0 mỗi máy. GCP Python 3.10.12, numpy 2.2.6, scipy 1.15.3. Laptop Python 3.14.5, numpy 2.5.3, scipy 1.18.1. Tổng wall là tổng các entry đã đo, gồm cả bước setup, không tính khoảng chờ hand-off.

- GCP lần 1 dừng trước mô phỏng với `/usr/bin/python3: No module named pip`. Lần 2 dừng trước mô phỏng với `ERROR: Can not perform a '--user' install. User site-packages are disabled for this Python.`. Sau đó bootstrap pip.pyz và cài --user dưới ~/p3e2/X1/deps. Driver nạp dependency qua đường dẫn riêng khi chạy Python -I.

- Lượt GCP chính trả `concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.` khi pool ở ngưỡng CPU worker. GCP đã lưu 1.424/1.520 checkpoint. Danh sách 96 đơn vị còn thiếu được lấy từ manifest SHA trước khi đọc kết quả và hoàn tất trên laptop, 191,02 CPU-s, wall 32,91 s, 6 worker. Giữ nguyên seed và toàn bộ 1.024 ô Sobol. [Log GCP](/home/vantai/papers/r2/p3e2/X1/out_x1_03/pipeline.log) · [Log phần chạy bù](/home/vantai/papers/r2/p3e2/X1/logs/recovery_run.log)

- Lần hợp nhất đầu dừng với `ValueError: 'out_x1_03/checkpoints/AR102_64_base_H.npz' is not in the subpath of '/home/vantai/papers/r2/p3e2/X1'`. Chuẩn hoá đường dẫn tuyệt đối rồi chấm lại từ cùng checkpoint. Sửa cùng lỗi ở bước manifest thời gian.
- Hai lần dò SSH bị `ssh: connect to host <VM_IP> port 22: Connection timed out`. Kết nối lại xác nhận job tiếp tục ghi checkpoint.

- Đối chiếu SHA-256 trên server và sau rsync. [Manifest thời gian](/home/vantai/papers/r2/p3e2/X1/results/server_manifest.csv) · [Các lệnh chạy](COMMANDS.md) · [SHA-256 report](SHA256SUMS) · [SHA-256 code/raw](/home/vantai/papers/r2/p3e2/X1/SHA256SUMS)

## 6. File đầu ra

- [Mã native](/home/vantai/papers/r2/p3e2/X1/slot.cc) · [Driver chạy](/home/vantai/papers/r2/p3e2/X1/simulate_v2.py) · [Mã chấm](/home/vantai/papers/r2/p3e2/X1/score_v2.py) · [Kiểm tra từ raw](/home/vantai/papers/r2/p3e2/X1/audit_v2.py)

- [Arm metrics](/home/vantai/papers/r2/p3e2/X1/results/arms_v2.csv) · [Site và quality regret](/home/vantai/papers/r2/p3e2/X1/results/regret_v2.csv) · [CI paired giữa toggle](/home/vantai/papers/r2/p3e2/X1/results/toggle_effects.csv)

- [Lát GPU và prefix R4](/home/vantai/papers/r2/p3e2/X1/results/flip_v2.csv) · [Seed từng session](/home/vantai/papers/r2/p3e2/X1/results/seeds_v2.csv) · [Manifest checkpoint](/home/vantai/papers/r2/p3e2/X1/results/session_manifest.csv)

- [Thiết kế D3c](/home/vantai/papers/r2/p3e2/X1/inputs/design_cov.csv) · [Kế hoạch X1](/home/vantai/papers/r2/p3e2/X1/inputs/plan_v2.csv) · [Sanity log](/home/vantai/papers/r2/p3e2/X1/logs/sanity.log) · [Kiểm hậu hợp nhất](/home/vantai/papers/r2/p3e2/X1/logs/audit.log)

Câu hỏi đọc lại. Khi bật H, phần miss nào ở tải thấp giảm? Ở ca đổi chiều, chênh 4−8 Mbps thay đổi thế nào khi S được bật cùng H?
