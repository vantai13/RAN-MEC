**Người soạn** Claude, 10/12/2026, theo ủy quyền của tác giả. Phép tính tay dùng tham số có nguồn ở `P1_app/PARAMS_P1.md` và `P2_deploy/PARAMS_P2.md` (Codex tra). Claude đã kiểm lại trên PDF ba số then chốt: iDriving mạng 9 ms trung bình, 17 ms P99 (arXiv 2207.08930v1, đoạn phân tích Fig. 9); 5G SA tại cảng P50/P95 14,4/20,9 ms (Limani et al., EuCNC 2024, bảng RTT); tàu cao tốc handover mỗi 13,7 s và 8,6 s (Li et al., MobiCom 2019, §1). Kết luận chưa được kiểm độc lập. Codex kiểm số học ở `CHECK/`.

# Cổng 0 của hướng A

## Kết luận
**Dừng hướng A ở cổng 0.** Lối thoát ở lại site nguồn rồi chuyển dần từng người đủ trên toàn vùng tham số có nguồn, trừ chỗ mà chính độ trễ mạng cơ sở đã vượt ngân sách. Ở chỗ đó, không quyết định đặt dịch vụ nào cứu được. Tỉ lệ tải trên dung lượng dưới 1 ở mọi tốc độ link của mạng thương mại. Không có nguồn nào đo được số người cùng chuyển một cặp site trong 100 ms. Ba điều kiện dừng của skill (lối thoát đủ, tỉ lệ dưới 1, thiếu nguồn tần suất) đều xảy ra.

Dự đoán đã khóa trước (`CLAUDE_FORECAST.md`, hash 8bc42cc5) là cổng 0 đóng A với xác suất khoảng 65%. Dự đoán đúng hướng. F2 (đường vòng cùng đô thị 1–5 ms) cao hơn số đo, thực tế 0,4–1,2 ms.

## 1. Ngân sách còn lại và đường vòng
Ngân sách còn lại bằng ngân sách trừ độ trễ mạng cơ sở và thời gian xử lý. Đường vòng là RTT thêm vào khi UE ở cell của site mới mà dịch vụ vẫn ở site cũ. Theo SSC mode 1, PSA ban đầu được giữ nên đây là hành vi mặc định (TS 23.501, theo `PARAMS_P2.md` dòng 19).

| Lớp ứng dụng | Ngân sách và độ trễ cơ sở (nguồn) | Ngân sách còn lại |
|---|---|---|
| Nhận thức xe (CarMap, iDriving) | Mục tiêu 100 ms. iDriving đo đầu cuối 57 ms trung bình, 91 ms P99, mạng Wi-Fi và Ethernet | 43 ms trung bình, 9 ms P99 |
| Cùng lớp trên 5G SA | Mạng 20 ms theo phân bổ của EdgeWarp. RTT 5G SA tới edge P95 20,9 ms khi không tải nền, 37,6 ms khi có tải (cảng) | Âm ở P95. Ngân sách đã vỡ trước khi có handover |
| AR phát hiện vật (SMEC) | SLO 100 ms. Suy luận P95 15,7 ms khi không tranh GPU, 43,6 ms khi stress 60%. RTT 5G P95 20,9–37,6 ms | 63 ms (thuận lợi), khoảng 19 ms (xấu nhất: 100 − 37,6 − 43,6) |
| XR render qua mạng, game đám mây | TS 22.261 cho rendering 5 ms UL cộng DL trong 5GS. TR 38.838 PDB DL 10 hoặc 15 ms. RTT 5G cơ sở 10–21 ms | Âm. Lớp này cần ATW cục bộ (TR 26.928, 50–60 ms khi có ATW) và không di trú phiên theo người dùng |

| Đường vòng | Giá trị có nguồn |
|---|---|
| Hai site cùng đô thị | RTT 0,396–1,167 ms (Equinix, Atlanta), cộng khoảng 0,1 ms xử lý GTP (Fondo et al.) |
| Hai site cách 200 km | 2 ms RTT chỉ tính lan truyền (mô hình V2X, tốc độ quang 200.000 km/s) |
| Liên thành phố 943,6 km | 15,1 ms RTT nhỏ nhất đo được (Bozkurt et al.) |

**Đọc.**
- Với nhận thức xe, đường vòng cùng đô thị hoặc 200 km (tối đa khoảng 2 ms) nhỏ hơn 9 ms ngân sách còn lại ở P99, nên lối thoát đủ. Đường vòng 15 ms chỉ xuất hiện giữa hai thành phố cách nhau gần 1.000 km. Hai site cạnh nhau không ở xa như vậy.
- Với AR, ngay cả đường vòng 15 ms vẫn dưới 19 ms của trường hợp xấu nhất.
- Hai lớp XR và game có ngân sách mạng nhỏ hơn RTT cơ sở. Chỗ hỏng nằm ở radio và lõi, không ở chỗ đặt dịch vụ.

## 2. Tỉ lệ tải trên dung lượng trong 100 ms báo trước
Dung lượng chở được trong L = 100 ms là C × L / 8. Ở 1 Gb/s là 12,5 MB, 1,62 Gb/s là 20,3 MB, 10 Gb/s là 125 MB, 25 Gb/s là 312,5 MB.

| K người, state S | 1 Gb/s | 1,62 Gb/s | 10 Gb/s | 25 Gb/s |
|---|---|---|---|---|
| K = 1, 5,4 MB (CarMap lớn nhất, EdgeWarp Bảng 4) | 0,43 | 0,27 | 0,04 | 0,02 |
| K = 6, 5,4 MB (mỗi làn một xe, 3 làn mỗi chiều) | 2,59 | 1,60 | 0,26 | 0,10 |
| K = 6, 3,1 MB (phần động 57,3% sau đồng bộ trước) | 1,49 | 0,92 | 0,15 | 0,06 |
| K = 40, 3 MB (cả toa, không có nguồn cho ứng dụng) | 9,6 | 5,9 | 0,96 | 0,38 |

- 1 Gb/s và 1,62 Gb/s là giá trị testbed (MOSE, EdgeWarp). Cổng router cell site thương mại là 10/25 GbE (Ciena), backhaul 25 Gb/s (du), router đến 100 Gb/s (Vodafone). Phần dung lượng thật sự còn rảnh cho di trú chưa có nguồn.
- Số xe: năng lực làn đường cao tốc 2.400 xe quy đổi mỗi giờ mỗi làn, tức 0,0667 xe mỗi 100 ms mỗi làn. Với 6 làn ở mức năng lực, trung bình 0,4 xe qua một mặt cắt mỗi 100 ms. Theo phân phối Poisson, xác suất có từ 5 xe trở lên khoảng 6 × 10⁻⁵, và mức K = 6 gần như không xảy ra.
- Tàu: người dùng sau gateway Wi-Fi có trung vị 30–43 người hoạt động mỗi giây, tối đa 98. Không có nguồn cho số người chạy ứng dụng tương tác nặng. Ứng dụng hợp lý trên tàu là AR, mà AR có ngân sách còn lại lớn nên ở lại vẫn đủ.

**Đọc.** Tỉ lệ vượt 1 chỉ ở tốc độ link của testbed và với số người không có nguồn. Ở link thương mại, tỉ lệ dưới 1 trong mọi hàng có nguồn. Nhóm 40 người ở 10 Gb/s cho 0,96, sát 1, nhưng nhóm này không có nguồn và có lối thoát ở lại.

## 3. Tần suất
- Không có nguồn mở nào báo số UE cùng chuyển một cặp cell hoặc một cặp site trong 100 ms, kể cả tàu, xe buýt hay đám đông rời sân vận động.
- Một dataset có độ phân giải 1 ms tồn tại nhưng đóng (*Through the Telco Lens*, `PARAMS_P2.md` dòng 52).
- Tàu cao tốc handover mỗi 8,6–13,7 s, nhưng đó là tần suất cho một UE, không phải kích thước nhóm.

## 4. Lối thoát ở lại rồi chuyển dần
Khi ở lại đủ, không còn hạn chót cho việc di trú. Có thể chuyển từng người sau handover theo thứ tự bất kỳ, nên đợt dồn trên link và trên GPU đích biến mất. Ví dụ 40 người × 3 MB ở 1 Gb/s cần 0,96 s. Thời gian ở trong vùng của một site là hàng chục giây trở lên nếu mỗi site edge phủ nhiều cell (giả định, chưa có nguồn), vì riêng một cell của tàu 300 km/h đã giữ UE khoảng 13,7 s. Chi phí là vài ms đường vòng trong khoảng một giây. Lối thoát này cũng tránh tranh GPU đích, vì người ở lại vẫn dùng GPU nguồn.

## 5. Góc còn lại và vì sao không theo đuổi
Hướng A chỉ còn sống khi cùng lúc có năm điều kiện:
- ngân sách còn lại nhỏ hơn đường vòng (tức site rất xa nhau, hoặc nhà mạng không có đường ngang giữa các site);
- link chỉ cỡ 1 Gb/s;
- nhóm cùng chuyển từ 5 người trở lên;
- state khó tái tạo cỡ vài MB;
- GPU đích gần đầy.

Không điều kiện nào có nguồn cho thấy chúng đi cùng nhau. Gemini (phản biện độc lập, `G_gemini/GEMINI_GATE0.md`) chỉ ra một mâu thuẫn cấu trúc. Site gần nhau có đường vòng nhỏ, còn site xa nhau thường là PoP vùng có link lớn. Claude đồng ý với lập luận này, nhưng các số Gemini đưa ra chưa được kiểm và không được dùng ở trên.

## Hạn chế của phép tính
1. Ngân sách 20 ms của EdgeWarp cho CarMap chưa xác định là một chiều hay hai chiều.
2. Dung lượng còn rảnh trên link giữa các site thương mại chưa có nguồn.
3. Độ trễ thật khi N3 đi từ gNB mới về UPF cũ trong mạng thương mại chưa đo được. Dùng DCI và lan truyền làm cận dưới.
4. Kích thước nhóm cùng chuyển chưa có nguồn. Đây là lý do dừng, không phải bằng chứng là nhóm nhỏ.
