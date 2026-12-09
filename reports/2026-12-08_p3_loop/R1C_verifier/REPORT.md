**Người thực hiện** Codex (job R1C, theo brief do Claude soạn). Tác giả chưa đọc.

Người phụ trách nghiên cứu Doan Van Tai.

# R1C. Kiểm giá trị của quyết định trước cutover

## Mục tiêu

Đo mức loss còn có thể giảm khi dùng trạng thái quan sát để chọn thời điểm hoặc procedure cutover. Timing chọn commit ngay hoặc chờ 10, 20, 50, 100 ms. Maintenance giới hạn thời gian chờ ở 50, 100 hoặc 200 ms. Mobility thêm độ trễ đường cũ 0, 2, 5, 10 hoặc 20 ms cho frame phát từ trigger đến trước commit. Procedure chọn G1 plain switch, G2 overlap có duplicate suppression, G4 buffer and drain hoặc G6 End Marker tại cùng mốc commit và cùng cặp đường cũ, đường mới của design.

## Mô hình và thay đổi code

R1C dùng bản sao M10 với slot 0,5 ms và HARQ off. Theo release clock, frame XR đạt deadline nếu mọi PDU hoàn thành chậm nhất ở slot `release + B_app − 1`. Loss `L` là số frame đạt deadline ở matched no-cutover control trừ số frame đạt ở cutover, trên các frame phát trong cửa sổ từ commit đến commit cộng 100 hoặc 200 ms, gồm cả hai biên. Hai run dùng chung seed, channel và đối thủ. Điểm quyết định timing mobility cộng loss của phần phát từ trigger đến trước commit. Độ nhạy cửa sổ được kiểm bằng `trigger_window_loss` từ trigger đến trigger cộng W và `m10_lookback_loss` có thêm các frame trước commit.

Code bổ sung forwarding penalty theo release và G6 theo đuôi gói đang truyền trên đường cũ. Bộ premise sinh từng action và tính điểm cho hai receiver. Bộ summary tính mean, median và CI 95% ghép cặp bằng 2.000 lượt bootstrap theo seed. Bộ checks đối chiếu đẳng thức loss, headroom và các cặp seed. [Mô hình traffic](code/p3m/traffic.py#L100) · [Premise](code/runs/verifier_premise.py#L301) · [Summary](code/runs/verifier_summary.py) · [Checks](code/runs/verifier_checks.py) · [Tham số và nguồn](PARAMS.md)

## Baseline và cách tune

Scheduler của mọi action là EDF-drop I1. R1C giữ margin 530 B và grid trọng số 0,5/1/2/4/8 như M10. Mỗi design và W chọn `c_ctrl` trên no-cutover controls của 10 train seed bằng upper endpoint của own-point gap. Nếu hòa, ưu tiên số frame bảo vệ đạt deadline cao hơn rồi tên policy. Floor dịch vụ đối thủ tính theo frame XR hoặc số PDU đồng kích thước tương đương floor theo byte với CBR và burst. Cờ `c_ctrl_certified` ghi khi lựa chọn được chứng nhận tối ưu trên grid. [Tune EDF-drop](code/runs/verifier_premise.py#L216)

Default timing dùng commit ngay với generator của design, default procedure dùng G1. Fixed chọn trong toàn bộ action hợp lệ theo loss trung bình nhỏ nhất của train seeds, rồi dịch vụ đối thủ lớn nhất, rồi mốc sớm hơn hoặc thứ tự G1/G2/G4/G6. Hindsight chọn loss thấp nhất riêng trên từng test seed cùng quy tắc hòa. Với mỗi seed, `V_hind = L_default − L_hind`, `V_fixed = L_default − L_fixed` và `H = V_hind − V_fixed = L_fixed − L_hind`. Loss cell có mean `L_fixed ≥ 0,5` frame/cutover. Các cell có loss âm vẫn tính trong mẫu số kiểm H. Pilot cân bằng độ trễ hai đường đã đưa loss âm về 0 trong 4/4 trường hợp G1/G6 được thử. [Fixed và hindsight](code/runs/verifier_summary.py#L50) · [Pilot cân bằng độ trễ](results/pilot_path_diagnostic.csv)

## Kết quả theo vùng

Mỗi design GCP dùng train seeds 18000–18009 và test seeds 28000–28009. Mẫu số chính gồm 16 cell timing trên mỗi design, tương ứng 2 cửa sổ và 8 cấu hình trigger, cùng 2 cell procedure trên mỗi receiver. `core` có 9 design G1/G3/G4/G6 và 3 design G2/G5 làm đối chứng. `stress` dùng tải 0,9–1,1, 4 đối thủ, CBR và burst ở 3 và 30 km/h, với procedure G4/G6 đặt hold sát PDB. `deadline` đặt cả timing hold sát PDB cho G4/G6. `reduced` là hai design G4 đã bổ sung trên GCP sau lượt local, với tải 1,1, 4 đối thủ, CBR và burst ở 30 km/h.

| Vùng GCP | Design | Timing maintenance H < 0,5 | Timing mobility H < 0,5 | Timing tổng H < 0,5 | Procedure H < 0,5 mỗi receiver | Loss cells timing / procedure |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| core, production XR 3 km/h | 9 | 39/54 | 76/90 | 115/144 | 18/18 | 16/144 và 0/18 |
| stress | 16 | 65/96 | 120/160 | 185/256 | 32/32 | 49/256 và 0/32 |
| deadline | 8 | 41/48 | 69/80 | 110/128 | 16/16 | 0/128 và 0/16 |
| reduced, lát G4 | 2 | 12/12 | 20/20 | 32/32 | 4/4 | 0/32 và 0/4 |
| core, đối chứng G2/G5 | 3 | 18/18 | 30/30 | 48/48 |  | 16/48 |

Trong `core`, H timing dưới ngưỡng ở 32/32 cell tải 0,7, 37/48 ở tải 0,9 và 46/64 ở tải 1,1. Cả 16 loss cell timing thuộc G3. Hindsight đạt đồng thời gain tuyệt đối 0,5 frame/cutover, gain tương đối 20% và CI 95% có cận dưới dương ở 0/16 loss cell `core`, và 8/49 ở `stress`. Tám cell này đều là G3 break 159 ms với burst 3 km/h và `X = 0` hoặc maintenance. Trong `core`, mean `V_hind` là 0,150 và mean `V_fixed` là −0,051 frame/cutover trên 144 cell timing. Fixed được chọn trên train nên có thể thua default ở test. Trong `stress`, hai số tương ứng là 0,325 và 0,021 trên 256 cell. [Bảng vùng core](results/gcp_core_summary/regions.csv) · [Bảng vùng stress](results/gcp_stress_summary/regions.csv) · [Bảng vùng deadline](results/gcp_deadline_summary/regions.csv) · [Bảng vùng reduced](results/gcp_reduced_summary/regions.csv)

Hai ví dụ loss cell dùng G3 break 159 ms, tải 1,1, 4 đối thủ, 3 km/h, W 200 ms và maintenance cap 100 ms. Loss và H tính bằng frame/cutover trên 10 cặp test seed. Các số dịch vụ theo thứ tự default, fixed và hindsight, với cùng cohort đối thủ từ trigger đến trigger cộng W cộng 100 ms.

| Vùng | L default / fixed / hindsight | Fixed loss theo pp offered | H mean / median / CI 95% | H trên fixed loss | Dịch vụ đối thủ |
| --- | --- | ---: | --- | ---: | --- |
| core, XR | 4,9 / 5,8 / 4,8 | 48,33 | 1,0 / 0,0 / [0,2, 1,8] | 17,2% | 608 / 600 / 609 trên 718 frame XR |
| stress, burst | 2,8 / 3,8 / 2,7 | 31,67 | 1,1 / 0,5 / [0,3, 2,0] | 28,9% | 28.953.370 / 28.786.420 / 29.090.110 trên 38.943.870 B |

Hindsight chỉ hơn commit ngay 0,1 frame/cutover trong cả hai ví dụ. Trên toàn bộ 144 cell timing `core`, chênh lệch dịch vụ hindsight so với fixed nằm trong [−2,50, +2,29] pp. Với 256 cell `stress`, khoảng này là [−0,17, +1,22] pp. Bảng frontier lưu loss tuyệt đối, loss theo pp offered, dịch vụ và trạng thái Pareto cho từng action ở mỗi cell. Bảng pairs giữ cả dịch vụ của comparator hindsight theo từng seed. [Frontier core](results/gcp_core_summary/frontier.csv) · [Frontier stress](results/gcp_stress_summary/frontier.csv) · [Frontier deadline](results/gcp_deadline_summary/frontier.csv) · [Frontier reduced](results/gcp_reduced_summary/frontier.csv)

Pilot đủ 4 design với một test seed cho 50/64 cell timing và 8/8 cell procedure mỗi receiver dưới ngưỡng. Ba design local đủ 20 seed cho 25/48 và 6/6, với 0/54 loss cell chính. Trong đó hai design local G1 CBR/burst có 9/32 cell timing dưới ngưỡng theo mốc commit và 32/32 theo trigger. Hai design G4 của lượt local bị timeout và đã hoàn tất trên GCP. Pilot chỉ dùng để thăm dò vì CI với một test seed suy biến. [Pilot](results/pilot_complete_summary/cells.csv) · [Lát local](results/local_validated_summary/cells.csv) · [Log timeout](logs/local_reduced.log)

## Cơ chế và dự đoán phụ

### Timing và cohort frame

Cửa sổ chính bắt đầu tại commit nên dời commit thay đổi tập frame được chấm. Cửa sổ neo trigger giữ nguyên thời điểm release đầu và cuối cho mọi action. Với `trigger_window_loss`, chọn lại fixed trên cùng train seeds và hindsight trên cùng test seeds để so hai cận với cùng tập action. Cột cuối kiểm thêm chính cặp action đã chọn theo điểm chính trên cohort neo trigger, giữ nguyên mô phỏng và lựa chọn.

| Vùng | H trung bình chính → neo trigger, frame/cutover | H < 0,5 khi neo trigger | Cell ban đầu có H ≥ 0,5 nhưng xuống dưới ngưỡng | Gain trung bình của chính cặp action cũ khi neo trigger |
| --- | --- | ---: | ---: | ---: |
| core | 0,201 → 0,047, giảm 76,5% | 142/144 | 28/29 | −0,124 |
| stress | 0,303 → 0,088, giảm 71,1% | 251/256 | 70/71 | +0,051 |
| deadline | 0,204 → 0,073, giảm 64,0% | 128/128 | 18/18 | +0,021 |
| reduced, lát G4 | 0,081 → 0,103 | 32/32 | 0 cell ban đầu đạt ngưỡng | +0,119 |

Trong `core`, mức chênh trung bình 0,154 frame/cutover và dấu âm khi chấm lại đúng cặp action cho thấy phần lớn headroom timing đo được phụ thuộc vào cohort. Với mobility, cửa sổ chính đã tính đoạn chờ từ trigger, nên giữ mốc cuối tại trigger cộng W chủ yếu loại phần đuôi được thêm do commit muộn. Với maintenance, cả đầu và cuối cửa sổ cùng đổi. Các mức giảm là độ nhạy theo cửa sổ, do đó phần trăm này đo mức thay đổi của cận khi chuẩn hóa cohort và thời gian theo dõi. Trên cùng cohort, `stress` vẫn có 5/36 loss cell đạt ba ngưỡng gain và CI, đều ở G3 break 159 ms. `core` có 0/13. [Cells core](results/gcp_core_summary/cells.csv) · [Cells stress](results/gcp_stress_summary/cells.csv) · [Cells deadline](results/gcp_deadline_summary/cells.csv) · [Cells reduced](results/gcp_reduced_summary/cells.csv)

Dự đoán về biến thiên RAN chỉ được ủng hộ một phần. Trong `stress`, chuyển CBR sang burst tăng H ở 52/128 cặp, giảm ở 46/128 và hòa ở 30/128, chênh trung bình +0,038 frame/cutover. Tăng tốc độ từ 3 lên 30 km/h giảm H trung bình 0,084 trên 128 cặp `stress` và tăng 0,039 trên 64 cặp `deadline`. Với mobility, tăng X từ 0 lên 20 ms giảm H trong 9/18 cặp `core` và hòa trong 9/18, trung bình −0,217 frame/cutover. Trong `stress`, mức thay đổi trung bình là −0,147 trên 32 cặp, gồm 15 giảm, 2 tăng và 15 hòa. Trong `deadline`, mức thay đổi là +0,006 trên 16 cặp. Dự đoán V2 vượt V0 quanh tải 0,9–1,1 chưa được thử. [Ghép cặp core](results/gcp_core_summary/contrasts.csv) · [Ghép cặp stress](results/gcp_stress_summary/contrasts.csv) · [Ghép cặp deadline](results/gcp_deadline_summary/contrasts.csv)

### Procedure và receiver

| Vùng | Cặp seed × W | G1 tối ưu, gồm hòa | G2 tối ưu, gồm hòa | G4 tối ưu, gồm hòa | G6 tối ưu, gồm hòa |
| --- | ---: | ---: | ---: | ---: | ---: |
| core | 180 | 177/180 | 177/180 | 180/180 | 136/180 |
| stress | 320 | 310/320 | 310/320 | 319/320 | 288/320 |
| deadline | 160 | 160/160 | 160/160 | 160/160 | 153/160 |
| reduced, lát G4 | 40 | 40/40 | 40/40 | 40/40 | 39/40 |

G4 thắng riêng 3/180 cặp `core` và 6/320 cặp `stress`. G6 thắng riêng ở seed 28003 của design `stress` G3 break 159 ms, CBR, 3 km/h, W 100 ms. Loss G6 là −1 frame, còn G1/G2/G4 đều 0. Vì vậy thứ hạng G4 phản ánh điều kiện thí nghiệm và cách chấm. Khi chấm thêm frame trước commit theo lookback M10, G4 đứng đầu hoặc hòa ở 75/180 cặp `core` và 275/320 cặp `stress`. Mean H procedure là 0 ở 18 cell `core` và 0,025 frame/cutover trên 32 cell `stress`, cho cả hai receiver. [Checks core](logs/gcp_core_checks.log) · [Checks stress](logs/gcp_stress_checks.log) · [Checks deadline](logs/gcp_deadline_checks.log) · [Checks reduced](logs/gcp_reduced_checks.log)

G1 và G2 đồng điểm theo cơ chế sinh gói. Với duplicate suppression, G2 lấy đường nhanh hơn trong overlap, và đường mới nhanh hơn hoặc bằng đường cũ trong cả 35/35 design có họ procedure trên GCP. G4 giữ các frame phát trước commit, nằm ngoài cohort chấm chính, dù lịch drain của chúng vẫn có thể đổi mức cạnh tranh RAN trong cohort. G6 dời ingress của traffic mới đến khi đường cũ đã drain và qua thời gian hold, nên có thể làm frame sau commit trễ thêm. [Sinh traffic](code/p3m/traffic.py#L100)

Receiver in-order giao frame đã nhận đủ PDU khi mọi frame trước đó đã giao hoặc đã hết hạn. Trên 5.600/5.600 tổ hợp design, seed, W và procedure ghép giữa hai receiver, số frame đạt deadline và loss trùng nhau. Với ngân sách deadline cố định và slot release tăng nghiêm ngặt theo frame ID, `d_prev + 1 ≤ d_current`. Frame cũ đã giao hoặc được giải phóng chậm nhất ở slot `d_prev + 1`, nên thứ tự có thể đổi thời điểm giao nhưng giữ nguyên nhãn đúng hạn của frame hiện tại. Một receiver có timer reorder độc lập với application expiry, giữ frame qua deadline của nó, sẽ làm loss nhạy hơn với thứ tự. Mô hình đã thử lấy cảm hứng từ giao có thứ tự và xử lý khi hết `t-Reordering` của PDCP, với timeout thay bằng deadline XR. [ETSI TS 138 323 V18.5.0, mục 5.2.2.1 và 5.2.2.2](/home/vantai/papers/r2/p3loop/R1C_verifier/ETSI_TS_138_323_V18.5.0.pdf) · [Cách chấm receiver](code/runs/verifier_premise.py#L122)

## Nhãn theo mục 4

**KILL tại Bước 1 trên lát cắt production `core`.** Áp dụng phạm vi trong bàn giao ngày 08/12/2026 của Claude. Tỷ lệ cell có H dưới 0,5 frame/cutover đạt 115/144 (79,9%) cho timing và 18/18 (100%) cho procedure, đều vượt hai phần ba. Vùng stress còn hiệu ứng hindsight hẹp ở G3, với 8/49 loss cell qua ba ngưỡng gain và CI. Các số này là cận cho quyết định có biết tương lai. Tiêu chí KEEP ở R1_COMMON §4 cần gain của một verifier triển khai được cùng kết quả về đối thủ, oracle và dự đoán phụ. [Brief R1C](../briefs/R1C.md) · [Quy tắc chung](../briefs/R1_COMMON.md) · [Bàn giao](CLAUDE_NOTE.md)

## Kiểm chứng và artifact

- Claude chạy `gcp/pipeline.sh` trên n2-highcpu-32 với tối đa 31 tiến trình design phía GCP, khác cấu hình ba worker trong RUNPLAN. Pipeline từ 21:57:32 đến 22:15:47 giờ địa phương. Cả 38/38 design thoát mã 0 và 11/11 test verifier đạt trong 1,63 s. Ba SHA-256 của đầu vào khớp RUNPLAN. Theo bàn giao, checksum danh sách file thu về khớp VM. [Pipeline](gcp/pipeline.sh) · [Log GCP](logs/gcp_pipeline.log) · [RUNPLAN](RUNPLAN.md)
- Claude chấm bằng `runs.verifier_summary` và kiểm bằng `runs.verifier_checks` trên từng mode. Lượt checks đầu trùng glob với thư mục summary và lỗi tìm `configuration.json`. Lượt sau dùng đúng các shard và cả 4/4 mode đạt. Các log lỗi vẫn lưu với hậu tố `_attempt1_globbed_summary.log`.
- Từ `code/`, lệnh cho mỗi shard GCP có dạng `timeout 7200 "$P" -m runs.verifier_premise "$mode" --workers 1 --design-offset "$offset" --design-count 1 --out "$raw_shard"`. Lệnh chấm là `"$P" -m runs.verifier_summary "${raw_dirs[@]}" --out "$summary"` và lệnh kiểm là `"$P" -m runs.verifier_checks "${raw_dirs[@]}" --summary "$summary"`. `raw_dirs` là danh sách các shard của mode.
- Codex chạy `timeout 90s "$P" -` từ `code/`, với script kiểm CSV qua stdin và độc lập với scorer, dùng Python cùng biến môi trường của brief. Kiểm 70.480 dòng thô và 29.920 cặp trong bảng chấm ở 38 shard, gồm phạm vi seed, tập action, đẳng thức loss và H, lựa chọn fixed/hindsight, mean, median, bootstrap CI và dịch vụ đối thủ. Dùng các cột objective trong `cells.csv` để đếm H theo vùng. So cùng action của `pairs.csv` với `trigger_window_loss` ở raw để kiểm độ nhạy cohort. Chạy `sha256sum` lại trên ba đầu vào local và PDF ETSI, cả 4 checksum khớp. Dùng `pdftotext` để kiểm hai mục receiver trong PDF.
- Codex chạy `timeout 90s "$P" -m pytest -q -p no:cacheprovider tests/test_verifier_premise.py tests/test_verifiers.py` từ `code/` ở lượt chốt và đạt 11/11 trong 2,06 s. Lượt local trước đó đạt 85/85 trong 78,18 s với `timeout 240s "$P" -m pytest -q -p no:cacheprovider tests screen`. [Log 85 test](logs/r1c_tests_final.log)
- CSV thô và `configuration.json` nằm trong từng shard `results/gcp_<mode>_<design>`. Mỗi thư mục summary giữ `cells.csv`, `pairs.csv`, `frontier.csv`, `regions.csv` và `contrasts.csv`. Lượt chốt cập nhật báo cáo và nhật ký dựa trên các artifact này. Không tạo biểu đồ. [Cấu hình core mẫu](results/gcp_core_00/configuration.json) · [Cặp core](results/gcp_core_summary/pairs.csv) · [Cặp stress](results/gcp_stress_summary/pairs.csv) · [Nhật ký](TRIALS.md)

## Những gì chưa làm

Các mode `local` 72 design và `full` 1.332 design, arrival clock phụ và seed xác nhận 68000–68999 chưa chạy. Lưới full release có 900 design G1/G3/G4/G6, tương ứng 14.400 cell timing và 1.800 cell procedure mỗi receiver, cùng 432 design đối chứng. Kết luận KILL có phạm vi `core` theo bàn giao. Gate của RUNPLAN dành cho lưới full vẫn thiếu dữ liệu. V0–V4 đã có code và unit test từ lượt trước, còn benchmark regret, phần H thu được, coverage, unsafe approvals và latency từng quyết định chưa chạy. [Code V0–V4](code/runs/verifiers.py) · [Bộ benchmark](code/runs/verifier_evaluate.py) · [Gate full](code/runs/verifier_gate.py)

## Bước tiếp theo đề xuất

Dừng benchmark R1C sau phép thử tiền đề. Giữ trường hợp G3 break dài trong vùng stress như giả thuyết hẹp về timing. Nếu cần kiểm lại giả thuyết đó cho Paper 3, dùng cohort neo trigger trên dữ liệu mới và giữ commit ngay trong tập đối chứng.
