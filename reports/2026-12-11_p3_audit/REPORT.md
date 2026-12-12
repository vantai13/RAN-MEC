# Báo cáo vòng AUDIT: Paper 3 có tác động thật chỉ khi nghẽn hoặc có sự cố? (11/12/2026)

Người phụ trách: Doan Van Tai. Claude điều phối, kiểm số và soạn báo cáo này. Codex làm A1 (audit), K3 (dữ liệu nghẽn/sự cố), và ba review độc lập R11, R12, R13. Gemini 4 Neon làm G5 (ý kiến độc lập, không chạy code). Ba review chạy hai phiên vì Codex hết lượt dùng lúc 17:28; tác giả đổi tài khoản và chạy tiếp lúc 17:32.

**Nhận định của tác giả** (11/12, nguyên văn): "tôi cảm giác các vấn đề tôi gặp phải là chú ý ở các bài toán từ đầu tới h … chỉ có ảnh hưởng thật sự ở trường hợp nghẽn, hay có vấn đề các thứ chớ bình thường thì chả cần cần hệ làm gì".

Dự báo của Claude khóa lúc 16:58:40, trước khi có kết quả: [CLAUDE_FORECAST.md](CLAUDE_FORECAST.md).

## 1. Kết luận ngắn

R13 tách nhận định thành hai vế để chấm.

| Vế | Phán quyết sau review | Vì sao |
|---|---|---|
| (a) Tác động thật chỉ xuất hiện khi nghẽn hoặc có sự cố | **ĐÚNG MỘT PHẦN** | Mọi hiệu ứng lớn trên dữ liệu thật hoặc trace thật đều nằm ở tải gần/vượt dung lượng có dao động (T-Mobile tín hiệu yếu, SMEC Dallas-Busy +40,8 pp), quá tải (LTE 1,1–1,2), hoặc sự cố. Hai ngoại lệ chưa phân xử: bốn điểm mô phỏng AR tải 0,3–0,6 (nguyên nhân đuôi uplink chưa xác định, có thể do engine), và SMEC đo 7/20/47% request trễ SLO lúc 2 giờ sáng (không có số tải đồng thời) |
| (b) Lúc bình thường không cần hệ thống | **CHƯA BIẾT** | Ở mọi chỗ kiểm được, hạ bitrate cố định (+ bỏ frame quá tuổi) lấy lại phần lớn số frame trễ: 12/14 phép so khi cho phép hạ bitrate. Nhưng cái giá là chất lượng (8 → 2 Mbps), và chất lượng người dùng chưa được đo. Hai ca handover CarMap vẫn dưới 70% (41,5% và 0%, mẫu nhỏ) |

**Chỉnh lại câu của bạn cho khớp bằng chứng.** Đúng hơn là: *tác động thật xuất hiện khi tải ở đúng thang thời gian của deadline (vài chục tới vài trăm ms) chạm dung lượng*. Điều này xảy ra cả khi tải trung bình không cao, do dung lượng dao động, burst của luồng khác, hoặc sự cố. Ví dụ:
- trace tín hiệu yếu có tải trung bình 0,86 nhưng 14,7% cửa sổ 100 ms thiếu dung lượng;
- mô phỏng AR ở tải trung bình 0,5–0,6 có phần đuôi do file nền 500 kB.

Khi tải ở thang deadline không chạm dung lượng, gần như không có gì để làm. Khi chạm, cách đơn giản (hạ bitrate, bỏ frame cũ, EDF ở server) thường lấy lại phần lớn số frame trễ. Phần còn lại nằm ở **chất lượng** hoặc ở **ảnh hưởng chéo giữa các UE**.

## 2. Đã làm gì

| Lane | Việc | Kết quả | Review |
|---|---|---|---|
| A1 (Codex) | Kiểm kê 144 họ kịch bản Paper 3 từ 07/12, phân lớp N (bình thường), H (gần dung lượng, dao động), O (quá tải), F (sự cố), A (artifact) trước khi đọc hiệu ứng; vẽ hiệu ứng theo tải | [A1/REPORT.md](A1/REPORT.md), [inventory.csv](A1/inventory.csv), [effect_vs_load.png](A1/effect_vs_load.png) | [R13/REVIEW.md](R13/REVIEW.md): 31/41 hàng MATCH, 10 MISMATCH, 28/28 mục INDEX có mặt |
| K3 (Codex) | Tìm dữ liệu công khai về nghẽn cell, sự cố, tải GPU, đo ghép radio–GPU | [K3/REPORT.md](K3/REPORT.md), 13 nguồn | [R12/REVIEW.md](R12/REVIEW.md): 13/13 định danh đúng; sửa mẫu số |
| G5 (Gemini) | Ý kiến độc lập trên 6 báo cáo cũ | [G5/ANSWER.md](G5/ANSWER.md): "Partly supported" | [G5/CLAUDE_CHECK.md](G5/CLAUDE_CHECK.md): 8/8 số khớp nguồn |

## 3. Kết quả chính

### 3.1 Hiệu ứng theo lớp (A1, R13 kiểm)
| Lớp | Có hiệu ứng | Dưới ngưỡng | Chưa chấm | Tổng |
|---|---:|---:|---:|---:|
| N bình thường | 4 (đều mô phỏng AR) | 8 (trace sóng tốt) | 0 | 12 |
| H gần dung lượng, dao động | 1 | 0 | 2 | 3 |
| O quá tải | 5 | 2 | 0 | 7 |
| F sự cố | 8 | 52 | 13 | 73 |
| F+H, F+O | 4 | 3 | 0 | 7 |
| A artifact | 8 | 4 | 2 | 14 |

- **Trên trace thật ở chế độ sóng tốt: 0/8 có hiệu ứng.**
- **Lớp F lớn nhưng phần lớn không có hiệu ứng (52/73 dưới ngưỡng).** Phần lớn kịch bản handover/cutover của Paper 3 không có đòn bẩy.
- **8 hiệu ứng lớn là artifact,** trong đó lớn nhất là: gain +23 tới +43 pp của bản thảo v07 do scheduler ns-3 bỏ phí PRB; mất frame do HARQ rơi vào slot S ở E2.

### 3.2 Bốn phản ví dụ ở lớp N (mô phỏng AR sau sửa HARQ)
| Điểm | Tải UL / GPU | Frame trễ 8 Mbps | Frame trễ 4 Mbps |
|---|---|---|---|
| A030060 | 0,3 / 0,6 | 2,11% | 0,88% |
| A060060 | 0,6 / 0,6 | 6,97% | 0,91% |

R13 phân rã từng frame trễ: **uplink chiếm phần lớn** (trung bình 154 ms ở A030060), trong khi một frame gửi trên đường trống chỉ mất 6–20 ms. Bỏ traffic nền không đổi gì ở tải 0,3 (vẫn 811 frame trễ), nhưng ở tải 0,6 giảm còn 749 (từ 2.678). Ở 0,5–0,6, phần đuôi do file nền 500 kB, tức burst ngắn hạn. Ở 0,3, nguồn đuôi uplink **chưa xác định**. Engine có BLER cố định 0,1, retry hoãn khi TBS không đủ, SR/BSR xấp xỉ, nên có thể tự khuếch đại đuôi. Cả bốn điểm đều chỉ cần hạ cố định xuống 4 Mbps.

### 3.3 Dữ liệu thật về tải thấp: SMEC §2.2
SMEC đo 7%, 20%, 47% request trễ SLO 100 ms ở Dallas, Nanjing, Seoul lúc 2 giờ sáng, khi VM chạy riêng (không tranh GPU). §2.3.1 và Hình 2–3 quy cho ít slot uplink và cách cấp grant kiểu PF không biết deadline; testbed cho BSR dương liên tục hơn 1 s, "có thể xảy ra cả khi tổng băng thông đủ". SMEC giải bằng lập lịch RAN và GPU theo deadline: AR 91,2% đạt SLO so với 60,4% của Tutti (§7.3). Đây là phản ví dụ thực địa có thể có cho vế (a), nhưng: không có số tải cell lúc đó, và **SMEC đã giải phần này**.

### 3.4 Nghẽn và sự cố trên dữ liệu công khai (K3, R12 kiểm)
| Nguồn | Có gì | Thiếu gì |
|---|---|---|
| Notre Dame QoE (WiNTECH 2026) | Ngày thi đấu: gửi ảnh 1 MB, trung vị 1,44 → 16,91 s (AT&T); thất bại AT&T 6/13, Verizon 4/9, T-Mobile 0/12 | Mẫu rất nhỏ, không có raw, không tải cell |
| SCGFailure (IEEE TMC) | Lỗi nhóm cell 5G NSA: 3,3–4,9% kết nối có đổi radio link; 6–17 báo cáo/giờ đo; lỗi lặp AT&T D1 kéo dài > 30 s ở 7/15 ca (bài ghi 40%) | Raw đầy đủ không tải được (lỗi TLS); không có uplink theo frame |
| EdgeBOL (CoNEXT 2021) | Lab, cùng ảnh: airtime UL 100% → 20% làm E2E trung bình 330 → 1.664 ms, GPU 121 → 134 ms | Không có hàng đợi nhiều UE, cả hai cấu hình đều quá 100 ms |
| Madrid LTE (WiNTECH 2023) | Grant theo 1 ms (bản Box) hoặc 1 s (GitLab) ở 6 trạm LTE | Không có PRB toàn cell, backlog; tải 1 ms chưa xác nhận schema |

**Tần suất nghẽn uplink ở cell thương mại: chưa biết** trong các nguồn đã kiểm (R12 phản tìm thêm; bộ Kaggle có `PRBUsageUL` trả HTTP 404). Không bộ dữ liệu công khai nào có đồng bộ uplink + hàng đợi GPU nhiều UE ở độ phân giải đủ cho D = 100 ms.

### 3.5 Lối thoát đơn giản (R13 kiểm lại 5 ca A1 báo dưới 70%)
| Ca | A1 (chỉ bỏ frame quá tuổi) | R13 (cho phép hạ bitrate) |
|---|---|---|
| T0 lái xe 15 Mbps | 35,0% | 84,5% (2 Mbps + bỏ frame quá tuổi; chất lượng 1,96 so với 15 Mbps) |
| T0 tín hiệu yếu 4 Mbps | 34,5% | 74,0% |
| T0 tín hiệu yếu 8 Mbps | 59,9% | 93,2% |
| CarMap handover chính | 23,4% | 41,5% (static hậu kiểm mạnh nhất) |
| CarMap độ nhạy | 0% | 0% |

## 4. Vấn đề gặp phải và cách xử lý
| Vấn đề | Xử lý |
|---|---|
| Codex hết lượt dùng lúc 17:28, ba review dừng giữa chừng | Dừng, báo tác giả; ghi `CLAUDE_NOTE.md` cho từng lane; tác giả đổi tài khoản, chạy tiếp 17:32, các review ghi rõ hai phiên |
| A1 kết luận một nhãn chung cho câu hai vế | R13 chấm riêng (a) và (b) |
| A1 tính lối thoát T0 chỉ bằng bỏ frame quá tuổi | R13 thêm hạ bitrate; ba ca T0 vượt 70% |
| K3 ghi SCGFailure "40%" theo bài | R12 tính từ CSV của hình: 7/15; giữ cả hai |

## 5. Chấm dự báo Claude (khóa 16:58:40)
| Mã | Dự báo | Kết quả |
|---|---|---|
| AU-F1 (85%) | Mọi hiệu ứng có ý nghĩa đều có tải ≥ 0,8, sự cố hoặc artifact | **Sai theo phân loại**: 4 điểm mô phỏng AR ở tải 0,3–0,6; nguồn đuôi chưa xác định |
| AU-F2 (80%) | Kịch bản bình thường không có hiệu ứng | **Sai trong mô phỏng** (4/12), **đúng trên trace thật** (0/8) |
| AU-F3 (60%) | ≥ nửa số stage có hiệu ứng, lối thoát đơn giản lấy ≥ 70% | **Đúng** (9/14, hoặc 12/14 khi cho hạ bitrate) |
| AU-F4 (75%) | ≥ 2 stage có hiệu ứng lớn nhất do artifact hoặc tham số cực đoan không nguồn | **Đúng** (ns-3 bỏ PRB, HARQ slot S, ngân sách CarMap) |
| AU-F5 (65%) | Phán quyết SUPPORTED hoặc PARTLY, kèm tinh chỉnh "≈ 1, có dao động" | **Đúng theo R13 và G5** (PARTLY, tải trung bình che dao động); **sai theo A1** (NOT SUPPORTED) |

## 6. Trạng thái bằng chứng
- **Vế (a):** đúng một phần, dựa trên audit hồi cứu có review độc lập; bằng chứng thực địa cho lớp N chỉ có SMEC §2.2, thiếu tải đồng thời.
- **Vế (b):** chưa biết; mọi lối thoát kiểm được đều đo trên số frame trễ, chưa đo chất lượng người dùng.
- **Tần suất nghẽn/sự cố ngoài thực địa:** chỉ có mẫu số theo chiến dịch đo (SCGFailure, HO); tần suất nghẽn uplink ở cell thương mại chưa biết.
- **Audit không chứng minh "không có bài toán".** Nó chỉ nói các bài toán Paper 3 đã thử nằm ở đâu.

## 7. Bài học
- **Trục đúng là tải ở thang deadline, không phải tải trung bình.** Mọi thiết kế kịch bản sau phải báo tỷ lệ cửa sổ (bằng thang deadline) mà nhu cầu vượt dung lượng.
- **So lối thoát phải gồm hạ bitrate, và báo chất lượng cạnh số frame trễ.**
- **Một câu nhận định hai vế phải chấm từng vế.**
- **Khi Codex hết lượt giữa review: ghi chú bàn giao + chạy lại khi đổi tài khoản là đủ;** các review đều tái dùng được phần phiên 1.

## 8. Bước tiếp theo
Thiết kế lại dữ liệu và kịch bản: [DATA_REDESIGN.md](DATA_REDESIGN.md) (Claude soạn, chờ tác giả duyệt hướng đo thật).

## 9. Đọc sau
- [A1/REPORT.md](A1/REPORT.md) §"Phản ví dụ ở N" và [R13/REVIEW.md](R13/REVIEW.md) §2 (vì sao tải thấp vẫn trễ trong mô phỏng)
- [R13/REVIEW.md](R13/REVIEW.md) §3 (SMEC lúc 2 giờ sáng)
- [K3/REPORT.md](K3/REPORT.md) và [R12/REVIEW.md](R12/REVIEW.md) §4 (nguồn nào dùng được cho D = 100 ms)

## 10. Câu hỏi cho tác giả (tối đa 3)
1. Vì sao tải trung bình 0,3 vẫn có thể làm frame trễ, và điều đó đổi cách bạn chọn "kịch bản nghẽn" ra sao?
2. Trong ba ca T0, hạ bitrate lấy lại > 70% số frame trễ. Cái giá phải trả là gì, và chưa đo được gì về cái giá đó?
3. SMEC đã giải phần trễ ở tải thấp bằng cách nào, và vì sao điều đó làm vùng "bình thường" càng ít chỗ cho hệ mới?
