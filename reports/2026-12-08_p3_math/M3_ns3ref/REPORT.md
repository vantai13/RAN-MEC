# M3 · Tham chiếu native ns-3 v07 cho mô hình slot-level

**Người thực hiện** Codex (job M3, 08/12/2026, theo `briefs/M3_ns3ref.md` do Claude soạn). Tác giả chưa đọc. Dòng này do Claude sửa lúc 15:17 vì bản gốc ghi nhầm tác giả là người thực hiện.

Tái phân tích 7,452 arm-episode từ chín panel đã lưu. SHA-256 của từng CSV khớp manifest; số offered, miss, decline, nhãn SLA, tập inherited miss, miss cạnh tranh và mốc bật mượn khớp `scored.jsonl`. Từ đây, mọi tổng hợp được ghi là **calculation** trên raw trace.

## Thiết lập và cách đếm

- **Dev** `dev_epa/dev_eva` gồm lưới mốc cố định và receiver. `boost_epa/boost_eva` và `mac_epa/mac_eva` dùng lại seed dev theo kênh. **Truth** `truth_epa/truth_eva` là panel v07 với seed riêng. `mac_confirm` là panel truth EVA riêng cho MAC drain. Hai thư mục capture dev bị gián đoạn được giữ ở nguồn, ngoài tập panel có manifest hoàn tất. Toàn bộ roster, seed và nguồn từng tham số nằm trong [old_params.md](old_params.md).

- Deadline 12 ms tính từ release đến tái lắp ở RLC cho protected và đến UDP RX cho competitor. Cửa sổ offered của SLA protected là [320,368) ms, của competitor là [320,388) ms. Gói bị từ chối vẫn nằm trong offered và tính miss. Nhãn SLA là miss ≤5% số offered protected.

- Inherited trong bảng đảo nhãn gồm mọi packet ID offered trước cutover (336 ms + 100 ns), kể cả prefill và warm-up. Mục `inherited_scored` cùng `new` trong JSON cho phép cộng lại đúng mẫu số SLA. Hai chiều đảo nhãn ghép theo episode + packet ID với `radio3_now`. Incumbent ở đây là RR v07 có admission và spare theo gate.

## Mốc V5 từ các panel truth

### Byte cấp và byte sử dụng theo TTI

Proxy audit lấy byte nhận trong [320,368) ms chia cho TBS cấp mới cùng cửa sổ. Với UE cạnh tranh, mỗi UDP RX 500 B được quy thành 530 B RLC; trace chỉ ghi grant và RX cho UE này. Vì grant và RX khác tầng, lệch thời điểm và có HARQ, phần bù của proxy chỉ là ước lượng byte không dùng. Với UE bảo vệ, `piece/pdu` cho phép đo trực tiếp byte SDU/PDU chuyển xuống MAC ở TTI cấp mới và phần TBS cấp mới chưa chứa PDU đã quan sát.

| Panel, incumbent, profile | n | TBS mới competitor (B) | RX quy đổi competitor (B) | RX/TBS mới | Phần bù proxy | TBS mới protected (B) | PDU protected (B) | Grant mới protected chưa dùng |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| truth_epa, 0 | 0 | 8,553,492 | 4,121,280 | 48.18% | 51.82% | 8,451,513 | 8,013,789 | 437,724 B (5.18%) |
| truth_epa, 1 | 0 | 8,560,440 | 6,774,460 | 79.14% | 20.86% | 8,326,731 | 7,905,792 | 420,939 B (5.06%) |
| truth_eva, 0 | 0 | 8,564,505 | 4,121,280 | 48.12% | 51.88% | 8,474,238 | 8,052,652 | 421,586 B (4.97%) |
| truth_eva, 1 | 0 | 8,559,162 | 6,777,110 | 79.18% | 20.82% | 8,477,703 | 8,046,913 | 430,790 B (5.08%) |

Mốc **48,2%** của audit là tỷ lệ *sử dụng* ước lượng ở profile 0 của `truth_epa`. Phần bù tương ứng là **51,8%**. CSV nén theo panel giữ grant mới, HARQ retry, MCS, PRB, byte RX theo TTI [220,460) ms và cột byte sử dụng tại MAC của protected. Ô trống cho byte dùng competitor biểu thị giá trị thiếu ở biên MAC. [Các CSV theo TTI](tti/)

### Thời điểm bật mượn và mượn thực tế

Ở rate 5 và arm `ack1000_g4_r16`, **18/18** ca có mượn thực bật ở 348 ms; **18/18** cấp RBG mượn đầu tiên ngay TTI đó, và **18/18** có TTI expiry bằng 348. Gói admitted kế thừa cuối trễ ở **14/18** ca; còn **4/18** gói cuối đúng hạn. Deadline cuối quan sát được là 347.220 ms. Ở thời điểm kiểm tra trước TTI 348 là 347.999990 ms, đã nhận reply ở 18/18 ca. Điều kiện ACK và expiry đều thỏa khi enable trong các ca này, nên trace chỉ xác định được mốc hành động chung. JSON giữ từng deadline gốc, reassembly, reply và hai mốc mượn để phân biệt các trường hợp. Suy ra đã mượn từ hai DCI mới trong cùng TTI có enable: đối thủ nhận dưới tám nhóm, bằng phần RR tám nhóm trừ số nhóm thực cấp. HARQ được ghi riêng.

### So sánh arm trên truth

### truth_epa

Mẫu số ở incumbent là 28,032/29,115 gói kế thừa và 17,002/34,344 gói cạnh tranh đúng hạn. Mỗi đảo chiều đúng→trễ xuất phát từ tập đúng hạn, mỗi đảo chiều trễ→đúng từ phần còn lại.

| Arm | Bảo vệ đúng hạn / offered | Kế thừa đúng→trễ / trễ→đúng | Cạnh tranh đúng→trễ / trễ→đúng | Ca đạt SLA |
|---|---:|---:|---:|---:|
| `radio3_now` | 23,739/34,992 (67.84%) | 0 / 0 | 0 / 0 | 87/162 |
| `fixed332` | 25,145/34,992 (71.86%) | 0 / 107 | 0 / 2 | 92/162 |
| `timed340_g4` | 25,086/34,992 (71.69%) | 0 / 80 | 0 / 0 | 92/162 |
| `expiry_g4` | 24,273/34,992 (69.37%) | 0 / 0 | 0 / 0 | 86/162 |
| `ack1000_g4_r16` | 24,277/34,992 (69.38%) | 0 / 0 | 0 / 0 | 86/162 |
| `ack4000_g4_r16` | 24,273/34,992 (69.37%) | 0 / 0 | 0 / 0 | 86/162 |
| `acklost_g4` | 24,273/34,992 (69.37%) | 0 / 0 | 0 / 0 | 86/162 |

### truth_eva

Mẫu số ở incumbent là 27,884/29,100 gói kế thừa và 17,018/34,344 gói cạnh tranh đúng hạn. Mỗi đảo chiều đúng→trễ xuất phát từ tập đúng hạn, mỗi đảo chiều trễ→đúng từ phần còn lại.

| Arm | Bảo vệ đúng hạn / offered | Kế thừa đúng→trễ / trễ→đúng | Cạnh tranh đúng→trễ / trễ→đúng | Ca đạt SLA |
|---|---:|---:|---:|---:|
| `radio3_now` | 22,847/34,992 (65.29%) | 0 / 0 | 0 / 0 | 72/162 |
| `fixed332` | 24,705/34,992 (70.60%) | 4 / 167 | 1 / 1 | 80/162 |
| `timed340_g4` | 24,472/34,992 (69.94%) | 7 / 67 | 0 / 0 | 78/162 |
| `expiry_g4` | 23,733/34,992 (67.82%) | 0 / 0 | 0 / 0 | 73/162 |
| `ack1000_g4_r16` | 23,738/34,992 (67.84%) | 0 / 0 | 0 / 0 | 73/162 |
| `ack4000_g4_r16` | 23,734/34,992 (67.83%) | 0 / 0 | 0 / 0 | 73/162 |
| `acklost_g4` | 23,733/34,992 (67.82%) | 0 / 0 | 0 / 0 | 73/162 |

So theo nhãn từng ca, receiver 1 ms và fixed expiry cho cùng kết quả ở 2/2 truth panel. Các bảng vẫn giữ đảo nhãn protected/competitor ở mốc cố định để đối chiếu trade-off, cùng cả hai chiều win/loss trong JSON.

## D1 · Đường đánh đổi trên dev

Trục ngang đếm đúng→trễ so với incumbent theo từng lớp. Trục dọc là tỷ lệ gói bảo vệ đúng hạn gộp theo packet. Điểm chồng nhau là các cấu hình đạt cùng hai metric. `fixed348` là comparator fixed-expiry cap 3 của hai panel này. Cả hai hình đều dùng dữ liệu đã lưu.

[Hình dev EPA](dev_epa/tradeoff.png) · [Hình dev EVA](dev_eva/tradeoff.png) · [Bảng CSV all arms](tradeoff.csv)

### dev_epa

Mẫu số ở incumbent là 9,374/9,690 gói kế thừa và 5,639/11,448 gói cạnh tranh đúng hạn. Mỗi đảo chiều đúng→trễ xuất phát từ tập đúng hạn, mỗi đảo chiều trễ→đúng từ phần còn lại.

| Arm | Bảo vệ đúng hạn / offered | Kế thừa đúng→trễ / trễ→đúng | Cạnh tranh đúng→trễ / trễ→đúng | Ca đạt SLA |
|---|---:|---:|---:|---:|
| `radio3_now` | 7,905/11,664 (67.77%) | 0 / 0 | 0 / 0 | 28/54 |
| `fixed332` | 8,366/11,664 (71.72%) | 0 / 24 | 0 / 1 | 32/54 |
| `fixed336` | 8,341/11,664 (71.51%) | 0 / 18 | 0 / 0 | 32/54 |
| `fixed340` | 8,283/11,664 (71.01%) | 0 / 18 | 0 / 0 | 30/54 |
| `fixed344` | 8,154/11,664 (69.91%) | 0 / 4 | 0 / 0 | 30/54 |
| `fixed348` | 7,959/11,664 (68.24%) | 0 / 0 | 0 / 0 | 29/54 |
| `ack0_r16_fixed` | 7,972/11,664 (68.35%) | 0 / 0 | 0 / 0 | 30/54 |
| `ack0_r16_queue` | 7,971/11,664 (68.34%) | 0 / 0 | 0 / 0 | 30/54 |
| `ack0_r546_fixed` | 7,950/11,664 (68.16%) | 0 / 0 | 0 / 0 | 30/54 |
| `ack0_r546_queue` | 7,949/11,664 (68.15%) | 0 / 0 | 0 / 0 | 30/54 |
| `ack1000_r1076_queue` | 7,905/11,664 (67.77%) | 0 / 0 | 0 / 0 | 28/54 |
| `ack1000_r16_fixed` | 7,972/11,664 (68.35%) | 0 / 0 | 0 / 0 | 30/54 |
| `ack1000_r16_queue` | 7,971/11,664 (68.34%) | 0 / 0 | 0 / 0 | 30/54 |
| `ack1000_r546_fixed` | 7,950/11,664 (68.16%) | 0 / 0 | 0 / 0 | 30/54 |
| `ack1000_r546_queue` | 7,949/11,664 (68.15%) | 0 / 0 | 0 / 0 | 30/54 |
| `ack2000_r16_fixed` | 7,971/11,664 (68.34%) | 0 / 0 | 0 / 0 | 30/54 |
| `ack2000_r16_queue` | 7,971/11,664 (68.34%) | 0 / 0 | 0 / 0 | 30/54 |
| `ack2000_r546_fixed` | 7,948/11,664 (68.14%) | 0 / 0 | 0 / 0 | 30/54 |
| `ack2000_r546_queue` | 7,948/11,664 (68.14%) | 0 / 0 | 0 / 0 | 30/54 |
| `ack4000_r16_fixed` | 7,969/11,664 (68.32%) | 0 / 0 | 0 / 0 | 30/54 |
| `ack4000_r16_queue` | 7,968/11,664 (68.31%) | 0 / 0 | 0 / 0 | 30/54 |
| `ack4000_r546_fixed` | 7,947/11,664 (68.13%) | 0 / 0 | 0 / 0 | 30/54 |
| `ack4000_r546_queue` | 7,947/11,664 (68.13%) | 0 / 0 | 0 / 0 | 30/54 |
| `ack500_r16_fixed` | 7,972/11,664 (68.35%) | 0 / 0 | 0 / 0 | 30/54 |
| `ack500_r16_queue` | 7,971/11,664 (68.34%) | 0 / 0 | 0 / 0 | 30/54 |
| `ack500_r546_fixed` | 7,950/11,664 (68.16%) | 0 / 0 | 0 / 0 | 30/54 |
| `ack500_r546_queue` | 7,949/11,664 (68.15%) | 0 / 0 | 0 / 0 | 30/54 |
| `acklost` | 7,959/11,664 (68.24%) | 0 / 0 | 0 / 0 | 29/54 |

### dev_eva

Mẫu số ở incumbent là 9,218/9,696 gói kế thừa và 5,701/11,448 gói cạnh tranh đúng hạn. Mỗi đảo chiều đúng→trễ xuất phát từ tập đúng hạn, mỗi đảo chiều trễ→đúng từ phần còn lại.

| Arm | Bảo vệ đúng hạn / offered | Kế thừa đúng→trễ / trễ→đúng | Cạnh tranh đúng→trễ / trễ→đúng | Ca đạt SLA |
|---|---:|---:|---:|---:|
| `radio3_now` | 7,715/11,664 (66.14%) | 0 / 0 | 0 / 0 | 26/54 |
| `fixed332` | 8,230/11,664 (70.56%) | 0 / 45 | 0 / 0 | 28/54 |
| `fixed336` | 8,187/11,664 (70.19%) | 0 / 37 | 0 / 0 | 28/54 |
| `fixed340` | 8,110/11,664 (69.53%) | 0 / 21 | 0 / 0 | 26/54 |
| `fixed344` | 7,946/11,664 (68.12%) | 3 / 0 | 0 / 0 | 26/54 |
| `fixed348` | 7,821/11,664 (67.05%) | 0 / 0 | 0 / 0 | 26/54 |
| `ack0_r16_fixed` | 7,821/11,664 (67.05%) | 0 / 0 | 0 / 0 | 26/54 |
| `ack0_r16_queue` | 7,821/11,664 (67.05%) | 0 / 0 | 0 / 0 | 26/54 |
| `ack0_r546_fixed` | 7,777/11,664 (66.68%) | 0 / 0 | 0 / 0 | 26/54 |
| `ack0_r546_queue` | 7,777/11,664 (66.68%) | 0 / 0 | 0 / 0 | 26/54 |
| `ack1000_r1076_queue` | 7,715/11,664 (66.14%) | 0 / 0 | 0 / 0 | 26/54 |
| `ack1000_r16_fixed` | 7,821/11,664 (67.05%) | 0 / 0 | 0 / 0 | 26/54 |
| `ack1000_r16_queue` | 7,821/11,664 (67.05%) | 0 / 0 | 0 / 0 | 26/54 |
| `ack1000_r546_fixed` | 7,777/11,664 (66.68%) | 0 / 0 | 0 / 0 | 26/54 |
| `ack1000_r546_queue` | 7,777/11,664 (66.68%) | 0 / 0 | 0 / 0 | 26/54 |
| `ack2000_r16_fixed` | 7,821/11,664 (67.05%) | 0 / 0 | 0 / 0 | 26/54 |
| `ack2000_r16_queue` | 7,821/11,664 (67.05%) | 0 / 0 | 0 / 0 | 26/54 |
| `ack2000_r546_fixed` | 7,777/11,664 (66.68%) | 0 / 0 | 0 / 0 | 26/54 |
| `ack2000_r546_queue` | 7,777/11,664 (66.68%) | 0 / 0 | 0 / 0 | 26/54 |
| `ack4000_r16_fixed` | 7,821/11,664 (67.05%) | 0 / 0 | 0 / 0 | 26/54 |
| `ack4000_r16_queue` | 7,821/11,664 (67.05%) | 0 / 0 | 0 / 0 | 26/54 |
| `ack4000_r546_fixed` | 7,777/11,664 (66.68%) | 0 / 0 | 0 / 0 | 26/54 |
| `ack4000_r546_queue` | 7,777/11,664 (66.68%) | 0 / 0 | 0 / 0 | 26/54 |
| `ack500_r16_fixed` | 7,821/11,664 (67.05%) | 0 / 0 | 0 / 0 | 26/54 |
| `ack500_r16_queue` | 7,821/11,664 (67.05%) | 0 / 0 | 0 / 0 | 26/54 |
| `ack500_r546_fixed` | 7,777/11,664 (66.68%) | 0 / 0 | 0 / 0 | 26/54 |
| `ack500_r546_queue` | 7,777/11,664 (66.68%) | 0 / 0 | 0 / 0 | 26/54 |
| `acklost` | 7,821/11,664 (67.05%) | 0 / 0 | 0 / 0 | 26/54 |

So sánh trên dev với cùng mẫu số gói và episode:

- `dev_epa` có 28, 32 và 30 ca đạt trên 54 theo thứ tự incumbent, `fixed332` và receiver 1 ms reserve 16 B mode queue. Không ghi nhận gói kế thừa đổi đúng→trễ.
- `dev_eva` có 26, 28 và 26 ca đạt trên 54 theo thứ tự incumbent, `fixed332` và receiver 1 ms reserve 16 B mode queue. `fixed344` có 3 gói kế thừa đổi đúng→trễ.

## Số ca khác biệt trong từng panel

Cột **CSV trùng** so SHA-256 toàn file. Cột **dữ liệu trùng** so chuỗi dòng nguyên văn của `DATA_KINDS` theo audit, giữ thứ tự các dòng được chọn và bỏ qua sự kiện điều khiển. Cột **dữ liệu khác** đếm episode có ít nhất một arm khác ở các dòng đó. Cột **mượn thực** đếm episode có ít nhất một lần chuyển RBG ở bất kỳ arm nào; số tọa độ gộp các lần lặp theo khoảng cách, profile, prefill và rate.

| Panel | Ca ghép / tọa độ | CSV trùng | Dữ liệu trùng | Dữ liệu trùng lúc gate đóng | Dữ liệu khác / tọa độ | Mượn thực / tọa độ |
|---|---:|---:|---:|---:|---:|---:|
| dev_epa | 54 / 54 | 0/54 | 44/54 | 36/36 | 10 / 10 | 10 / 10 |
| dev_eva | 54 / 54 | 0/54 | 45/54 | 36/36 | 9 / 9 | 9 / 9 |
| boost_epa | 54 / 54 | 0/54 | 45/54 | 36/36 | 9 / 9 | 9 / 9 |
| boost_eva | 54 / 54 | 0/54 | 45/54 | 36/36 | 9 / 9 | 9 / 9 |
| truth_epa | 162 / 54 | 0/162 | 130/162 | 108/108 | 32 / 14 | 32 / 14 |
| truth_eva | 162 / 54 | 0/162 | 131/162 | 108/108 | 31 / 13 | 31 / 13 |
| mac_epa | 54 / 54 | 0/54 | 45/54 | 36/36 | 9 / 9 | 9 / 9 |
| mac_eva | 54 / 54 | 0/54 | 45/54 | 36/36 | 9 / 9 | 9 / 9 |
| mac_confirm | 108 / 54 | 0/108 | 90/108 | 72/72 | 18 / 9 | 18 / 9 |

Hai truth panel có **216/324** ca đóng gate với dữ liệu trùng, đúng phạm vi đã đếm trong audit. Mở rộng phép đối chiếu cho cả ca mở gate cho **261/324** ca dữ liệu trùng và **63/324** ca dữ liệu khác. SHA-256 toàn CSV trùng ở **0/324** vì các arm vẫn ghi dữ liệu điều khiển. Hai panel truth độc lập về seed; số ca khác nhau là mẫu số mô tả, không dùng làm cỡ mẫu độc lập suy luận.

- `truth_epa` có 27/162 ca receiver 1 ms thực sự mượn, 0/27 ca thuộc profile burst. `fixed332` có thêm 5 ca profile burst được chuyển RBG. Trung vị bật trong tập có mượn thực là 345 ms. Incumbent giữ cùng nhãn SLA qua mọi lần lặp ở 40/54 tọa độ.
- `truth_eva` có 27/162 ca receiver 1 ms thực sự mượn, 0/27 ca thuộc profile burst. `fixed332` có thêm 4 ca profile burst được chuyển RBG. Trung vị bật trong tập có mượn thực là 346 ms. Incumbent giữ cùng nhãn SLA qua mọi lần lặp ở 46/54 tọa độ.

## Tái lập và giới hạn

- **Tái tính từ raw** mọi số trong JSON, CSV và hình. Script tái sử dụng hàm chấm `summarize` của `rescore_receiver.py` và bộ lọc sự kiện của `competitor_and_gate.py`; đối chiếu kết quả với audit đã lưu cho truth và MAC confirm. Hai số tổng byte của từng profile ở `competitor_padding.txt` chỉ dùng làm giá trị kỳ vọng để kiểm tra. [Mã tái tạo](build_reference.py) · [Audit gốc](../../2026-12-08_ranmec_lever/AUDIT_paper3/AUDIT_REPORT.md)

- `queue_trajectories.csv` lấy các ca 120 m, lặp 0 ở mỗi truth panel, gồm tải 5 với prefill 2 ở hai profile, tải 4 với prefill 2 ở profile ổn định và tải 5 với prefill 0 ở profile ổn định. Mỗi ca có incumbent, fixed332, timed340, expiry và receiver 1 ms. Queue là phần SDU chưa chuyển xuống MAC, lấy mẫu cuối TTI [310,380) và thêm snapshot gate ở 320 ms + 100 ns. [CSV queue](queue_trajectories.csv)

- `reference.json` có tổng hợp theo toàn bộ panel/arm, số met/offered theo lớp, chi tiết từng episode, seed, hash và hai định nghĩa đồng nhất. Mốc 48,2% và các thời điểm lending dùng làm tham chiếu hồi cứu. Kiểm định V5 của mô hình toán cần được chạy trên mô hình của M1. [Reference JSON](reference.json) · [Log tái tạo](regeneration.log)

Từ thư mục `2026-12-08_p3_math`, tạo venv và chạy bộ tái tạo:

```bash
python3 -m venv M3_ns3ref/.venv
M3_ns3ref/.venv/bin/python3 -m pip install --no-cache-dir 'matplotlib==3.11.2'
set -o pipefail
M3_ns3ref/.venv/bin/python3 -B M3_ns3ref/build_reference.py 2>&1 | tee M3_ns3ref/regeneration.log
```

Bộ tái tạo đọc trace và source đã lưu rồi ghi kết quả vào thư mục M3. Chưa đo chính xác byte MAC dùng của UE cạnh tranh. Phân tích này dùng trace đã lưu. Hai hình dev mô tả đánh đổi trong chính lưới đã quan sát. So sánh với scheduler buffer-aware nằm ngoài tập trace này.
