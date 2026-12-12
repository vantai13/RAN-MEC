# R9 · Kiểm tra độc lập tiền đề uplink của T0

**Người phụ trách** Doan Van Tai. Codex thực hiện kiểm tra độc lập ngày 11/12/2026 theo brief R9. **Tiền đề về tỷ lệ frame trễ ngoài thực địa còn bỏ ngỏ.** Trên sáu recording CellReplay, các số đếm T0 được tái lập. Với 8 Mbps, 30 FPS và D = 100 ms, T-Mobile weak-signal có **21,552%** miss ở A và **8,991%** ở B. Lịch hindsight T0 đạt **0,572%** trong miền lịch đã khóa. Kết quả xác nhận tác động trong replay và cho thấy cần đo ứng dụng đồng bộ trên đường truyền thật. [Brief R9](../briefs/R9_review_T0.md) · [Quy ước R9](CHOICES.md) · [T0](../T0/REPORT.md)

## 1. Toàn vẹn, thứ tự khóa và ghép shard

| Claim | Giá trị T0 | Giá trị R9 | Nhãn |
| --- | --- | --- | --- |
| Manifest hiện hành | Report, scratch, raw, input đều hợp lệ | Report 10/10, scratch 1.751/1.751, raw 20/20, input 20/20, khóa 1/1 | MATCH |
| Artifact trả về từ GCP | 465 mục, gồm hai lượt | Forward 29/29 + interval 436/436. Bản snapshot forward 15/15 và bản interval cũ 436/436 cũng khớp | MATCH |
| Manifest input GCP của lượt forward | 20 mục | 18/20 ở đường dẫn gốc. Khôi phục đối chiếu `replay.cpp` qua `pilot/replay.gcp-forward.cpp` cho 19/20. Chưa tìm thấy byte của `run_shards.py` cũ đúng hash | MISMATCH lịch sử |
| Manifest báo cáo partial và scratch trước resume | 5 và 152 mục | Báo cáo 3/5 ở đường dẫn hiện tại và 5/5 qua `REPORT.partial.md` và `replay.partial.csv`. Scratch 149/152 ở đường dẫn gốc và 150/152 khi map `report_tables.partial.md`. Hai CSV `*.pre_resume.csv` có hash của lượt hoàn chỉnh, khác hai hash lịch sử | MATCH báo cáo partial / MISMATCH scratch lịch sử |
| Khóa trước outcome | `CHOICES.md` và SHA-256 có trước khi tính | 13:43:30,487 và 13:43:30,491, trước log CellReplay đầu còn lưu 13:45:54,051. Cùng hash trong manifest partial và final. Ba log partial xuất hiện lúc 13:58:36, 14:02:05 và 14:11:55, giờ Việt Nam | MATCH theo artifact còn lưu |
| Ngưỡng, nhãn và dòng kết quả sau partial | Giữ quy tắc và bổ sung bốn ô | Giữ đủ 434/434 dòng cũ. 108 dòng đổi duy nhất trường chẩn đoán `oracle_states`. 12/12 dòng nhãn ổn định giữ nguyên. Bốn dòng mới đúng weak-signal, 15 Mbps, 30/60 FPS × 100/150 ms | MATCH |
| Forward GCP | 9 job, 5 xong, 4 exit 143 | 9 shard, 5 oracle, 4 shard chỉ có A/B. Tất cả 23 dòng có mặt khớp các trường kết quả cuối | MATCH |
| Interval GCP và bản ghép | 144 oracle, 288 baseline, 6 sanity | 144 shard unique và 144 exit 0, chia theo 6 trace × 2 FPS × 3 deadline × 4 rate. 438/438 dòng khớp bản ghép, không thiếu/trùng thừa ô. CSV công bố khớp CSV scratch | MATCH |

Bắt đầu phần này sau khi đã có `DONE_GCP`, T0 ghi trạng thái hoàn thành và không thấy process T0 trong các process local quan sát được. T0 forward chừa các khóa oracle đã có trong `--have`, còn interval chạy toàn lưới bằng 18 worker. Khi ghép, `run_shards.py` khóa theo trace/FPS/D/rate/policy và báo lỗi nếu hai bản cùng khóa khác giá trị. R9 đếm trực tiếp khóa và đối chiếu các dòng từ từng shard. Log partial đầu in **134/40 cells** do mẫu số của dòng log sai, trong khi 422 dòng = 288 baseline + 134 oracle. Hai log sau in 137/144 và 140/144. Mốc mtime cùng snapshot còn lưu xác nhận thứ tự theo hồ sơ hiện có. Giữa từng lần xuất partial không có snapshot `CHOICES.md` độc lập để chứng minh lịch sử bất biến từng thời điểm. [Khóa T0](../T0/CHOICES.md) · [Log partial đầu](/home/vantai/papers/r2/p3tr/T0/summarize.partial.log) · [Ghép shard](/home/vantai/papers/r2/p3tr/T0/run_shards.py:24) · [Kiểm toàn vẹn R9](/home/vantai/papers/r2/p3tr/R9/raw/integrity.json)

## 2. Hai hiện thực replay và độ nhạy F

T0 khóa F = 5 ms. T1 đặt F = 7 ms trong kiểm tra CellReplay V2. R9 dùng F = 5 ms cho cả hai khi đối chiếu. [T1 V2](/home/vantai/papers/r2/p3tr/T1/cellcheck.py:37)

Dùng sáu đoạn UL đầu trace gồm driving, stationary-good và weak-signal của T-Mobile, cùng crowded, stationary-good và walking của Verizon. CellReplay gọi weak-signal là stationary-weak, thu trong tầng hầm. Mỗi đoạn có 3.600 frame trong 120 s và chừa đuôi 150 ms. Cùng 30 FPS, D = 100 ms, payload không header, packet 1.400 B và đuôi, buffer vô hạn và F = 5 ms. `>1 ms` chia cho toàn bộ frame. Nếu chỉ một bên giao được frame thì frame được tính vào cột chênh, còn max chỉ dùng các cặp có timestamp ở cả hai bên. Mỗi giá trị phần trăm ở cột T0/T1 là tỷ lệ miss. Các hàng F = 5/7 dùng toàn bộ khoảng replay hợp lệ của Verizon, với Δ theo điểm phần trăm.

| Claim / cấu hình | Giá trị T0 | Giá trị R9 | Nhãn |
| --- | --- | --- | --- |
| A, tmobile/driving, 2 Mbps | 18/3600 (0.500%) | T1 18/3600 (0.500%). >1 ms 311/3600 (8.639%), max 22 ms, một bên không giao 0 | MATCH tỷ lệ miss |
| B, tmobile/driving, 2 Mbps | 17/3600 (0.472%) | T1 17/3600 (0.472%). >1 ms 669/3600 (18.583%), max 22 ms, một bên không giao 2 | MATCH tỷ lệ miss |
| A, tmobile/driving, 8 Mbps | 27/3600 (0.750%) | T1 27/3600 (0.750%). >1 ms 1260/3600 (35.000%), max 25 ms, một bên không giao 0 | MATCH tỷ lệ miss |
| B, tmobile/driving, 8 Mbps | 21/3600 (0.583%) | T1 21/3600 (0.583%). >1 ms 1394/3600 (38.722%), max 25 ms, một bên không giao 4 | MATCH tỷ lệ miss |
| A, tmobile/stationary-good, 2 Mbps | 0/3600 (0.000%) | T1 0/3600 (0.000%). >1 ms 1760/3600 (48.889%), max 16 ms, một bên không giao 0 | MATCH tỷ lệ miss |
| A, tmobile/stationary-good, 8 Mbps | 0/3600 (0.000%) | T1 0/3600 (0.000%). >1 ms 12/3600 (0.333%), max 10 ms, một bên không giao 0 | MATCH tỷ lệ miss |
| A, tmobile/weak-signal, 2 Mbps | 0/3600 (0.000%) | T1 0/3600 (0.000%). >1 ms 49/3600 (1.361%), max 25 ms, một bên không giao 0 | MATCH tỷ lệ miss |
| B, tmobile/weak-signal, 2 Mbps | 0/3600 (0.000%) | T1 0/3600 (0.000%). >1 ms 49/3600 (1.361%), max 25 ms, một bên không giao 0 | MATCH tỷ lệ miss |
| A, tmobile/weak-signal, 8 Mbps | 21/3600 (0.583%) | T1 21/3600 (0.583%). >1 ms 0/3600 (0.000%), max 0 ms, một bên không giao 0 | MATCH tỷ lệ miss |
| B, tmobile/weak-signal, 8 Mbps | 19/3600 (0.528%) | T1 19/3600 (0.528%). >1 ms 12/3600 (0.333%), max 26 ms, một bên không giao 9 | MATCH tỷ lệ miss |
| A, verizon/crowded, 2 Mbps | 0/3600 (0.000%) | T1 0/3600 (0.000%). >1 ms 652/3600 (18.111%), max 19 ms, một bên không giao 0 | MATCH tỷ lệ miss |
| A, verizon/crowded, 8 Mbps | 0/3600 (0.000%) | T1 0/3600 (0.000%). >1 ms 1377/3600 (38.250%), max 36 ms, một bên không giao 0 | MATCH tỷ lệ miss |
| A, verizon/stationary-good, 2 Mbps | 0/3600 (0.000%) | T1 0/3600 (0.000%). >1 ms 865/3600 (24.028%), max 15 ms, một bên không giao 0 | MATCH tỷ lệ miss |
| A, verizon/stationary-good, 8 Mbps | 0/3600 (0.000%) | T1 0/3600 (0.000%). >1 ms 186/3600 (5.167%), max 22 ms, một bên không giao 0 | MATCH tỷ lệ miss |
| A, verizon/walking, 2 Mbps | 0/3600 (0.000%) | T1 0/3600 (0.000%). >1 ms 0/3600 (0.000%), max 1 ms, một bên không giao 0 | MATCH tỷ lệ miss |
| A, verizon/walking, 8 Mbps | 0/3600 (0.000%) | T1 0/3600 (0.000%). >1 ms 5/3600 (0.139%), max 29 ms, một bên không giao 0 | MATCH tỷ lệ miss |
| A, verizon/crowded, 4 Mbps, F = 5/7 ms | F5 0/29567 (0.000000%) | F7 0/29567 (0.000000%), Δ +0.000000 pp | MATCH lượt F7 của T0 |
| A, verizon/crowded, 8 Mbps, F = 5/7 ms | F5 0/29567 (0.000000%) | F7 0/29567 (0.000000%), Δ +0.000000 pp | MATCH lượt F7 của T0 |
| A, verizon/stationary-good, 4 Mbps, F = 5/7 ms | F5 2/33444 (0.005980%) | F7 16/33444 (0.047841%), Δ +0.041861 pp | MATCH lượt F7 của T0 |
| A, verizon/stationary-good, 8 Mbps, F = 5/7 ms | F5 6/33444 (0.017940%) | F7 4/33444 (0.011960%), Δ -0.005980 pp | MATCH lượt F7 của T0 |
| A, verizon/walking, 4 Mbps, F = 5/7 ms | F5 2/37445 (0.005341%) | F7 1/37445 (0.002671%), Δ -0.002671 pp | MATCH lượt F7 của T0 |
| A, verizon/walking, 8 Mbps, F = 5/7 ms | F5 2/37445 (0.005341%) | F7 2/37445 (0.005341%), Δ +0.000000 pp | MATCH lượt F7 của T0 |

**A.** T0 làm tròn base delay nội suy và offset kích thước tới ms trước khi chọn PDO. T1 giữ timestamp theo µs khi nội suy và tính mốc packet-ready. Một thay đổi nhỏ ở mốc sẵn sàng có thể làm lỡ PDO cùng tick, dịch thời điểm hoàn tất rồi đổi lần hết timer F. Khi đưa hai phép làm tròn của T0 vào adapter trên thư viện T1, **43.200/43.200 timestamp khớp chính xác**, so với 6.477 frame lệch >1 ms ở bản T1 giữ độ phân giải gốc. Điều này giải thích chênh timestamp trên panel A. [T0 base và offset](/home/vantai/papers/r2/p3tr/T0/replay.cpp:187) · [T0 timer](/home/vantai/papers/r2/p3tr/T0/replay.cpp:249) · [T1 base và light](/home/vantai/papers/r2/p3tr/T1/replay/cellreplay.py:95) · [T1 packet-ready và timer](/home/vantai/papers/r2/p3tr/T1/replay/cellreplay.py:143) · [Adapter](/home/vantai/papers/r2/p3tr/R9/cross_replay.py:46)

**B.** T0 chỉ bỏ toàn frame nếu byte đầu tiên sẽ được phục vụ sau deadline. T0 giữ frame đã bắt đầu và dùng barrier FIFO khi bỏ. T1 gắn cùng hạn cho từng packet của frame và bỏ cả phần còn lại của packet đã phục vụ một phần. Event reset diễn ra sau khi staging/FIFO trống, nên việc bỏ byte có thể làm chênh lịch các frame kế tiếp. Sau khi đồng nhất clock, còn **358**, **154**, **0**, **21** frame chênh >1 ms theo thứ tự bốn hàng B. Số miss bằng nhau ở từng hàng, dù các hành vi hết hạn khác nhau. [T0 drop và barrier](/home/vantai/papers/r2/p3tr/T0/replay.cpp:272) · [T1 gắn hạn theo packet](/home/vantai/papers/r2/p3tr/T1/replay/application.py:86) · [T1 bỏ phần còn lại](/home/vantai/papers/r2/p3tr/T1/replay/link.py:60) · [Timestamp và kết quả tổng](/home/vantai/papers/r2/p3tr/R9/raw/cross.json)

Table 2 xác nhận F = 5 ms cho T-Mobile và F = 7 ms cho Verizon. Đổi sang 7 ms làm thay đổi 3/6 ô Verizon được yêu cầu, lớn nhất **+0,041861 pp**. Cả sáu ô vẫn dưới 2%. Các giá trị chính của T0 giữ F = 5 ms theo khóa. [CellReplay, Table 2, PDF p. 18](https://www.usenix.org/system/files/nsdi25-sentosa.pdf#page=18) · [Kết quả T0 F7](/home/vantai/papers/r2/p3tr/T0/resume_verify/verizon_f7/fixed_sensitivity.csv) · [Chạy lại R9](/home/vantai/papers/r2/p3tr/R9/raw/sensitivity.json)

## 3. Oracle

R9 dùng DP độc lập trên danh sách cơ hội phục vụ tường minh cho từng epoch, giữ epoch và lượng byte đã đi qua. Điểm so sánh theo thứ tự số frame đúng hạn, tổng rung danh định của frame đúng hạn và số byte đã phục vụ ít hơn. Với ba đoạn thật, vị trí chọn là đoạn cold-start 450 ms đầu tiên trên lưới 300 ms có miss của A ở 8 Mbps. Cả ba đều chấm 9 frame, giữ 150 ms đuôi.

| Claim / phép kiểm | Giá trị T0 | Giá trị R9 | Nhãn |
| --- | --- | --- | --- |
| T-Mobile driving, bắt đầu 61,800 s | A/B/C đúng hạn 6/6/8 trên 9 | A/B/DP đúng hạn 6/6/8 trên 9, C tổng rung 52 | MATCH |
| T-Mobile weak-signal, bắt đầu 54,900 s | A/B/C đúng hạn 8/8/9 trên 9 | A/B/DP đúng hạn 8/8/9 trên 9, C tổng rung 68 | MATCH |
| Verizon walking, bắt đầu 122,700 s | A/B/C đúng hạn 8/8/9 trên 9 | A/B/DP đúng hạn 8/8/9 trên 9, C tổng rung 66 | MATCH |
| DP theo miền đã khóa, 100 ca ngẫu nhiên seed 20261211 | DP chỉ nhận frame đúng hạn và so thêm lịch A/B nguyên vẹn | 100/100 khớp cả hai hiện thực DP T0 và nhánh cuối C theo ba thành phần điểm | MATCH |
| C là cận trên cho mọi dãy rung ≤ r hoặc skip | T0 loại hành động nhận frame trễ trong DP | Khi cho phép nhận frame trễ, 8/100 ca ngẫu nhiên tăng số frame đúng hạn, thêm 1/100 ca tăng tổng rung với cùng số frame. Ba đoạn thật cùng nghiệm trong hai miền | MISMATCH với cách hiểu cận trên toàn miền |
| Phản ví dụ xác định, 6 frame | A/B/C đúng hạn 0/0/0 | Gửi rung 2 tại frame 0 và 2, bỏ các frame còn lại, thu 1/6 đúng hạn | MISMATCH toàn miền |
| C ≥ A và B trên lưới, cả số đúng hạn lẫn ba thành phần điểm | 144/144 | 144/144, 0 vi phạm | MATCH |

T0 thực hiện đúng miền ghi trong `CHOICES.md` gồm hợp của lịch chỉ nhận frame kịp hạn và hai lịch A/B xét nguyên vẹn. DP loại một hành động nếu frame hoàn tất sau D, kể cả khi frame đó giữ epoch active có ích về sau. Trong phản ví dụ, epoch bắt đầu ở t = 0 có base 10 ms, light PDO tại 10 ms và 14 heavy PDO cùng tick 101 ms. Các cold-start sau có base 130 ms. Frame 0 rung 2 về ở 101 ms, vừa quá D = 100 ms. Frame 2 phát ở 66 ms nên dùng epoch cũ và về ở 101 ms, trong hạn. A/B trần 8 Mbps đều không thể hoàn tất frame đầu với 21.000 byte phục vụ trong trace. Hai fallback bảo đảm C ≥ A/B theo cách xây dựng và không bao phủ các lịch lai. Do vậy C là lịch hindsight khả thi dùng để đo chênh lệch đã quan sát, còn khoảng B–C chưa xác định trần headroom của mọi dãy rung hoặc skip. [Khóa T0](../T0/CHOICES.md) · [T0 điều kiện nhận](/home/vantai/papers/r2/p3tr/T0/replay.cpp:302) · [T0 fallback](/home/vantai/papers/r2/p3tr/T0/replay.cpp:582) · [Oracle R9](/home/vantai/papers/r2/p3tr/R9/raw/oracle.json)

## 4. Tái tính số liệu chính

C_100 tính lại bằng số PDO trong cửa sổ [t, t+100 ms) lấy trực tiếp từ ZIP. So từng biên episode và so thống kê với `capacity_summary.csv`. Tỷ lệ A/B/C và floor tính lại từ số đếm trong `replay.csv`, đối chiếu `replay_summary.csv` và bảng chính tại các mức có in. Mỗi hàng có một trace nên CI bằng NA. Trong bảng, C_100 ghi số cửa sổ thiếu / mẫu số. Thống kê episode gồm tổng số, episode/phút và p50/p90 (ms). Tỷ lệ A/B/C và floor dùng chung mẫu số frame.

| Claim / cấu hình | Giá trị T0 | Giá trị R9 | Nhãn |
| --- | --- | --- | --- |
| tmobile/driving, 4 Mbps | C_100 67,454/1,964,014 (3.434497%). Ep 245; 7.48467/phút; 125/642.6 ms. N 54,966; A/B/C 2.499727/2.326893/1.286250%; floor 0.926027% | C_100 67,454/1,964,014 (3.434497%). Ep 245; 7.48467/phút; 125/642.6 ms. N 54,966; A/B/C 2.499727/2.326893/1.286250%; floor 0.926027% | MATCH |
| tmobile/driving, 8 Mbps | C_100 82,627/1,964,014 (4.207047%). Ep 301; 9.19545/phút; 130/670 ms. N 54,966; A/B/C 3.494888/3.076447/1.273515%; floor 0.926027% | C_100 82,627/1,964,014 (4.207047%). Ep 301; 9.19545/phút; 130/670 ms. N 54,966; A/B/C 3.494888/3.076447/1.273515%; floor 0.926027% | MATCH |
| tmobile/weak-signal, 4 Mbps | C_100 41,034/893,743 (4.591253%). Ep 521; 34.97650/phút; 3/102 ms. N 26,726; A/B/C 6.020355/4.149517/0.591185%; floor 0.000000% | C_100 41,034/893,743 (4.591253%). Ep 521; 34.97650/phút; 3/102 ms. N 26,726; A/B/C 6.020355/4.149517/0.591185%; floor 0.000000% | MATCH |
| tmobile/weak-signal, 8 Mbps | C_100 131,593/893,743 (14.723808%). Ep 9,734; 653.47645/phút; 4/10 ms. N 26,726; A/B/C 21.552047/8.991244/0.572476%; floor 0.000000% | C_100 131,593/893,743 (14.723808%). Ep 9,734; 653.47645/phút; 4/10 ms. N 26,726; A/B/C 21.552047/8.991244/0.572476%; floor 0.000000% | MATCH |
| verizon/walking, 4 Mbps | C_100 4/1,375,242 (0.000291%). Ep 1; 0.04363/phút; 4/4 ms. N 37,445; A/B/C 0.005341/0.002671/0.002671%; floor 0.000000% | C_100 4/1,375,242 (0.000291%). Ep 1; 0.04363/phút; 4/4 ms. N 37,445; A/B/C 0.005341/0.002671/0.002671%; floor 0.000000% | MATCH |
| verizon/walking, 8 Mbps | C_100 26/1,375,242 (0.001891%). Ep 3; 0.13089/phút; 10/12.4 ms. N 37,445; A/B/C 0.005341/0.005341/0.002671%; floor 0.000000% | C_100 26/1,375,242 (0.001891%). Ep 3; 0.13089/phút; 10/12.4 ms. N 37,445; A/B/C 0.005341/0.005341/0.002671%; floor 0.000000% | MATCH |
| Tiêu chí A <2% ở 2/4/8 Mbps, D = 100 ms, 30 FPS | Đạt hai stationary-good, Verizon walking và crowded. Không đạt T-Mobile driving và weak-signal | 6/6 nhãn trùng trên tỷ lệ chưa làm tròn. Độ nhạy 60 FPS cũng 6/6 | MATCH |

Ở 8 Mbps, số miss A/B/C lần lượt là **1.921/1.691/700 trên 54.966** frame driving, **5.760/2.403/153 trên 26.726** frame weak-signal và **2/2/1 trên 37.445** frame walking. Tại weak-signal, B giảm **12,561 pp** so với A và lịch C giảm thêm **8,419 pp**, kèm khả năng gửi ở rung thấp hơn. [Raw T0](/home/vantai/papers/r2/p3tr/T0/raw/replay.csv) · [Tái tính R9](/home/vantai/papers/r2/p3tr/R9/raw/headlines.json)

## 5. Ý nghĩa phép đo và nguồn tham số

| Claim | Giá trị T0 | Giá trị R9 | Nhãn |
| --- | --- | --- | --- |
| Heavy PDO | Đo dưới tải bão hòa, replay nối light/heavy và dùng delay biến thiên | §4.1–4.3 xác nhận Saturator và nối PDO. C_100 mô tả service bão hòa theo trace. Với nguồn frame UL của T0, chiều và độ lớn sai lệch miss ngoài thực địa là **not known** | MATCH ngữ nghĩa, OPEN ngoại suy |
| 2 Mbps | Cận dưới dải H.264 UAV | Baltaci et al., §3.2, PDF p. 5, ghi dải 2–25 Mbps và 30 FPS | MATCH |
| 4 Mbps | Điểm chọn trong dải UAV | §3.2 xác nhận dải. Nguồn được khóa chưa chỉ đích danh 4 Mbps. Bài Sensors §3.1.1 xác nhận encoder H.264 4 Mbps/30 FPS và được T0 bổ sung sau khóa | MATCH phạm vi, locator ban đầu chỉ là dải |
| 8 Mbps | UAV rural và SMEC AR | Baltaci §3.2 và Fig. 6 trực tiếp ghi 8 Mbps rural; SMEC §7.1, PDF p. 10, dùng 1080p 30 FPS 8 Mbps | MATCH |
| 15 Mbps | Target WebRTC quan sát sau giảm tốc | Teleop5G §7, PDF p. 11, đoạn liên quan Fig. 17 ghi target giảm 40 → 15 Mbps | MATCH |
| D = 50 ms | ETSI cloud gaming | ETSI TR 103 702 V1.2.1 §A.1.2, p. 37, ghi response 50 ms ở 2K/4K 60 FPS | MATCH nguồn, UL là giả định |
| D = 100 ms | SMEC AR và Teleop5G | SMEC Table 1, §7.1 ghi SLO 100 ms. Teleop5G Table 1 ghi UL 100 ms tầng ứng dụng và 40–45 ms tầng mạng 5G | MATCH nguồn, UL replay là giả định của T0 |
| D = 150 ms | SMEC video conference và jitter buffer UAV | SMEC Table 1, §7.1 ghi SLO 150 ms. Baltaci §3.2, PDF p. 6, ghi buffer 150 ms | MATCH nguồn, UL là giả định |
| Floor T-Mobile driving, 54.966 frame | D 50/100/150 ms, Delay / zero PDO / thiếu byte: 0/13/777, 0/2/507, 0/0/424. Frame cô lập 1.539/727/544 | Tái tính độc lập cùng số đếm. Floor 790/509/424 | MATCH |
| Floor T-Mobile weak-signal, 26.726 frame | D 50/100/150 ms: 0/0/48, 0/0/0, 0/0/0. Frame cô lập 1.291/146/44 | Tái tính độc lập cùng số đếm. Floor 48/0/0 | MATCH |

CellReplay §4.1 viết các flow trung bình có “performance somewhere between the extremes”. §5.5 ghi “higher errors for HTTP/2 than for HTTP/1.1” vì HTTP/2 tạo nhiều flow trung bình phải nội suy. §5.6 ghi sai số của CellReplay tăng trên các tải nhỏ khi vượt kích cỡ probe, ví dụ download 250 KB trên Verizon. §5.7 và Fig. 14 ghi sai số của heavy-only cao hơn ở tải trung gian (10 KB, 100 KB, 1 MB) và giảm khi tới 10 MB gần Saturator. Trên microbenchmark §5.4, sai số ở train dài hơn light probe (75 packet T-Mobile, 100 Verizon) còn rõ, tới 6,44% và 7,74% ở train 200 packet với CellReplay, so với 26,68% và 43,24% của Mahimahi. Đây là sai số phân phối TCT, còn dấu của sai lệch phải đọc riêng. Table 4 cho ví dụ download 1 MB của T-Mobile có mean CellReplay 135,88 ms và live 142,52 ms. [CellReplay §4.1, §5.4–5.7, Fig. 14 và Table 4](https://www.usenix.org/system/files/nsdi25-sentosa.pdf)

Heavy PDO có thể **làm thấp số miss** nếu lịch bão hòa cung cấp service sớm hoặc dày hơn nguồn thật. §3.2 có bằng chứng cho cơ chế này theo **downlink**, với TCT live cao hơn đường Saturator tới 11,5% ở T-Mobile và 35,8% ở Verizon. Cùng §3.2, phép lặp ở **uplink** cho biết “the link’s rate remains uniform regardless of N” trong các train được thử. Một phép replay cũng có thể **làm cao số miss** nếu một khoảng khan hiếm trong heavy trace của UE đo trở nên nghiêm trọng hơn lịch thật của UE chạy ứng dụng, chẳng hạn hai máy bám hai cell khác nhau khi di động. §4.2 và §6 ghi nhận hạn chế hai UE, còn dữ liệu T0 thiếu cặp frame live–replay để ước lượng hướng hoặc độ lớn của hiệu ứng này. Bằng chứng download và phép thử train không xác định dấu cho frame UL 2–15 Mbps. [CellReplay §3.2, §4.2 và §6](https://www.usenix.org/system/files/nsdi25-sentosa.pdf)

Trong floor, điều kiện “không có PDO” nghĩa là không còn PDO dùng được sau mốc packet-ready trong D, dưới tập epoch lạc quan. Nhãn này không xác nhận một outage RRC. Ở driving 100 ms, **507/509** frame floor thuộc loại thiếu byte. Weak-signal có **146** frame cô lập trễ nhưng floor bằng 0 khi cho thử epoch cũ. Floor mô tả tính bất khả thi dưới định nghĩa replay lạc quan ở rung 2 Mbps. [T0 floor](/home/vantai/papers/r2/p3tr/T0/replay.cpp:333) · [R9 floor](/home/vantai/papers/r2/p3tr/R9/raw/floor.json)

Nguồn tham số đọc lại ở phần chỉ định. Mốc thời gian trong mỗi nguồn phục vụ mục tiêu khác nhau, nên việc dành toàn bộ D cho UL là giả định thí nghiệm. [Baltaci et al., §3.2 và Fig. 6](https://vaibhavbajpai.com/documents/papers/proceedings/uav-imc-2022.pdf#page=5) · [SMEC §7.1](https://www.usenix.org/system/files/nsdi26-zhang-xiao.pdf#page=10) · [Teleop5G Table 1](https://arxiv.org/pdf/2507.20438#page=3) · [Teleop5G §7](https://arxiv.org/pdf/2507.20438#page=11) · [ETSI §A.1.2](https://www.etsi.org/deliver/etsi_tr/103700_103799/103702/01.02.01_60/tr_103702v010201p.pdf#page=37) · [Sensors §3.1.1](https://pmc.ncbi.nlm.nih.gov/articles/PMC12846244/#sec3dot1dot1-sensors-26-00571)

## 6. Real-Time Uplink và Remote Piloting

| Claim | Giá trị T0 | Giá trị R9 | Nhãn |
| --- | --- | --- | --- |
| WebRTC collapse ≥50% từ giây kề trước | 53/2.392 = 2,216%; CI 95% [0,919%; 3,833%] | 53/2.392 = 2,216%; CI [0,919%; 3,833%], 40 phiên | MATCH |
| WebRTC throughput <4 Mbps | 1.653/2.432 = 67,969% | 1.653/2.432 = 67,969%; CI 95% [60,738%; 75,236%] | MATCH |
| Remote Piloting ground, p50 HET và tần suất | 1,641 ms trên 331 HO; 0,368 HO/phút | 1,641 ms, CI [0,513; 1,857], 331 HO/898,5 modem-phút = 0,368, CI [0,109; 0,996] | MATCH |
| Remote Piloting aerial, p50 HET và tần suất | 1,768 ms trên 2.126 HO; 3,111 HO/phút | 1,768 ms, CI [0,400; 1,875], 2.126 HO/683,367 modem-phút = 3,111, CI [1,720; 5,787] | MATCH |

WebRTC dùng CSV gốc với các cặp giây liên tiếp trong từng phiên. Remote dùng CSV sự kiện và exposure Fig. 4a/10b, kiểm duration bằng timestamp chính xác tới µs và giữ giả định exposure của modem như T0. Bootstrap percentile 95%, 5.000 lần, seed 20261211, theo phiên WebRTC và site-day Remote. Remote đo thời lượng sự kiện và tần suất theo exposure. Hai bộ thiếu cặp timestamp phát/nhận tương ứng với headline replay T0. [Thống kê ứng dụng R9](/home/vantai/papers/r2/p3tr/R9/raw/apps.json) · [Exposure Fig. 4a/10b](https://github.com/hendrikcech/imc22-remote-piloting/blob/7f114e40657343f19fd03a16ff5bf85080938a0b/figures/handover-durations-fig4a%2B10b.csv)

R9 dùng sáu UL record trong CellReplay (repo GPL-3.0, chưa xác nhận license riêng cho ZIP), 40 phiên Real-Time Uplink (CSV công khai, chưa xác nhận license riêng) và sự kiện Remote Piloting IMC22 (CC BY 4.0). Các kết quả Wheels và G0P Lithuania giữ phạm vi kiểm kê của T0. Wheels công khai và chưa xác nhận license dữ liệu. G0P Lithuania là bài mô tả Real-Time Uplink, PDF CC BY 4.0. [CellReplay](https://github.com/williamsentosa95/cellreplay/tree/2ca662cb01a222dd7fcc10f9ed79293803b4ef21) · [Real-Time Uplink](https://doi.org/10.1109/ACCESS.2025.3554340) · [Remote Piloting](https://mediatum.ub.tum.de/1687221) · [Wheels](https://github.com/NUWiNS/imc2023-cellular-network-performance-on-wheels-data/tree/d2e04b4c1f9d5150afae3a2656b1c511dfa865f6)

## Các điểm cần sửa trước khi dựa vào kết quả

1. Gọi C là benchmark hindsight trên miền lịch đã khóa. Khi cần upper bound của mọi chuỗi rung hoặc skip, phải tính cả quyết định gửi một frame trễ để giữ epoch, cùng quy tắc chuyển trạng thái tương ứng.
2. Giữ các con số 21,552% và 8,991% gắn với recording cụ thể, workload giả định và ngân sách replay UL. Dẫn cùng kết quả UL của §3.2 khi nói về giới hạn của heavy PDO. Mỗi operator × regime hiện có một recording.
3. Ghi sự khác nhau giữa bỏ cả frame chưa phục vụ và hết hạn từng packet. Giữ chú thích F riêng theo nhà mạng và nguồn trực tiếp 4 Mbps được thêm sau khóa. Lưu manifest lịch sử cùng file có đường dẫn cố định để xác minh byte của runner cũ và hai CSV scratch.

**Phán định.** T0 hỗ trợ tiền đề trong phạm vi **replay trên các trace đã đo**: driving và weak-signal của T-Mobile không đạt quy tắc ổn định, và bỏ frame hết hạn vẫn để lại **3,076%** và **8,991%** miss tại 8 Mbps, 30 FPS, D = 100 ms. Verizon walking có **0,005%** ở cả A/B. Đối chiếu hai hiện thực giữ cùng số miss trên các đoạn kiểm nhưng không hiệu chuẩn được sai số theo frame ngoài thực địa. C cho thấy có lịch hindsight khả thi tốt hơn trong mô hình, với lợi ích gắn với khả năng hạ rung và bỏ frame. T0 chưa đủ để xác nhận hay bác bỏ tiền đề về frame thực của ứng dụng trên nhiều phiên không ổn định.

**Phép đo kế tiếp duy nhất** là thu trace ghép trên cùng đường UE–edge cho video 8 Mbps, 30 FPS, cùng timestamp phát/nhận đồng bộ và log service/probe, qua nhiều phiên driving có đoạn weak-signal. Dùng các phiên đó so trực tiếp miss thật và replay tại D = 100 ms, với CI bootstrap theo phiên.

## Tái lập, thời gian và lỗi

R9 chạy trên laptop, trong giới hạn 4 worker. Mỗi lượt lệnh đo compute mất dưới 32 giây tường. Các script dùng `python3 -I -B`. Các lệnh trong bảng chạy từ thư mục scratch R9. Lồng `/usr/bin/time -f 'user %U sys %S wall %e exit %x'` cho từng lệnh. CPU-s là user + system. Các lần chạy bổ sung để đối chứng timing và rà dữ liệu được giữ trong log.

| Bước | Lệnh thực thi | CPU-s | Wall (s) | Kết quả |
| --- | --- | ---: | ---: | --- |
| Biên dịch | `g++ -std=c++20 -O3 -Wall -Wextra -Wno-unused-function -DT0_INTERVAL_ORACLE t0_probe.cpp -o t0_probe` | 2,35 | 2,70 | Exit 0 |
| Đối chiếu replay | `python3 -I -B cross_replay.py cross` hai lượt | 62,47 | 62,46 | Exit 0 cả hai |
| Đổi F | `python3 -I -B cross_replay.py sensitivity` | 1,35 | 1,36 | Exit 0 |
| Oracle | `python3 -I -B audit_model.py oracle` | 4,34 | 3,98 | Exit 0, 104 ca |
| Floor | `python3 -I -B audit_model.py floor` | 3,93 | 3,54 | Exit 0 |
| Số chính | `python3 -I -B rescore.py headlines` hai lượt | 19,89 | 18,54 | Exit 0 cả hai |
| Dữ liệu ứng dụng | `python3 -I -B rescore.py apps` | 3,25 | 2,52 | Exit 0 |
| Toàn vẹn | `python3 -I -B integrity.py` hai lượt, gọi `sha256sum -c` | 2,32 | 2,32 | Script exit 0. Manifest lịch sử có exit 1 như bảng phần 1 |
| Test R9 | `python3 -I -B verify_r9.py` | 0,07 | 0,09 | 5/5 PASS |
| Cộng các thời gian đã đo | | **99,97** | **97,51** | Tổng thời lượng các lệnh, kể cả bước chạy song song |

File khóa R9 ban đầu được ghi ở thư mục cha. Đã chuyển hai tệp vào R9, giữ nguyên SHA-256 và mtime 14:58:59. Lượt đầu kiểm manifest R9 ở sai đường dẫn báo `FileNotFoundError: [Errno 2] No such file or directory: 'R9/REVIEW.md'` và `sha256sum: CHOICES.md: No such file or directory`, sau đó kiểm lại đủ bốn mục. Kiểm SHA lịch sử của T0 ghi nguyên văn `replay.cpp: FAILED`, `run_shards.py: FAILED`, `REPORT.md: FAILED`, `replay.csv: FAILED`, `raw/replay.csv: FAILED`, `raw/replay_summary.csv: FAILED`, `raw/report_tables.current.md: FAILED` và `sha256sum: WARNING: 2 computed checksums did NOT match` hoặc `sha256sum: WARNING: 3 computed checksums did NOT match` tùy manifest. Sau khi map snapshot còn lại, lỗi chưa giải được là runner GCP cũ và hai CSV scratch cũ. Log forward còn có `exit=0` trong output của GNU time trên bốn tệp bị signal, nên R9 đối chiếu theo dòng signal và trạng thái subprocess 143. Lượt đọc bản PDF Sensors local bằng `pdftotext` trả `Syntax Error: Couldn't find trailer dictionary` và `Syntax Error: Couldn't read xref table`. R9 xác nhận lại locator từ XML bài báo và trang xuất bản. Lượt web mở PDF Wheels báo lỗi `URL https://ranger.uta.edu/~jmeng/pubs/imc23-driving.pdf is not accessible via this tool.` Lỗi forward GCP thuộc lượt T0 và có thông báo `Command terminated by signal 15` và `one or more shard jobs failed`. [Log R9](/home/vantai/papers/r2/p3tr/R9/raw/) · [Log GCP T0](/home/vantai/papers/r2/p3tr/T0/resume_gcp/gcp.log)

- Mã chạy [C++ probe](/home/vantai/papers/r2/p3tr/R9/t0_probe.cpp), [đối chiếu](/home/vantai/papers/r2/p3tr/R9/cross_replay.py), [DP và floor](/home/vantai/papers/r2/p3tr/R9/audit_model.py), [tái tính](/home/vantai/papers/r2/p3tr/R9/rescore.py), [toàn vẹn](/home/vantai/papers/r2/p3tr/R9/integrity.py) và [test](/home/vantai/papers/r2/p3tr/R9/verify_r9.py).
- Dữ liệu xuất [CSV timestamp, JSON và log](/home/vantai/papers/r2/p3tr/R9/raw/), [manifest scratch](/home/vantai/papers/r2/p3tr/R9/SHA256SUMS) và [manifest báo cáo](SHA256SUMS). Cấu hình nằm trong [CHOICES.md](CHOICES.md).

Hai câu hỏi đọc lại

- Vì sao lịch gửi một frame chắc chắn trễ vẫn có thể nâng số frame đúng hạn trong CellReplay?
- Số liệu nào trong T0 là quan sát trực tiếp từ trace, và số liệu nào phải kiểm lại với timestamp frame live?
