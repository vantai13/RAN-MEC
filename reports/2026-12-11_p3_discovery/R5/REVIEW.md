# R5 · Rà soát độc lập D3c

Doan Van Tai phụ trách. Codex rà soát ngày 11/12/2026 theo [brief R5](../briefs/R5_review_D3c.md). R-slot là mô phỏng, mỗi session có cohort 64 s.

## Toàn vẹn và thời điểm khóa

- `sha256sum -c` PASS **8/8** mục manifest báo cáo, **326/326** mục manifest mã/dữ liệu, **2/2** digest CHOICES riêng và **5/5** checkpoint pilot. Kiểm trực tiếp manifest, phân công và checkpoint cho **288 ID duy nhất**, **147 ô khả thi có đúng một checkpoint chính**, **141 ô bất khả thi** và **588 arm**. **6/6** đối chiếu A030060/G030110 giữa laptop và ba máy còn lại khớp seed và toàn bộ mảng thống kê từng session. Sai khác trong metadata tối đa 7,11×10⁻¹⁵ ms. [SHA báo cáo](logs/checksums_reports.log) · [SHA dữ liệu](logs/checksums_data.log) · [SHA pilot](logs/checksums_pilot.log) · [Kiểm độc lập](logs/rescore.log)
- Giờ UTC+7. CHOICES và digest gốc có mốc **09:31:39**, bảng thiết kế **09:32:24**. Log in **288/147** trước lệnh chạy pilot, nên quy tắc loại 141 ô đã có trước outcome. Pilot bắt đầu **09:33:34**, ghi checkpoint frame đầu khoảng **09:33:40**. Phụ lục và digest **09:40:12** khớp cùng digest bảng thiết kế và phân công. Checkpoint chính đầu **09:41:08**, bản hợp nhất tạm đầu **09:42:56**. Phụ lục ghi chỉ đọc timing pilot và tên checkpoint. Log hỗ trợ trình tự này, còn việc ai đã xem nội dung NPZ pilot trước phụ lục thì chưa xác minh được. [Mốc giờ và digest](logs/chronology.log) · [Log thiết kế trước pilot](../logs/D3c.run1.log#L3924) · [Log khóa phụ lục](../logs/D3c.log#L3267)
- **Thay đổi có dấu vết sau pilot.** Phụ lục chốt tái dùng 5 × 20 session, phân bổ 51/28/48/20 ô chính, sáu bản đối chiếu, trần CPU và điều kiện chờ/chuyển shard. R5 kiểm số đếm và seed của 5 checkpoint pilot được tái dùng. Sau checkpoint chính có công cụ merge, preview, test clock/load/parity và script phân tích. Sau khi đã có preview, GCP dùng venv/wheel và sửa gate load, Kaggle thêm retry khi đọc trạng thái và dùng wrapper timing, Colab nối lại và cài GNU time. Phân công cuối khớp digest phụ lục và SHA engine/sweep khớp cả bốn shard. Báo cáo/PHENOMENA sửa lỗi gõ 14.626→14.526, bổ sung tọa độ E2, cập nhật nhãn prior X1, mở N1 từ 33 ô thô lên cả hai ô mịn, thêm E3/Q3/N2 hậu kiểm và thay số preview bằng kết quả hợp nhất. [Log preview](../logs/D3c.log#L3903) · [Sửa vận hành](../logs/D3c.log#L4086) · [Sửa bảng hiện tượng](../logs/D3c.log#L6887) · [SHA engine](logs/engine_hashes.log)

## Bản đồ độ phủ

Mỗi hàng ứng với **từng** giá trị ρ_radio từ 0,30 đến 1,30, bước 0,10. `+` đã chạy, `×` bất khả thi. Hai đường mịn dùng 0,90–1,10, bước 0,02.

```text
ρ_GPU lưới thô             .30 .40 .50 .60 .70 .80 .90 1.00 1.10 1.20 1.30
AR, mỗi ρ_radio             ×   ×   ×   +   +   +   +    +    +    +    +   88/121
Gaming, mỗi ρ_radio         ×   ×   ×   ×   ×   ×   ×    ×    +    +    +   33/121

Tọa độ đường mịn           .90 .92 .94 .96 .98 1.00 1.02 1.04 1.06 1.08 1.10
AR, quét radio (GPU .60)    +   +   +   +   +    +    +    +    +    +    +   11/11
AR, quét GPU (radio .60)    +   +   +   +   +    +    +    +    +    +    +   11/11
Gaming, radio (GPU .60)     ×   ×   ×   ×   ×    ×    ×    ×    ×    ×    ×    0/11
Gaming, GPU (radio .60)     ×   ×   ×   ×   ×    ×    ×    ×    ×    +    +    2/11
XR riêng                    X0026, X0003                                     2/2
```

Ở profile near stress 20, service mean 17,978 ms và FPS cố định 30/60, nên tải GPU sàn của AR/gaming là **0,53934/1,07868** khi tốc độ job nền bằng 0. Cả 141 ô thiếu sẽ cần tốc độ job nền âm và vẫn lệch quá ±0,01 khi đưa tốc độ đó về 0. **Khoảng trống D3 vẫn còn nguyên với gaming**. Toàn bộ 35 ô gaming có near GPU quá tải, thấp nhất 1,08. AR đã có vùng dưới 1. Các tải kiểm được là offered danh định. Trên 145 ô có đích, độ lệch near-high lớn nhất **2,22×10⁻¹⁶**. A030060/AR090/AR094/AR110 đạt đúng các cặp UL/GPU 0,30/0,60, 0,90/0,60, 0,94/0,60 và 1,10/0,60. Ở AR110 tier 4 Mbps có ρ_UL = 0,95939. Ba witness AR090/094/110 đều vượt trần tải nền D3 cũ. [Bảng thiết kế](</home/vantai/papers/r2/p3disc/D3c/results/design_cov.csv>) · [Kết quả tính lại theo ô](rescore.json)

## Tính lại claim

Tính số đếm, quyết định và regret từ `grid_cov.csv` kết hợp các cột cần thiết ở `arms_cov.csv` và checkpoint. Các mục ghi **NOT RECOMPUTABLE** chỉ rõ giới hạn khi dùng **riêng** `grid_cov.csv`. CI 95% danh nghĩa theo ô dùng 600 mẫu bootstrap ghép theo session. [Script độc lập](rescore.py) · [Grid gốc](</home/vantai/papers/r2/p3disc/D3c/results/grid_cov.csv>) · [Arm gốc](</home/vantai/papers/r2/p3disc/D3c/results/arms_cov.csv>)

| Claim | D3c | Tính lại | Nhãn |
|---|---|---|---|
| AR110 quality regret | 21,14 frame/s, CI 20,86–21,40 | 21,13848 từ chênh số frame / 10.240 s | MATCH |
| AR110 CI cùng hai arm | 20,86–21,40 frame/s | 20,85718–21,39618 từ checkpoint 160 session | NOT RECOMPUTABLE từ grid. MATCH từ checkpoint |
| AR110 đúng hạn 8 / 4 Mbps | 1,94 / 23,08 frame/s | 19.907 / 236.365 frame, tương ứng 1,94404 / 23,08252 frame/s. Gate 8 Mbps 92,80 ms | MATCH ở 8 Mbps. NOT RECOMPUTABLE từ grid ở 4 Mbps, MATCH từ arms |
| AR090 đã có quality regret | 10,20 [9,97–10,43] frame/s tại 0,90 | 10,19785 [9,97080–10,43468], 320 session | MATCH |
| Onset đúng tại ρ_UL = 0,90 | 0,90 là điểm đầu đường mịn, D3c để ngỏ onset | Đã có 4,26563 [4,15070–4,37736] frame/s ở 0,30/0,60. Onset thật chưa định vị | MISMATCH nếu lấy 0,90 làm onset |
| Site regret lớn nhất | 0,161 frame/s tại AR094 | 0,161426 [0,14653–0,17648] từ 10,93477 → 11,09619 frame/s ở far → near | MATCH |
| A030060 miss dự báo / mô phỏng | 0% / 37,83% | 0% / 14.526 trên 38.400 = 37,828125%, 20 session | MATCH |
| A030060 miss do UL loss | 14.034 trên 14.526 | 14.034 UL loss, 488 DL loss, 4 frame hoàn tất trễ | NOT RECOMPUTABLE từ grid. MATCH từ arms và replay |
| Gaming site và quality regret bằng 0 | 35/35 | 35/35, tính lại theo số frame đúng hạn mỗi arm | MATCH |
| X0003 far 45 Mbps, đạt PDB | 47.145/1.474.560 | **47.145/1.474.560 = 3,1972%**, 384 session | NOT RECOMPUTABLE từ grid. MATCH từ arms và checkpoint |

## Độ nhạy HARQ

- **NR và RRC.** Với unicast NR được cấp lịch động như ở đây, cap số lần phát lại theo feedback do scheduler gNB đặt. TS 38.321 §§5.3.2, 5.4.2 và TS 38.331 §6.3.2 mô tả HARQ process, gồm `nrofHARQ-ProcessesForPDSCH` và `ConfiguredGrantConfig.nrofHARQ-Processes`. Các trường đó đếm process song song. Với một bundle UL, TS 38.321 §5.4.2.1 cho tối đa `REPETITION_NUMBER − 1` lượt lặp sau lần đầu, theo TS 38.214, gồm trường hợp RRC đặt `repK` cho configured grant. LTE có trường RRC `maxHARQ-Tx` cho UL theo TS 36.321 §5.4.2.2. Ví dụ triển khai NR srsRAN đặt mặc định `pdsch/pusch.max_nof_harq_retxs = 4`. [TS 38.321 V17.4.0](https://www.etsi.org/deliver/etsi_ts/138300_138399/138321/17.04.00_60/ts_138321v170400p.pdf) · [TS 38.331 V17.1.0](https://www.etsi.org/deliver/etsi_ts/138300_138399/138331/17.01.00_60/ts_138331v170100p.pdf) · [TS 36.321 V16.4.0](https://www.etsi.org/deliver/etsi_ts/136300_136399/136321/16.04.00_60/ts_136321v160400p.pdf) · [srsRAN config](https://docs.srsran.com/projects/project/en/latest/user_manuals/source/config_ref.html)
- **RLC.** RLC AM dùng STATUS/NACK để phát lại SDU/segment qua ARQ, có thể phục hồi sau lỗi MAC nếu kịp deadline. RRC cấu hình `maxRetxThreshold` với các mức 1, 2, 3, 4, 6, 8, 16, 32. RLC báo lên tầng trên khi chạm ngưỡng. UM thiếu ARQ. [TS 38.322 V18.0.0 §§5.3.1–5.3.2](https://www.etsi.org/deliver/etsi_ts/138300_138399/138322/18.00.00_60/ts_138322v180000p.pdf#page=19) · [TS 38.331 §6.3.2, RLC-Config](https://www.etsi.org/deliver/etsi_ts/138300_138399/138331/17.01.00_60/ts_138331v170100p.pdf)
- **Giả định trong bài XR/AR.** Hai mô phỏng XR DL dùng tối đa **ba** retransmission, với HARQ adaptive/CBG và tra bảng SINR–BLER hoặc Chase combining. Bài Link Adaptation dùng 10% làm target lỗi TB của baseline. Bài AR UL của Paymard et al. dùng video 10 Mbps/60 fps, ưu tiên HARQ retry và dùng 10% làm ví dụ target BLER cho link adaptation, chưa xác định cap trong mô tả mô phỏng. TR 38.838 Bảng A.1-3 yêu cầu báo cáo cap/BLER và timing. Ba retry có căn cứ trong mô phỏng XR, còn cap điển hình của AR UL trên mạng thật chưa xác định. [XR/eMBB, §III và Bảng I](https://vbn.aau.dk/ws/portalfiles/portal/717789554/Performance_of_Joint_XR_and_Best_Effort_eMBB_Traffic_in_5G-Advanced_Networks_Resubmitted_Finalized.pdf#page=3) · [XR Link Adaptation, §VI và Bảng I](https://arxiv.org/pdf/2210.14578#page=19) · [AR UL power control, §§II-B, II-D](https://doi.org/10.1109/ACCESS.2024.3450087) · [TR 38.838 V17.0.0](https://www.3gpp.org/ftp/Specs/archive/38_series/38.838/38838-h00.zip)
- **R-slot và phép đo.** D3c lấy BLER 0,1 ở phát đầu. Một retry đủ điều kiện sau 4 ms, đợi slot TDD và cấp phát. Nếu dung lượng ở MCS hiện tại thấp hơn TB đã khóa, R-slot bỏ các PDU liên quan và đánh dấu frame mất. Replay dùng toàn bộ **20/320/160** seed gốc tương ứng A030060/AR090/AR110 và bốn arm. Với ba retry có BLER hoặc retry đến thành công, mỗi lần phát cần đủ dung lượng theo luật cũ và tỉ lệ lỗi Bernoulli 0,1 được áp dụng cả trên retry. Thêm đối chứng chỉ nâng cap để giữ riêng tác động của điều kiện BLER. Mỗi UE/chiều vẫn chỉ có một retry đang chờ và phải đợi nó trước khi phát dữ liệu mới. Retry đến thành công chạy đến STOP 70 s, giữ cả frame censor trong miss. Ba retry là biến thể có căn cứ về cap trong nghiên cứu, engine vẫn thiếu các process song song, adaptive grant, soft combining và RLC AM. [Engine gốc](</home/vantai/papers/r2/p3disc/D3c/slot.cc>) · [Engine R5](sim/slot.cc) · [Script replay](sim/harq_audit.py)

Miss E2E là % trên toàn cohort của hai arm near 4/8 Mbps. Regret site dùng hai arm 8 Mbps. Đơn vị regret là frame/s, ngoặc vuông là CI 95% ghép cặp. CSV có đủ miss và số đếm cho cả bốn arm.

| Ô, số session | HARQ | Miss 4 / 8 Mbps (%) | Quality regret [CI] | Site regret [CI] |
|---|---|---:|---:|---:|
| A030060, 20 | D3c | 23,61 / 37,83 | 4,266 [4,151–4,377] | 0 [0–0,022] |
| | 3, chỉ đổi cap | 21,90 / 35,73 | 4,152 [4,051–4,266] | 0 [0–0,023] |
| | 3, BLER 0,1 | 22,20 / 35,91 | 4,112 [4,027–4,213] | 0 [0–0,045] |
| | Đến thành công, BLER 0,1 | 91,26 / 96,87 | 1,683 [0–4,704] | 0 [0–0] |
| AR090, 320 | D3c | 23,38 / 57,37 | 10,198 [9,971–10,435] | 0,143 [0,129–0,155] |
| | 3, chỉ đổi cap | 18,78 / 67,88 | 14,729 [14,418–15,057] | 0,138 [0,123–0,152] |
| | 3, BLER 0,1 | 19,15 / 68,94 | 14,935 [14,616–15,255] | 0,137 [0,123–0,151] |
| | Đến thành công, BLER 0,1 | 81,21 / 99,65 | 5,531 [4,678–6,470] | 0 [0–0,0004] |
| AR110, 160 | D3c | 23,06 / 93,52 | 21,138 [20,857–21,396] | 0,038 [0,029–0,048] |
| | 3, chỉ đổi cap | 17,64 / 97,76 | 24,037 [23,917–24,155] | 0,017 [0,012–0,023] |
| | 3, BLER 0,1 | 18,13 / 97,86 | 23,917 [23,806–24,034] | 0,015 [0,010–0,020] |
| | Đến thành công, BLER 0,1 | 94,21 / 99,88 | 1,701 [1,253–2,230] | 0 [0–0,002] |

Với ba retry và BLER 0,1, cả ba ô vẫn có gate 8 Mbps lạc quan và quality regret dương. Khi phát lại đến thành công, regret còn dương theo CI ở 0,90 và 1,10, thứ tự giữa hai ô đảo chiều và site regret về 0. Ở tải thấp, near 8 Mbps có 13.487 UL loss với ba retry. Khi bỏ cap, UL/DL loss đều bằng 0 nhưng **36.480/38.400 frame** còn tồn tới STOP và đã quá hạn. Đây là dấu hiệu của chặn hàng đợi trong thiết kế một retry chờ trên mỗi UE/chiều. Phép thử giới hạn ở ba ô, nên chưa kiểm được độ bền theo HARQ của cực đại site tại AR094, các hiện tượng AR khác, gaming hoặc XR. [CSV độ nhạy](sim/results/harq.csv) · [Checkpoint theo seed](sim/results/) · [Log replay](logs/harq.log)

## XR và kết luận gộp

PDB **10 ms** khớp đoạn gNB→UE và profile VR DL trong TR 38.838 §5.1.1.3, Bảng 5.3.1-1. §5.1.1.1 xem tập IP packet của một video frame là một đơn vị. R-slot tính từ `dl_entry` tại gNB sau compute và backhaul đến khi UE nhận đủ frame. Kiểm khớp **8/8** mẫu số: gồm frame tới gNB trước STOP, giữ DL loss/censor trong mẫu số và cho cận trên/dưới với censor chưa đủ 10 ms. X0003 far 45 Mbps phát 1.474.566 frame, trừ đúng 6 UL loss, không có censor DL. X0003 near 45 Mbps loại 654.785 frame trước gNB, trong đó chỉ 6 là UL loss. Hai mẫu số khác nhau vì còn 654.779 frame chưa tới gNB mà chưa bị đánh dấu mất UL, nên tỷ lệ DL có điều kiện chỉ diễn giải cho đoạn radio. [TR 38.838 V17.0.0](https://www.3gpp.org/ftp/Specs/archive/38_series/38.838/38838-h00.zip) · [Đếm lại XR](rescore.json) · [Scoring XR](</home/vantai/papers/r2/p3disc/D3c/sweep_cov.py:43>)

**Danh sách hiện tượng gộp.** Giữ Q1 như một witness AR trong R-slot, vì gate mean chọn 8 Mbps trong khi 4 Mbps có nhiều frame đúng hạn hơn ở các ca tải cao đã thử lại. Giữ E1 và E3 như quan sát benchmark về sai số gate, C1 và N1 như thông tin độ phủ, X1 như kết quả DL có điều kiện. Tạm giữ E2/Q2/Q3/S1 ở mức mô tả theo đúng cấu hình D3c và N2 ở mức thống kê trên frame hoàn tất. Các độ lớn 21,14 frame/s và 37,83%, onset tại 0,90 và null gaming ngoài vùng GPU đã quét đều thiếu căn cứ để đưa vào như phát biểu về mạng thật.

**Tái lập.** Chạy `sha256sum -c SHA256SUMS` ở hai thư mục nguồn và thư mục raw, `sha256sum -c CHOICES.sha256 CHOICES.addendum.2026-12-11.sha256`, `python3 -B rescore.py ~/papers/r2/p3disc/D3c`, `g++ -O3 -std=c++17 -fPIC -shared sim/slot.cc -o sim/slot.so` và `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python3 -B sim/harq_audit.py ~/papers/r2/p3disc/D3c`. Lượt đầu mặc định `forkserver` của Python 3.14 tạo thêm tiến trình phụ. Lượt lặp bằng `fork` chạy đúng ba worker và một tiến trình điều phối, PASS **48** dòng trong **216,73 s**. `diff -rq sim/results_initial sim/results` khớp byte toàn bộ CSV và 12 NPZ. Hai lượt hết **428,32 s**. Baseline khớp **12.000/12.000** trường đếm nguyên theo arm-session. SHA pilot chạy lại từ `raw/` đạt 5/5 sau lần đầu đứng sai thư mục. [Log SHA pilot](logs/checksums_pilot.log) · [Log kiểm](logs/rescore.log) · [Log lượt đầu](logs/harq_initial.log) · [Log replay](logs/harq.log)

Câu hỏi đọc lại. Vì sao 0,90 chỉ là điểm đầu lát cắt? Vì sao bỏ cap retry có thể tăng miss dù UL/DL loss bằng 0?
