# P7 · Kiểm lại đảo chiều trên profile FIFO mới

Người phụ trách **Doan Van Tai**. Thực hiện ngày 07/12/2026 theo phần P7 của roadmap nhận xét v04. [Thiết kế và dự đoán trước run](DESIGN.md) · [Khóa trước run](lock.sha256)

## Kết quả

**NOT_OBSERVED.** Dự đoán có ít nhất một nhóm đảo chiều quyết định trên panel mới chưa đứng. Có **0/384 nhóm đủ điều kiện** đạt mẫu đảo chiều đã khóa. Mẫu này đòi hỏi hai dịch chuyển trong cùng nhóm đều thực sự compliant, một dịch chuyển chỉ được Edge duyệt và một dịch chuyển chỉ được RAN duyệt. Trong 576 nhóm thiết kế, 192 nhóm có ít hơn hai dịch chuyển compliant. Thứ tự hai bên theo cận số gói trễ vẫn đảo ở **25/576 nhóm**. Khi cả hai dịch chuyển làm chứng phải compliant, còn **3 nhóm**.

| Chỉ tiêu | Kết quả |
|---|---:|
| Tọa độ / nhóm ghép | 4.032 / 576 |
| Compliant / noncompliant | 2.452 / 1.580 |
| Được cả hai split 68 byte duyệt | 1.329 / 2.452 |
| Chỉ được Edge 4/3 duyệt | 13 / 2.452 |
| Chỉ được RAN 3/4 duyệt | 413 / 2.452 |
| Cả hai abstain trong tập compliant | 697 / 2.452 |
| Edge 4/3 / RAN 3/4 duyệt đúng | 1.342 / 1.742 |
| Edge 4/3 / RAN 3/4 duyệt sai | 0 / 0 trong 1.580 |
| Gốc symmetric 3/3, 64 byte, duyệt đúng | 1.314 / 2.452 |
| Tham chiếu full-input duyệt đúng | 2.069 / 2.452 |
| Best fixed / offline union tại 68 byte | 1.742 / 1.755 |
| Dư địa offline | 13 / 2.452, tức 0,53 điểm phần trăm |

Full factorial thay đổi bốn hình burst và ba hình recovery so với P1. Outage dài 2 hoặc 4 ms, floor trong outage 0 hoặc 1 gói/slot, deadline 2/3/4 ms, backlog đầu 0 hoặc 2 gói và clock radius 0 hoặc 1 slot. Mỗi nhóm có bảy dịch chuyển từ −3 tới +3 ms và giữ đúng 23 gói thực. Slot dài 1 ms. Dải trễ tối đa 5% và count floor 20 cho phép cận một gói. Các nhánh dùng cùng episode và lịch offset, với cùng 68 byte giữa hai split chính. Nhánh chứng nhận đủ thông tin dùng planning inputs đầy đủ; nhãn tuân thủ tính trên trace thực.

## Tại sao cận đảo bên mà quyết định chưa đảo

- Các ca chỉ Edge duyệt nằm trong 10 nhóm và chỉ RAN duyệt nằm trong 115 nhóm khác. Các nhóm này không giao.
- Recovery fast decay có 2 ca chỉ Edge và 65 ca chỉ RAN trong 832 ca compliant. Slow ramp có 11 ca chỉ Edge và 0 chỉ RAN trong 792 ca compliant. Hai pulse có 0 ca chỉ Edge và 348 ca chỉ RAN trong 828 ca compliant.
- Lời giải thích liên quan trực tiếp đến biểu diễn service. Với slow ramp, message RAN 4 đoạn giải mã đúng cùng profile như 3 đoạn cho cả 1.344 ca. Với fast decay, thêm đoạn RAN giữ thêm hai gói tổng floor trên cả 1.344 ca và không giảm floor ở slot nào. Với hai pulse, tổng floor tăng từ hai đến bốn gói và 336 ca bị giảm floor ở ít nhất một slot dù tổng tăng. Tác động của thêm record phụ thuộc cả hình recovery và vị trí slot được giữ lại.
- Nhóm 447 minh họa trường hợp gần đảo chiều quyết định. Ở −2 và 0 ms đều có **1/23** gói trễ thật. Cặp cận Edge/RAN đổi từ **2/3** sang **3/1**. Cận Edge nhỏ hơn ở −2 ms nhưng vẫn cao hơn ngưỡng một gói, nên cả hai abstain tại dịch chuyển đó. Nhóm dùng plateau, fast decay, outage hai slot với floor một gói/slot, deadline hai slot, backlog hai gói và radius một slot. Bản ghi 3130 và 3132 cung cấp toàn bộ profile và byte message.

Kết quả P1 về sự tồn tại vẫn có chứng nhân đã tái lập. P7 thu hẹp phạm vi của bằng chứng thực nghiệm về đảo chiều nhãn. Các tỷ lệ chỉ mô tả các tọa độ được xây dựng, chia sẻ nhiều tham số và dùng giả định floor hợp lệ theo thiết kế. P7 dùng lại mô hình FIFO, codec, verifier và bù clock của P1. Các service floor được kiểm không trùng với P1. Phân tích ưu tiên dựa vào vùng đủ điều kiện, cụ thể là cận phải vượt được ngưỡng duyệt. Mức gain offline nhỏ nhất quán với quyết định P4 ưu tiên block service. Không có xác nhận về tỷ lệ xảy ra trong mạng thật.

## Chạy và kiểm

```sh
sha256sum -c lock.sha256
python3 -B -m unittest -v test_p7.py
python3 -B run.py
sha256sum -c raw.sha256
python3 -B audit.py
python3 -B score.py
python3 -B diagnose.py
```

Năm test đạt, gồm hai trường hợp đối ứng của P1. Preflight đầu ghi lại một giá trị kỳ vọng sai trong fixture hai slot. Dịch +1 làm cả hai slot lỡ hết sáu gói. Kỳ vọng test được sửa trước khi ghi khóa và sinh raw. Run local mất 2,63 s theo đồng hồ thực. Audit độc lập mất 1,83 s, đối chiếu toàn bộ 4.032 nhãn thực, 4.032 cận full-input và 12.096 cận message giải mã từ dây. Bộ audit dựng closure bằng liệt kê các phân hoạch khoảng và dùng recurrence cohort riêng. Kết quả kỹ thuật khớp toàn bộ. Phân tích hình recovery là hậu kiểm đọc cùng raw đã đóng hash. Mã `plot_p7.py` đọc JSON hậu kiểm để dựng hình vector.

[Raw và wire](raw.jsonl) · [Raw SHA-256](raw.sha256) · [Summary](summary.json) · [Bảng các nhóm](groups.csv) · [Chi tiết theo cấu hình](strata.csv) · [Chi tiết theo alignment](alignments.csv) · [Hậu kiểm theo recovery](diagnostic.json) · [Hình vector](generalization.pdf) · [Audit](audit.json)
