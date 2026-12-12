# R3 · Rà soát độc lập D3

Doan Van Tai phụ trách. Codex thực hiện review theo [brief R3](../briefs/R3_review_D3.md) ngày 11/12/2026. Kết quả dưới đây thuộc mô phỏng R-slot. `pp` là điểm phần trăm.

## Tính toàn vẹn và mốc khóa

SHA-256 khớp toàn bộ manifest báo cáo **5/5**, hai bản CHOICES **2/2**, manifest lane local **1.251/1.251** và manifest sweep **1.106/1.106**. Log D3 ghi lệnh khóa nội dung prepilot lúc khoảng 08:22:46, trước checkpoint pilot đầu lúc 08:34:10. Bản `.prepilot.md` mang mtime 08:40:30, sau khi sweep đã bắt đầu, vì được phục hồi từ phần đầu `CHOICES.md` và đối chiếu với digest gốc ngay khi phục hồi. Bản sweep và digest có mtime 08:34:55, trước lúc launch 08:37:50, checkpoint sweep đầu 08:37:59 và kết quả holdout 08:56:38 (UTC+7). [Kiểm SHA-256](checksums.log) · [Mốc giờ và diff đầy đủ](chronology.log) · [Log khóa gốc](../logs/D3.log#L4341)

Diff chỉ thêm ba nội dung sau pilot.

1. Chốt pilot 10 × 8, 4 worker, seed 232119, ca nặng nhất 1,347 CPU-s, cận kế hoạch 119.000 CPU-s (3,3 giờ local), GCP tối đa 24 worker và timeout 4 giờ 40 phút kèm quy tắc giữ checkpoint. Ghi rõ nguồn app, BE và GPU dừng ở giây thứ 5, cohort giây 1–5. Log chứng minh timing đã được xem. Outcome pilot đã có trong checkpoint, còn CSV chấm pilot xuất lúc 08:36:17, sau khi khóa. Việc đã xem điểm QoS pilot qua đường khác chưa xác định được.
2. Bổ sung luật holdout seed 831119, tối đa 23 regime từ hợp top 8 site, top 8 quality và tối đa 7 ô lưới đối dấu hoặc null, mỗi ô 80 session. Giữ arm R-slot chọn từ sweep khi tính chênh lệch có dấu. Luật có trước outcome sweep và holdout. Các ID cụ thể được chọn theo kết quả sweep.
3. Sửa locator Chen sang §§2.1.1–2.1.2, gồm (2) và phần tổng trễ, cùng Server Selection sang (9) và (11). Mốc khóa có trước outcome sweep và holdout. Tình trạng outcome pilot giống mục 1. [Diff và dấu thời gian](chronology.log) · [Log thao tác](../logs/D3.log#L6177)

## M-common tính độc lập

Với mỗi chiều $d$, tính $C_d=E[\mathrm{TBS}_{\mathrm{full},d}]/T_{\mathrm{slot}}$ qua các MCS và slot TDD, kể cả slot có TBS bằng 0. Với tải nền $b_d$ theo byte/s, $p_d=\max(1/n_{\mathrm{UE}},1-b_d/C_d)$ và $R_d=0{,}9C_dp_d$. Từ trace inference lấy $S$ theo giây, rồi tính $\rho_{\mathrm{GPU}}=(\mathrm{FPS}+\lambda_{\mathrm{bg}})S$. Tổng dự báo là $\hat T=B_{\mathrm{UL}}/R_{\mathrm{UL}}+\mathrm{RTT}+G+B_{\mathrm{DL}}/R_{\mathrm{DL}}$, với $G=S/(1-\rho_{\mathrm{GPU}})$ dưới 1 và $+\infty$ từ 1 trở lên. Miss dự báo là $\mathbf{1}[\hat T>D]$. Radio chỉ có byte chia rate trung bình. Khi $\rho_{\mathrm{radio}}=\max_d (\mathrm{FPS}\,B_d+b_d)/(0{,}9C_d)\ge 1$, công thức radio vẫn hữu hạn. Site lấy mean thấp hơn ở quality offered (hòa chọn near). Quality chọn high tại near nếu đạt hạn (nếu trượt thì dùng low).

Mean theo thứ tự **near low / near high / far low / far high**, đơn vị ms. Mỗi quyết định ghi theo thứ tự **site / quality**.

- **S0331** 65,92 / 84,76 / 78,67 / 97,50. Near ở 4 Mbps / chọn 8 Mbps. Tại 8 Mbps, $\rho_{\mathrm{UL}}=1{,}122$ mà mean vẫn dưới 100 ms.
- **S0798** ∞ / ∞ / 178,28 / 182,05. Far ở 8 Mbps / fallback low. Hai site ở quality offered đều trượt gate 50 ms.
- **S0004** 63,26 / 75,87 / 60,95 / 73,55. Far ở 8 Mbps / chọn 8 Mbps. Near offered 75,87 ms dự báo đạt 100 ms.
- **S0583** 120,70 / 123,36 / 65,88 / 68,54. Far ở 4 Mbps / fallback low. Near offered 120,70 ms dự báo trượt 100 ms. [Mã tính độc lập](audit.py) · [Kết quả 16 arm](audit.json)

## Đối chiếu PHENOMENA

| Claim | D3 | Tính lại từ `arms.csv` | Nhãn review |
|---|---:|---|---|
| Q1 · S0331, regret chọn 8 thay vì 4 Mbps | 17,22734 frame/s | **MATCH** 17,22734 | **Likely real** trong R-slot. Chênh lệch qua ngưỡng tải UL còn ở 64 s. |
| S1 · S0798, regret chọn far thay vì near | 5,28633 frame/s | **MATCH** 5,28633 | **Likely artifact** do khởi động phiên và GPU near quá tải. |
| E1 · S0004, gate lạc quan | −85,84115 pp | **MATCH** −85,84115 | **Likely artifact** về độ lớn. Tắt BLER trong probe D3 hạ miss từ 85,11% xuống 0,20%. |
| E2 · S0583, gate bi quan | +94,35938 pp | **MATCH** +94,35938 | **Likely real** trong R-slot. Hai tải near offered dưới 1 và gate mean dự báo 100% miss khi đo được 5,64%. |
| H1 · S0798, bỏ BLER làm tăng E2E miss | +4,03667 pp | **NOT RECOMPUTABLE** từ arm sweep. Probe paired cho **+4,03667 pp**, 34.541 → 36.091 miss trên 38.398 frame mỗi biến thể. | **Likely artifact** về độ lớn, phụ thuộc HARQ của simulator và GPU quá tải. |
| R1 · Binning tải dự báo sai số miss | R² 0,907485 | **MATCH** 0,907485 | **Likely artifact** nếu diễn giải là quy luật hệ thống. Gate dùng trực tiếp $\rho_{\mathrm{GPU}}$. |
| N1 · XR có cả hai regret bằng 0 | 342 regime | **MATCH** 342. Cả bốn arm đều 0 đúng hạn. | **Likely artifact** do dải RTT, deadline và service proxy. |
| N2 · Grid có cả hai regret bằng 0 | 81 regime | **MATCH** 81. Near offered đạt 0/12.441.485, riêng near low ở G00 đạt 19.829 frame. | **Likely artifact** do lưới chỉ lấy vùng GPU near quá tải ở quality offered. |
| N3 · Tail excess dương trên frame hoàn tất | 0 regime | **MATCH** 0/1.105 từ `tail_excess` đã lưu. Giá trị lớn nhất −14,927 ms tại S0623. | **Unresolved** ngoài tập frame hoàn tất. CSV thiếu p99 từng component để tính lại chính `tail_excess`. |

Binning dùng một near offered mỗi regime Sobol, bốn fold cố định seed 73401 và mean train khi bin vắng (3 dự báo). R² miss/site regret/quality regret lần lượt **0,907485 / 0,010393 / 0,739155**. Giữ nguyên fold, lọc cả radio và GPU dưới 1 rồi fit lại, R² miss vẫn **0,928354** trên 143 regime (MAE **10,41 pp**, toàn Sobol **2,88 pp**). Yêu cầu cả bốn arm đều dưới 1 cho **0,926999** trên 136 regime. Cả hai tập sau lọc đều chỉ gồm AR. [Bảng tính lại](phenomena_rescore.csv) · [Chi tiết fold và mẫu số](audit.json) · [Probe H1](</home/vantai/papers/r2/p3disc/D3/raw/diagnostics/paired_counts.json>)

## Kiểm transient trên holdout

Mỗi dòng dùng 80 session ghép cặp, đúng luồng seed holdout 831119 theo ID. Warm-up 1 s, cohort 4/16/64 s và drain tối đa 5 s. Cả nguồn app và tải nền chạy qua hết cohort. Bản 4 s khớp **320/320** vector thống kê arm-session gốc. CI 95% bootstrap theo cặp (10.000 lượt, seed 917023) dùng hai arm cố định của sweep. Các cột kết quả tính theo frame đúng hạn/s. [Cấu hình holdout](</home/vantai/papers/r2/p3disc/D3/raw/holdout/design.csv>)

| Regime | Cohort (s) | M-common | Tham chiếu R-slot | Regret [CI 95%] |
|---|---:|---:|---:|---:|
| S0331 (8 / 4 Mbps) | 4 | 0 | 17,434 | 17,434 [17,128–17,738] |
| S0331 (8 / 4 Mbps) | 16 | 0 | 17,256 | 17,256 [17,076–17,429] |
| S0331 (8 / 4 Mbps) | 64 | 0 | 17,266 | 17,266 [17,138–17,390] |
| S0798 (far / near) | 4 | 0 | 5,097 | 5,097 [3,512–6,794] |
| S0798 (far / near) | 16 | 0 | 2,020 | 2,020 [1,419–2,670] |
| S0798 (far / near) | 64 | 0 | 0,510 | 0,510 [0,358–0,675] |

Backlog tăng khi tải vào thực vượt tốc độ phục vụ trong thời gian dài. Các giá trị $\rho$ của D3 dùng tải offered danh nghĩa, nên đối chiếu trực tiếp với thời gian chờ và vị trí frame đúng hạn. **S0331 còn regret.** Ở 8 Mbps, không frame nào đúng hạn sau warm-up. Ở 4 Mbps, 16 giây cuối vẫn đạt 17,20 frame/s. **S0798 chủ yếu là transient.** Trong 64 s, near có 2.586/2.612 frame đúng hạn ở 16 giây đầu, frame đúng hạn cuối ở giây 18, và 16 giây cuối cả hai site đều bằng 0. Mean chờ GPU near trên frame vào GPU tăng từ 122 ms ở giây đầu lên 3.140 ms trong 16 giây cuối. Mô phỏng 64 s lặp vòng log service 1.799 mẫu theo engine gốc. [Tổng hợp rerun](transient.csv) · [Số đếm theo giây và seed](transient_windows.csv)

## Mức độ có nguồn và độ phủ

- **XR 20 ms và RTT.** `SOURCES.md` dẫn TR 26.928 §6.2.4.2 cho mốc motion-to-photon 20 ms. D3 áp mốc đó cho release-to-reassembly. TR 26.926 §6.4 cho các ví dụ một chiều **encoder→gNB** 3/10 ms, được D3 nhân đôi để đặt RTT 6/20 ms. Fezeu §7.1 Bảng 2 đo Core+Internet RTT 10,25/30,81/35,82 ms trên mmWave. Không có bộ đo chung cho các cặp n78/GPU đã ghép. Với far, RTT ≥ 20 ms cộng thời gian xử lý dương buộc miss. Với near, proxy GPU AR cho $\rho_{\mathrm{GPU}}=1{,}079$–$3{,}052$ và đường radio còn chịu SR/BSR theo engine. **342/342** là bão hòa của benchmark. [TR 26.928, tr. 66–67](https://www.etsi.org/deliver/etsi_tr/126900_126999/126928/18.00.00_60/tr_126928v180000p.pdf#page=67) · [TR 26.926, tr. 41](https://www.etsi.org/deliver/etsi_tr/126900_126999/126926/18.02.00_60/tr_126926v180200p.pdf#page=42) · [Fezeu, Bảng 2](https://ahmadhassandebugs.github.io/assets/pdf/5Gmmwavelatency_pam23.pdf)
- **GPU và lưới.** `SOURCES.md` có locator SMEC App. A.2 và artifact Dallas cho inference AR ở stress 0/20/40/60, với mean tính lại 14,906/17,978/21,276/25,435 ms. Dải $\rho>1$ là kết quả ghép workload và service trong benchmark. `SOURCES.md` thiếu locator đo trực tiếp dải này, dòng job Poisson ghép thêm 0–60 job/s, và profile service XR/gaming. Lưới theo thiết kế một gaming 60 fps, profile near stress 20 và trục job nền 0–60. Vì vậy $\rho_{\mathrm{GPU}}=(60+\lambda_{\mathrm{bg}})\times0{,}017978$ cho 1,079–2,157. Mapping khớp thiết kế khai báo, với giới hạn độ phủ do cách chọn điểm gốc. [Hồ sơ nguồn D3](../D3/SOURCES.md) · [Bài SMEC, App. A.2](https://www.usenix.org/system/files/nsdi26-zhang-xiao.pdf) · [Mapping lưới](sim/design.py#L77)

**Danh sách hiện tượng gộp.** Giữ Q1 như một ca mô phỏng chênh khoảng 17 frame/s qua ngưỡng tải UL và E2 như một ca gate mean đánh giá quá bi quan dưới tải. R1 dùng làm thống kê mô tả của benchmark, N1/N2 dùng làm ghi chú độ phủ. Tạm để ngoài danh sách hiện tượng có thể khái quát các mức regret gaming S1, độ lớn E1/H1 và nhận định về đuôi N3. Bằng chứng cho hệ thống thật còn thiếu.

**Tái lập.** Đã chạy `sha256sum -c` tại từng thư mục gốc của manifest, `g++ -O3 -std=c++17 -fPIC -shared sim/slot.cc -o sim/slot_duration.so`, `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 /usr/bin/time -v timeout 19m python3 -B sim/transient.py` và `OPENBLAS_NUM_THREADS=1 python3 -B audit.py`. Lần đầu replay gặp lỗi `forkserver` khi mở socket, sau đó chạy thành công bằng `fork`, 4 worker, **9,22 giây wall** trên laptop. [Script replay](sim/transient.py) · [Log replay](transient.log) · [Log audit](audit.log)
