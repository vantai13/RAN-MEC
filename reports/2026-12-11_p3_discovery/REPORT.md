# Báo cáo giai đoạn P3-DISC: vòng khám phá Paper 3 RAN–MEC (11/12/2026)

**Người làm.** Claude điều phối, viết brief, kiểm số và viết báo cáo này (11/12/2026). Các lane do agent chạy:
- Codex: D1, D2, D3, D3b, D3c và các review R1–R5;
- Gemini Neon: G1 (bản đồ hiện tượng đã biết), C1–C5 (Kaggle/Colab).

Brief của từng lane nằm trong `briefs/`.

**Thời gian.** 08:16–10:26.

**Máy.**
- GCP n2-highcpu-32: khoảng 44.700 CPU-s (D2 325, D3 22.102, D3b 20.497, D3c 1.756).
- Colab: 1,15 CU (139,25 → 138,10).
- Kaggle: 9 kernel CPU.
- Laptop.
- VM đã về `n2-custom-12-49152` TERMINATED lúc 10:13. Không còn session Colab hay kernel Kaggle nào chạy.

**Trạng thái bằng chứng.** Khám phá (E1).
- Có hai ứng viên hiện tượng bền **trong mô phỏng** (M1, M2) và ba quan sát trên **dữ liệu thật** (R1, R2, R4).
- Phần mô phỏng chưa có ứng viên nào được đo trên hệ thống thật.
- Chưa ứng viên nào được kiểm "đã biết" theo từng bài gốc, vì bản đồ G1 chỉ đúng 6/10 dòng soát.

## 1. Mục tiêu giai đoạn
**Câu hỏi làm việc** (UNCONFIRMED, chờ tác giả viết lại; `PLAN.md`): ứng dụng edge tương tác qua mạng di động mất QoS ở đâu, khi nào, do thành phần nào, và các mô hình độ trễ thường dùng có quyết định đúng trong các trường hợp đó không.

Giai đoạn này chỉ quét hệ thống hiện có (E0–E1), không đề xuất phương pháp (skill `tai-paper`, "Order of work"; `11_discovery_sweeps.md`).

**Quyết định mà kết quả có thể đổi:** chọn một hiện tượng để làm E2 (cơ chế), hoặc dừng và đổi nguồn dữ liệu.

## 2. Đã làm gì
| Lane | Nội dung | Review | Đầu ra |
|---|---|---|---|
| D1 | 5 bộ dữ liệu phía ứng dụng (SMEC, Wheels, RealTime Uplink, IMC22 Remote Piloting, Midband), 75.314 dòng | R1: 17/17 số khớp | [D1/REPORT.md](D1/REPORT.md), [R1](R1/REVIEW.md) |
| D2 | Domino (19 phiên, 4 cell), CellReplay; căn RAN và app ở 10 ms, 100 ms, 1 s | R2: 10/10 khớp | [D2/REPORT.md](D2/REPORT.md), [R2](R2/REVIEW.md) |
| D3 | Mô hình trung bình (M-common) so với mô phỏng slot NR (R-slot), 1.024 Sobol + 81 ô lưới, phiên 4 s, regret quyết định | R3: số khớp; chạy lại 4/16/64 s | [D3/REPORT.md](D3/REPORT.md), [R3](R3/REVIEW.md) |
| G1 | Bản đồ hiện tượng đã biết (Gemini) | R1 phần B: 6/10 dòng đúng | `~/papers/r2/p3disc/G1_ws/out/KNOWN.md` |
| D3b | D3 với phiên 16 s và 64 s, chạy trên GCP + Colab + 4 Kaggle | R4: 9.945/9.945 nhãn khớp | [D3b/REPORT.md](D3b/REPORT.md), [R4](R4/REVIEW.md) |
| D3c | Lưới tải ρ_radio × ρ_gpu 0,3–1,3, phiên 64 s, XR theo PDB 3GPP; laptop + Kaggle + GCP + Colab | R5: khớp; độ nhạy HARQ | [D3c/REPORT.md](D3c/REPORT.md), [R5](R5/REVIEW.md) |
| C1–C5 | Đo Kaggle/Colab, dò 9 loại máy Colab, chạy shard Colab cho D3b/D3c | Claude kiểm log và checksum | `~/papers/r2/p3disc/compute_lane*/` |

Claude tự đếm lại các số sau từ file gốc, và tất cả đều khớp:
- D1: Dallas-Busy 8.861/9.012 frame, chuỗi dài nhất 737;
- D2: OWD 39,83/12,39 ms, CI [15,20; 38,34];
- R3: S0331 và S0798 ở 4/16/64 s;
- D3b: S0331 17,19/17,15, S0798 1,78/0,56 frame/s;
- D3c: đỉnh 21,14 frame/s ở AR110 và 141 ô "gpu_below_floor";
- checksum các shard Colab.

## 3. Kết quả chính: danh sách hiện tượng gộp
Mọi kết quả là **khám phá**. Nhãn lấy theo review độc lập; cột "Đã biết?" chưa được kiểm theo bài gốc.

**A. Trong mô phỏng R-slot (tham số có nguồn, AR/gaming/XR)**

| ID | Hiện tượng | Độ lớn, điều kiện | Nhãn sau review | Đã biết? |
|---|---|---|---|---|
| M1 | M-common (bytes / tốc độ trung bình, không có hàng đợi radio) chọn mức 8 Mbps cho AR khi đường UL của mức đó gần hoặc quá tải; 4 Mbps cho nhiều frame đúng hạn hơn | S0331: 17,23 / 17,19 / 17,15 frame/s ở 4/16/64 s; lưới D3c: đỉnh 21,14 frame/s ở ρ_UL 1,10; dương từ ρ_UL 0,30 (R5). Với 3 lần HARQ retry: 23,9; với retry đến khi thành công: 1,7 | Bền trong mô phỏng qua độ dài phiên, seed và HARQ ≤ 3 retry. **Độ lớn phụ thuộc luật HARQ của simulator** | Ở tải trên 1, đây có thể là hệ quả hiển nhiên của một mô hình không có hàng đợi. Chưa kiểm |
| M2 | Đổi chiều theo thời lượng: phiên ngắn 4 Mbps tốt hơn, phiên dài 8 Mbps tốt hơn. Nghẽn UL ở 8 Mbps đưa ít frame vào GPU hơn, nên hàng đợi GPU dồn chậm hơn | S0959: +3,16 → −5,46 điểm % FPS; S0599: +6,59 → −2,83 (CI chạm ±1). Cần GPU near quá tải | Có vẻ thật trong mô phỏng: không phải warm-up/drain (drain dài hơn chỉ đổi 0,02 pp); có hồ sơ theo giây (R4) | Chưa kiểm |
| M3 | Gate trung bình bi quan: mean dự báo quá hạn trong khi phần lớn frame đúng hạn | S0583: dự báo 100% miss, đo 5,64% | Có vẻ thật trong mô phỏng (R3) | Mean so với phân phối là kiến thức cơ bản; khả năng cao đã biết |
| M5 | Miss cao ở tải thấp | Ô 0,30/0,60: M-common 0%, R-slot 37,8% (8 Mbps), đa số do mất UL | **Nghi artifact của simulator** (luật bỏ TB khi MCS giảm lúc phát lại). Vẫn 35,9% với 3 retry; chưa phân giải | — |
| M6 | XR: frame đạt PDB 10 ms trên đoạn gNB→UE ở site xa, tier 45 Mbps | 47.145/1.474.560 frame (3,2%) | Có điều kiện, chỉ DL | — |
| — | Bị loại: site regret S0798 | 5,10 → 2,02 → 0,51 frame/s ở 4/16/64 s | **Artifact phiên ngắn** (R3, D3b, R4) | — |

**Độ phủ còn thiếu:**
- gaming chỉ có ρ_gpu ≥ 1,08, AR chỉ từ khoảng 0,7: 141/288 ô bất khả thi với cấu hình GPU đã khóa;
- XR ở D3 bão hòa do áp sai chặng.

**B. Trên dữ liệu thật**

| ID | Quan sát | Độ lớn, mẫu số | Nhãn sau review | Đã biết? |
|---|---|---|---|---|
| R1 | Chuỗi trễ deadline dài trong SMEC AR Dallas-Busy | 8.861/9.012 frame > 100 ms; chuỗi dài nhất 737 frame (khoảng 24,6 s ở 30 FPS danh định); **1 phiên** | Có vẻ thật trong trace | SMEC báo tỷ lệ/CDF, không báo chuỗi (theo D1) |
| R2 | Liều stress GPU | Stress mạnh (Dallas): +40,8 pp miss (n = 4 + 4); stress nhẹ (Nanjing): +0,67 pp, CI [−2,87; +3,49] | Có vẻ thật trong thí nghiệm | Tiền đề của SMEC, khả năng cao đã biết |
| R3 | Hai site đổi thứ hạng theo budget | +5,16 pp ở một budget, −25,85 pp ở 100 ms (n = 5 + 5) | Mô tả | Chưa kiểm |
| R4 | Domino, cùng WebRTC: cell FDD 15 MHz so với TDD 100 MHz | OWD DL 39,8 so với 12,4 ms (Δ 27,4, CI [15,2; 38,3], 5 + 5 phiên); P95 − P50 DL 62,6 so với 0,96 ms; FPS gần nhau (27,5 so với 28,0) | Quan sát về **hai cell**; duplex, băng thông, tải và giờ đo cùng khác nên chưa quy được nguyên nhân | Domino là nguồn; chưa kiểm |
| R5 | GCC giảm kéo dài > 30 s | FDD DL 44/283, UL 49/474; TDD 0/130, 4/444 | Ngưỡng 30 s **post hoc** (không có trong CHOICES); phụ thuộc detector | Chưa kiểm |
| R6 | Tỷ lệ đợt QoS không giải thích được bằng sự kiện RAN | 11,2% (FDD) / 24,1% (TDD) | Khám phá; rất nhạy cửa sổ (FDD 17,8% ở 1 s → 5,1% ở 5 s) | — |

**Loại vì artifact:**
- Wheels khuếch đại 120×: chỉ 1 ca, ở offset clock +100 ms, post hoc;
- Remote Piloting 2.321×: báo hiệu 0,25 ms so với RTT lấy mẫu 200 ms;
- VMAF theo RSRP: đổi dấu khi xét tốc độ xe;
- OWD âm ở cell private: clock;
- khoảng trống grant: chọn sai RNTI;
- ACF CellReplay: phụ thuộc độ rộng ô.

**Dự báo của Claude** ([CLAUDE_FORECAST.md](CLAUDE_FORECAST.md), sha f4099c34, viết trước khi lane nào chạy; Claude tự chấm):

| Dự báo | Chấm |
|---|---|
| F1: HO < 10% frame mất QoS (60%) | Không chấm được: D1 không đo tỷ lệ này; hai tỷ số HO là artifact |
| F2: tác hại ≥ 3× sự kiện ở ≥ 2 bộ (55%) | Không đứng: chỉ 1 bộ (Domino FDD DL, 20× [10; 120], khám phá) |
| F3: RAN giải thích < 50% ở cell 100 MHz, nhiều hơn ở 15 MHz (55%) | Sai vế đầu: khoảng 76% đợt ở 100 MHz được giải thích. Vế sau đúng (khoảng 89% ở 15 MHz) |
| F4: M-common sai miss > 10 pp ở ≥ 30% regime (50%) | Đứng một phần: 419/1.024 regime (40,9%) có ít nhất một arm sai > 10 pp (Claude đếm từ `D3/results/arms.csv`; dự báo không ghi rõ arm). Đúng là tập trung theo tải (R² 0,91), nhưng bytes/TBS chưa kiểm |
| F5: site regret ≥ 5% frame ở ≥ 10% regime (35%) | Sai: ca lớn nhất là artifact; D3c tối đa 0,16 frame/s |
| F6: ≥ 1 pattern lạ ngoài G1, qua kiểm artifact (35%) | Chưa phân giải: M2 qua kiểm artifact trong mô phỏng, chưa kiểm literature |

## 4. Vấn đề gặp phải và cách xử lý
| Vấn đề | Nguyên nhân | Đã xử lý thế nào | Kết quả |
|---|---|---|---|
| Regret chọn site ở D3 | Phiên 4 s ngắn hơn thời gian hàng đợi GPU quá tải dồn lên | Chạy lại 16/64 s (R3, D3b) | S0798 bị loại; S0331 giữ |
| Lưới D3 chỉ có GPU quá tải; XR bão hòa | Ánh xạ lưới theo cấu hình GPU cố định; deadline XR áp sai chặng | D3c: lưới mới, PDB có nguồn | XR sửa được. GPU thấp vẫn bất khả thi (141/288) |
| Miss do mất UL chiếm ưu thế | Luật HARQ 1 retry và bỏ TB của simulator | R5 chạy độ nhạy 3 retry và retry đến khi thành công | M1 giữ dấu; độ lớn phụ thuộc HARQ; M5 nghi artifact |
| Kaggle/Colab/GCP lỗi khi chạy shard | `StopIteration`, thiếu `/usr/bin/time`, API timeout; Colab "Service Unavailable", rớt WebSocket; GCP thiếu venv/numpy | Agent thử lại hoặc cài, ghi log | Mọi shard đủ; Colab = GCP từng byte; Kaggle lệch ≤ 1,8e−12 ms |
| Azure treo 28 phút | `az` (Windows) treo trong sandbox của agy; chạy không sandbox bị hệ thống chặn | Dừng job; tác giả chọn bỏ Azure lúc này | Không tạo gì trên Azure |
| Đổi tài khoản Codex giữa chừng | Quota gần hết | Đóng băng/dừng agent, ghi `CLAUDE_NOTE.md`, chạy lại; tính toán trên GCP/Kaggle chạy tiếp | Không mất kết quả. Agent D3c bị dừng trước khi tác giả nói "không tắt gì" |
| Báo động quota nhầm 3 lần | Bộ theo dõi dò chữ trong log, mà log có trích skill/ghi chú | Chỉ theo dõi lúc thoát rồi đọc kết quả | Hết báo nhầm |
| Cho Codex quyền ghi thư mục đăng nhập Colab bị chặn | Thư mục chứa credential | Codex đóng gói shard, Gemini chạy Colab (READY/DONE) | Chạy được |

## 5. Giải thích đang được kiểm
- **M1:**
  - giải thích chính: mô hình không có hàng đợi radio nên lạc quan khi mức chất lượng cao đẩy UL tới gần hoặc quá dung lượng;
  - giải thích cạnh tranh: luật mất TB của simulator làm phóng đại miss ở 8 Mbps.

  R5 cho thấy dấu giữ nguyên với ≤ 3 retry, còn độ lớn thì đổi.
- **M2:**
  - giải thích chính: nghẽn UL "giới hạn đầu vào" của GPU quá tải, nên về lâu dài mức cao có lợi;
  - đã loại: warm-up/drain (R4);
  - chưa loại: phụ thuộc vào GPU near quá tải (cả hai ca đều ở vùng này) và vào mô hình hàng đợi FIFO của GPU.
- **R4:** khác biệt hai cell còn bốn nguyên nhân chồng lên nhau (duplex, băng thông, tải, giờ đo). Không có đối chứng nào tách được chúng trong dữ liệu hiện có.

## 6. Đánh giá
- **Ta biết được:**
  - mô hình trung bình thường dùng trong bài MEC chọn sai mức chất lượng AR khi UL gần hoặc quá tải (M1), nhưng điều này có thể chỉ là hệ quả hiển nhiên;
  - một tương tác UL–GPU theo thời lượng (M2) là ứng viên thú vị hơn, nhưng mới chỉ có trong mô phỏng và chỉ ở vùng GPU quá tải;
  - dữ liệu thật cho thấy GPU contention mạnh làm miss tăng mạnh, và các chuỗi trễ kéo dài (1 phiên), cả hai có khả năng đã biết;
  - phần lớn tín hiệu "lạ" trên dữ liệu thật hóa ra là artifact (clock, lấy mẫu, gộp biến, post hoc).
- **Phạm vi:**
  - dữ liệu công khai gần như chỉ có 1 UE;
  - không có trace nào có cùng lúc nhiều UE tranh chấp, grant UL và hàng đợi GPU trên một đồng hồ. Đây cũng là giới hạn đã thấy ở các vòng trước (`08_history.md`, Paper 3).
- **Còn khớp câu hỏi lõi:** có. Chưa đổi câu hỏi.
- **So với SMR:** SMR có một tham chiếu chính xác (CTMC) và một quyết định rõ ràng. Ở đây tham chiếu là một simulator có luật riêng (HARQ/TB), nên mọi hiện tượng mô phỏng cần kiểm độ nhạy với luật đó trước khi tin.

## 7. Bài học cho lần sau
1. **Phiên ngắn tạo artifact khi tải gần hoặc trên 1.** S0798 đã bị đọc sai ở D3. Pilot phải chạy 2–3 độ dài phiên trên vài regime tải cao trước sweep.
2. **Kiểm tính khả thi của lưới trong pilot.** D3 và D3c đều có lưới không tới được vùng tải thấp. In bản đồ ô khả thi trước khi chạy.
3. **Luật mô hình hóa của simulator có thể quyết định kết quả** (HARQ/TB). Chạy độ nhạy với các luật đó ngay trong pilot, không đợi review.
4. **Bộ theo dõi job chỉ dựa vào mã thoát và file kết quả**, không dò chữ trong log.
5. **Tạm dừng = đóng băng, không tắt** (tác giả: "tạm dừng thôi k tắt gì cả").
6. **Nhiều server chạy được:** 21 phút cho D3b trên GCP + Colab + Kaggle, kết quả giống nhau giữa các máy (skill `07_agents_compute.md`).

## 8. Việc tiếp theo (tác giả quyết)
1. **Kiểm "đã biết" cho M1, M2, R1, R2** (Codex, tra cứu): rẻ, nên làm trước E2. G1 không đủ tin cậy để dùng thẳng.
2. Nếu M2 chưa được biết: **làm E2 trên M2**: knockout hàng đợi GPU hoặc giới hạn UL, dự báo zero-fit vùng đổi chiều, khóa trước khi chạy regime mới. Đồng thời tìm dữ liệu thật có cả UL và GPU (SMEC có nhiều UE, cần xem có đủ không).
3. **Phủ vùng GPU tải thấp** cần đổi profile GPU hoặc FPS, tức là thiết kế mới; chỉ làm nếu tác giả thấy cần.
4. Nếu tác giả thấy các ứng viên này yếu: theo luật dừng của skill, đổi nguồn (đo của chính mình, thầy, trace thương mại) thay vì quét thêm cùng nguồn.

## 9. Đọc lại nhanh
- **Đang ở đâu:** xong vòng khám phá E1 Paper 3 với 3 lane dữ liệu và mô hình cộng 2 lane kiểm thêm (D3b, D3c), có review độc lập cho từng lane.
- **Kết luận chính:**
  - M1 bền trong mô phỏng nhưng có thể hiển nhiên;
  - M2 là ứng viên cơ chế duy nhất chưa thấy trong nguồn đã soát;
  - dữ liệu thật chủ yếu cho kết quả đã biết hoặc artifact.
- **File mở đầu tiên:** báo cáo này, rồi [R4/REVIEW.md](R4/REVIEW.md) (M2) và [R5/REVIEW.md](R5/REVIEW.md) (HARQ).
- **Dữ liệu:** `~/papers/r2/p3disc/{D1,D2,D3,D3b,D3c}/` (ngoài Git), mỗi thư mục có SHA256SUMS.

## 10. Câu hỏi cho tác giả (tối đa 3)
1. Trong M1, M2, R1, R2, R4, bạn muốn đi tiếp với hiện tượng nào? Claude đề xuất kiểm "đã biết" cho M2 trước, rồi E2.
2. Vì sao M1 ở tải trên 1 có thể chỉ là hệ quả hiển nhiên của mô hình không có hàng đợi, còn M2 thì không?
3. Bạn viết lại câu hỏi làm việc ở `PLAN.md` bằng lời của mình được không? (`PROBLEM_CARD.md`, trường RQ.)
