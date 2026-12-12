# R2 · Kiểm tra độc lập lane D2

**Người phụ trách** Doan Van Tai. **Kiểm tra** Codex, 11/12/2026, theo [brief R2](../briefs/R2_review_D2.md).

`sha256sum -c raw/SHA256SUMS` đạt **362/362**, 0 lỗi. `python3 -I recompute.py` tính lại trên laptop từ các ô theo phiên, bảng grant đã parse, trace CellReplay và log/join gốc cho G0. Script dùng 1.000 bootstrap theo phiên, seed 20261211, cho CI 95%. Phạm vi là các mẫu trong brief. [Script](recompute.py) · [Log lệnh và kết quả](recompute.log)

## Đối chiếu số liệu

FDD và TDD dưới đây lần lượt là hai cell T-Mobile 15 MHz và 100 MHz. Đã kiểm giá trị, đơn vị và mẫu số của **10/10 dòng CSV**. D2-02 có sai khác làm tròn trong REPORT, D2-06 thiếu thời lượng trace và D2-04 mô tả quá mức bằng chứng khóa ngưỡng. Các điểm này được ghi bên dưới. [PHENOMENA.csv](../D2/PHENOMENA.csv) · [REPORT.md](../D2/REPORT.md)

| Claim | Giá trị D2 | Tính lại và số phiên | Nhãn độc lập |
|---|---|---|---|
| D2-01 · OWD DL, WebRTC/GCP/video 15 phút | 39,83 / 12,39 ms, Δ +27,45 ms [15,20 đến 38,34], 8.835/8.330 ô 1 s | **MATCH** 39,834 / 12,387 ms, Δ +27,447 ms [15,204 đến 38,344], cùng số ô, **5/5 phiên** | Có khả năng thật trong mẫu, độ lớn tuyệt đối còn phụ thuộc clock và đường đo |
| D2-02 · FPS giải mã DL, cùng nhóm | 27,52 / 28,02 FPS, Δ −0,50 [−1,62 đến +0,79], 8.912/8.402 ô 1 s | **MATCH** hai mean, CI và số ô, **5/5 phiên**. Δ −0,494894 FPS khớp CSV (−0,495). **MISMATCH** làm tròn báo cáo, Δ hai chữ số là −0,49 FPS | Có khả năng thật trong mẫu, CI nằm trong biên ±2 FPS cho mean |
| D2-03 · Trung vị P95−P50 OWD theo phiên | DL/UL 62,58/12,42 ms ở FDD, 0,96/5,03 ms ở TDD | **MATCH** 62,583/12,419 và 0,959/5,030 ms, **8/6 phiên**, cả hai hướng | Có khả năng thật, hiệu phân vị triệt offset hằng |
| D2-04 · Đợt GCC dài >30 s | FDD DL 44/283, UL 49/474. TDD DL 0/130, UL 4/444 | **MATCH** cả bốn tỷ số. FDD **8 phiên/hướng**, 7 có đợt dài mỗi hướng. TDD **5 phiên DL** đủ dữ liệu (2 sinh đợt, 0 có đợt dài), **6 phiên UL** (2 có đợt dài). Đợt dài bị kiểm duyệt cuối hoặc mất dữ liệu: FDD 8 DL và 5 UL, TDD 1 UL | Có khả năng thật với detector này, chịu ảnh hưởng GCC và độ phủ |
| D2-05 · Packet OWD âm, Mosolabs DL | 435.323/573.923 gói, Mosolabs 0426 | **MATCH** 435.323/573.923 gói, **1 phiên**. Amarisoft 0421 và 0501 lần lượt 59.773/553.322 và 199.623/553.787 gói | Artifact clock có khả năng cao |
| D2-06 · ACF 1/e, Verizon crowded UL | 10 ms / 26,5 s / 47 s ở ô 10/100/1.000 ms | **MATCH** cả ba, **1 trace** heavy PDO dài 1.120,882 s (4.271.101 opportunity) | Có khả năng là artifact gộp ô nếu đọc như một hằng số thời gian của cell |
| D2-07 · Chưa giải thích theo phép sàng RAN | 11,18% (684/6.116) FDD và 24,10% (792/3.286) TDD | **MATCH** 11,1838% và 24,1023%, cùng mẫu số trên tổng 8.942/5.405 đợt, **8/6 phiên**. Mẫu số gồm cả đợt không có RAN event trong cửa sổ, khi đó bỏ qua kiểm độ lớn | Chưa phân giải cơ chế, phụ thuộc phép sàng và thành phần đợt |
| D2-08 · Gap grant 100 ms sau sửa RNTI | Trước 1.713,9 s mỗi hướng, sau tối đa 0,1 s DL và 0 đợt UL | **MATCH**, **1 phiên** Amarisoft 0421, hai hướng. Đối chiếu hai ID 24147 và 24167 với metadata và PHY đã parse | Gap cũ là artifact chọn RNTI |
| D2-09 · OWD TDD DL, Q4−Q1 tải PRB khác | −0,44 ms [−3,27 đến +1,94], 2.211/3.994 ô 1 s | **MATCH** −0,442 ms [−3,270 đến +1,940], cùng số ô, **6 phiên ghép**. Kiểm nhạy với trọng số đều theo phiên cho −0,220 ms | Có khả năng thật trong miền quan sát, chưa suy ra hiệu ứng khi can thiệp tải |
| D2-10 · Tỷ số thời lượng GCC/dip TBS, FDD DL | 20 lần [10 đến 120], lag trung vị 0 s, 145 đợt | **MATCH** 20 lần [10 đến 120], lag 0 s, 145 đợt thuộc **8 phiên**, với dip TBS là sự kiện RAN gần onset nhất | Chưa phân giải, nhạy với cách ghép và lưới thời gian |
| G0 · Nhánh chính lịch sử | 58 đợt có OWD ở 4 phiên FDD, 7 ở 1 phiên TDD | **MATCH** 58/59 ứng viên ở **4/4 phiên** có join FDD, 7/8 ở **1/2 phiên** có join TDD | Có khả năng thật như phép đếm lịch sử, cùng bộ dữ liệu |

## Confounds

- **So hai cell.** So sánh giữ WebRTC, nhãn GCP và nhóm video thu sẵn 15 phút. Hai cell cùng nhà mạng T-Mobile, khác duplex, băng thông, tần số, cấu hình và tải. Timestamp cho thấy các phiên đo lệch giờ. Metadata công bố Princeton, chưa xác nhận cùng điểm thu. OWD có thể gồm WAN và offset giữa tap. Chênh lệch mô tả hai cell trong các lần đo, chưa cô lập được tác động của duplex, băng thông, tải hoặc cấu hình. [Domino, Bảng 1 và §3](https://olivermichel.github.io/doc/domino-imc25.pdf)
- **Ba hướng OWD âm.** Mosolabs 0426 DL và Amarisoft 0421/0501 DL nằm ngoài các phép tính chính nêu trong brief. REPORT vẫn dùng chúng để mô tả OWD tuyệt đối của cell tư nhân và làm chẩn đoán D2-05. Cả ba hướng sinh 0 đợt OWD theo detector của D2. Việc các gói thương mại có OWD dương chưa xác nhận đồng bộ tuyệt đối. Phép sàng dùng sai khác so với nền trong phiên, nên offset hằng triệt tiêu nhưng sai số căn RAN và drift còn có thể ảnh hưởng.
- **Khóa trước outcome.** Hash của CHOICES khớp, file và lock có mtime 08:19:25 giờ Việt Nam. Log pilot ingest kết thúc 08:28:37, pilot analyze 08:41:06 và analyze cuối 08:48:05. Bản khóa ghi quy tắc app/RAN, cửa sổ từ 2 s trước tới hết ô onset và các phép nhạy. CHOICES thiếu ngưỡng **thời lượng** GCC >30 s và một số chi tiết triển khai phép sàng như yêu cầu 80% ô radio có dữ liệu. Mốc >30 s có tiền lệ ở Domino và G0, nhưng bằng chứng hiện có chưa xác nhận đã khóa chỉ tiêu đếm đó cho D2. Mtime và hash cho phép đối chiếu thứ tự các artifact còn lưu. [CHOICES.md](../D2/CHOICES.md) · [Domino §6.2](https://olivermichel.github.io/doc/domino-imc25.pdf#page=12) · [Log kiểm thời gian](recompute.log)

## Đưa vào danh sách tổng hợp

Giữ chênh OWD/FPS, đảo hướng đuôi OWD, các đợt GCC kéo dài và hiệu ứng tải PRB nhỏ dưới dạng quan sát trong đúng các cell, phiên và detector đã đo. Ghi OWD âm, gap do RNTI và độ nhạy ACF theo ô như các điểm kiểm chất lượng đo. G0 xác nhận phép đếm trên cùng nguồn Domino. Để tỷ lệ chưa giải thích và tỷ số GCC/TBS ở mức khám phá. Thay cửa sổ từ 1 s sang 5 s làm tỷ lệ FDD đổi từ 17,84% xuống 5,10% và TDD từ 32,57% xuống 12,99%. TBS chịu ảnh hưởng của tải ứng dụng, nên các con số này chưa xác định nguyên nhân. Một trace heavy PDO chỉ chứng minh độ nhạy theo ô của chính trace đó. [CellReplay §3–4](https://www.usenix.org/system/files/nsdi25-sentosa.pdf)
