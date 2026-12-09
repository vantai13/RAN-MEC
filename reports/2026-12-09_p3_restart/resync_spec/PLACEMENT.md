# Vị trí ReSync và CSM trong baseline ladder

## Vị trí theo năm và theo điều kiện triển khai

| Arm hoặc nhánh | Thứ tự theo năm | Điều kiện và vai trò trong ladder |
| --- | --- | --- |
| Không migration, reactive stop-and-copy, iterative pre-copy | L0, L1, L2 theo brief L_LADDER | Mốc chức năng của model. L0 giữ nguồn sau HO và trả chi phí đường vòng. L1 chuyển toàn state tại HO. L2 dùng vòng copy dirty-page và terminal freeze. |
| CSM | IEEE TMC tháng 6/2024, lên mạng tháng 11/2023 | Đặt trước MOSE và EdgeWarp theo thời gian. Theo điều kiện triển khai, dùng nhánh riêng cho ứng dụng rendering có logic server, PDU mới/cũ song song, hai renderer và selector UE. CSM tr. 7084, §III, Hình 7 và §VI, tr. 7089–7091 và 7094–7095. [CSM](https://doi.org/10.1109/TMC.2023.3331773) |
| MOSE | IEEE TNSM tháng 10/2025 | L3 giữ vai trò chọn cấu hình di trú container theo KPI, profiling state, dirty rate, thời hạn và băng thông. MOSE coi scheduler quyết định thời điểm khởi tạo là phần ngoài phạm vi. §IV-B/C, Hình 4–5, tr. 4830–4832. [MOSE](https://doi.org/10.1109/TNSM.2025.3579051) |
| EdgeWarp | ACM/IEEE SEC tháng 12/2025 | L4 chủ động đồng bộ theo key dựa trên hint và dọn residual lúc HO. Cần data store sửa theo key và nguồn hint. Arm ladder chuyển static trước là xấp xỉ của bước sync nền theo thứ tự update rate. EdgeWarp tr. 1, §4.3–4.4, Bảng 2 và §6.4, Bảng 4–5. [EdgeWarp](https://doi.org/10.1145/3769102.3770610) |
| ReSync | IEEE TMC tháng 11/2026, lên mạng tháng 7/2026 | L5 đặt sau EdgeWarp, trước oracle. Cần checkpoint có thể restore, input UE quan sát/replay được và việc replay đủ để tái tạo state. Coordinator chọn START từ A3 dự báo và nhận sự kiện HO/đổi kết nối thực. ReSync tr. 21044, §III-A–E và §VI, tr. 21047–21051 và 21057–21058. [ReSync](https://doi.org/10.1109/TMC.2026.3716750) |
| Oracle | Mốc nội bộ sau các arm | Bao phủ các plan khả thi của những arm được so, giữ cùng cách chấm frame và cùng cổng tài nguyên. |

## Khuyến nghị dùng trong so sánh

**ReSync nên là L5 trong so sánh chính** trên profile replay được có input rate, input bytes và năng lực replay được khai báo. Dùng trace radio, episode seed, chính sách RAN, băng thông và điều kiện sai đích chung. Nếu dùng hint chung để cô lập cơ chế copy/replay, ghi `ReSync-slot` và công bố lead đã dùng. Chạy nhánh coordinator theo Algorithm 1 như sensitivity khi có cửa sổ đo và bảng thời gian đến ready. Nếu workload hiện chỉ có dirty-page rate, chạy `ReSync-slot` ở panel sensitivity với các giả định input công khai và giữ L5 chưa đủ dữ liệu cho panel chính. Phải tính cả freeze tại checkpoint, tail replay sau HO và byte sai đích. Căn cứ ReSync §III-A–E, §V-A/D và §VI, tr. 21047–21053 và 21056–21058. [ReSync](https://doi.org/10.1109/TMC.2026.3716750).

**CSM nên là sensitivity riêng** cho workload có hai renderer tái tạo được từ logic cloud, PDU hoặc đường tương đương song song và một budget compute/radio chung. Tách thời gian chờ cloud/PDU/SSIM khỏi gián đoạn vài ms lúc đổi luồng. Tính byte cloud, byte video phụ, CPU/GPU và hold time của cả hai renderer. Nếu chỉ có mô hình byte state và một luồng UE thì `CSM-slot` với switch 5–14 ms là điểm sensitivity lạc quan có điều kiện. Đưa vào panel chính chỉ khi cùng workload và điều kiện cấp tài nguyên hỗ trợ đúng các capability đó. Căn cứ CSM §III-A–C, §V-B/D/F và §VI, tr. 7089–7095. [CSM](https://doi.org/10.1109/TMC.2023.3331773).

**Diễn giải cho oracle và metric.** Oracle hiện lấy `ep.plan()` trên grid thời gian và residual dirty pages. Chèn kết quả plan thật của mỗi arm vào tập ứng viên có cùng engine chấm và cùng ràng buộc radio. Break sớm ReSync và traffic phụ CSM phải đi qua cùng scorer. Nếu oracle chỉ cho phép no-RLF hoặc một cơ chế copy, phạm vi cận chỉ gồm tập khả thi tương ứng. Báo cả deadline miss và payload/compute bổ sung, vì downtime công bố ở ReSync §V-B/C, CSM §V-B/F và EdgeWarp §6.4 đo trên các cửa sổ khác nhau. [ReSync](https://doi.org/10.1109/TMC.2026.3716750), [CSM](https://doi.org/10.1109/TMC.2023.3331773), [EdgeWarp](https://doi.org/10.1145/3769102.3770610).

[Đặc tả ReSync](RESYNC_SPEC.md) · [Đặc tả CSM](CSM_SPEC.md) · [Nhật ký truy vấn](SEARCH_LOG.md)

Điểm tích hợp đọc được tại thời điểm bàn giao là `resync_plan(ep, knobs)` trong [ladder.py](../ladder/code/p3m/ladder.py#L76), hiện là stub L5. `radio_plan()` hiện xuất một `Plan` với một break.
