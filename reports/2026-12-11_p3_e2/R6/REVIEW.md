# R6 · Kiểm độc lập X1 và R-slot v2

**Người phụ trách** Doan Van Tai. Codex thực hiện ngày 11/12/2026 theo [brief R6](../briefs/R6_review_X1.md) và [khóa R6](CHOICES.md). Tiếp tục từ lượt trước theo [ghi chú bàn giao](CLAUDE_NOTE.md). Phiếu bài toán E2 đang ở trạng thái UNCONFIRMED. Kết quả dưới đây áp dụng cho các phiên mô phỏng và objective của X1.

R6 tái tính 149.242 trường số/nhãn trong CSV và đối chiếu 535 giá trị, dấu trong các bảng công bố. Cả hai phép kiểm có **0 sai khác**. R6 đọc 2.688 checkpoint, trong đó 2.682 panel có quyết định site/quality. Sáu panel XR PDB DL giữ nguyên trong kiểm độ phủ và seed theo khóa X1. [Chấm từ raw](/home/vantai/papers/r2/p3e2/R6/logs/rescore.log) · [Đối chiếu bảng công bố](/home/vantai/papers/r2/p3e2/R6/logs/headlines.log)

## 1. Toàn vẹn, thứ tự khóa và phần chạy bù

| Claim | X1 | R6 | Nhãn |
| --- | --- | --- | --- |
| Manifest hợp lệ | SHA-256 cho khóa, input, code, raw và kết quả | `sha256sum -c --quiet` trả 0 ở 11/11 manifest, 3.182 dòng kiểm có lặp giữa các manifest. SHA của khóa R6 trả OK. | MATCH |
| Khóa trước sweep | Khóa lựa chọn trước sanity, dự toán sau pilot timing | Giờ UTC+7 ngày 11/12. CHOICES 11:26:30.840, SHA 11:26:30.844, projection 11:32:04.056, PLAN.sha256 11:32:04.168. GCP bắt đầu 11:36:38.988, checkpoint sweep đầu tiên 11:38:08.373. | MATCH |
| Đủ đơn vị chạy | 1.520 khóa sweep, 96 hoàn tất trên laptop | 1.424 khóa GCP + 96 khóa laptop = 1.520 khóa duy nhất. Kiểm từng bản ghi log, metadata, checkpoint và manifest hợp nhất. Phần bù có 87 Sobol và 9 witness, cùng cấu hình và seed theo plan. | MATCH |
| Đủ chế độ | 147/288 ô khả thi, 1.024 Sobol H ở 16 s | Đủ 147 ô cho H và H+S, gồm 110 AR, 35 gaming, 2 XR. Giữ 141 ô `gpu_below_floor` trong bảng thiết kế. Có 1.020 khóa Sobol H riêng và 4 khóa H 16 s trùng yêu cầu witness/flip, tổng 1.024 ID. | MATCH |
| Checkpoint legacy và sanity | Đối chứng dùng raw D3c/D3b, A030060 H dùng kết quả sanity | Tổng hợp 1.520 sweep + 1 A030060 H + 147 V0 D3c + 1.020 V0 D3b = 2.688. A030060 H có bản sanity trước projection lúc 11:31:13.415 và bản thêm metadata lúc 11:36:41.920. Cả 5 mảng dữ liệu giống từng byte. Bản sau xuất hiện một lần trong bảng chấm. | MATCH |

Plan chạy theo CPU-s dự phóng, checkpoint ghi khi hoàn tất đơn vị. GCP dừng với `concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.` Tổng CPU của riêng bước chạy là 38.789,51 CPU-s, sát ngưỡng 30 worker × 1.293 CPU-s/worker. Mã đặt `RLIMIT_CPU` cứng và log phù hợp với việc chạm cap. Log Python ghi lỗi pool, chưa định danh worker hoặc tín hiệu OS. Tập chạy bù khớp chính xác hiệu giữa plan và checkpoint GCP, danh sách tạo trước lần hợp nhất đầy đủ. Không có khóa hoàn tất bị bỏ hoặc chạy bù lần hai. Tác vụ đang dở khi pool chết có thể đã bắt đầu trên GCP rồi chạy lại từ đầu trên laptop. Việc giữ hay bù checkpoint dựa vào khóa hoàn thành. [SHA](/home/vantai/papers/r2/p3e2/R6/logs/integrity.log) · [Kiểm khóa và seed](/home/vantai/papers/r2/p3e2/R6/logs/coverage_final.log) · [Xử lý cap](/home/vantai/papers/r2/p3e2/X1/simulate_v2.py:159) · [Log GCP](/home/vantai/papers/r2/p3e2/X1/out_x1_03/pipeline.log:1450) · [Danh sách chạy bù](/home/vantai/papers/r2/p3e2/X1/inputs/recovery_v2.csv)

Kiểm 170.860 dòng seed công bố duy nhất và cỡ mẫu cho tất cả 2.688 panel, tương ứng 412.660 lượt seed theo panel hay 1.650.640 vector arm. Kiểm trực tiếp mảng seed lưu ở 1.668 panel. Với 1.020 checkpoint V0 D3b lưu session theo thứ tự, R6 tái sinh seed từ role, ID và cỡ mẫu theo quy tắc nguồn. Mốc thời gian dựa vào mtime, log và manifest input GCP được lưu. [Seed công bố](/home/vantai/papers/r2/p3e2/X1/results/seeds_v2.csv) · [Role D3b](/home/vantai/papers/r2/p3disc/D3b/long.py:14) · [Định nghĩa seed X1](/home/vantai/papers/r2/p3e2/X1/v2_inputs.py:43)

## 2. Engine v2 đối chiếu với brief

| Claim | X1 | R6 | Nhãn |
| --- | --- | --- | --- |
| Số process | 16 UL, 8 DL mỗi UE | Hai instance tại `slot.cc:499–501`, mask theo UE tại 268–282, giải phóng process qua ACK tại 285–301, assert cap tại 399–404. Peak của các panel H nằm trong cap. TS 38.331 V17.1.0 §6.3.2 quy định các giá trị này khi trường cấu hình tương ứng vắng. [Mã](/home/vantai/papers/r2/p3e2/X1/slot.cc:499) · [TS 38.331](https://www.etsi.org/deliver/etsi_ts/138300_138399/138331/17.01.00_60/ts_138331v170100p.pdf) | MATCH |
| Retry cap | 4 lượt phát lại sau lần đầu, độ nhạy 3 | Bảng biến thể đặt cap 4/3. Lần đầu có `attempts=1`, mỗi retry tăng 1. Chỉ tiếp tục khi fail và `attempts <= max_retx`, nên tối đa 5/4 lần phát. Fail cuối làm mất fragment và bỏ đuôi PDU nếu còn trong buffer. RLC AM nằm ngoài mô hình. [Config](/home/vantai/papers/r2/p3e2/X1/v2_inputs.py:16) · [Mã](/home/vantai/papers/r2/p3e2/X1/slot.cc:373) · [Tham chiếu cap 4 của srsRAN](https://docs.srsran.com/projects/project/en/latest/user_manuals/source/config_ref.html) | MATCH |
| BLER | Bernoulli 0,1 mỗi lượt phát dưới H | Draw riêng theo chiều, UE và slot usable, cùng seed giữa các arm. Cả lần đầu lẫn retry gọi `fails(u)`. Mô hình giả định độc lập, không có soft combining. [Draw và ngưỡng](/home/vantai/papers/r2/p3e2/X1/slot.cc:575) · [Retry](/home/vantai/papers/r2/p3e2/X1/slot.cc:373) · [Lần đầu](/home/vantai/papers/r2/p3e2/X1/slot.cc:399) | MATCH |
| Retry thích nghi, special slot S | Giữ TB, tăng PRB khi cần, đợi nếu thiếu PRB | Dùng dung lượng theo MCS và phase hiện tại, chọn grant theo RBG sẵn có trước dữ liệu mới. Grant thiếu giữ nguyên TB chờ slot usable kế tiếp, kể cả special slot. Đủ thì có thể phát trên S và chịu xác suất lỗi 0,1 như các slot khác. Giữ ngưỡng RTT 4 ms sau một lượt phát lỗi. [Tính grant](/home/vantai/papers/r2/p3e2/X1/slot.cc:304) · [Chờ slot](/home/vantai/papers/r2/p3e2/X1/slot.cc:350) · [RTT](/home/vantai/papers/r2/p3e2/X1/slot.cc:476) | MATCH |
| Dữ liệu mới khi có retry chờ | Process trống được dùng | Điều kiện `!granted[u] && used[u] != all` cho UE phát TB mới khi chưa được cấp grant retry slot đó và còn process. Một TB/UE/chiều/slot. Callback chỉ hoàn thành frame sau khi đếm đủ bytes. [Cấp process](/home/vantai/papers/r2/p3e2/X1/slot.cc:392) · [Đếm bytes](/home/vantai/papers/r2/p3e2/X1/slot.cc:617) | MATCH |
| Bỏ frame GPU theo tuổi | S bỏ app frame khi tới lượt và tuổi đầu-cuối > deadline | `start=max(entry, gpu_free)`. S bỏ ở đúng điều kiện và giữ `gpu_free` khi bỏ. Draw service vẫn tiến, job nền vẫn FIFO. Triton có timeout tính thời gian trong queue, còn S lấy tuổi từ lúc release. S_pred cộng thời gian phục vụ dự báo. [Mã](/home/vantai/papers/r2/p3e2/X1/slot.cc:584) · [Triton 2.44, Queue Policy](https://docs.nvidia.com/deeplearning/triton-inference-server/archives/triton-inference-server-2440/user-guide/docs/user_guide/model_configuration.html#queue-policy) · [SMEC, §5.3](https://www.usenix.org/system/files/nsdi26-zhang-xiao.pdf#page=9) | MATCH |
| Hai toggle tắt | V0 giữ hành vi v1 | Native chọn `Direction::slot` khi cap 0 và GPU policy 0 đi đường FIFO. So sánh với D3c gốc bằng `diff -u`. Replay A030060 khớp bit 80/80 vector frame giữa v1/v2 và 80/80 vector session với checkpoint D3c, dùng 20 seed × 4 arm. [Dispatch](/home/vantai/papers/r2/p3e2/X1/slot.cc:615) · [Diff](/home/vantai/papers/r2/p3e2/R6/logs/slot.diff) · [Replay](/home/vantai/papers/r2/p3e2/R6/logs/replay.log) | MATCH |

**Unit tests.** Với pha 7 của 7DS2U, TB 60 B phát lại được trên special slot 17, cấp 3 PRB. TB 260 B nhận 0 PRB ở special slot, đợi tới full-UL slot 18 rồi hoàn tất. Cả hai có 0 drop. Fixture HARQ low-load tái chạy với hai seed của R6. [Test special slot](/home/vantai/papers/r2/p3e2/R6/special_slot.cc) · [Log special slot](/home/vantai/papers/r2/p3e2/R6/logs/special.log) · [Log HARQ](/home/vantai/papers/r2/p3e2/R6/logs/harq.log)

| Cap retry | Seed | TB mất / resolved X1 | TB mất / resolved R6 | Khoảng dự báo binomial 99,9% | Peak / cap, MCS drop R6 |
| --- | ---: | ---: | ---: | --- | --- |
| 4 | 681275 | 50/5.000.000 | 52/5.000.000 = 1,04×10⁻⁵ | [28, 75] TB | 3/8, 0 |
| 3 | 681274 | 497/5.000.000 | 497/5.000.000 = 9,94×10⁻⁵ | [428, 575] TB | 2/8, 0 |

## 3. Chấm lại các kết quả chính

Các ngoặc vuông là CI 95% danh nghĩa, 600 lượt bootstrap dùng cụm session ghép cặp, seed bootstrap `SeedSequence([917023,n])`. Miss tuyệt đối dùng thêm Wilson guard của X1. Phiên có warm-up 1 s, drain tối đa 5 s. Regret tính frame đúng hạn/s trong cohort và dùng cùng hai lựa chọn site hoặc bitrate như X1. Các CI theo ô, riêng CI của cực đại không hiệu chỉnh việc chọn ô từ lưới. [Mã chấm](/home/vantai/papers/r2/p3e2/R6/rescore.py) · [Bảng gốc X1](../X1/REPORT.md)

### M1 · Quality regret, frame/s

Mỗi ô/biến thể có 160 seed. AR110 dài 64 s, S0331 dài 16 s. Cả tám panel có quyết định M-common near/8 Mbps và R-slot near/4 Mbps.

| Claim | Variant | X1 | R6 [CI] | Lớp so V0 · nhãn |
| --- | --- | ---: | --- | --- |
| AR110 | V0 | 21,138 | 21,138 [20,857, 21,396] | mốc · MATCH |
| AR110 | H | 28,877 | 28,877 [28,741, 29,024] | giữ, tăng · MATCH |
| AR110 | S | 21,123 | 21,123 [20,841, 21,377] | co nhẹ · MATCH |
| AR110 | H+S | 28,825 | 28,825 [28,682, 28,976] | giữ, tăng · MATCH |
| S0331 | V0 | 17,187 | 17,187 [17,064, 17,323] | mốc · MATCH |
| S0331 | H | 25,914 | 25,914 [25,624, 26,217] | giữ, tăng · MATCH |
| S0331 | S | 17,187 | 17,187 [17,064, 17,323] | giữ · MATCH |
| S0331 | H+S | 25,948 | 25,948 [25,661, 26,247] | giữ, tăng · MATCH |

AR110 H đạt 29,73 và 0,85 frame/s tương ứng ở 4 và 8 Mbps. Mức 8 Mbps có 296.081/307.200 frame trễ ngay trên UL, 13/307.200 mất UL. Tác động H−V0 là +7,739 [7,524, 7,982] frame/s ở AR110 và +8,727 [8,447, 8,998] ở S0331. Regret dương V0 56/110, H 28/110, H+S 31/110. Số ô có cận dưới > 0 tương ứng 55, 28, 28. Trong H, các dải ρ_UL của arm near/8 Mbps <0,7, [0,7,0,9), [0,9,1], >1 cho 8/43, 4/16, 10/22, 6/29 ô regret dương. Biên ρ_UL tại các ô dương là 0,30–1,10. Đây là trade-off về FPS đúng hạn, còn objective của X1 chưa định giá chất lượng ảnh. [Dữ liệu witness](/home/vantai/papers/r2/p3e2/R6/results/witness.csv) · [Toàn lưới](/home/vantai/papers/r2/p3e2/R6/results/grid.csv) · [Ảnh hưởng toggle](/home/vantai/papers/r2/p3e2/R6/results/toggle.csv)

### M2 · Chênh lệch 4−8 Mbps, pp của 30 FPS

S0599 và S0959 đều dùng 640/160/40 seed ở 4/16/64 s, mỗi arm có 76.800 frame theo mỗi độ dài. Tải GPU gốc của hai ca là 1,078685.

| Claim | Variant | X1, 4 / 16 / 64 s | R6 4 s [CI] | R6 16 s [CI] | R6 64 s [CI] | Lớp flip · nhãn |
| --- | --- | --- | --- | --- | --- | --- |
| S0599 | V0 | +6,59 / +2,57 / −2,83 | +6,59 [5,37, 7,96] | +2,57 [1,16, 4,11] | −2,83 [−4,53, −1,08] | đảo dấu 4→64 s · MATCH |
| S0599 | H | +6,68 / +2,69 / +0,61 | +6,68 [5,76, 7,68] | +2,69 [2,03, 3,53] | +0,61 [0,26, 1,09] | flip mất · MATCH |
| S0599 | S | +19,89 / +21,20 / +21,47 | +19,89 [18,78, 20,91] | +21,20 [20,15, 22,33] | +21,47 [20,02, 22,87] | flip mất · MATCH |
| S0599 | H+S | +25,40 / +29,15 / +31,04 | +25,40 [24,01, 26,82] | +29,15 [27,68, 30,61] | +31,04 [29,07, 32,89] | flip mất · MATCH |
| S0959 | V0 | +3,16 / +0,25 / −5,46 | +3,16 [2,07, 4,47] | +0,25 [−1,19, 1,68] | −5,46 [−7,28, −3,58] | đảo dấu 4→64 s · MATCH |
| S0959 | H | +5,33 / +1,67 / +0,69 | +5,33 [4,58, 6,13] | +1,67 [1,21, 2,20] | +0,69 [0,35, 1,11] | flip mất · MATCH |
| S0959 | S | +17,57 / +21,30 / +21,15 | +17,57 [16,50, 18,69] | +21,30 [19,85, 22,79] | +21,15 [19,79, 22,63] | flip mất · MATCH |
| S0959 | H+S | +17,82 / +22,10 / +22,28 | +17,82 [16,54, 19,01] | +22,10 [20,27, 23,79] | +22,28 [20,67, 23,88] | flip mất · MATCH |

| Claim trên lát ρ_GPU = 0,85 / 0,90 / 0,95 / 1,00 / 1,05 | X1 | R6 | Nhãn |
| --- | --- | --- | --- |
| V0 | 29/30 dấu dương, một chưa phân giải | 29/30 dương. S0959 64 s ở 1,05 có CI phủ 0. | MATCH |
| H, S, H+S | 90/90 dấu dương | H 30/30, S 30/30, H+S 30/30. Từng dấu trên 120/120 panel khớp. | MATCH |

Ở 64 s, H−V0 là +3,44 [1,69, 5,27] và +6,15 [4,44, 7,78] pp. S−V0 là +24,30 [22,82, 25,76] và +26,61 [25,31, 27,95] pp. H làm hai tier có số frame qua UL gần bằng nhau ở mỗi ca, từ 62.129/53.111 lên 76.796/76.797 ở S0599 và từ 66.202/55.326 lên 76.793/76.784 ở S0959. S riêng giữ nguyên đầu vào GPU qua UL, giảm chờ GPU của S0599 từ 294,64/98,30 ms xuống 40,47/25,31 ms, của S0959 từ 710,52/199,72 ms xuống 43,82/28,98 ms. H riêng còn hiệu ứng điểm dưới 1 pp ở 64 s. [M2 đầy đủ, gồm sensitivity và CI từng mức tải](/home/vantai/papers/r2/p3e2/R6/results/m2_all.csv)

**Replay từ đầu:** S0599 64 s tải gốc, 40 seed theo `SeedSequence([6417531,599,0])` × 4 arm. H và S khớp 160/160 vector mỗi biến thể trên 5 mảng `session`, `causes`, `radio`, `arms`, `seeds`. Near 4/8 Mbps đúng hạn 874/407 trên 76.800 frame mỗi tier dưới H, 41.836/25.350 dưới S, tương ứng +0,608073 và +21,466146 pp. [Seed và mảng H](/home/vantai/papers/r2/p3e2/R6/results/S0599_64_base_H.npz) · [Seed và mảng S](/home/vantai/papers/r2/p3e2/R6/results/S0599_64_base_S.npz)

### M3 · Tỷ lệ miss S0583, %

Near/4 Mbps, deadline 100 ms, 19.200 frame mỗi biến thể theo mỗi độ dài. M-common dự báo 100% miss cho cả tám panel. Sai lệch gate theo pp bằng 100 trừ cột miss, với hai đầu CI đổi chỗ.

| Claim | Variant | X1 | R6 [CI] | Lớp · nhãn |
| --- | --- | ---: | --- | --- |
| S0583 4 s, 160 seed | V0 | 5,64 | 5,64 [4,90, 6,50] | mốc · MATCH |
| S0583 4 s | H | 2,40 | 2,40 [1,53, 3,56] | giữ, gate bi quan hơn · MATCH |
| S0583 4 s | S | 5,44 | 5,44 [4,80, 6,17] | giữ, gate bi quan hơn · MATCH |
| S0583 4 s | H+S | 2,04 | 2,04 [1,35, 3,00] | giữ, gate bi quan hơn · MATCH |
| S0583 16 s, 40 seed | V0 | 6,84 | 6,84 [5,76, 8,11] | mốc · MATCH |
| S0583 16 s | H | 3,19 | 3,19 [1,99, 4,86] | giữ, gate bi quan hơn · MATCH |
| S0583 16 s | S | 6,32 | 6,32 [5,47, 7,28] | giữ, gate bi quan hơn · MATCH |
| S0583 16 s | H+S | 2,30 | 2,30 [1,47, 3,47] | giữ, gate bi quan hơn · MATCH |

H−V0 tăng độ lệch gate +3,24 [2,82, 3,66] pp ở 4 s và +3,65 [3,21, 4,08] ở 16 s. S−V0 tương ứng +0,20 [0,06, 0,40] và +0,53 [0,21, 0,86]. [CI ghép cặp](/home/vantai/papers/r2/p3e2/R6/results/toggle.csv)

### M5 · Tỷ lệ miss A030060, %

Near/8 Mbps, 20 seed × 64 s, 38.400 frame mỗi biến thể, ρ_UL = 0,30 và ρ_GPU = 0,60.

| Claim | Variant | X1 | R6 [CI] | UL loss / UL late / GPU miss / DL miss | Lớp · nhãn |
| --- | --- | ---: | --- | --- | --- |
| A030060 | V0 | 37,83 | 37,83 [37,32, 38,34] | 14.034 / — / — / — | mốc · MATCH |
| A030060 | H | 2,11 | 2,11 [1,95, 2,28] | 2 / 455 / 240 / 114 | co mạnh · MATCH |
| A030060 | S | 37,83 | 37,83 [37,32, 38,34] | 14.034 / 0 / 1 / 491 | giữ · MATCH |
| A030060 | H+S | 2,09 | 2,09 [1,93, 2,26] | 2 / 455 / 238 / 108 | co mạnh · MATCH |

H−V0 là −35,72 [−36,19, −35,22] pp. S−V0 là 0 [0, 0] pp. Với H, 811/38.400 frame miss, gồm bốn nhóm trong bảng. Residual loss TB của UE ứng dụng là 2/222.712 UL và 0/41.188 DL. V0 legacy lưu 488 mất DL và 4 hoàn tất trễ, thiếu phân rã mới. Việc bỏ 558 GPU request dưới H+S tính riêng với quy tắc phân rã miss theo chặng, nên số drop có thể lớn hơn nhóm GPU miss. Kết quả xác nhận phần lớn 37,83% phụ thuộc HARQ v1. Mức miss còn lại dưới H dương. [Phân rã witness](/home/vantai/papers/r2/p3e2/R6/results/witness.csv) · [Telemetry X1](/home/vantai/papers/r2/p3e2/X1/results/arms_v2.csv)

### Site regret · AR094 cố định và cực đại, frame/s

| Variant | X1 AR094 / cực đại | R6 AR094 [CI], 320 seed | R6 cực đại [CI], phạm vi | Lớp tại AR094 · nhãn |
| --- | --- | --- | --- | --- |
| V0 | 0,161 / 0,161 | 0,161 [0,147, 0,176] | AR094 0,161 [0,147, 0,176], 145 ô | mốc · MATCH |
| H | 0,000 / 0,130 | 0,000 [0,000, 0,000] | A060060 0,130 [0,083, 0,184], 145 ô | đảo dấu chênh lệch · MATCH |
| S | 0,204 / 0,204 | 0,204 [0,189, 0,218] | AR094 0,204 [0,189, 0,218], 3 witness | giữ, tăng · MATCH |
| H+S | 0,207 / 0,285 | 0,207 [0,191, 0,221] | A080060 0,285 [0,254, 0,313], 145 ô | giữ, tăng · MATCH |

Ở AR094 M-common chọn far/high trong cả bốn biến thể. R-slot H cũng chọn far/high vì hiệu near−far là −0,269 [−0,303, −0,237] frame/s. R-slot V0, S, H+S chọn near/high. Regret H tại AR094 giảm −0,161 [−0,176, −0,147] so V0. [Các cực đại và mẫu số](/home/vantai/papers/r2/p3e2/R6/results/site_max.csv)

### Độ nhạy

| Variant | M1 AR110 frame/s | M2 S0599 64 s pp | M2 S0959 64 s pp | M3 4 s miss % | M5 miss % | Site AR094 frame/s | Nhãn |
| --- | --- | --- | --- | --- | --- | --- | --- |
| H3 | 28,867 [28,733, 29,010] | 0,61 [0,26, 1,09] | 0,70 [0,35, 1,13] | 2,43 [1,55, 3,59] | 2,17 [2,00, 2,34] | 0,000 [0,000, 0,000] | MATCH |
| H3+S | 28,812 [28,672, 28,959] | 30,96 [28,96, 32,86] | 22,23 [20,66, 23,76] | 2,07 [1,38, 3,02] | 2,15 [1,99, 2,32] | 0,208 [0,193, 0,221] | MATCH |
| S_pred | 21,119 [20,836, 21,374] | 25,66 [24,23, 27,09] | 25,85 [24,49, 27,17] | 5,12 [4,62, 5,71] | 37,83 [37,32, 38,34] | 0,218 [0,204, 0,233] | MATCH |
| H+S_pred | 28,821 [28,677, 28,974] | 39,93 [37,48, 42,25] | 28,52 [26,68, 30,42] | 1,51 [1,00, 2,18] | 2,08 [1,92, 2,25] | 0,242 [0,225, 0,257] | MATCH |

72/72 số công bố của bảng độ nhạy khớp. M1 vẫn dương ở AR110 và S0331, S_pred giảm nhẹ tại AR110. S0331 lần lượt 25,923 [25,628, 26,220], 25,953 [25,662, 26,251], 17,188 [17,064, 17,324], 25,998 [25,706, 26,294] frame/s. Cả hai ca M2 mất flip 4→64 s dưới cả bốn biến thể ở tải gốc. M3 vẫn bi quan. M5 co dưới ba biến thể có H và giữ dưới S_pred. Site AR094 đảo dấu dưới H3 và giữ dưới ba biến thể kia. [Giá trị và lớp witness](/home/vantai/papers/r2/p3e2/R6/results/witness.csv) · [M2 theo độ dài](/home/vantai/papers/r2/p3e2/R6/results/m2_all.csv) · [Site trên ba witness](/home/vantai/papers/r2/p3e2/R6/results/site_max.csv)

## 4. Sáu điểm G2 còn lại trong v2

Mức độ dưới đây đánh giá khả năng ảnh hưởng đến diễn giải X1. Các tác động định lượng của sáu điểm chưa có ablation riêng.

| Điểm G2 | Đúng/sai, bằng chứng v2 | Mức độ và ảnh hưởng có thể có |
| --- | --- | --- |
| Chung MCS cho UL/DL | **Đúng.** Cùng mảng `mcs[u]` từ random walk được truyền vào hai hướng ở cả H và V0. Bảng dung lượng vẫn khác theo chiều và phase TDD. TS 38.214 có thủ tục MCS/TBS riêng cho PDSCH và PUSCH. [Walk](/home/vantai/papers/r2/p3e2/X1/slot.cc:561) · [Dispatch](/home/vantai/papers/r2/p3e2/X1/slot.cc:617) · [TS 38.214, §§5.1.3, 6.1.4](https://www.etsi.org/deliver/etsi_ts/138200_138299/138214/17.10.00_60/ts_138214v171000p.pdf) | **Cao.** Tương quan ép dùng chung ảnh hưởng năng lực UL/DL và tail. Có thể dời ranh giới M1 và đổi mức M2, M5 hoặc site regret khi thay profile link. |
| SR→BSR→PUSCH không có DCI slot | **Đúng trong mô hình.** `control_ready` lấy phase SR rồi gọi `next_ul` hai lần. S7→U8→U9 của 7DS2U hợp lệ với hàm này, cách nhau 0,5 ms ở 30 kHz. Scheduler new-data chỉ kiểm `ready`. Mô hình thiếu bước cấp dynamic grant qua DCI, các ràng buộc K₂ và thời gian chuẩn bị PUSCH. UL có DMRS, DL chừa control symbols trong bảng dung lượng. [Control](/home/vantai/papers/r2/p3e2/X1/slot.cc:440) · [Enqueue](/home/vantai/papers/r2/p3e2/X1/slot.cc:529) · [Eligibility](/home/vantai/papers/r2/p3e2/X1/slot.cc:145) · [TS 38.214, §§6.1.2.1, 6.4](https://www.etsi.org/deliver/etsi_ts/138200_138299/138214/17.10.00_60/ts_138214v171000p.pdf) | **Trung bình.** Có thể làm M3 bớt bi quan và tăng miss dư M5, thay đổi điểm biên M1/M2 nếu buffer hay rỗng. H/S cùng thừa kế clock này. |
| Byte của frame đã mất vẫn được phát | **Đúng.** V0 đánh dấu frame mất rồi bỏ PDU liên quan. H khi hết retry đánh dấu các frame liên quan và chỉ bỏ đuôi PDU sát con trỏ buffer. Bộ cấp phát tiếp tục lấy bytes từ buffer, kể cả phần còn lại hoặc fragment đã đặt vào process khác. Test `pdu_tail` còn chuyển thành công 500 B sau drop. [V0](/home/vantai/papers/r2/p3e2/X1/slot.cc:62) · [H](/home/vantai/papers/r2/p3e2/X1/slot.cc:379) · [Bỏ đuôi](/home/vantai/papers/r2/p3e2/X1/slot.cc:88) · [Test](/home/vantai/papers/r2/p3e2/R6/harq_r6.cc:48) | **Trung bình.** Phần PRB này có thể làm nặng V0 với nhiều UL loss, nên ảnh hưởng mức chênh M5 hoặc M2. RLC UM mô phỏng không có lệnh hủy toàn bộ frame ở tầng ứng dụng. |
| Trace GPU bị wrap | **Đúng về wrap, sai nếu hiểu ≥4 vòng cho mỗi stream app/64 s.** Mỗi stream chọn một trong 4 log và vị trí bắt đầu, lặp lại sau 1.799 sample. App và nền có hai stream. 65 s kể cả warm-up giới hạn stream app ở tối đa 2 lần chạm điểm wrap cho AR 30 FPS, 3 cho gaming/XR 60 FPS, kể cả offset đầu. S vẫn tiêu thụ sample khi drop. Stream nền phụ thuộc tốc độ Poisson, số lần wrap không có trong checkpoint. [Trace](/home/vantai/papers/r2/p3e2/X1/slot.cc:451) · [Hai stream](/home/vantai/papers/r2/p3e2/X1/slot.cc:480) · [Nguồn log](/home/vantai/papers/r2/p3e2/X1/design.py:110) · [Dequeue](/home/vantai/papers/r2/p3e2/X1/slot.cc:589) | **Trung bình.** Việc lặp có thể đổi tương quan và thời gian nghẽn dài, đáng kể cho M2 ở ρ_GPU gần 1 và cho M3/site qua tail GPU. Hai arm chia sẻ quy tắc lấy mẫu theo seed. |
| XR/gaming dùng thời gian YOLO AR | **Đúng.** `configurations` chọn profile bằng stress và site, `simulate` dùng chung `traces()[stress]` cho mọi app. SMEC §6 mô tả workload AR 30 FPS chạy YOLO. X1 đưa profile này sang workload 60 FPS. 141 ô không khả thi gồm 108 gaming và 33 AR. [Profile](/home/vantai/papers/r2/p3e2/X1/simulate_v2.py:37) · [Chọn stress](/home/vantai/papers/r2/p3e2/X1/design.py:162) · [Thiết kế khả thi](/home/vantai/papers/r2/p3e2/X1/inputs/design_cov.csv) · [SMEC §6](https://www.usenix.org/system/files/nsdi26-zhang-xiao.pdf#page=10) | **Cao cho gaming/XR.** Profile này quyết định sàn tải và phạm vi độ phủ. Site regret trên lưới có gaming phụ thuộc proxy. Các witness M1–M5 trong brief là AR. |
| PF cập nhật average cả ở slot không dùng được | **Đúng.** V0 cập nhật ngoài khối `if (usable)`. H nhân 0,99 rồi thoát ở slot unusable, đồng thời cập nhật băng thông ở slot usable. Priority là capacity/average². Suy giảm chung trong một slot giữ thứ tự tức thời, còn lịch sử phục vụ được cân theo slot vật lý. Với α = 0,01, thời gian bán rã khoảng 34,5 ms ở 30 kHz và 69 ms ở 15 kHz. [Priority](/home/vantai/papers/r2/p3e2/X1/slot.cc:145) · [V0](/home/vantai/papers/r2/p3e2/X1/slot.cc:254) · [H](/home/vantai/papers/r2/p3e2/X1/slot.cc:325) · [H cập nhật](/home/vantai/papers/r2/p3e2/X1/slot.cc:428) | **Trung bình, chỉ các ô PF.** Có thể đổi phân bổ PRB theo tải nền, tác động biên M1/M2, M5 và site. Luật này dùng chung giữa các toggle. |

## 5. Tái lập, giới hạn và bước đo tiếp theo

- **PASS:** 11/11 manifest X1, SHA khóa R6, coverage đầy đủ, V0 bit-exact, hai replay M2 bit-exact, hai cap HARQ trong khoảng dự báo, hai tình huống special slot, 149.242 trường và 535 giá trị hoặc dấu hiển thị. Sai số tuyệt đối lớn nhất của tải nominal ở lưới là 2,22×10⁻¹⁶, lát GPU là 0 theo phép tính lại. Từng regret/cận regret được kiểm không âm. Bảng miss theo dải tải trong X1 khớp cả 9 dòng. [Kiểm coverage](/home/vantai/papers/r2/p3e2/R6/logs/coverage_final.log) · [Kiểm số](/home/vantai/papers/r2/p3e2/R6/logs/headlines.log)
- **Lệnh đã chạy.** `sha256sum -c --quiet` theo thư mục gốc của từng manifest và `diff -u …/D3c/slot.cc …/X1/slot.cc` (mã thoát 1 nghĩa là có diff). `bash -x replay.sh` biên dịch bằng `g++ -Wall -Wextra -O3 -std=c++17` và chạy `./harq_r6`, `./special_slot`, `python3 -I -B replay_r6.py`. Sau khi tiếp tục, chạy `python3 -I -B rescore.py`, `python3 -I -B coverage_r6.py`, `python3 -I -B headlines_r6.py` bằng `/usr/bin/time -f '%U,%S,%e,%x'`. Các bước có NumPy nặng giới hạn thread BLAS/OMP/MKL ở 1. Python 3.14.5, g++ 11.4.0. [Lệnh replay](/home/vantai/papers/r2/p3e2/R6/logs/replay_commands.log) · [Script kiểm độ phủ](/home/vantai/papers/r2/p3e2/R6/coverage_r6.py) · [Script đối chiếu báo cáo](/home/vantai/papers/r2/p3e2/R6/headlines_r6.py)
- **R6 laptop:** 47,19 CPU-s và 91,28 s tổng wall cho các bước có timing, kể cả hai lần chạy coverage được sửa. Replay 10,14 CPU-s / 10,14 s wall. Rescore 10,29 CPU-s / 53,49 s wall. Coverage cuối 5,77 CPU-s / 5,78 s. R6 chỉ chạy laptop. Timing X1 đọc từ manifest là laptop 303,57 CPU-s / 224,39 s và GCP 38.804,32 CPU-s / 1.309,39 s. Phần bù laptop của X1 dùng 6 worker trong 191,02 CPU-s / 32,91 s. [Timing R6](/home/vantai/papers/r2/p3e2/R6/logs) · [Manifest thời gian X1](/home/vantai/papers/r2/p3e2/X1/results/server_manifest.csv)
- **Lỗi R6 đã xử lý.** Lượt trước dừng với `ERROR: Your workspace is out of credits. Ask your workspace owner to refill in order to continue.` Lượt coverage đầu dừng với `AssertionError: /home/vantai/papers/r2/p3e2/X1/out_x1_03/checkpoints/AR102_64_base_H.npz` vì X1 cập nhật các trường thời gian sau khi ghi checkpoint. Lượt kế dừng với `KeyError: 'seeds is not a file in the archive'` vì D3b V0 legacy không lưu mảng seed. R6 so định danh và kiểm chiều thời gian theo đúng thứ tự ghi, tái sinh seed D3b theo nguồn và chạy coverage đến PASS. [Lỗi quota](../logs/R6.run1259.log) · [Lỗi coverage lần 1](/home/vantai/papers/r2/p3e2/R6/logs/coverage.log) · [Lỗi coverage lần 2](/home/vantai/papers/r2/p3e2/R6/logs/coverage_verified.log)
- **Dò phụ.** `rg: command not found` nên dùng `find` và `grep`. `git rev-parse` trả `fatal: not a git repository (or any of the parent directories): .git` tại thư mục báo cáo. Một lượt dò schema arm có `KeyError: 'ul_tb_lost'`, tên cột thực tế là `tb_lost_ul` hoặc `tb_lost_ul_app`. Số TB trong báo cáo lấy trực tiếp từ checkpoint.
- **Lỗi đã lưu của X1.** Hai lần setup GCP có `/usr/bin/python3: No module named pip` và `ERROR: Can not perform a '--user' install. User site-packages are disabled for this Python.` Hai lần SSH có `ssh: connect to host <VM_IP> port 22: Connection timed out`. Merge lần đầu có `ValueError: 'out_x1_03/checkpoints/AR102_64_base_H.npz' is not in the subpath of '/home/vantai/papers/r2/p3e2/X1'`. Lượt GCP chính báo BrokenProcessPool ở mục 1. Các kết quả sau phục hồi được kiểm trên dữ liệu đã tải về. [Log setup GCP](/home/vantai/papers/r2/p3e2/X1/out_x1_01/pipeline.log) · [Log thử lại](/home/vantai/papers/r2/p3e2/X1/out_x1_02/pipeline.log) · [Log merge](/home/vantai/papers/r2/p3e2/X1/logs/score_initial.log) · [Lỗi và thời gian X1](../X1/REPORT.md)

Kết quả xác nhận M1 và M3 giữ theo thước đo X1, M2 mất flip khi bật riêng H hoặc S ở hai ca tải gốc, M5 giảm chủ yếu ở UL loss, còn cực đại site regret của lưới đầy đủ dưới H và H+S đều dưới 0,3 frame/s. H bật nhiều thay đổi HARQ cùng lúc nên số liệu dò được ảnh hưởng gộp. Việc tái lập với các seed cũ củng cố kết luận trong mô phỏng. Hành vi mạng thương mại và GPU production vẫn cần đo trên cùng đồng hồ. Phép đo giảm bất định nhất là một cặp trace 64 s ở 4/8 Mbps, ρ_GPU xấp xỉ 1, ghi giờ UL reassembly, GPU enqueue/dequeue/drop và frame về UE để kiểm trực tiếp cơ chế giảm tải GPU của M2.

**Tệp lưu kết quả:** [khóa R6](CHOICES.md) · [SHA report](SHA256SUMS) · [mã, logs và raw replay](/home/vantai/papers/r2/p3e2/R6) · [SHA dữ liệu R6](/home/vantai/papers/r2/p3e2/R6/SHA256SUMS) · [cấu hình X1](/home/vantai/papers/r2/p3e2/X1/inputs/plan_v2.csv).

1. Vì sao cả H và S đều làm M2 mất flip dù tác động lên hai chặng khác nhau?
2. Vì sao 52 TB mất trên 5 triệu TB trong unit test và 811 frame miss tại A030060 mô tả hai đại lượng khác nhau?
