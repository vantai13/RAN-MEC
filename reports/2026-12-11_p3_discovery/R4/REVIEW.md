# R4 · Rà soát độc lập D3b

Doan Van Tai phụ trách. Codex thực hiện ngày 11/12/2026 theo [brief R4](../briefs/R4_review_D3b.md). Trong báo cáo, pp là điểm phần trăm và CI là khoảng tin cậy 95%.

| Claim | D3b | R4 | Nhãn |
|---|---|---|---|
| SHA-256 và độ phủ 16/64 s | 1.105 regime mỗi độ dài, 8.840 hàng arm | 2.714/2.714 mục manifest chính khớp. Đủ 8.840 khóa arm duy nhất, 2.210 checkpoint sweep và 18 checkpoint đối chiếu đã khai báo | **MATCH** |
| S0331 quality regret, 16/64 s, frame/s | 17,187 [17,064–17,323] / 17,152 [16,968–17,313] | 17,187 [17,064–17,323] / 17,152 [16,968–17,313] | **MATCH** |
| S0798 site regret, 16/64 s, frame/s | 1,784 [1,332–2,249] / 0,565 [0,351–0,829] | 1,784 [1,332–2,249] / 0,565 [0,351–0,829] | **MATCH** |
| Miss S0798 near-low, 4/16/64 s | 91,190% / 97,026% / 99,059% | 91,190% / 97,026% / 99,059%. CI 64 s [98,537–99,415]% | **MATCH** |
| Miss S0087 near-high, 4/16/64 s | 6,146% / 5,927% / 5,760% | 6,146% / 5,927% / 5,760%. CI 64 s [5,532–5,998]% | **MATCH** |
| Miss trung bình near offered, 4/16/64 s | 89,418% / 89,868% / 90,129% | 89,418% / 89,868% / 90,129%. MAE 8,161 / 7,720 / 7,471 pp | **MATCH** |
| R² miss error, 4/16/64 s, hai trục tải | 0,9075 / 0,9071 / 0,9063 | 0,907485 / 0,907087 / 0,906327. Mỗi độ dài có 1.024 Sobol, 4 fold và 3 ô test dùng mean train | **MATCH** |
| Phân loại điểm và CI | `change_counts.csv` | 9.945/9.945 cặp regime–metric khớp cả hai nhãn. 864/864 hàng số đếm phân tầng khớp | **MATCH** |
| Mục tiêu CI cả bốn arm, 4/16/64 s | 977 / 141 / 146 trong 1.105 regime | 977 / 141 / 146. Theo từng arm là 4.224 / 1.400 / 1.335 trong 4.420 arm | **MATCH** |
| S0599 chênh 4−8 Mbps, 4→64 s | +6,59 [5,37–7,96] → −2,83 [−4,53 đến −1,08] pp FPS | Khớp phép tính 600 lượt. Bootstrap 10.000 lượt ở 64 s cho [−4,62 đến −0,90] pp, chạm vùng ±1 pp | **MATCH** |
| S0959 chênh 4−8 Mbps, 4→64 s | +3,16 [2,07–4,47] → −5,46 [−7,28 đến −3,58] pp FPS | Khớp phép tính 600 lượt. Bootstrap 10.000 lượt ở 64 s cho [−7,21 đến −3,66] pp | **MATCH** |
| Đối chiếu liên máy | Colab khớp byte với GCP. Kaggle lệch tối đa 1,82×10⁻¹² ms | Colab 3/3 tệp byte-match. 15/15 mảng session khớp. Kaggle lệch tối đa 1,8189894×10⁻¹² ms, chỉ ở `completed_mean` | **MATCH** |

Điểm được tính từ `met`, `offered`, số session và thời lượng trong CSV arm. CI được tính lại từ checkpoint theo session, với bootstrap ghép cặp giữa arm, lấy mẫu độc lập giữa thời lượng và Wilson guard cho miss. R3 dùng 80 session seed role 831119. Ở 16/64 s, R3 đo S0331 **17,256 / 17,266** và S0798 **2,020 / 0,510** frame/s. CI R3 và D3b giao nhau ở cả bốn so sánh. S0331 giữ regret lớn nhưng CI của Δ 4→64 s [−1,029 đến +0,530] pp còn vượt biên tương đương. S0798 suy giảm, với CI 64 s đi qua ngưỡng 0,6 frame/s. [Tính lại theo ca](case_rescore.csv) · [Log audit](audit.log) · [R3 seed khác](../R3/transient.csv)

**Thứ tự khóa và phục hồi.** Giờ ICT 11/12/2026. `CHOICES.md` và digest khớp từ **09:23:02**, trước timing pilot đầu **09:27:23**. Pilot lưu timing, còn chế độ `timing_only` bỏ ghi QoS. `RUN_PLAN.md`, digest và manifest phân bổ khớp từ **09:28:29**, trước checkpoint cross đầu **09:28:55** và sweep đầu **09:29:11**. Log đã kiểm ba bản cross từ GCP trước lần đổi tài khoản. Sau đó D3b sửa mount Kaggle và thay GNU time bằng `resource.getrusage`, bổ sung kiểm hash, thiết kế và tái tính mean latency liên máy từ số nguyên. Scorer sửa dấu margin thành *M-common trừ arm còn lại*, dùng CI paired D3 cho từng cửa sổ khi phân lớp, giữ fold theo ID ở bản tạm và xuất cả ô tải rỗng. Hai ID đảo dấu được chọn để mô tả sau sweep. Hai tài liệu khóa vẫn khớp digest ban đầu. [Kiểm khóa](chronology.log) · [Lệnh khóa gốc](../logs/D3b.run1.log#L5300) · [Kiểm bản cross sớm](../logs/D3b.run1.log#L5998) · [Diff scorer](../logs/D3b.log#L9190)

GCP giữ lượt detach gốc. Kaggle v1 dừng trước mô phỏng ở cả bốn shard do `StopIteration`. Kaggle 1 v2 dừng trước runner do thiếu `/usr/bin/time`. Bốn shard hoàn tất với bootstrap đã sửa, tại **kernel v3 của Kaggle 1 và v2 của Kaggle 2–4**. Cả 240 tệp trong bốn archive tải về khớp byte với raw chuẩn. `gcp_smoke_copy` là bản tải sớm của ba cross checkpoint GCP. Native parity 4 s là phép kiểm riêng đã chạy lại sau gián đoạn tài khoản. Các checkpoint và log hiện có không cho thấy sweep job nào chạy hai lần hay có hai bản QoS để chọn. Assignment và mục đích của replica đã được khóa. Quy tắc chọn giữa hai lượt Kaggle hợp lệ không có trong kế hoạch và tình huống đó không xuất hiện trong hồ sơ. [Phiên bản kernel](../logs/D3b.log#L8464) · [Manifest sự kiện](/home/vantai/papers/r2/p3disc/D3b/results/server_events.csv) · [Kiểm archive](audit.log)

## Độ chính xác

Theo thứ tự **đã đổi / tương đương / chưa phân giải**, với mỗi bộ có 1.105 regime. Tương đương đòi hỏi toàn CI của Δ độ lớn nằm trong (−1, +1) pp. Đã đổi gồm các lớp vượt ngưỡng theo CI và các ca có toàn CI của Δ độ lớn nằm ngoài ±1 pp dù lớp chi tiết còn mơ hồ.

- **4→16 s** · Miss **77/74/954**, site **9/1.092/4**, quality **37/977/91**.
- **4→64 s** · Miss **89/45/971**, site **9/1.093/3**, quality **65/976/64**.
- **16→64 s** · Miss **37/69/999**, site **3/1.099/3**, quality **29/995/81**.

Nhãn ổn định theo điểm nhưng CI còn vượt biên theo thứ tự miss/site/quality là **909/2/61**, **942/2/43**, **953/3/46**. Riêng 4→64 s, trong số ca tương đương theo CI của metric, **37/960/886** có ít nhất một arm miss thiếu precision ở một trong hai cửa sổ. Với site và quality có **988/896** CI bootstrap Δ suy biến [0,0], thường do regret bị chặn ở 0 trong cả hai mẫu. Các CI đó phản ánh dữ liệu quan sát và không có Wilson guard cho regret, nên chưa đủ để ngoại suy tới sự kiện đúng hạn hiếm. [Số đếm](precision.csv) · [Chi tiết theo regime](change_rescore.csv)

## Hai ca đảo dấu

![Frame đúng hạn mỗi giây ở 4 và 8 Mbps cho S0599 và S0959](flip_profile.png)

Replay 64 s khớp **160/160** vector arm-session. Mỗi điểm hình lấy trung bình 40 session ghép cặp, AR 30 FPS, deadline 100 ms, seed role 6417531. Trục x tính từ lúc app phát, cohort bắt đầu ở giây 1 sau warm-up. Ở 4 giây đầu và 16 giây cuối của cohort, FPS đúng hạn (4/8 Mbps) lần lượt là **10,03/7,71 → 4,43/6,16** ở S0599 và **8,41/7,08 → 0,58/3,91** ở S0959. Lợi thế muộn của 8 Mbps rõ trong các đoạn 32–48 và 48–64 s. Tiền tố 4 s dùng seed 64 s của S0959 có CI [−1,06 đến +10,27] pp vì chỉ có 40 session, còn kết quả 4 s gốc dùng 640. Hai CI gốc của mỗi ca nằm khác phía 0 và ngoài ±1 pp theo scorer D3b. Biên ±1 pp của S0599 nhạy với số lượt bootstrap. Các CI theo từng ca chưa hiệu chỉnh đa kiểm định. [Hồ sơ từng giây](flip_profile.csv) · [Kết quả đối chứng](flip_summary.csv)

- **Drain và khởi động.** Hai arm near đều có 0 censor ở baseline 64 s. Giữ tải nền qua drain 10 s làm chênh 4−8 Mbps đổi nhiều nhất **0,021 pp** so với drain gốc với cùng seed, xét cả 4 và 64 s. Tăng warm-up toàn hệ lên 8 s làm lợi thế điểm trong 4 giây đầu co từ +7,73/+4,46 còn −0,27/+0,69 pp cho S0599/S0959, còn chênh toàn 64 s là −3,58/−7,38 pp. Chạy nền trước app thêm 7 s giữ lợi thế điểm đầu phiên và chênh 64 s âm (−2,16/−6,04 pp). Bỏ SR/BSR wait và lỗi HARQ cho app UL trong giây đầu cũng giữ chênh 64 s âm (−3,02/−5,50 pp). [Log replay](flip_probe.log) · [Số đo warm-up](flip_warmup.csv)
- **Tải và hàng đợi.** Ở 64 s, ρ_UL offered thực đo (4/8 Mbps) là **0,680/0,882** và **0,681/0,835**, dùng TBS đo theo MCS và haircut 0,9. Tỷ lệ PRB UL được cấp toàn cell là **64,4/81,9%** và **67,7/82,4%**. Tải nền UL từ đầu đến cuối cohort là 9,38→9,56 và 13,70→13,86 Mbps ở hai ca. Arm 8 Mbps đưa ít frame/s vào GPU hơn (**24,27→20,75** và **25,86→21,61**), hạ tải công việc GPU thực (**0,976→0,912** và **1,003→0,925**) và thời gian chờ GPU trung bình (**295→98 ms** và **711→200 ms**). Khi giảm tải GPU nền từ 30 xuống 15 job/s, UL giữ nguyên số frame qua cổng và chênh 64 s trở thành **+32,87/+34,66 pp** nghiêng về 4 Mbps. Cả hai ca **likely real trong R-slot**. 4 Mbps có lợi thế radio sớm, sau đó lượng frame qua UL nhiều hơn khiến hàng đợi GPU tích lũy. Trong arm 4 Mbps, chờ GPU từ 4 giây đầu đến 16 giây cuối tăng 131→327 ms và 146→1.017 ms. Tác động phụ thuộc trạng thái đầu phiên và tải GPU của benchmark. [Cấu hình probe](PROBE.md) · [Số đo theo cửa sổ](flip_summary.csv)

**Danh sách hiện tượng gộp.** Giữ S0331 như ca quality regret bền qua các cửa sổ và seed đã kiểm. Giữ S0798 như ca site regret đầu phiên suy giảm dưới GPU tải cao. Giữ hai ca AR như bằng chứng mô phỏng về đánh đổi UL–GPU theo thời lượng, kèm độ nhạy ngưỡng ở S0599. R² và các vùng regret bằng 0 có giá trị mô tả benchmark. Kết quả p99 chỉ áp dụng cho frame hoàn tất. Luật đảo dấu tổng quát, tương đương ngoài các CI đủ hẹp và hiệu ứng trên mạng thật còn thiếu bằng chứng.

**Tái lập.** Đã chạy `sha256sum -c`, `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -Bu audit.py`, `g++ -O3 -std=c++17 -fPIC -shared sim/slot.cc -o sim/slot.so`, `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 timeout 18m /usr/bin/time … python3 -B sim/flip_probe.py` và `MPLBACKEND=Agg python3 -B plot_flip.py`. Replay một process mô phỏng, wall **26,28 s**. Lần kiểm SHA shard đầu dùng sai thư mục gốc của manifest và đã chạy lại đúng. [Log kiểm chính](integrity.log) · [Mã tính lại](audit.py) · [Mã replay](sim/flip_probe.py) · [Mã vẽ](plot_flip.py)
