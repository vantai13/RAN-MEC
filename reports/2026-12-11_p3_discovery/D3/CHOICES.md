# D3 · Quy ước trước khi chạy pilot

Người phụ trách **Doan Van Tai**. Codex triển khai theo COMMON/D3 ngày 11/12/2026. Câu hỏi E0–E1 của PLAN ở trạng thái UNCONFIRMED. R-slot và M-common được so trên cùng lựa chọn site và chất lượng hiện có, dựa vào QoS và số frame đúng hạn/s.

## M-common

Với mỗi chiều d, C_d = E[TBS(full BWP)] / T_slot, gồm cả slot TDD bằng 0. Mức chia PRB p_d = max(1/n_UE, 1 − b_d/C_d), b_d là tổng offered background B/s. Suất trung bình R_d = 0,9 C_d p_d; dùng chung cho RR/PF, nhân 0,9 theo BLER trong xấp xỉ mean. Đặt S là mean GPU service (giây), λ = FPS + rate job GPU đồng cư, ρ_gpu=λS. Latency dự báo T̂ = B_UL/R_UL + RTT + S/(1−ρ_gpu) + B_DL/R_DL; khi ρ_gpu ≥1 mean dừng là +∞. RTT gộp lan truyền và transport. Deadline decision là T̂≤D; predictive miss point model bằng 0/1, p95=p99=T̂. Lưu sensitivity distribution radio+RTT (hằng số) + Exp(mean S/(1−ρ_gpu)) từ M/M/1, cũng dùng T̂ để quyết định. Không dùng outcome slot để hiệu chỉnh mean.
- [Chen et al., 2020, §3.2–3.3](https://doi.org/10.1155/2020/7016307) gộp bốn chặng UL/backhaul/DL/compute và truyền input theo data size/rate.
- [Edge Server Selection with Round-Robin-Based Task Processing, 2025, §3.1–3.2, (7)–(10)](https://pmc.ncbi.nlm.nih.gov/articles/PMC12158191/) cộng mean truyền, service và queue để chọn nơi offload.
- [Modeling and Performance Analysis of Task Offloading, 2025, §4.1, (13)–(17)](https://www.mdpi.com/2076-3417/15/8/4307) cộng mean truyền, chờ và exponential service. M/M/1 dùng ở D3 là trường hợp một server và queue không giới hạn.

## Phạm vi và nguồn

| Covariate | Giá trị / cách dùng | Nguồn |
|---|---|---|
| Cell | 1 UE ứng dụng, 0–11 UE BE; n78 (MHz,kHz)=(40,15),(40,30),(80,30),(100,30) | SMEC §7.1 dùng 12 UE và 80 MHz; TS 38.101-1 bảng 5.3.2-1/5.3.5-1. Slot 1/0,5 ms theo TS 38.211 §4.3.2. |
| TDD | 30 kHz DDDSU 10:2:2, 7D/S/2U 6:4:4, 6D/S/3U 8:6:0; ở 15 kHz dùng DDDSU 5 ms | M2 nr_cell; 15 kHz giữ số slot/symbol theo lựa chọn chu kỳ TS 38.331 TDD-UL-DL-Pattern. |
| MAC/PHY | PF α=0,01, exponent 2 và RR buffer-aware; rank 1, MCS 12/18/23/27, biến thiên random walk ±4 với xác suất bước 0,15/0,5 ms, quy đổi 1−0,85² cho 1 ms; BLER 0,1, một retry sau 4 ms, chờ slot đúng chiều | P3-math E3_PLACEHOLDERS và Channel stochastic, M2 defaults, TS 38.214 §5.1.3.2 và §6.1.4.2. UL dùng cùng họ MCS và nhóm PRB như DL, DMRS 6 RE ở special UL và 12 ở full UL, chưa mô hình power control. |
| UL control | SR khi queue rỗng chuyển sang có data ở cơ hội UL theo pha pattern, BSR ở cơ hội UL kế tiếp, data từ sau đó; backlog tiếp diễn piggyback BSR | TS 38.321 §5.4.4–5.4.5, 38.331 §6.3.2, SMEC §4.1–4.2. Control không trừ thêm PRB data, chưa mô phỏng K2/LCG. |
| BE | Offered tổng 0–0,5 C_d mỗi chiều nếu có UE BE. Chia đều UE BE, CBR hoặc file Poisson 500 kB; chọn rate file theo offered byte | M2 load, TR 38.864 Annex A FTP3. Dải 0–50% của nguồn là các mốc utilization đánh giá, dùng làm neo offered load. Nhịp file thay theo offered load. |
| AR | 30 fps, UL 4/8 Mbit/s, DL 5 kB, D=100 ms | SMEC §2.1, Bảng 1 (1080p/30/8), Liu et al. MobiCom 2019 §2 Hình 3d (dải encode AR). 5 kB là mốc probe Hình 2 SMEC dùng làm proxy response vì thiếu cỡ response thật. |
| XR | 60 fps, DL 30/45 hoặc 45/60 Mbit/s, UL 100 B/job, D=20 ms | TR 38.838 Bảng 5.3.1-1/2, TR 26.926 §5.8, TR 26.928 §4.5.1, §6.2.4.2. Ghép một pose/request trên mỗi frame. |
| Gaming | 60 fps, DL 8/30 hoặc 30/45 Mbit/s, UL 100 B/job, D=50 ms | TR 38.838 Bảng 5.4.1-1/2, TR 26.925 §6, TR 26.928 §4.5.2 và §6.2.4.2. Cỡ input chung với pose/action là proxy. |
| Burstiness | σ/µ=0,03/0,105 và truncate [0,91,1,09]/[0,5,1,5]; pha đều, jitter 0 cho AR hoặc σ=2 ms chặn ±4 ms cho XR/gaming | TR 38.838 Bảng 5.1.1.1-1 và 5.1.1.2-1, B/frame=Mbit/s×10^6/(8FPS). Dùng cùng VBR cho AR ở phân tích sensitivity. Max PDU 1500 B theo M2. |
| Transport | RTT near 6/10,25 ms, far 20/30,81/35,82 ms, tách đối xứng | 2× các mốc one-way minh họa 3/10 ms từ TR 26.926 §6.4; Fezeu et al. PAM 2023 §7.1 Bảng 2 (Core+Internet). Cặp chéo là sensitivity, không phải mẫu đo joint trên n78. |
| GPU | near Dallas AR 20/40/60, far mức 0; queue FIFO, thêm job đồng cư vào near 0/15/30/60 job/s Poisson (tối đa tương đương 2 AR×30 fps); far không job đồng cư. Block service liền mạch, lấy file/offset theo session, bỏ frame_id 0 mỗi file | SMEC App. A.2 Hình 25, log shm_yolo inference ms, không dùng processing/E2E làm service. Mức log là stress ngoại sinh, job FIFO là tải bổ sung. XR/gaming dùng proxy GPU AR vì thiếu trace render/inference riêng. |

Giữ nguyên bản sao p3m. Vòng lặp native triển khai subcase PF/RR không cutover, dùng bảng TBS/RBG trực tiếp từ P3-math. Kiểm bằng trace arrival, MCS, lỗi được cấp giống nhau cho Episode.slot. Tắt loan, edge hold, cutover và early drop. Reassembly đủ PDU, hoàn tất ở cuối slot. Clock release, transport, GPU tính µs. Chưa mô phỏng render/display hay xử lý thiết bị, nên XR/gaming chỉ kiểm phần pipeline có trong mô hình với số deadline E2E lấy từ nguồn.

## Panel, điểm số và quy tắc hợp lệ

- Sobol scrambled 1024 điểm seed 313303. Lưới đủ 9×9 theo ρ_radio = max_d[(FPS E B_d + b_d)/(0,9 C_d)] và ρ_gpu = (FPS+λ_bg)S. Cố định quality high, một cấu hình gaming và một profile near; thay riêng background byte và GPU job/s trong miền có neo. Lưu ratio UL/DL, E B_d/TBS(full slot), E B_d·FPS·T_slot/TBS(full slot), D/(1/FPS), RTT/D, σ/µ và burst mode.
- 4 arm near LOW/HIGH, far LOW/HIGH; QoS chính lấy LOW/HIGH theo Sobol, lưới dùng HIGH. Site chọn min T̂ tại quality offered, tie near. Quality chọn mức cao nhất thỏa T̂≤D tại near, fallback LOW nếu cả hai vi phạm. Tham chiếu chọn max đúng hạn/s trên mọi session trong từng regime; tie near/high. Regret = chênh đúng hạn/s và chia FPS danh định. Lưu chênh lệch có dấu theo cặp và bootstrap theo session, vì optimal action và regret trên cùng mẫu có sai lệch chọn max.
- 1 s warm-up, 4 s release cohort/session, tối đa 5 s drain. Mọi frame released trong cửa sổ thuộc mẫu số. Đúng hạn nếu hoàn tất ≤D. Frame mất HARQ hoặc censor vẫn tính miss khi biết đã trễ; báo số lượng từng loại. Với censor, báo cận dưới, chỉ định p95/p99 xác định được nếu rank nằm trước cận của mọi censor; mean khi có trường hợp hữu hạn chưa quan sát được đánh dấu. Frame mất hẳn có latency +∞ trong unconditional; thêm thống kê conditional hoàn tất. Không ngoại suy mean dừng cho R-slot chạy cửa sổ hữu hạn.
- Attribution trên miss hoàn thành: share largest component, và share miss cứu được nếu trừ riêng từng component (có chồng lấn). Lưu UL/DL HARQ loss, censor và p95/p99 từng component. Kiểm tổng các thành phần bằng latency.
- Seed pilot 232119, sweep 532119, bootstrap 917023, holdout 831119. Pilot 10 cấu hình nặng nhất theo SCS, số UE, RBG và tải offered tính trước, không đi vào sweep. Ngân sách vận hành chốt từ pilot timing. Thang 80/160/320/640 session, dừng khi half-width CI 95% miss <1 pp ở mọi arm hoặc chạm 640. Bootstrap 600 draws resample session và Wilson guard theo effective n từ phương sai session, lấy n_sessions ở biên 0/1. CI nominal theo từng regime ở discovery, có kiểm lặp, không là confidence sequence. Không loại regime vì CI rộng.
- Vùng sai số nhỏ nếu CI toàn bộ nằm trong ±1 pp về miss hoặc regret share; mean dùng ±2 ms. Giữ các trường hợp cận, không kết luận null khi CI thiếu độ chính xác. Tail excess = p99 tổng trừ tổng p99 component trên mẫu hoàn thành. Regret tham chiếu cùng sample phải ≥0; nếu dùng holdout, chênh lệch có thể âm do sai số lấy mẫu lựa chọn.
- Parser phải có field/ID/duration hợp lệ; xử lý clock và conservation bất nhất như lỗi triển khai, giữ log. Không loại theo tải, outcome hoặc cap drain. GCP khi bước dự kiến >20 phút, tối đa 24 worker, tổng lane 5 giờ. VM do Claude điều khiển.

## Chốt vận hành sau pilot, trước sweep

Pilot local 10×8 session, 4 worker, seed 232119. Chỉ dùng timing để cấp ngân sách. Cấu hình nặng nhất dùng 1,347 CPU-s cho 8 session ×4 arm. Cận kế hoạch nếu mọi regime tốn như ca này và dùng 640 session là khoảng 119.000 CPU-s, 3,3 giờ với 10 core local bão hòa. Dùng dt4n-gcp với 24 worker tối đa, timeout 4 giờ 40 phút cho sweep. Nếu bị timeout, giữ toàn bộ checkpoint cùng danh sách regime thiếu. Traces được warm-up 1 giây và cả nguồn ứng dụng, BE, job GPU dừng phát lúc 5 giây để drain; fixed-D vẫn xét toàn bộ cohort 1–5 giây.

Holdout trên seed 831119, định trước kiểm tối đa 23 regime: top 8 site regret, top 8 quality regret, cộng tối đa 7 ô có đối dấu hoặc null của lưới, hợp theo ID, mỗi ô 80 session. Holdout giữ lựa chọn R-slot đã chọn từ sweep để tính hiệu ứng có dấu, không chọn lại khi diễn giải khoảng tin cậy holdout.

Đính chính locator: Chen et al. tổng delay ở §2.1.1–2.1.2, công thức (2) và phần tổng trễ, thay cho §3.2–3.3. Server Selection viết tổng ở (9), thành phần theo rate ở (11). 
