# P6 · Queue-level validation trên ns-3 LTE

Người phụ trách **Doan Van Tai** · 07/12/2026. Kết luận **BOUNDARY** cho áp dụng trực tiếp certificate của paper vào native LTE. Trace mới đo được hàng đợi RLC UM và gói hoàn thành sau reassembly. Dữ liệu phân biệt một grant, byte được đưa từ RLC vào MAC, và radio completion. Chúng chưa xác lập lượng service packet khả dụng độc lập với tải tại ranh giới của mô hình. Một fixture packet FIFO trong ns-3 với capacity ngoại sinh kiểm riêng sự nhất quán của cách chấm P5.

## 1. Thực hiện

Giữ một eNB LTE/EPC dùng 25 PRB, một UE đích và một UE cạnh tranh. Hai replica gửi UDP 500 byte, qua link 1 Gbit/s có 400 và 900 µs propagation delay. Ứng dụng chuyển site phát từ mốc 336 ms. Thử 2 scheduler RR/PF, 3 khoảng cách 120/360/650 m, 2 tải nền stable/burst, 2 mức gửi mục tiêu 1/3 gói/ms và 2 lần lặp, thành **48 ca regular**. Giữ EPA 3 km/h, cùng scenario và RNG run cho **48 probe** bão hòa 30 gói/ms. Thử thêm **8 bản bypass** instrumentation. Tổng 104 process và 1.194.668 dòng thực tế, cùng ns-3.47 revision e2c9e30c6ebdfd534aa7e30f6324b5674d138b9f. [Cấu hình](config.json) · [Thiết kế](DESIGN.md) · [Manifest](manifest.json)

Trace dây chuyền gắn application sequence ở SAP PDCP→RLC UM của eNB. Một byte tag bao toàn bộ 530 byte PDCP PDU để khớp cả khi RLC phân mảnh hoặc ghép nhiều SDU. Tap ghi byte từng SDU lần đầu đi RLC→MAC, kích thước RLC PDU, header, BSR và grant TBS theo RNTI. Tap ở UE ghi reassembly ngay trước khi chuyển lên PDCP. Điểm reassembly có cùng timestamp với UDP nhận trong panel này. Các tap nối tiếp tới SAP thật. So event gửi UDP, nhận UDP và MAC scheduling với 8 ca bypass, kết quả khớp **8/8**. Ns-3 source và shared libraries giữ nguyên.

Cohort đủ điều kiện gồm mọi packet vào RLC của UE đích trong [320,368) ms. Deadline đo từ timestamp ingress đến reassembly và đến đúng hạn được tính đạt. Phân tích ngân sách thời gian trên [320,388) ms, gồm tail cho deadline 20 ms. Tại đầu slot, backlog byte của eNB được dựng từ ingress, drop và các phần đã chuyển MAC. BSR khớp với số byte còn trong RLC cộng 2 byte trên SDU hoặc đoạn cuối còn lại, theo quy ước của RLC UM. Đếm hàng in-flight riêng.

## 2. Kết quả native LTE

- **5.664 gói** thuộc cohort regular, tất cả reassemble trong thời gian mô phỏng. **1.835/5.664** gói có fragment đi MAC ở nhiều slot. **5.664/5.664** gói reassemble ở slot muộn hơn lần chuyển cuối sang MAC. Chênh lệch theo timestamp có median **2,999999 ms**, max **9,999999 ms**.
- Ở mốc 320 ms, tổng trên 48 ca là **61** packet còn byte trong TX buffer của eNB và **109** packet đã chuyển hết byte sang MAC nhưng chưa reassemble. Cả **48/48** ca có ít nhất một packet in-flight. Cận backlog lấy ở TX buffer bỏ qua phần work đã rời ranh giới này nhưng chưa hoàn tất qua radio.
- Có **2.844/3.264** slot regular với byte đang chờ ở eNB ngay đầu slot. Trong toàn bộ cửa sổ regular có **49** slot vừa có data ở TX buffer đầu slot vừa có TBS dương nhưng UE không reassemble gói nào. Ngược lại, **52** slot có UE reassemble mà không ghi TBS cho UE cùng slot.
- Tất cả 48 probe có backlog đầu slot tại mọi tick trong cửa sổ đo. Grant vector 68 slot đổi khi thay demand ở **24/48** cặp regular–probe, chia đều **12/24** ở RR và PF. Do scheduler có thể cấp TBS khác khi demand đổi, kết quả probe bão hòa chưa định danh được service khả dụng của ca regular.
- **275.520** báo cáo BSR khớp byte reconstruction ở regular và probe. Kiểm bảo toàn byte bao gồm phần còn chờ và gói buffer drop. Probe cố tình được phép đầy buffer. Khoảng 93% arrival trong cohort probe bị drop (**63.008/67.680**), nên các nhãn deadline dưới đây đọc từ regular.

## 3. Can thiệp vào cách đọc grant

Trong bảng, “duyệt sai” nghĩa là mô hình FIFO nhận lịch service thay thế, biết realized arrivals và backlog, cho tỷ lệ trễ không quá 5%, còn label theo packet thật vượt 5%. Dòng TBS tại cùng slot dùng số gói floor(TBS/530) và q0 TX buffer, một cách sử dụng grant trực tiếp để kiểm phản ví dụ. Hai cách có delay dịch TBS tiến thêm 3 ms, theo median hậu kiểm, và cho q0 gồm packet in-flight. Cột trừ header dùng cả số byte header RLC đã quan sát. Không có calibration trong phép chẩn đoán này.

| Deadline | Compliant | Noncompliant | TBS cùng slot, duyệt sai | TBS dịch 3 ms, duyệt sai | Trừ header RLC rồi dịch, duyệt sai |
|---:|---:|---:|---:|---:|---:|
| 8 ms | 0 | 48 | 14 | 12 | 12 |
| 12 ms | 21 | 27 | 2 | 2 | 2 |
| 20 ms | 23 | 25 | 1 | 1 | 1 |

Tại 12 ms, TBS cùng slot duyệt đủ 21 ca compliant nhưng sai ở hai ca. Dùng deadline từ lúc UDP gửi trên cùng cohort chỉ có 16 ca compliant, với 2.941 gói muộn so với 2.859 khi đo từ RLC ingress. Vị trí bắt đầu đo làm đổi nhãn ngay cả khi giữ cùng packet ID và ngưỡng.

Dùng số reassembly thực cùng trace làm s(i) có thể tái lập đúng **144/144** số gói trễ trong các ca regular và ba deadline. Đây là replay cùng episode sau khi kết quả đã xảy ra. Do cách tạo s(i) dùng số gói đến ở đầu ra, nó vừa mang mục tiêu chấm vừa phụ thuộc hàng đợi đã chạy. Vì vậy phép thử này chỉ kiểm nhãn và dòng events. TBS cộng delay hay trừ overhead chưa mô tả được lượng phục vụ tại slot khi phản hồi HARQ, phần gói từ slot trước và scheduler thay đổi theo backlog. Một contract native hợp lệ cần định nghĩa work và completion chung, tính phần in-flight, và bảo đảm service theo cả profile backlog được cấp phép. Đánh giá full-input, compact và calibrated native còn mở khi service tại ranh giới đó chưa xác lập. [Kết quả native](summary.json) · [Thử delay và header](mapping_diagnostic.json)

## 4. Fixture packet FIFO cùng capacity ngoại sinh

C++ chạy ns-3::Simulator với DropTailQueue và lịch packet capacity được cấp từ ngoài. Mỗi slot log offered capacity cho cả FIFO rỗng. Chạy lại **cùng 600 ca evaluation P5** với **253.200** gói đủ điều kiện. Packet ID và timestamp từ C++ khớp độc lập **1.800/1.800** số gói trễ ở 4/8/12 ms so với P5. Ghi **6.337** slot có offered capacity dương trong khi FIFO rỗng và không có arrival, minh họa sự khác nhau giữa available service và realized departures ở mô hình này.

Ở 64 byte, 8 ms và 490 ca compliant, full-reference dùng lịch phục vụ thực biết sau ca duyệt 474, calibrated per-slot duyệt 212, block-only và block+cap đều duyệt 0. Tại 12 ms, với 550 ca compliant, các giá trị này là 544, 307, 0, 41. Không thấy duyệt sai ở fixture tại 64 byte và ba deadline. Đây là reproducibility check nhãn bằng engine sự kiện rời rạc khác, trên cùng dữ liệu P5. Phần này giữ giả định service ngoại sinh và không có vô tuyến. [Fixture kết quả](fixture/verified.json) · [Raw packet replay](fixture/packet_replay.csv)

## 5. Chạy và kiểm

- Chạy `bash build.sh`, smoke link và 104 ca bằng `python3 -B run.py`, thời gian sinh 14,47 giây local. Runner ghi hash từng trace trong manifest trước kiểm. Chạy `python3 -B audit.py`, chấm 3,55 giây, và `python3 -B check_native.py` để đọc độc lập packet ID, q0 in-flight, fragmentation, đổi grant profile và nhãn deadline.
- Chẩn đoán phép ánh xạ grant chạy `python3 -B diagnose_mapping.py` trên raw đã thấy. Fixture chạy `bash fixture/build.sh`, `python3 -B replay.py prepare`, `./fifo_fixture < input.txt > packet_replay.csv`, sau đó khóa raw và chạy `python3 -B replay.py audit` trong thư mục fixture. Lượt preflight fixture đầu chuyển nhầm checksum log vào STDIN và dừng trước ca đầu tiên. Sau đó một lỗi đọc nhầm hash input trong scorer được sửa, file packet replay giữ nguyên.
- Local build và đường mô phỏng dùng C++23/GCC. Thư mục raw chứa 104 CSV và stderr theo episode. Summary và mapping diagnostic có hash trong outputs.sha256. [C++ native](queue_audit.cc) · [Log sinh trace](run.log) · [Log đối chiếu](independent_check.log) · [Log fixture](fixture/run.log)
