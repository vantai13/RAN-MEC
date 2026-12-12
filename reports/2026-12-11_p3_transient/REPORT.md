# Báo cáo vòng P3-TR: chế độ không ổn định có tác động thật không? (11/12/2026)

**Giai đoạn 1 (tiền đề, công cụ, bảng so sánh): xong, đã review độc lập.** Giai đoạn 2 (P1, dò cơ chế): xong 17:16, review độc lập R11 xong 17:45 (mục 8). Giai đoạn 3 (P2, hại chéo GPU): xong 18:06, review R14 xong 18:19 (mục 8b).

Người phụ trách: Doan Van Tai. Claude điều phối và soạn báo cáo; Codex chạy T0, T1, K2, P1 và review R8, R9, R10; Gemini 4 Neon làm G3 (gợi ý hướng) và G4 (phản biện thiết kế P1). Tác giả giao toàn quyền ngày 11/12 với yêu cầu: "quét phải có ảnh hưởng thật, đừng có quét lúc bài toán ổn định", tìm cơ chế trước khi đưa giải pháp. Đây là phép dò (E0–E1), không phải xác nhận.

Kế hoạch: [PLAN.md](PLAN.md) · Dự báo Claude khóa 13:35: [CLAUDE_FORECAST.md](CLAUDE_FORECAST.md)

## 1. Mục tiêu giai đoạn
Sau E2 (mô phỏng slot có lỗi HARQ; trạng thái ổn định thì mô hình hàng đợi sách giáo khoa đã đủ), vòng này đo trên trace thật:
1. Đường lên (uplink, UL) thiếu dung lượng bao lâu, bao sâu, ở chế độ nào?
2. Thiếu như vậy làm bao nhiêu frame trễ hạn với các hành vi đơn giản, so với oracle biết trước?
3. Có công cụ phát lại trace nào tái tạo được độ trễ đo thật không?
4. Ai đã làm gì trong vùng này (2021–2026)?

## 2. Đã làm gì
| Lane | Việc | Người làm | Review |
|---|---|---|---|
| T0 | Phát lại 6 trace UL CellReplay (NSDI '25), thang tốc độ 2/4/8/15 Mbps có nguồn, 30/60 FPS, D 50/100/150 ms; A cố định, B bỏ frame quá tuổi, C oracle hindsight; thêm WebRTC Vilnius và Remote Piloting | Codex, GCP n2-highcpu-32 rồi n2-custom-12 | R9 (Codex) |
| T1 | Thư viện phát lại có test; V1 kiểm với OWD đo của Domino; V2 tự kiểm CellReplay; V3 kiểm giải tích | Codex | R8 (Codex) |
| K2 | Bảng so sánh cột cố định, 28 công trình, 12 bộ dữ liệu UL | Codex | R10 (Codex) |
| G3 | Gợi ý chế độ không ổn định đáng xét (dẫn nguồn, nhiều mục "unchecked") | Gemini | R10 phần 4 |
| G4 | Phản biện thiết kế P1 trước khi chạy | Gemini (tài khoản 2) | Claude kiểm từng điểm: [G4/CLAUDE_CHECK.md](G4/CLAUDE_CHECK.md) |

## 3. Kết quả chính

### 3.1 Tiền đề trên trace thật (T0, R9 tính lại khớp)
**Mỗi ô nhà mạng × chế độ chỉ có một bản ghi.** CI theo trace là NA; mọi câu "theo chế độ" là câu về một bản ghi.

| Trace (UL) | Thời gian C₁₀₀ < 8 Mbps | Frame trễ, 8 Mbps, 30 FPS, D = 100 ms: A / B / C | Nhãn ổn định (A < 2% ở mọi r ≤ 8) |
|---|---|---|---|
| T-Mobile tín hiệu yếu (tầng hầm) | 14,72% | 21,55% / 8,99% / 0,57% (5.760 / 2.403 / 153 trên 26.726) | Không |
| T-Mobile lái xe | 4,21% | 3,49% / 3,08% / 1,27% (sàn 0,93%) | Không |
| T-Mobile đứng yên tín hiệu tốt | 0,13% | 0,16% / 0,14% / 0,09% | Có |
| Verizon đông người, đứng yên, đi bộ | ≤ 0,002% | ≤ 0,03% | Có |

- **Chỉ một trace có tác động lớn:** T-Mobile tín hiệu yếu. Dung lượng ở đó dưới 15 Mbps 99% thời gian, tức là dao động quanh tốc độ ứng dụng. Thời gian thiếu so với 8 Mbps giảm theo cửa sổ đo: 22,4% (50 ms), 14,7% (100 ms), 10,3% (200 ms), 9,0% (1 s). Có 9.734 đợt thiếu (trung vị 4 ms, do dao động quanh ngưỡng), nhưng 11 đợt dài hơn 2 s chiếm 34% tổng thời gian thiếu, dài nhất 6,7 s. Vậy có cả dao động chậm (vài giây) lẫn nhanh (dưới 100 ms).
- **Lái xe:** tác động nhẹ. 507/509 frame "sàn" (rung 2 Mbps cũng không kịp) là do thiếu byte trong ngân sách D, không do base delay.
- **Tác động phụ:** WebRTC Vilnius sụp ≥ 50% trong 2,22% số giây [0,92; 3,83]. Remote Piloting có 3,11 HO/phút khi bay so với 0,37 HO/phút ở mặt đất. Trung vị 1,77 ms và 1,64 ms là thời lượng sự kiện RRC ghi trong log modem (Claude kiểm: cột `duration` tính bằng giây, khớp `end_ts − start_ts`), không phải thời gian gián đoạn dữ liệu. Wheels đo theo định nghĩa khác, trung vị 49–75 ms (R10). Hai bộ này không có chuỗi dung lượng để chấm frame.
- **R9 xác nhận** từng số trong bảng, nhãn ổn định 6/6, sàn, và hai bộ dữ liệu ứng dụng (MATCH). Hai bản cài phát lại độc lập (T0 C++, T1 Python) cho cùng số frame trễ ở 16/16 cấu hình. Thời điểm từng frame lệch tới 36 ms chỉ vì T0 làm tròn tới ms; đồng nhất cách làm tròn thì khớp 43.200/43.200.
- **Oracle C chỉ là benchmark trong miền khai báo, không phải chặn trên.** R9 tìm phản ví dụ: gửi một frame dù biết trễ sẽ giữ epoch "ấm" và cứu được frame sau (8/100 ca tổng hợp). Trên ba đoạn trace thật, hai miền cho cùng nghiệm.
- **Tham số F của CellReplay** là 5 ms cho T-Mobile và 7 ms cho Verizon (Bảng 2, tr. 18). T0 dùng 5 ms cho cả hai. Chạy lại Verizon với 7 ms đổi tỷ lệ trễ tối đa 0,042 điểm phần trăm, nhãn không đổi.

### 3.2 Công cụ phát lại (T1, R8 tính lại khớp)
- **V1 FAIL theo cổng đã khóa:** 1/9 phiên held-out, 0/3 cell. Nguyên nhân thuộc dữ liệu: ở T-Mobile, byte video đi qua vượt tổng TBS ghi được trong 7.083/15.549 cửa sổ 1 s, thiếu 1,33 GB. Claude tự tính lại hai số này khớp. Tỷ lệ DCI bị bỏ sót đã công bố (1,4%) chỉ giải thích khoảng 4 MB. Nguồn gốc còn mở: chưa phân biệt được capture thiếu, grant ngoài carrier, hay lỗi TBS của decoder.
- **Ô Amarisoft (log phía gNB, một UE, không tranh chấp):** các phiên log đầy đủ có sai số p50 ≤ 17% và p95 ≤ 21%. Phiên 0421 thiếu 91 s log PUSCH. Đây là cách đọc sau khi biết kết quả; cổng vẫn FAIL.
- **V2 (CellReplay tự kiểm) khớp 0 µs** nhưng là kiểm vòng tròn: phát lại chính các probe đã tạo ra trace. **V3 PASS 13/13.**
- **Hệ quả:** số liệu T0 dựa vào kiểm định đã công bố của CellReplay (§5.4–5.7: sai số TCT 6–8% ở train 200 packet; sai số cao hơn ở tải trung gian), không dựa vào kiểm định của nhóm. Chiều sai lệch của frame UL 2–15 Mbps là **chưa biết** (R9 §5).

### 3.3 Bảng so sánh (K2, R10 kiểm)
- **Định danh và claim:** 13/15 định danh đúng; 8/10 claim khớp PDF (RemoteUAV sai locator, Yeregui sai mô tả điều kiện); 6/6 số trong báo cáo K2 khớp.
- **Vùng "chỉnh tốc độ video theo biến động UL" đã đông:**
  - GBR-CC (SIGCOMM '26) đọc tỷ số grant/BSR từ modem khoảng mỗi 5 ms. Khi đi bộ, nó giảm freeze hơn 40% so với WebRTC.
  - SAGE (SIGCOMM '26) dự báo nhu cầu UL theo ms để cấp grant chủ động, giảm trễ UL trung bình 2,53 lần.
  - Còn có Salsify, Mowgli, LoLa, TGaming, Prognos, CapAware.
- **Ô trống còn giữ trong các nguồn đã kiểm:** phép đo trên mạng thương mại ghép handover, nhiều UE và hàng đợi GPU đích cho từng frame. Trong 16 mục gần nhất, 14 thiếu ít nhất một cột.
- **Phần G3 đã kiểm:**
  - Giả thuyết "backlog dồn vào GPU sau HO" chưa có nguồn nào đo, nên chỉ là câu hỏi.
  - Số liệu Hassan sai (167 so với 76 ms là khoảng 2,2 lần, không phải 1,19 lần).
  - CICV5G là RTT, không phải UL OWD.
  - ULR-MC5G phải đăng nhập mới tải được.

## 4. Vấn đề gặp phải và cách xử lý
| Vấn đề | Xử lý |
|---|---|
| Oracle FIFO chính xác chậm (55 s cho 15 s trace) | T0 xin GCP (20.000 CPU-s dự trù). Sau đó viết lại thành DP theo khoảng: 144 ô hết 129 CPU-s |
| Codex hết credit 14:26 khi T0 đang lấy kết quả từ GCP | Theo luật cứng: dừng, báo tác giả, tắt VM. Có credit thì bật lại VM và cho T0 chạy tiếp theo CLAUDE_NOTE |
| Gemini tài khoản 1 hết thời gian xác thực ở chế độ không giao diện | Chạy tài khoản 2. Tác giả xác nhận tài khoản 1 vẫn đăng nhập được |
| Claude nối phụ lục vào file dự báo đã khóa làm hash lệch | Tách phụ lục ra [CLAUDE_FORECAST_P1_ADDENDUM.md](CLAUDE_FORECAST_P1_ADDENDUM.md); file gốc kiểm `sha256sum -c` OK |
| Script khởi chạy đưa hai đường dẫn brief vào prompt P1 (bản v0 trùng glob) | Dừng P1 sau khoảng 20 giây, khi chưa có file nào. Sửa glob, chạy lại. Log giữ ở `logs/P1.mislaunch_1509.log` |
| Cổng của P1 dừng vì R9 ghi "MISMATCH" về cách hiểu oracle, không phải lỗi code | Claude ghi quyết định và lý do trong [P1/CLAUDE_NOTE.md](P1/CLAUDE_NOTE.md) (sau khi đã thấy R9). Báo cáo dừng của P1 được giữ. P1 thêm benchmark C+ cho phép gửi frame trễ để giữ epoch |

## 5. Chấm dự báo Claude (khóa 13:35, trước khi thấy số CellReplay)
| ID | Dự báo | Kết quả |
|---|---|---|
| TR-F1 | Đứng yên tín hiệu tốt: C₂₀₀ < 8 Mbps dưới 2% thời gian | **Đúng** (0,097% và 0,000%) |
| TR-F2 | Có chế độ không ổn định có tỷ lệ đó ≥ 10% | **Đúng, sát ngưỡng** (tín hiệu yếu 10,31%) |
| TR-F3 | Trung vị đợt sụt 100–500 ms và ≥ 5% đợt dài hơn 2 s | **Sai** (tín hiệu yếu: trung vị 4 ms, 0,11% đợt > 2 s; lái xe: 130 ms, 1,33%) |
| TR-F4 | 8 Mbps cố định, D = 100: có chế độ ≥ 5% trễ, đứng yên < 1% | **Đúng** (21,55% so với 0,16% / 0,02%) |
| TR-F5 | Ở chế độ ≥ 5% trễ: oracle giảm ≥ 50%, bỏ frame cũ giảm ≥ 30% | **Đúng** (tín hiệu yếu: giảm 97% và 58%) |
| TR-F6 | Phát lại tái tạo OWD Domino (p50 ≤ 20%, p95 ≤ 30%) | **Sai** (V1 FAIL) |
| TR-F7 | ≥ 5 hệ thống 2021–2026 chỉnh tốc độ video tương tác qua di động | **Đúng** (GBR-CC, Mowgli, LoLa, TGaming, Prognos, CapAware, Teleop5G…) |
| TR-F8 | Có chế độ ≥ 5% trễ mà mọi chính sách đơn giản đã có còn để lại ≥ 30% khoảng cách tới oracle | **Sai nếu chỉ tính số frame trễ**: ở tín hiệu yếu, gửi cố định 2 Mbps + bỏ frame quá tuổi lấp 83% (2,0% so với 8,99% → 0,57%) nhưng chất lượng còn 1,96 Mbps. **Đúng nếu giữ chất lượng gần 8 Mbps**: không chính sách đã có nào lấp được (mục 8) |

## 6. Trạng thái bằng chứng
- **Tác động trên trace:** E0–E1, đo bằng phát lại trace thật, có tính lại độc lập. Mới một bản ghi cho mỗi chế độ; chưa hiệu chỉnh với frame thật đo trực tiếp.
- **Công cụ:** đúng về ngữ nghĩa (hai bản cài khớp, test giải tích đạt). Kiểm định với độ trễ đo thật không đạt trên Domino vì dữ liệu thiếu byte; chỉ có kiểm định đã công bố của CellReplay.
- **"Đã biết":** vùng chỉnh tốc độ UL đã đông, có bằng chứng (R10 kiểm). Ô ghép HO + nhiều UE + GPU trống trong các nguồn đã kiểm. Không kết luận novelty.
- **Cơ chế:** giai đoạn 1 chưa có; ứng viên từ giai đoạn 2 ở mục 8.

## 7. Bài học cho lần sau
- **Cổng phải tách "lỗi cài đặt" khỏi "giới hạn cách hiểu".** Cổng của P1 dừng vì một chữ MISMATCH không phải lỗi code. Brief sau ghi rõ cổng bắt cái gì.
- **Không nối thêm vào file đã khóa hash.** Mọi phụ lục đi vào file riêng có hash riêng.
- **Glob chọn brief phải loại các bản lưu (v0).** Đã sửa `launch.sh`.
- **Một bản ghi cho mỗi chế độ là giới hạn lớn nhất của dữ liệu công khai này.** Kết luận "chế độ X ổn định" phải ghi là "trace X".
- **So chính sách phải so ở cùng chất lượng.** "Phần khoảng cách lấp được" chỉ tính trên số frame trễ thì thưởng cho việc hạ chất lượng. Luôn đặt mức tĩnh 2/4/8 Mbps cạnh chính sách thích nghi trên mặt (trễ, chất lượng).
- **Kiểm xem bộ giả lập có chi phối kết quả không trước khi đọc kết quả.** Epoch của CellReplay giữ base delay hàng trăm ms cho cả chục nghìn frame khi hàng đợi không trống.

## 8. Giai đoạn 2: P1 và review R11 (xong 17:45)
Báo cáo: [P1/REPORT.md](P1/REPORT.md) · review độc lập: [R11/REVIEW.md](R11/REVIEW.md) (Codex, hai phiên vì hết lượt dùng giữa chừng). R11 tính lại khớp 18/18 số chính, 10/10 dòng residual, 112/112 ô GPU, 8/8 ô R3. Claude đã đối chiếu các số dưới đây với bảng A1, bảng B của P1 và `T0/replay_runs/*.csv`.

**Câu hỏi.** Ở hai trace có tác động thật, các chính sách đã có còn để lại bao nhiêu khoảng cách tới oracle, và phần còn lại nằm ở đâu? Part B: một UE di động dùng chung GPU với UE sóng tốt có gây hại chéo không?

### Kết quả (30 FPS, D = 100 ms, một bản ghi mỗi trace)
| Trace | Gửi cố định 2 Mbps + bỏ frame quá tuổi | Chính sách đã có tốt nhất theo số frame trễ | Bỏ frame quá tuổi ở 8 Mbps | Oracle C+ (trần 8 Mbps) |
|---|---|---|---|---|
| Lái xe, 54.966 frame | 1.099 trễ (2,00%), chất lượng 1,96 Mbps | R1-1000+B: 1.128 (2,05%), 1,96 Mbps | 3,08%, 7,75 Mbps | 1,26%, 7,81 Mbps |
| Tín hiệu yếu, 26.726 frame | 536 (2,01%), 1,96 Mbps | R1-1000: 716 (2,68%), 1,95 Mbps | 8,99%, 7,28 Mbps | 0,57%, 7,65 Mbps |

- **Chính sách "tốt nhất" chỉ là hạ xuống mức 2 Mbps.** R1 (theo thông lượng) và GCC giảm số frame trễ bằng cách hạ chất lượng. Gửi cố định 2 Mbps + bỏ frame quá tuổi bằng chúng ở lái xe (chênh +0,053 pp, CI [−0,164; +0,260]) và hơn chúng ở tín hiệu yếu (+0,674 pp, CI [+0,082; +1,684]). Không chính sách thích nghi nào nằm trên mặt Pareto (trễ, chất lượng) khi tính cả oracle. R1 tự khóa ở mức 2 Mbps cả trên trace sóng tốt vì mẫu số "tick có backlog" cộng thang mức rời rạc. R1 chỉ mượn luật chọn mức của dash.js, không phải bộ điều khiển RTC thật.
- **Các chính sách cố giữ 8 Mbps thua cả gửi cố định 8 Mbps, nhưng nguyên nhân là bộ phát lại.** Ở lái xe: N100 (now-cast) 46,9%, SCReAM 39,4%, R4-proxy+B 83,2%, so với gửi cố định 3,5%. R11 truy từng frame: CellReplay bốc thăm base delay khi mở epoch và giữ nguyên cho tới khi hàng đợi trống ≥ 5 ms. Chính sách nào giữ hàng đợi bận liên tục thì kẹt cả chục nghìn frame trong một epoch có base 263–392 ms. Khi giữ một epoch, phục vụ heavy từ đầu, số frame trễ ở lái xe giảm mạnh: N100 25.781 → 1.653 (ít hơn gửi cố định 8 Mbps: 1.870), SCReAM 21.638 → 1.786. **Vậy kết quả của các chính sách giữ chất lượng phụ thuộc vào cơ chế epoch của bộ giả lập, chưa nói được gì về mạng thật.**
- **Lái xe chủ yếu là mất sóng.** Kể cả oracle chỉ gửi 2 Mbps vẫn trễ 1,31%, gói 1 MTU vẫn trễ 1,92%. Phần điều khiển được chỉ khoảng 0,7 pp.
- **Khoảng cách ở chất lượng cao có trong phát lại.** Ở cùng trần 8 Mbps, từ bỏ-frame-quá-tuổi tới C+ giảm 1,82 pp (lái xe) và 8,42 pp (tín hiệu yếu), đồng thời chất lượng tăng. Khoảng cách này đo trong bộ phát lại có epoch; chưa biết thu hồi được bao nhiêu trên mạng thật.

### Part B: hai UE dùng chung một GPU (16 đoạn lái xe, tải GPU 0,8)
| Tổ hợp | Frame trễ của UE sóng tốt: một mình → có UE di động | Tăng | Đối chứng chỉ tăng tải (thêm một UE sóng tốt lệch pha) | Phần còn lại |
|---|---|---|---|---|
| Gửi mọi frame + FIFO | 1,15% → 5,31% | +4,17 pp | +0,61 pp | **+3,56 pp** [1,31; 6,75] |
| Gửi mọi frame + EDF kiểu SMEC | 1,77% → 2,87% | +1,10 pp | +0,15 pp | **+0,95 pp** [0,24; 1,92] |
| R1 + EDF kiểu SMEC | 1,11% → 1,90% | +0,79 pp | +0,12 pp | **+0,67 pp** [0,19; 1,32] |

- **Tải trung bình chỉ giải thích khoảng 14–15% phần hại chéo.** Phần còn lại đến từ dạng đến (burst sau khi uplink hồi), pha và phân bố deadline của UE di động. Lập lịch kiểu SMEC giảm khoảng 3/4 nhưng còn 0,7–0,95 pp. Đây là tín hiệu đáng theo nhất của vòng này, và nằm đúng vùng "tải GPU cao + uplink dao động".
- **Chưa loại trừ:** burst có thể một phần do cơ chế epoch của CellReplay (như ở Part A), không chỉ do fade thật. Ở tín hiệu yếu, EDF kiểu SMEC còn 0,16–0,36 pp. GPU nối tiếp, không batching. Hai UE trên một GPU là cấu hình nhỏ.
- **UE sóng tốt chạy một mình với "chỉ giữ frame mới nhất" (L) trễ 37%** do quy tắc overwrite của chính L (18.213/18.258 frame bị xóa trước byte đầu), không do GPU.

### Chấm dự báo Claude (khóa 14:59 và 15:09, trước khi có kết quả P1)
| Mã | Dự báo | Kết quả |
|---|---|---|
| P1-F1 (70%) | Chính sách đã có tốt nhất lấp ≥ 50% | Đúng về số (56,8% / 75,0%) nhưng bằng cách hạ chất lượng |
| P1-F2 (35%) | ≥ 80% | Sai |
| P1-F3 (60%) | Now-cast tốt nhất lấp ≥ 80% | Sai (lái xe −12%, tín hiệu yếu 61%) |
| P1-F4 (50%) | ≥ 50% frame trễ còn lại nằm trong dip ngắn hơn thời gian phản ứng | Đúng ở lái xe (57,7%), sai ở tín hiệu yếu (17,9%) |
| P1-F5 (45%) | GCC trễ nhiều hơn R1 (W = 500 ms) | Sai (GCC ít hơn ở cả hai) |
| P1-F6 (80%) | Không chính sách nào làm hại trace sóng tốt quá 0,2 pp | Sai (L 44%, R4-proxy 11% trên trace T-Mobile tốt) |
| P1-F7b (50%) | Hại chéo ≥ 1 pp ở FIFO, gửi mọi frame | Đúng (+4,17 pp) |
| P1-F8 (70%) | EDF kiểu SMEC + bỏ frame quá tuổi còn < 0,3 pp | Sai ở lái xe (0,91 pp), đúng ở tín hiệu yếu (0,16 pp) |
| P1-F9 (65%) | Lái xe: chính sách tốt nhất cách oracle ≤ 0,5 pp | Sai (0,78 pp) |
| P1-F10 (40%) | L lấp ≥ 50% ở tín hiệu yếu | Sai (L tệ hơn B) |
| P1-F11 (60%) | SCReAM ít trễ hơn GCC ở tín hiệu yếu | Sai (30,8% so với 2,7%) |

Claude đánh giá quá cao các chính sách thích nghi và now-cast, và không lường trước rằng cơ chế epoch của bộ phát lại chi phối kết quả.

### Trạng thái bằng chứng giai đoạn 2
- **Part A:** "chính sách đã có = hạ xuống mức thấp" có tính lại độc lập. Khoảng cách ở chất lượng cao chỉ có trong phát lại, và phụ thuộc mô hình epoch của bộ giả lập. Chưa có bằng chứng thu hồi được trên mạng thật.
- **Part B:** hại chéo vượt phần do tải (+0,67 tới +3,56 pp), có tính lại và có đối chứng tải. Đây là phép dò E1 trên phát lại + mô phỏng GPU, một bản ghi lái xe, chưa tách phần do epoch.
- **Cơ chế:** ứng viên là "burst sau khi uplink hồi đổ vào GPU đang tải cao làm trễ UE khác". Chưa được kiểm bằng dự đoán mới.

### Phép đo kế tiếp (R11 và P1 cùng đề xuất)
Ghi đồng bộ grant/BSR, thời điểm phát và nhận frame, mốc HO/fade và GPU enqueue/start/end, với nhiều phiên một UE di động và một UE sóng tốt dùng chung GPU, ở cùng chất lượng mục tiêu. Ghép cặp theo tải để tách phần do burst. Trên dữ liệu công khai, bước rẻ trước đó là chạy lại Part B với base delay không giữ theo epoch, để xem phần hại chéo còn lại có đứng không.

## 8b. Giai đoạn 3: P2 "hại chéo trên GPU có thật không?" và review R14 (xong 18:19)
Báo cáo: [P2/REPORT.md](P2/REPORT.md) · review độc lập: [R14/REVIEW.md](R14/REVIEW.md) (khớp U1 từng frame 16.299/16.299, 3.231/3.231 burst, mọi headline GPU). Dự báo Claude khóa 17:50: [CLAUDE_FORECAST_P2.md](CLAUDE_FORECAST_P2.md).

**Thiết kế.** Giữ nguyên Part B của P1 (16 đoạn lái xe, 8 đoạn tín hiệu yếu, log GPU SMEC, D = 100 ms E2E, tải GPU 0,7/0,8/0,9). So ba mô hình uplink:
- U0: CellReplay gốc.
- U1: base delay theo thời gian thay vì giữ theo epoch.
- U2: một epoch, heavy từ đầu.

Đối chứng cùng tải:
- thêm một UE sóng tốt lệch pha (C-load);
- làm phẳng arrival (C-smooth);
- giãn arrival quá sát (C-respace).

Thêm hai luật server đơn giản: ưu tiên tĩnh và chia lượt theo UE.

**Kết quả (lái xe, tải GPU 0,8, gửi mọi frame).**
| Luật | Hại chéo trên UE sóng tốt (U1) | Phần vượt đối chứng tải |
|---|---|---|
| FIFO | +2,93 pp | **+2,66 pp** [0,77; 5,19] |
| UE bỏ frame quá tuổi + FIFO | +0,47 | +0,30 |
| Server bỏ job đã quá hạn | +0,30 | +0,20 |
| EDF kiểu SMEC | +0,23 | +0,20 |
| Ưu tiên tĩnh (UE tốt trước) | +0,20 | +0,18 |
| Chia lượt theo UE | +0,38 | +0,18 |

- **Không phải artifact của epoch.** Phần vượt tải của FIFO còn +2,66 pp ở U1 và +2,57 pp ở U2 (U0: +3,56). Không burst nào đến từ epoch có base giữ > 100 ms. Khoảng 38–41% burst theo sau một quãng ≥ 50 ms không có PDO. Các epoch 263–392 ms mà R11 thấy là do lịch của N100 và R4-proxy, không xuất hiện ở send-all.
- **Cơ chế không phải "burst" mà là GPU phục vụ frame đã trễ.** P2 báo làm phẳng arrival gỡ 100%, nhưng phép đó cũng biến 1.886 frame vốn trễ ở uplink thành đúng hạn. R14 giữ các frame đó trễ như cũ thì làm phẳng chỉ gỡ **5,8%** [1,9%; 19,7%], giãn arrival gỡ 11,3%. Phần lớn hại chéo đến từ việc FIFO vẫn chạy những frame của UE di động đã quá hạn, chặn frame của UE tốt. Đây là nguyên lý quen thuộc (không phục vụ request đã hết hạn), và một luật bỏ job quá hạn là gỡ được.
- **Một luật đơn giản bất kỳ, ở UE hoặc ở server, gỡ 89–93%**, còn +0,18 tới +0,30 pp, và tổng số frame đúng hạn của hai UE tăng (91.480 → 92.464–93.682).
- **Phần EDF "còn ~1 pp" ở P1 chủ yếu là do epoch:** ở U1 chỉ còn +0,20 pp, ở U2 còn +0,06 pp.

**Chấm dự báo Claude.**
| Mã | Dự báo | Kết quả |
|---|---|---|
| P2-F1 (55%) | U1, FIFO: phần vượt tải ≥ 1 pp | Đúng (+2,66) |
| P2-F2 (45%) | U1, EDF: ≥ 0,3 pp | Sai (+0,20) |
| P2-F3 (50%) | ≥ 50% burst sau quãng mất PDO ≥ 50 ms | Sai (37,6–41,6%; phần còn lại sau quãng rỗng ngắn hơn) |
| P2-F4 (65%) | Làm phẳng gỡ ≥ 70% | Đúng theo định nghĩa đã khóa (100%), nhưng định nghĩa đó lẫn hai cơ chế; giữ frame trễ thì chỉ 5,8% |
| P2-F5 (55%) | Ưu tiên tĩnh gỡ ≥ 80%, UE di động trễ thêm < 1 pp | Đúng (gỡ 93%, +0,73 pp) |

**Trạng thái bằng chứng.** E1 trên phát lại + mô phỏng GPU, có tính lại độc lập, một bản ghi lái xe. Ứng viên cơ chế S2 trong [DATA_REDESIGN.md](../2026-12-11_p3_audit/DATA_REDESIGN.md) đã được kiểm: hiệu ứng có thật trong phát lại nhưng **lối thoát đơn giản đã giải gần hết**. Đây là thêm một bằng chứng cho vế (b) trong nhận định của tác giả.

## 9. Đọc lại nhanh
- T0: [T0/REPORT.md](T0/REPORT.md), review [R9/REVIEW.md](R9/REVIEW.md)
- P1: [P1/REPORT.md](P1/REPORT.md), review [R11/REVIEW.md](R11/REVIEW.md)
- P2: [P2/REPORT.md](P2/REPORT.md), review [R14/REVIEW.md](R14/REVIEW.md)
- T1: [T1/REPORT.md](T1/REPORT.md), review [R8/REVIEW.md](R8/REVIEW.md)
- K2: [K2/TABLE.md](K2/TABLE.md), review [R10/REVIEW.md](R10/REVIEW.md)
- G3/G4: [G3/ANSWER.md](G3/ANSWER.md), [G4/CRITIQUE.md](G4/CRITIQUE.md)
- Phép đo thật mà R8, R9 và T0 cùng đề xuất: video UL 8 Mbps, 30 FPS với timestamp phát/nhận đồng bộ, cùng log dung lượng và probe, qua nhiều phiên lái xe có đoạn sóng yếu.

## 10. Câu hỏi cho tác giả (tối đa 3)
1. Vì sao "chính sách đã có tốt nhất" của P1 thực chất chỉ là gửi cố định 2 Mbps, và cái giá của nó là gì?
2. Ở GPU dùng chung, vì sao làm phẳng arrival gần như không giúp khi giữ các frame trễ, còn luật "bỏ job quá hạn" thì gỡ gần hết?
3. Với mọi hiệu ứng trên dữ liệu công khai đều bị một luật đơn giản gỡ gần hết, bạn muốn tự đo (testbed/thực địa), chuyển thước đo sang chất lượng, hay viết kết quả âm có đặc trưng hóa?
