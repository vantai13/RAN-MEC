**Người soạn** Claude, 10/12/2026, theo ủy quyền của tác giả. Phép tính tay dùng tham số có nguồn ở `P1_app/PARAMS_P1.md` và `P2_deploy/PARAMS_P2.md` (Codex tra). Claude đã kiểm lại trên PDF ba số then chốt: iDriving mạng 9 ms trung bình, 17 ms P99 (arXiv 2207.08930v1, đoạn phân tích Fig. 9); 5G SA tại cảng P50/P95 14,4/20,9 ms (Limani et al., EuCNC 2024, bảng RTT); tàu cao tốc handover mỗi 13,7 s và 8,6 s (Li et al., MobiCom 2019, §1). Codex đã kiểm độc lập (`CHECK/CHECK_GATE0.md`): số học khớp, năm chỗ diễn giải quá mạnh đã sửa theo mục Đính chính. Bản trước khi sửa giữ ở `CHECK/GATE0_before_check.md`.

# Cổng 0 của hướng A

## Kết luận
**Dừng hướng A ở cổng 0, như một quyết định sàng lọc.** Hồ sơ không xác nhận được một ca triển khai cần giải.
- Lối thoát ở lại site nguồn rồi chuyển dần đủ theo các số đại diện có nguồn (đường vòng cùng đô thị khoảng 0,5–1,3 ms so với ngân sách còn lại vài ms trở lên). Nhưng chưa có phép đo ghép cặp độ trễ tới site cũ so với site mới sau cùng một handover.
- Tỉ lệ tải trên dung lượng dưới 1 ở link 10–25 Gb/s nếu di trú được dùng gần trọn tốc độ link. Dung lượng còn rảnh thật chưa có nguồn.
- Số người cùng chuyển một cặp site trong 100 ms chưa tìm thấy trong các nguồn đã kiểm.

Như vậy cả ba câu của cổng 0 đều không ủng hộ hướng A, dù hai câu đầu là đọc trên số đại diện chứ chưa phải đo trong mạng thương mại. Điều kiện mở lại nằm ở cuối file.

Dự đoán đã khóa trước (`CLAUDE_FORECAST.md`, hash 8bc42cc5) là cổng 0 đóng A với xác suất khoảng 65%. Dự đoán đúng hướng. F2 (đường vòng cùng đô thị 1–5 ms) cao hơn số đo, thực tế 0,4–1,2 ms.

## 1. Ngân sách còn lại và đường vòng
Ngân sách còn lại bằng ngân sách trừ độ trễ mạng cơ sở và thời gian xử lý. Đường vòng là RTT thêm vào khi UE ở cell của site mới mà dịch vụ vẫn ở site cũ. SSC mode 1 giữ UPF làm PSA ban đầu (TS 23.501 §5.6.9.2.1), nhưng chuẩn không quy định ứng dụng ở lại site cũ. Việc ở lại là một lựa chọn của bên điều phối edge.

| Lớp ứng dụng | Ngân sách và độ trễ cơ sở (nguồn) | Ngân sách còn lại |
|---|---|---|
| Nhận thức xe (CarMap, iDriving) | Mục tiêu 100 ms. iDriving đo đầu cuối 57 ms trung bình, 91 ms P99, mạng Wi-Fi và Ethernet | 43 ms trung bình, 9 ms P99 |
| Cùng lớp trên 5G SA | Mạng 20 ms theo phân bổ của EdgeWarp. RTT 5G SA tới edge P95 20,9 ms khi không tải nền, 37,6 ms khi có tải (cảng) | Âm ở P95. Ngân sách đã vỡ trước khi có handover |
| AR phát hiện vật (SMEC) | SLO 100 ms. Suy luận P95 15,7 ms khi không tranh GPU, 43,6 ms khi stress 60%. RTT 5G P95 20,9–37,6 ms | 63 ms (thuận lợi), khoảng 19 ms (minh họa xấu: 100 − 37,6 − 43,6; cộng hai P95 từ hai phép thử khác nhau không cho P95 đầu cuối) |
| XR render qua mạng, game đám mây | TS 22.261 cho rendering 5 ms UL cộng DL trong 5GS. TR 38.838 PDB DL 10 hoặc 15 ms. RTT 5G cơ sở 10–21 ms | Âm nếu coi các đồng hồ tương thích (PDB là một chiều gNB → UE, RTT là hai chiều). TR 26.928 mô tả cấu hình có ATW cục bộ, 50–60 ms. Di trú phiên render vẫn có thử nghiệm (CSM, Snake và Minetest) |

| Đường vòng | Giá trị có nguồn |
|---|---|
| Hai site cùng đô thị | RTT 0,396–1,167 ms (Equinix, Atlanta), cộng khoảng 0,1 ms xử lý GTP (Fondo et al.) |
| Hai site cách 200 km | 2 ms RTT chỉ tính lan truyền (mô hình V2X, tốc độ quang 200.000 km/s) |
| Liên thành phố 943,6 km | 15,1 ms RTT nhỏ nhất đo được (Bozkurt et al.) |

**Đọc.**
- Với nhận thức xe, đường vòng cùng đô thị hoặc 200 km (tối đa khoảng 2 ms) nhỏ hơn 9 ms ngân sách còn lại ở P99, nên lối thoát đủ. Đường vòng 15 ms chỉ xuất hiện giữa hai thành phố cách nhau gần 1.000 km. Hai site cạnh nhau không ở xa như vậy.
- Với AR, ngay cả đường vòng 15 ms vẫn dưới 19 ms của trường hợp xấu nhất.
- Hai lớp XR và game có ngân sách mạng nhỏ hơn RTT cơ sở theo các số trên. Theo nhận định của Claude, chỗ hỏng chính nằm ở radio và lõi, nhưng chưa có phép đo phân rã đường XR hay game để khẳng định.

## 2. Tỉ lệ tải trên dung lượng trong 100 ms báo trước
Dung lượng chở được trong L = 100 ms là C × L / 8. Ở 1 Gb/s là 12,5 MB, 1,62 Gb/s là 20,3 MB, 10 Gb/s là 125 MB, 25 Gb/s là 312,5 MB.

| K người, state S | 1 Gb/s | 1,62 Gb/s | 10 Gb/s | 25 Gb/s |
|---|---|---|---|---|
| K = 1, 5,4 MB (CarMap lớn nhất, EdgeWarp Bảng 4) | 0,43 | 0,27 | 0,04 | 0,02 |
| K = 6, 5,4 MB (mỗi làn một xe, 3 làn mỗi chiều) | 2,59 | 1,60 | 0,26 | 0,10 |
| K = 6, 3,1 MB (phần động 57,3% sau đồng bộ trước) | 1,49 | 0,92 | 0,15 | 0,06 |
| K = 40, 3 MB (cả toa, không có nguồn cho ứng dụng) | 9,6 | 5,9 | 0,96 | 0,38 |

- 1 Gb/s và 1,62 Gb/s là giá trị testbed (MOSE, EdgeWarp). Cổng router cell site thương mại là 10/25 GbE (Ciena), backhaul 25 Gb/s (du), router đến 100 Gb/s (Vodafone). Phần dung lượng thật sự còn rảnh cho di trú chưa có nguồn.
- Số xe: năng lực làn đường cao tốc 2.400 xe quy đổi mỗi giờ mỗi làn, tức 0,0667 xe mỗi 100 ms mỗi làn. Với 6 làn ở mức năng lực, trung bình 0,4 xe qua một mặt cắt mỗi 100 ms. Nếu giả định xe tới theo Poisson (giả định, chưa kiểm), xác suất có từ 5 xe trở lên là 6,1 × 10⁻⁵ và từ 6 xe là 4,0 × 10⁻⁶. Số xe khác số phiên ứng dụng cần di trú.
- Tàu: người dùng sau gateway Wi-Fi có trung vị 30–43 người hoạt động mỗi giây, tối đa 98. Không có nguồn cho số người chạy ứng dụng tương tác nặng. Ứng dụng hợp lý trên tàu là AR, mà AR có ngân sách còn lại lớn nên ở lại vẫn đủ.

**Đọc.** Tỉ lệ vượt 1 chỉ ở tốc độ link của testbed và với số người không có nguồn. Ở link thương mại, tỉ lệ dưới 1 trong mọi hàng có nguồn. Nhóm 40 người ở 10 Gb/s cho 0,96, sát 1, nhưng nhóm này không có nguồn và có lối thoát ở lại.

## 3. Tần suất
- Các nguồn đã kiểm không báo số UE cùng chuyển một cặp cell hoặc một cặp site trong 100 ms, kể cả tàu, xe buýt hay đám đông rời sân vận động.
- Chưa tìm thấy trong các nguồn đã kiểm. Một dataset có độ phân giải 1 ms tồn tại nhưng đóng (*Through the Telco Lens*, `PARAMS_P2.md` dòng 52).
- Tàu cao tốc handover mỗi 8,6–13,7 s, nhưng đó là tần suất cho một UE, không phải kích thước nhóm.

## 4. Lối thoát ở lại rồi chuyển dần
Khi ở lại đủ, không còn hạn chót cho việc di trú. Có thể chuyển từng người sau handover theo thứ tự bất kỳ, nên đợt dồn trên link và trên GPU đích biến mất. Ví dụ 40 người × 3 MB ở 1 Gb/s cần 0,96 s. Thời gian ở trong vùng của một site là hàng chục giây trở lên nếu mỗi site edge phủ nhiều cell (giả định, chưa có nguồn), vì riêng một cell của tàu 300 km/h đã giữ UE khoảng 13,7 s. Chi phí là vài ms đường vòng trong khoảng một giây. Lối thoát này cũng tránh tranh GPU đích, vì người ở lại vẫn dùng GPU nguồn.

## 5. Góc còn lại và vì sao không theo đuổi
Hướng A chỉ còn sống khi cùng lúc có năm điều kiện:
- ngân sách còn lại nhỏ hơn đường vòng (tức site rất xa nhau, hoặc nhà mạng không có đường ngang giữa các site);
- link còn rảnh nhỏ so với tổng state của nhóm (ở 1 Gb/s chỉ cần 3 người với 5,4 MB, vì 16,2 MB > 12,5 MB; ở 10 Gb/s cần khoảng 24 người);
- nhóm cùng chuyển đủ lớn theo điều kiện trên;
- state khó tái tạo cỡ vài MB;
- GPU đích gần đầy.

Các nguồn đã kiểm không cho thấy chúng đi cùng nhau. Đây không phải chứng minh rằng tổ hợp này không tồn tại. Gemini (phản biện độc lập, `G_gemini/GEMINI_GATE0.md`) chỉ ra một mâu thuẫn cấu trúc. Site gần nhau có đường vòng nhỏ, còn site xa nhau thường là PoP vùng có link lớn. Claude đồng ý với lập luận này, nhưng các số Gemini đưa ra chưa được kiểm và không được dùng ở trên.

## Hạn chế của phép tính
1. Ngân sách 20 ms của EdgeWarp cho CarMap chưa xác định là một chiều hay hai chiều.
2. Dung lượng còn rảnh trên link giữa các site thương mại chưa có nguồn.
3. Độ trễ thật khi N3 đi từ gNB mới về UPF cũ trong mạng thương mại chưa đo được. Dùng DCI và lan truyền làm cận dưới.
4. Kích thước nhóm cùng chuyển chưa có nguồn. Đây là lý do dừng, không phải bằng chứng là nhóm nhỏ.

## Đính chính sau kiểm độc lập (Codex, 10/12/2026)
1. "Lối thoát đủ trên toàn vùng có nguồn" được hạ thành đọc trên số đại diện. Chưa có phép đo ghép cặp đường tới site cũ so với site mới. Fezeu et al. đo chênh 20,56 ms (thành phần lõi cộng Internet) giữa Wavelength và Local Zone trong cùng vùng. Vậy nếu hai site edge không có đường nối ngang, đường vòng có thể lớn hơn nhiều so với số DCI.
2. Ở 1 Gb/s, nhóm 3 người với state 5,4 MB đã vượt dung lượng 100 ms. Điều kiện "từ 5 người" trong bản trước là sai.
3. Cộng hai P95 từ hai phép thử khác nhau không cho P95 đầu cuối, nên con số 19 ms chỉ là minh họa.
4. SSC mode 1 giữ anchor UPF nhưng không quy định nơi đặt ứng dụng.
5. "Không có nguồn mở nào" được đổi thành "chưa tìm thấy trong các nguồn đã kiểm".

## Điều kiện mở lại
Mở lại cổng 0 nếu có một trace thương mại ghi lặp lại một chế độ thỏa đồng thời ba điều sau:
- ở lại site nguồn vi phạm SLO;
- phục vụ ở site đích đạt SLO nếu state đã sẵn;
- dung lượng thật trong khoảng báo trước không chở hết state của cùng một đợt.

Ví dụ, sáu phiên mỗi phiên 5,4 MB cần 2,59 Gb/s còn rảnh trong 100 ms.
