**Người thực hiện** Codex (job E_PREMISE, theo brief do Claude soạn). Tác giả chưa đọc.

# E_PREMISE · Di trú KV-cache khi nhiều UE handover

## Kết luận theo quy tắc đã khóa

**PREMISE FAILS trong mô hình.** OR vượt ít nhất một ngưỡng ở **72/192 cell sourced (37,50%)**, nhưng tại **10 Gb/s có 0/24**. Tại **25 Gb/s**, điểm phản biện ngoài lưới sourced, cũng có **0/24**. Chênh lệch SLO giữa BEST và OR nằm trong 5 điểm phần trăm ở **148/192 cell (77,08%)**, đủ điều kiện FAILS. Detour P0 đạt cả hai ngưỡng cho **21.600/21.600 lượt UE ở 192/192 cell sourced** theo giả định một handover nhẹ. NARROW cũng không kích hoạt vì lợi thế xuất hiện trong dải sourced và tại cả K = 1, 2, 4. [Kết quả quyết định](results/verdict.json), [quy ước đã khóa](DECISION_LOCK.md).

| B hiệu dụng (Gb/s) | Cell OR vượt ≥10 điểm SLO hoặc ≥100 ms worst SIT | Cell chênh SLO ≤5 điểm |
|---:|---:|---:|
| 0,10 | 16/24 | 13/24 |
| 0,30 | 9/24 | 20/24 |
| 0,50 | 10/24 | 17/24 |
| 0,94 | 11/24 | 17/24 |
| 1 | 11/24 | 17/24 |
| 2 | 12/24 | 17/24 |
| 5 | 3/24 | 23/24 |
| 10 | 0/24 | 24/24 |
| 25 | 0/24 | 24/24 |

Có 36/192 cell vượt ngưỡng SLO và 53/192 vượt ngưỡng worst-user SIT, với 17 cell đạt cả hai. Theo K = 1/2/4/8, đếm vượt một trong hai ngưỡng là 18/48, 7/48, 26/48 và 21/48. Nhóm 0,10–0,94 Gb/s có 46/96 cell vượt, nhóm mốc transport giả định 1–10 Gb/s có 26/96. [Chi tiết theo cell](results/gaps.csv).

Ở 10 Gb/s, mức giảm worst-user SIT lớn nhất là 41,22 ms và mức tăng SLO lớn nhất là 2,92 điểm. Ở 25 Gb/s, hai giá trị tương ứng là 6,67 ms và 1,25 điểm. Hai giá trị cực đại mỗi mức có thể thuộc các cell khác nhau. Nếu chỉ mô tả bốn mốc prototype, 46/96 cell có lợi thế và 11/24 cell ở 0,94 Gb/s vượt ngưỡng. Cách đọc đó cho thấy điều kiện ở biên trên phụ thuộc vào việc có đạt goodput nhiều Gb/s. [Chi tiết theo cell](results/gaps.csv).

## Kiểm chứng báo cáo của các bài

* **Pallas**. Fig. 8(a), §6.4 xác nhận worst-user SIT 237 ms tại K = 1 và 359 ms tại K = 4, Qwen3-14B, 2.000 token, 1 Gb/s aggregate, mỗi cấu hình lặp 10 lần. ctHO trong cùng bốn cấu hình là 442, 490, 507 và 506 ms. Resident P99 ITL **104,15 ms** ở Fig. 8(b) là ca **một UE di trú và ba phiên resident**. [Pallas §6.4](https://arxiv.org/pdf/2608.16477v1#page=11).
* **ctHO**. IEEE TVT 2026, DOI **10.1109/TVT.2026.3743902**. Bản preprint §IV-B Fig. 3(d) cho khoảng 0,95 s với ctHO, 1,25 s với tHO và 3,35 s với cHO tại K = 12. Eq. (18) thiếu điều kiện cho khoảng rỗi giữa release. Với hai release 0 và 10 s, hai payload 1 và 5 token và R = 1 token/s, Eq. (18) cho 1 s trong khi worst delay tối ưu là 5 s. Mô hình dùng lịch EDF §III-B và tính completion bằng recurrence giữ đúng khoảng rỗi. [DOI IEEE](https://doi.org/10.1109/TVT.2026.3743902), [ctHO preprint](https://arxiv.org/abs/2603.28018v1).
* **ImpactHO**. §VI-E xác nhận **98,2–99,5% của cận MILP clairvoyant** trên average accuracy qua dải 1–8 HO/s. §VI-A dùng 20 Gb/s làm mặc định và mô tả từ 50 Gb/s cấp phát trở nên đơn giản trong thiết lập bài. [ImpactHO §VI](https://arxiv.org/pdf/2608.10545v1#page=5).
* **He et al.** §VI-C, Fig. 11 xác nhận khoảng **1,9 s** average migration time với các thuật toán lập lịch và **299,89 s** với nosch trong S3. Downtime khoảng 0,13 s là đại lượng riêng. Ca S3 tạo 37.822 yêu cầu live container migration trong 1 giờ toàn mạng. [He et al. §VI-C](https://clouds.cis.unimelb.edu.au/~rbuyya/papers/MigPlan-SDCEdge-TMC.pdf#page=12).
* **Tài liệu 2025–2026**. Xác minh **4 công trình trực tiếp** gồm 1 bản tạp chí và 3 preprint. PAEO ngày 03/12/2026 bổ sung lựa chọn giữ nguồn hoặc chuyển KV khi handover đến, dựa trên phí chuyển, backlog và khả năng chứa KV ở đích. §III-C và §IV-D dùng chính sách reactive, có bằng chứng riêng về mức nhạy với remote delay. [Nhật ký sàng](SEARCH_LOG.md), [PAEO v1](https://arxiv.org/abs/2612.06571v1).

## Mức độ sát thực tế

Pallas dùng **0,10–0,50 Gb/s** goodput có shaping và đo khoảng **0,94 Gb/s** TCP trên LAN 1 Gb/s. GSMA đưa mốc nâng từ **1 lên 10 Gb/s** cho site. ETSI Table 2 có mốc tail link nông thôn **dưới 2–3 Gb/s**, ngoại ô **dưới 3–5 Gb/s**, đô thị mature **5–10 Gb/s và nhóm từ 10 Gb/s**. Chưa có phép đo đại diện cho phần capacity dư được cấp riêng cho MEC migration. Grid lấy B = 1, 2, 5 và 10 Gb/s làm goodput toàn phần giả định. [Pallas §6.1](https://arxiv.org/pdf/2608.16477v1#page=9), [GSMA transport](https://www.gsma.com/solutions-and-impact/technologies/networks/gsma_resources/5g-era-mobile-network-cost-evolution/), [ETSI Table 2](https://www.etsi.org/deliver/etsi_tr/104100_104199/104142/01.01.01_60/tr_104142v010101p.pdf#page=14).

Trong grid BF16, **Llama-3-8B có 131.072 byte/token** và **Qwen3-14B có 204.800 byte/token**, tương ứng **65,536–589,824 MB** và **102,4–921,6 MB** cho 500–4.500 token. Cấu hình dùng khoảng **22–40 token/s decode** theo ITL local Table 2, **1.800–2.400 token/s prefill** ước tính từ Fig. 6, và **100 ms ITL** theo lựa chọn conversational của Pallas và MLCommons. [Nguồn và quy đổi](SOURCES.md).

NGMN dùng proxy **5–8 ms một chiều** trong thảo luận transport. Grid giả định detour một lần thêm **5–15 ms mỗi ITL**. Pallas Fig. 1 đo ba hop với P90 khoảng **127–131 ms** trên hai model. Table 2 đo replay nhiều handover có average Detour ITL **241,3 và 261,7 ms** trên hai model của grid. Chưa tìm thấy trace production ghép đích MEC, handover và trạng thái đang decode. K trong cửa sổ 2 s là điều kiện mô phỏng. [Nguồn detour và đồng thời](SOURCES.md).

## Mô hình và phép so sánh

Pallas §2.3 Eq. (2)–(3) dùng cửa sổ T_w từ trigger đến handover dự đoán, sinh xấp xỉ r_d T_w token KV mới trước cutover. §4.1 tr. 6 Eq. (4) dùng T_hist = L_hist/r_p khi model đã có trên GPU. Eq. (5) dùng T_res = max(0, S_inc/B − T_w). Eq. (6) dùng T_SIT = T₀ + max(0, T_hist − T_w, T_res). Eq. (7)–(8) cộng chi phí chuẩn bị sớm với α = 0,8 theo §6.3. §4.2 Eq. (9) dự báo context tại trigger. Mô hình dùng T_w tối đa 4 s, bước 20 ms, prefix canh block 16 token và suffix truyền theo dòng fluid. Hai hàng đợi GPU và link thay thời gian chuẩn bị riêng trong Eq. (6) bằng completion thực của lịch. Đích thật có một GPU, GPU khác dùng cho dự đoán sai, hai đích chia cùng bottleneck nguồn. Nguồn dừng sinh token tại handover khi di trú. [Pallas Eq. (3)–(9)](https://arxiv.org/pdf/2608.16477v1#page=6), [mã mô hình](code/premise.py).

| Policy | Cách mô hình hóa |
|---|---|
| P0 | Giữ inference ở nguồn và forward token. SIT do phục hồi state bằng 0. ITL bằng nhịp decode local cộng detour đều trong 5–15 ms theo UE. |
| P1 | Bắt đầu sau handover. Chọn full-copy hoặc full-reprefill theo tốc độ cô lập, thực thi FCFS khi có contention. |
| P2 | Trigger mỗi UE theo Pallas với estimate r_p/K và B/K. Prefill FCFS, link equal-share có chia lại phần rỗi. Nếu chưa chuẩn bị lúc handover, bắt đầu phục hồi tại đích thật. |
| P3 | Cùng trigger và prefix của P2. GPU và link ưu tiên handover dự đoán sớm nhất. GPU preemptible theo fluid. |
| P3b | Cùng cơ chế chọn start của Pallas. Forecast dùng EDF trên GPU và link. Tìm prefix chung L theo block để tối thiểu hóa max delay dự đoán. Khi dự đoán đổi, tính lại cho công việc chưa khóa và cập nhật priority. Split của job đã chạy giữ cố định để giữ KV đã sinh. Phần cấp phát ctHO được áp vào release trước handover với suffix tăng động. |
| ctHO | Sau handover thật, chọn common prefix theo block. Dùng EDF dựa trên release thật và batch prefix từ biên 10 ms sau cùng. Batch giả định tăng 0,5 đơn vị công việc mỗi UE thêm. Phần phục hồi cộng cùng T₀ để đối chiếu SIT. |
| P4 | Weighted water-filling có mô tả ở ImpactHO §V, Theorem 1 và Algorithm 1. Không chạy vì cần utility theo đúng model, context và ngưỡng accuracy phục vụ partial KV. §IV xác nhận được dạng sigmoid ở Llama-3.1-8B và Qwen3-14B nhưng thiếu tham số và tiêu chí tương đương để áp lên grid full KV ở 500–4.500 token. |
| OR | Biết handover, đích và B thật. Với K ≤ 2, duyệt tích Descartes trên window 1/2/4 s và prefix 0/50/100% history, thêm lựa chọn phản ứng full-copy. Với K = 4, mỗi UE chọn độc lập (4 s,100%), (4 s,50%), (4 s,0%) hoặc (2 s,100%). Với K = 8, duyệt cả chín cặp chung cho nhóm. Lịch EDF fluid được so với replay lịch migration baseline khả thi. Chọn tối đa số UE đạt SLO rồi chọn worst-user SIT thấp nhất. Chứng nhận toàn mô hình khi chạm sàn T₀ và số SLO tối đa do sàn cho phép. |

Có 216 cell, 30 seed mỗi cell, tổng 6.480 ca và 24.300 lượt UE gốc ghép cặp. Dùng seed 0–29 chung giữa arm và các tham số. Mỗi UE sinh context phân tầng qua bốn khoảng, handover trong cửa sổ 2 s. Ba mức sai số dùng các tỷ lệ biên của Table 3 Pallas. T_avail đều trong 0–2, 2–3 và 3–5 s với trọng số theo tỷ lệ nguồn. Dự đoán ban đầu lấy magnitude đều đến P90/0,9, chọn sớm hoặc muộn với xác suất 1/2 và giảm nửa magnitude phía muộn. P90 được khớp có điều kiện trên nhánh sớm. Tại một lần cập nhật, đích đổi về đúng và sai số thời điểm còn đều trong ±100 ms. Các phân phối và phụ thuộc này là giả định. Mô hình thiếu ca đích không bao giờ ổn định. [Cấu hình](code/config.json), [sampler](code/premise.py).

SIT đo từ handover thật đến khi đủ hai phần KV cộng T₀. ITL tính giữa các token sau khi nối lại. Model đã warm với thời gian decode hiệu dụng cố định, nên ITL penalty của arm migration bằng 0 theo thiết kế. Wasted bytes là KV đã đi sai đích và bị loại, cộng trên K UE mỗi seed. Metric chưa tính prefix recompute bị hủy, token-ID traffic, framing, ambient GPU load hoặc dung lượng cache. OR vẫn có thể chọn một lịch replay dùng byte sai đích nếu lịch đó thắng trên SLO và SIT. [Raw từng UE và seed](results/raw.csv).

## Metric đo từ mô hình

Bảng dùng **192 cell sourced**. Cột SLO gộp 21.600 lượt UE mỗi policy. Worst SIT lấy max qua K UE tại mỗi seed, trung bình theo seed rồi trung bình đều giữa các cell. Wasted MB là MB thập phân, lấy trung bình tổng wasted bytes mỗi seed và mỗi cell.

| Policy | SLO đạt | Worst SIT (ms) | Mean ITL penalty (ms) | Wasted (MB/seed) |
|---|---:|---:|---:|---:|
| P0 | 21.600/21.600 | 0,00 | 10,26 | 0,00 |
| P1 | 0/21.600 | 3.371,18 | 0,00 | 0,00 |
| P2 | 6.832/21.600 | 1.276,69 | 0,00 | 5,96 |
| P3 | 7.634/21.600 | 1.103,14 | 0,00 | 6,00 |
| P3b | 7.048/21.600 | 825,16 | 0,00 | 64,47 |
| ctHO | 0/21.600 | 3.190,34 | 0,00 | 0,00 |
| P3 với thông tin thật | 7.788/21.600 | 1.264,85 | 0,00 | 0,00 |
| P3b với thông tin thật | 8.973/21.600 | 708,72 | 0,00 | 0,00 |
| BEST theo cell | 8.411/21.600 | 748,96 | 0,00 | 54,72 |
| BEST với thông tin thật | 9.015/21.600 | 727,29 | 0,00 | 0,00 |
| OR | 9.378/21.600 | 639,10 | 0,00 | 3,16 |

BEST chọn P3b ở 110/192 cell và P3 ở 82/192. Chọn lại với thông tin thật được 132/192 và 60/192. Trung bình đều qua cell, OR hơn BEST **5,44 điểm SLO**, gồm **4,65 điểm từ thông tin thật về thời điểm và đích** và **0,79 điểm dư sau khi biết thông tin thật**. OR giảm **109,86 ms worst-user SIT**, gồm **21,67 ms từ thông tin thật** và **88,19 ms dư**. Phần dư còn chứa tự do chọn start và split của OR. Phép tách không định danh tác động riêng của timing hoặc thuật toán cấp phát. CSV cũng lưu phản thực giữ policy BEST của cell và chỉ đổi đầu vào dự đoán. [Chênh lệch 216 cell](results/gaps.csv), [kiểm số từ raw](results/audit.json).

Khi giữ nguyên policy BEST đã chọn ở từng cell, cung cấp thông tin thật tăng trung bình 4,06 điểm SLO nhưng worst SIT tăng 42,62 ms qua 192 cell. Thông tin thật đổi cả thời điểm khởi động và thứ tự phục vụ trong các policy cố định, nên hiệu ứng có thể đổi dấu theo metric. [Chênh lệch theo policy giữ nguyên](results/gaps.csv).

Trong ca minh họa K = 8, B = 0,1 Gb/s, Qwen3-14B, Table 3 hàng 50 m, worst-user SIT qua 30 seed là **5.518,83 ms** BEST, **5.725,56 ms** BEST biết thật và **5.276,76 ms** OR. Bootstrap ghép seed 5.000 lần cho chênh BEST − OR **242,07 ms** với khoảng mô tả 95% **111,18–390,91 ms**. Khoảng này mô tả bất định theo sampler của cell. OR đánh giá 63.014 ứng viên và có chứng nhận sàn ở 5.303/6.480 ca. Ở 161/6.480 ca, lịch OR theo tiêu chí SLO trước có worst SIT cao hơn lịch migration tối ưu riêng theo worst SIT trong tập đối chứng. [Kiểm số từ raw](results/audit.json).

## Chạy, kiểm và giới hạn

* Local chạy `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s code -v` và GCP chạy cùng suite. **PASS 7/7**. Qwen3-14B tại 2.000 token, 1 Gb/s, K = 1 cho **227,57 ms** so với **237 ms** ở Pallas Fig. 8(a), lệch **3,98%**. T₀ lấy 227,57 ms từ một ca SIT plateau khác ở §6.3. Test đối chiếu mức sàn ở điều kiện một UE. Kiểm độc lập với K = 4, 2.000 token, 1 Gb/s và handover đồng thời biết trước cho **458,68 ms** P2 so với **359 ms** trong Fig. 8(a), lệch **27,77%**. Tình trạng dự đoán và runtime prototype chưa khớp trong ca phụ này.
* Đồng bộ bằng `rsync -a --exclude='__pycache__/' code/ dt4n-gcp:~/p3restart/E_premise/code/`. Smoke GCP chạy `python3 -u code/run.py --workers 2 --smoke --output smoke`, đủ 2/2 cell trong 1,52 s wall. Lệnh detach theo brief trả về nhưng chưa tạo log. Chạy foreground bằng `ssh -o BatchMode=yes dt4n-gcp 'cd ~/p3restart/E_premise && bash run.sh > run.log 2>&1'`. Grid `timeout 1150 python3 -u code/run.py --workers 8 --output results` chạy đủ 216/216 trong **17,06 s wall** và thoát 0. Log time báo 4,49 s user, 0,08 s system và max RSS 50.468 KiB của lệnh được đo. Venv chỉ định trên VM dùng Python 3.14.5, khác phiên bản 3.10 ghi trong brief. Mã dùng cú pháp tương thích 3.10.
* Chạy `sha256sum -c SHA256SUMS` tại VM và local đều **PASS 5/5**. SHA-256 log hai máy khớp. Chạy `python3 code/audit_results.py results` kiểm 218.700 dòng UE ghép cặp, 58.320 lượt seed-arm, 1.944 dòng summary, các ngưỡng sourced và bảng metric. Lượt audit đầu gặp khác cách ghi khóa 1 và 1.0 giữa hai CSV. Chuẩn hóa khóa rồi chạy lại PASS. Agent kiểm độc lập chấm từ raw không dùng scorer, xác nhận 216/216 dòng gap và toàn bộ điều kiện verdict. Chưa có lượt đọc chéo cuối của Claude. [Log local](results/local-tests.log), [log GCP](results/run.log), [checksum](results/SHA256SUMS), [audit](results/audit.json).
* **Các giả định quyết định kết quả.** P0 có SIT bằng 0 và ITL quan sát trong mô hình **30,01–60,59 ms**, tức P0 đạt SLO ngay từ giả định. Qwen3-14B có nhịp xấp xỉ 45,60 ms/token, còn dư 54,40 ms/token đến ngưỡng. Grid gán T₀ = 227,57 ms cho mọi Qwen3-14B migration, làm 96/192 cell Qwen có chênh SLO bằng 0. Nếu chỉ mô tả 96 cell Llama thì near-share còn 52/96. Sàn 195 ms của Llama chỉ còn 5 ms tới ngưỡng và cao hơn average 153,8 ms Pallas đo trong replay khác ở Table 2. Sàn trong grid là proxy theo cấu hình. ITL cố định bỏ qua mức tăng tail của resident trong prototype. Chưa có dữ liệu production về effective bandwidth, các phiên decode cùng đến đích và detour tail. [Đối chiếu thực nghiệm và đầu vào](SOURCES.md).

## Artifact

Mã ở [code](code), [script VM](run.sh) và [cấu hình](code/config.json). Kết quả ở [raw CSV](results/raw.csv), [summary CSV](results/summary.csv), [gaps CSV](results/gaps.csv), [verdict JSON](results/verdict.json) và [audit JSON](results/audit.json). Nguồn ở [SOURCES.md](SOURCES.md) và [SEARCH_LOG.md](SEARCH_LOG.md). Không tạo biểu đồ.
