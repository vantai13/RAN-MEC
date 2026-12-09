# Paper 3 · Truy nguyên và cải tiến điều khiển cutover
Doan Van Tai, 07/12/2026.

**Tóm tắt** — Mở lại hướng system với cùng ứng dụng deadline 12 ms, chỉ tiêu tối đa 5% offered miss và điều kiện bảo vệ gói cũ. Truy gói từ app qua MAC và PHY tới RLC. Sau khám phá 16 arm, chính sách mở cấp phát thêm sau 3 ms đạt toàn bộ tiêu chí đã khóa so với stock và stock cùng Burst7 trên cả hai panel mới. Bằng chứng về ưu thế riêng của delay3 so với bật ngay còn giới hạn ở ca lỗi được chẩn đoán. Giữ verdict độc lập của v06.

## Nguyên nhân
1. Bật spare từ 210 ms làm 8 gói cũ mới trễ, cùng một seed. Last MAC submission muộn 2–4 ms, tail giữ nguyên. Lỗi nằm trước mốc cutover, nên dùng quiet warm-up và gate theo backlog.
2. Bật ở 320 ms sau khi biết backlog lớn làm 25 gói cũ mới trễ trong một seed 650 m. 15 gói có last submit giống stock. Một witness cùng last-submit 322 ms, RLC reassembly 325→332 ms. Log PHY cho thấy hai transport block 2.385 byte, MCS 28 trên 26 PRB có TBLER 27,1725% và 13,5474%, đều decode fail. Stock và delay3 giữ TB 2.196 byte trên 24 PRB ở đúng slot đó, TBLER làm tròn bằng 0 và cả hai decode thành công. Reproduce 3/3 trace byte-identical. Phân biệt quan sát ở case này với quy luật trên toàn vùng.
3. Chờ hết deadline cũ quá muộn so với công việc mới. Trong 3.733 miss nặng của nhánh đó, 2.910 gói được phát sau thời điểm hết hạn cũ, 375 phát trước đó và 448 bị từ chối. Chuyển vị trí temporal của grant cần được thử cùng mức admission.

Chi tiết và Claude review: [CAUSE](CAUSE.md) · [Trace PHY](phy/target_window.json) · [Phản biện](review/CLAUDE.md).

## Đã thử để sửa
Chạy 16 arm × 56 phối cảnh = 896 lượt khám phá. Trong đó 54 ca mới khi mở vòng và hai seed lỗi đã biết. Thử cùng budget với radio stock, từ chối theo vị trí đầu/burst, delay 0/3/6/11.22 ms với vị trí từ chối được ghi trong grid, và giảm MCS 1–2 bậc khi có backlog cũ. Điều kiện giữ TBS loại giảm MCS gây hụt service, nhưng không xử lý được ca lỗi 25 gói. Giảm MCS vô điều kiện hạ compliance từ 38 xuống 27/54. Delay3 giữ 38/54 bằng immediate, trên stock 27/54. Delay3 giữ 0 old reversal ở cả hai witness; immediate còn 25 ở witness thiết yếu. Delay6 và 11.22 chỉ đạt 32 và 27/54 với admission đầu cửa sổ. Đổi early/Burst7 đơn thuần cho cùng 38/54 ở matched immediate. Chọn delay3 + Burst7 trước truth. Đây là tuning chính sách, không có mô hình ML cần huấn luyện. [Thiết kế](EXPLORATION.md) · [Bảng dev](dev_split.json)

## Truth locked
Đơn vị là episode, app release → RLC reassembly trong 12 ms. Có cả EPA fading, HARQ, PHY errors, ngưỡng 5%, cùng offered releases và cạnh tranh.

| Panel | Stock | Stock + Burst7 | Bật ngay + Burst7 | Delay3 + Burst7 | Old reversal của delay3 vs stock |
|---|---:|---:|---:|---:|---:|
| EPA nhiều cấu hình | 81/180 | 81/180 | 124/180 | 123/180 | 0 |
| EPA 650 m, prefill nặng, UE cạnh tranh đều | 0/160 | 0/160 | 73/160 | 69/160 | 0 |

- **Panel rộng** — delay3 phía app đạt 42 gains, 0 losses so với stock hoặc stock + Burst7, +23,33 pp, exact one-sided paired p = 2,274×10⁻¹³. So với immediate thấp hơn 0,56 pp. Không thêm gói cũ trễ so với stock, phục hồi 7. UE nền 35.994→36.802 deliveries và 19.239→19.097 miss. Cả immediate và delay3 đều đạt zero old reversal so với stock. Theo distance 120/360/650 m, delay3 lần lượt đạt 57/57, 36/55, 30/68 so với stock 36/57, 21/55, 24/68.
- **Panel stress** — delay3 phía app đạt 69 gains, 0 losses so với stock hoặc stock + Burst7, +43,125 pp. Immediate đạt cao hơn delay3 4 ca, chênh 2,50 pp. Không quan sát old reversal so với stock ở cả hai phương án. Delay3 phục hồi 29 gói cũ, immediate 48. UE nền có 21.778 deliveries ở stock và 21.777 ở cả hai spare, không có miss 12 ms ở panel này. Điều kiện chứng minh delay3 an toàn hơn immediate trên phân phối stress chưa đạt vì cả hai có 0 episode harmed.

PASS theo các điều kiện chính đã khóa của delay3 trên hai panel. Forecast zero old reversal trên panel rộng khớp quan sát. Bài học cần đưa vào nhánh system là cần điều phối cả *khi nào bật spare* và *dùng bao nhiêu admission budget*. Trên rộng cũng như stress, không quan sát ưu thế tổng quát của delay3 so với mở ngay đã gated, dù delay3 sửa witness cụ thể. So trực tiếp với immediate, delay3 không giữ được 5 gói cũ mà immediate phục hồi trên panel rộng và 19 gói trên panel stress. Đây là lợi ích phục hồi bị mất so với immediate, khác với làm gói vốn đúng hạn dưới stock trở thành trễ. Đây là điều khiển RAN native dùng tín hiệu trước outcome; việc đóng vòng quyết định đổi replica trên testbed và xác thực service floor vẫn chưa thực hiện trong đợt này.

[Khóa xác nhận](CONFIRM.md) · [Khóa stress](STRESS.md) · [Truth JSON](native/truth_results.json) · [Stress JSON](stress/truth_results.json) · [Audit truth](audit_truth.json) · [Audit stress](audit_stress.json)

## Kiểm chứng và bàn giao
2.256 lượt native gồm 896 dev, 720 truth và 640 stress, cộng ba replay PHY. Dùng bash build.sh, python3 capture.py dev/truth --workers 8, python3 score.py dev/truth, python3 audit_recovery.py. Ba batch audit độc lập trên raw. Không cần GCP. Code mới tại native, raw tại native/{dev,truth} và stress/truth. Không đổi số liệu hay nội dung bản PDF v06 trong lượt này. [Tái lập](REPRO.md)
