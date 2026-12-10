# G0-P: lựa chọn phân tích, ghi trước khi tính đầy đủ (10/12/2026, 14:35)

Người làm là Claude, làm thay Codex vì Codex hết lượt lúc khoảng 14:06. Luật dừng đã khóa ở `../CLAUDE_FORECAST_G0.md` (sha a0df4cb3). File này chỉ cụ thể hóa cách tính, không đổi luật.

## 0. Những gì đã nhìn thấy trước khi ghi file này
- Schema của gcc, in-rtp, out-rtp, join-pkts, dcilog, notes.
- Đếm trạng thái GCC theo phiên. Kênh xuống (gcc-1, phía server) không có overuse ở bất kỳ phiên nào. Kênh lên ở T-Mobile 100 MHz có 0–10 mẫu overuse mỗi phiên. Ở Amarisoft có 50–527 mẫu.
- Một số dòng target của phiên 0419, phần khởi động.
- Chu kỳ mẫu: out-rtp khoảng 67 ms, network_controller khoảng 25 ms.
- Chưa tính sự kiện, T_app, T_net hay shadow ở phiên nào.

## 1. Dữ liệu
- Domino PDC, bốn cell, 19 phiên.
- Phân tích chính chỉ dùng phiên có join-pkts (OWD theo gói):
  - T-Mobile 15 MHz: 0416, 0417, 0418, 0422;
  - T-Mobile 100 MHz: 0419, 0423;
  - Amarisoft: 0312, 0420, 0421;
  - Mosolabs: 0426.
- Các phiên còn lại chỉ dùng trong phép nhạy với proxy trendline (mục 6).
- Luật dừng chỉ xét hai cell T-Mobile. Amarisoft và Mosolabs là cell riêng, chỉ báo cáo để so.

## 2. Gán phía và hướng
- Mỗi phiên có hai peer. Peer có SSRC (audio hoặc video trong out-rtp-k) xuất hiện trong join-pkts-up là UE, gcc-k của nó điều khiển kênh lên.
- Peer có SSRC xuất hiện trong join-pkts-down là server, gcc-k của nó điều khiển kênh xuống.
- Nếu không khớp được SSRC thì loại phiên đó khỏi phân tích chính và ghi lý do.

## 3. Chuỗi target và sự kiện
- **Target.** Dùng `pushback_target_rate_bps` của dòng `network_controller` trong gcc-k, là mức GCC giao cho phía gửi. Phép nhạy dùng `target_bitrate` của luồng video trong out-rtp-k.
- **Bỏ phần khởi động.** Bỏ 30 s đầu của mỗi chuỗi target.
- **Sự kiện bắt đầu tại t0**, khi xảy ra một trong hai điều sau:
  - mẫu đầu của một chuỗi `trendline` ở trạng thái `overusing`;
  - target giảm ít nhất 20% trong 1 s, so với giá trị lớn nhất của 1 s trước đó.
- **Gộp.** Sự kiện cách nhau dưới 1 s gộp làm một. Sự kiện mới xảy ra khi đợt trước chưa hồi phục thì gộp vào đợt trước, đợt giữ t0 và mức tham chiếu ban đầu.
- **Mức tham chiếu** là trung bình target trong 5 s trước t0.

## 4. T_app và T_net
- **T_app** là thời gian từ t0 tới lúc target lần đầu trở lại ít nhất 90% mức tham chiếu.
  - Nếu tới cuối phiên vẫn chưa trở lại thì kiểm duyệt phải tại cuối phiên. Không bỏ đợt đó.
  - Trung vị tính theo Kaplan–Meier có kiểm duyệt. Trung vị thô cũng báo kèm.
- **T_net** là thời gian từ t0 tới lúc trung vị trượt 200 ms của OWD lần đầu xuống dưới (trung vị OWD trong 10 s trước t0) + 20 ms và ở yên dưới đó ít nhất 1 s.
  - OWD lấy từ các gói video của hướng do gcc-k điều khiển.
  - Nếu OWD không vượt ngưỡng lúc t0 thì T_net bằng 0.
  - Tỉ số dùng max(T_net, 1 s) ở mẫu số. Sàn 1 s làm tỉ số nhỏ đi, tức là thiên về phía dừng.
- **Tỉ số** T_app/max(T_net, 1 s), tính theo từng đợt. Báo trung vị theo cell và theo hướng.

## 5. Căn đồng hồ
- gcc-k và out-rtp-k cùng đồng hồ máy của peer k, đơn vị ms. join-pkts dùng epoch.
- **Căn thô.** Dóng lúc `packets_sent` của video trong out-rtp-k bắt đầu tăng với gói video đầu tiên trong join-pkts.
  - Kênh lên dùng `ts_ms_ue`, thời điểm gửi tại UE.
  - Kênh xuống dùng `ts_ms_core`, thời điểm qua core, gần phía server.
- **Căn tinh.** Tương quan chéo tốc độ byte theo ô 100 ms giữa out-rtp-k (hiệu `bytes_sent`) và join-pkts, độ lệch trong khoảng ±5 s quanh mốc căn thô.
- **Kiểm.** Đỉnh tương quan dưới 0,5 thì phiên đó coi như không căn được. T_net của phiên đó chuyển sang proxy trendline và ghi rõ.

## 6. Phép nhạy (không thay luật)
- **S1, proxy trendline.** T_net là thời gian tới lúc trendline trở về `normal` và giữ ít nhất 1 s. Áp dụng cho cả 19 phiên.
- **S2, target encoder.** Thay target bằng `target_bitrate` video của out-rtp.
- **S3, ngưỡng giảm 30%** thay cho 20%.
- **S4, không gộp đợt.** Mọi sự kiện cách nhau ít nhất 1 s đều tính riêng.

## 7. Shadow
- **Mệnh đề trong luật.** Shadow là phần thời gian target dưới 90% mức tham chiếu trong khi dung lượng khả dụng ước lượng đạt ít nhất 1,5 lần target.
- **Ước lượng dung lượng từ dcilog chỉ làm nếu kịp.** Dung lượng = (bit trên PRB theo MCS gần nhất của UE) × (PRB của sóng mang trừ PRB đã cấp cho RNTI khác), theo cửa sổ 1 s. Cách này cần biết số PRB của sóng mang, mẫu TDD và giả định sniffer giải mã đủ mọi RNTI.
- Nếu không làm được hoặc giả định không đứng thì mệnh đề shadow là NOT_EVALUABLE, như luật đã ghi.
- **Proxy báo kèm, không thay luật.** shadow_proxy là tổng thời gian trong [t0 + T_net, t0 + T_app] chia cho thời lượng phiên đã bỏ 30 s đầu. Đây là thời gian mạng đã hết trễ mà ứng dụng vẫn dưới 90%. Proxy giả định dung lượng sau T_net không thấp hơn mức trước sự kiện.

## 8. Tái lập Domino §6.2
- Kiểm hai điều.
  - Có đợt nào T_app trên 30 s không, và phần nào của các đợt.
  - Có khớp được ví dụ Hình 21 (1,8 s tới 30 FPS sau khi link hồi phục) không, nếu tìm được phiên tương ứng.
- Không chỉnh tham số để khớp số của bài.

## 9. Kiểm độc lập
- Chọn ngẫu nhiên 5 đợt (seed 58000) và đọc tay các dòng thô quanh t0, T_net, T_app.
- Khi Codex trở lại thì giao chấm lại read-only bằng script riêng.
