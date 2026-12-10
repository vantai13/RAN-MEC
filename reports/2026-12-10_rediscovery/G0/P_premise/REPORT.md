# G0-P. Kiểm tiền đề H-AMP trên dữ liệu Domino (10/12/2026)

- **Người làm.** Claude làm thay Codex vì Codex hết lượt lúc khoảng 14:06. Đây là bản do AI làm, chưa có agent khác kiểm. Chưa có ý kiến tác giả.
- **Dữ liệu.** Domino-IMC-Data trên Princeton Data Commons, giấy phép CC BY 4.0. Tải từng thành viên zip bằng HTTP Range, khoảng 535 MB nén, lưu ở `~/papers/r2/rediscovery/datasets/G0P_Domino_PDC/` ngoài Git. CRC của mọi thành viên đều khớp. Hash đầu vào ở `results/run1/inputs.sha256` (165 file).
- **Lựa chọn phân tích.** Ghi trước khi tính trong `CHOICES.md` (sha 462961ea) và `CHOICES_ADDENDUM.md` (sha b336a5a2).
- **Lệnh tái lập** (từ thư mục `G0/P_premise`):
  1. `python3 -I code/analyze_amp.py <root> results/run1`
  2. `python3 -I code/capacity_dci.py <root> results/run1 results/capacity`
  3. `python3 -I code/qoe_shadow.py <root> results/run1 results/qoe`
  4. `python3 -I code/escape_coverage.py <root> results/run1 results/capacity`
  5. `python3 -I code/cell_load.py <root>`

## 1. Kết luận theo luật bỏ đã khóa
| Cell | Số đợt (phiên có OWD) | Trung vị T_app/T_net | Shadow, dung lượng DCI | Shadow, cắt 50% dung lượng | Vế nào làm bỏ |
|---|---|---|---|---|---|
| T-Mobile 15 MHz FDD | 58, trong 4 phiên, 97 phút-hướng | 24,97 | 71,4% | 49,0% | không vế nào |
| T-Mobile 100 MHz TDD | 7, trong 2 phiên, 59 phút-hướng | 0,37 | NOT_EVALUABLE | NOT_EVALUABLE | vế tỉ số |

**H-AMP không bị bỏ theo luật.** Luật chỉ bỏ khi cả hai cell trượt. Cell 15 MHz qua cả hai vế.

Có hai điều kiện đi kèm kết luận này.
- Cell 100 MHz trượt vế tỉ số. Ở cell này target thường cao gấp 2–4,5 lần mức video cần (mục 3), nên một lần rơi target gần như không ảnh hưởng người dùng.
- Vế shadow dùng dung lượng ước lượng từ PRB. Ước lượng này nghiêng về phía cao (mục 7). Ở mức cắt 50%, kênh lên còn 1,7–60% theo phiên, kênh xuống vẫn 69–88%.

## 2. Tái lập Domino §6.2
Bài viết rằng pha tăng của GCC cần hơn 30 s để về mức trước sự cố, và đường hồi nhanh chỉ chiếm khoảng 1% số bất thường. Phép tính lại không dùng mã của Domino. Định nghĩa đợt là của ta, nên đây không phải tái lập một-một.

| Cell | Số đợt | T_app > 30 s | T_app ≤ 1 s |
|---|---|---|---|
| T-Mobile 15 MHz | 59 | 28 (47%) | 13 (22%) |
| T-Mobile 100 MHz | 8 | 1 (12%) | 6 (75%) |
| Amarisoft | 34 | 8 (24%) | 10 (29%) |

Hiện tượng "hơn 30 s" tái hiện được ở khoảng một nửa số đợt của cell 15 MHz. Số "1% hồi nhanh" không tái hiện. Ta thấy 22% đợt hồi trong 1 s, phần lớn là các nhịp pushback rất ngắn. Chưa thử tái lập ví dụ Hình 21.

## 3. Phân phối chi tiết (biến thể chính, phiên có OWD)
Nguồn: `results/run1/percentiles.txt`. Các số là P25 / P50 / P75 / P90.

| Cell, hướng | n | Kiểm duyệt | T_app (s) | T_net (s) | Tỉ số |
|---|---|---|---|---|---|
| 15 MHz, xuống | 28 | 4 | 2,0 / 17,6 / 112,7 / 187,4 | 0,10 / 0,45 / 2,05 / 4,61 | 1,8 / 13,8 / 72 / 187 |
| 15 MHz, lên | 31 | 3 | 4,9 / 26,3 / 72,8 / 168,9 | 0,04 / 0,11 / 0,24 / 0,62 | 6,8 / 28,9 / 75 / 169 |
| 100 MHz, xuống | 2 | 0 | 0,41 / 0,46 / 0,50 / 0,53 | 0,01 / 0,02 / 0,02 / 0,03 | 0,4 / 0,5 / 0,5 / 0,5 |
| 100 MHz, lên | 6 | 2 | 0,13 / 0,46 / 1,7 / 167,8 | 0,02 / 0,04 / 0,24 / 0,58 | 0,1 / 0,1 / 0,8 / 201 |
| Amarisoft, lên | 34 | 3 | 0,45 / 7,0 / 24,9 / 71,7 | 0,07 / 0,63 / 1,5 / 2,0 | 0,5 / 6,0 / 20 / 39 |

- Trung vị T_app theo Kaplan–Meier, chỉ tính đợt có giảm, ở cell 15 MHz là 47,9 s.
- Tần suất là khoảng 0,6 đợt mỗi phút mỗi hướng ở 15 MHz và khoảng 0,1 ở 100 MHz.
- Kênh xuống của mọi cell không có trạng thái overuse nào. Mọi đợt kênh xuống đến từ target giảm.

**Thiệt hại cho người dùng.** Phần này là phân tích thêm sau khi đã thấy kết quả luật, nằm ngoài luật. Nguồn là `results/qoe/`.
- **Video cần bao nhiêu.** Ở các cell không bị giới hạn (100 MHz, Mosolabs, kênh xuống Amarisoft), tốc độ gửi thật bão hòa ở khoảng 2,7–2,9 Mbps cho kênh xuống và 5,6–5,7 Mbps cho kênh lên, với QP 40. QP 40 là mức sàn của bộ mã hóa trong dữ liệu này. Đây là mức nội dung cần.
- **Cell 100 MHz.** Target trung vị khoảng 12–13 Mbps, gấp 2–4,5 lần mức cần. Một lần rơi target chủ yếu chỉ cắt phần dư.
- **Cell 15 MHz.** Target thường sát hoặc dưới mức cần. QP trung vị của kênh xuống ở bốn phiên là 40, 105, 67 và 71, so với 40 ở mọi phiên 100 MHz cùng video và cùng máy. QP trung vị của kênh lên là 40, 60, 40 và 40.
- **Trong bóng hồi của kênh xuống 15 MHz,** QP thường tăng mạnh so với 5 s trước sự cố, ví dụ 45→154, 46→120, 52→109, 56→92. Có một đợt FPS gửi giảm từ 30 xuống 15,5. Trong bóng hồi của kênh lên thì QP tăng ít, điển hình 40→48.
- **Nhiễu do nội dung.** Video có cảnh thay đổi theo thời gian (độ cao khung từ 360 đến 1080), nên so trước và sau sự cố bị nhiễu bởi nội dung. Chưa căn được dòng thời gian video giữa các phiên để có đối chứng sạch.

**Dung lượng.** Nguồn là `results/capacity/`.
- Ở bốn phiên tháng 4 của cell 15 MHz, các RNTI khác chiếm 3–12% PRB, P90 theo giây là 10–32%.
- UE dùng 3–6% PRB kênh xuống. Dung lượng kênh xuống ước lượng 25–45 Mbps, gấp khoảng 10 lần mức video cần.
- Như vậy, trong phạm vi độ tin của ước lượng PRB, target kênh xuống nằm dưới mức cần không phải vì cell đầy.

## 4. Theo nguyên nhân
Chưa làm. Dữ liệu không có nhãn nguyên nhân sẵn, và chưa chạy mã phân loại của Domino.
- **Đã thấy.** Các RNTI khác dùng ít PRB ở mọi phiên 15 MHz (`results/capacity/cell_load.txt`). Như vậy tải chéo trong cell không phải nguyên nhân chính của phần lớn đợt.
- **Chưa phân biệt được.** Retransmission, chờ grant và đường WAN.

## 5. Nguồn thứ hai
Chưa làm. Hai dataset ứng viên là Lithuania uplink và IMC22 Remote Piloting.

## 6. Độ nhạy
Các số dưới đây là của cell 15 MHz, chỉ phiên có OWD, trừ khi ghi khác.

| Biến thể | Số đợt | Trung vị tỉ số | Trung vị T_app KM, đợt có giảm |
|---|---|---|---|
| Chính (target pushback, giảm 20%, gộp đợt) | 58 | 24,97 | 47,9 s |
| S2, target của encoder | 53 | 31,6 | 66,2 s |
| S3, giảm 30% | 58 | 24,97 | 47,9 s |
| S4, không gộp đợt | 473 | 2,12 (đợt có giảm 3,96) | 5,7 s |
| S1, T_net theo trendline, cả 8 phiên 15 MHz | 847 | 0,76 (đợt có giảm 1,42) | 1,5 s |

- **S4 và S1 cho thấy tỉ số không bền.**
  - Không gộp đợt thì trung vị chỉ còn 2,12, sát ngưỡng 2.
  - S1 thêm bốn phiên tháng 5 của cùng cell. Bốn phiên này có 0,1–10 đợt mỗi phút mỗi hướng với T_app trung vị 0,2–10 s. Riêng bốn phiên tháng 4 thì tỉ số S1 theo phiên vẫn là 5–115.
  - Các phiên tháng 5 có target thấp (0,36–4,6 Mbps). UE có kênh kém hơn, ví dụ phiên 0502 có kênh lên chỉ 94 bit/PRB so với 184–228 ở tháng 4, trong khi cell vẫn vắng.
- **Cell 100 MHz.** Biến thể S2 cho trung vị T_app 60 s, nhưng chỉ trên 4 đợt.
- **Kiểm tay.** 5 đợt chọn bằng seed 58000, chi tiết ở `results/handcheck_pick.txt`. Tính lại bằng awk từ dòng gcc thô khớp đúng 5/5 về mức tham chiếu, T_app và trạng thái kiểm duyệt. T_net của một đợt cũng khớp. Bốn trong năm đợt rơi vào phiên không có OWD, nên chỉ kiểm được một T_net.
- **Sửa lỗi trước khi chạy run1.** Ba lỗi đã sửa:
  - pandas lệch cột vì dấu phẩy cuối dòng (sửa bằng `index_col=False`);
  - header gcc 11 cột ở phiên 0312;
  - lấy thời gian sai trong `owd_grid`.

  Cả ba đều là lỗi đọc dữ liệu, không đổi định nghĩa nào. Sau run1 sửa thêm hai điểm:
  - nhánh biên của `t_net_trend`;
  - cờ `near_end`.

  Hai điểm này cũng không đổi định nghĩa. run1 đã chạy với mã đã sửa (`results/run1/code.sha256`).

## 7. Giới hạn
- **Đơn vị độc lập là phiên, không phải đợt.** Cell 15 MHz chỉ có 4 phiên có OWD, cell 100 MHz có 2. Tất cả là một UE, một địa điểm, trong tháng 4 và tháng 5 năm 2025, cùng một video.
- **T_net bị nhiễu bởi chính phản ứng của ứng dụng.** Khi phía gửi giảm tốc, OWD tự giảm. Vì vậy T_net nhỏ không chứng minh dung lượng đã hồi. Vế shadow với dung lượng DCI mới là vế trả lời câu này.
- **Dung lượng DCI nghiêng về phía cao.** Sniffer có thể sót DCI của RNTI khác. Kênh lên giới hạn công suất không giữ được MCS khi có thêm PRB. Kênh lên nhạy với giả định này, kênh xuống thì không.
- **Không mô phỏng GCC.** Câu "nếu probe sau khi rơi được bật thì bao nhiêu bóng hồi biến mất" mới chỉ là tính tay (`results/capacity/escape_coverage.csv`). Theo các điều kiện xấp xỉ, khoảng 57% thời gian bóng hồi của 15 MHz (2440/4267 s) rơi vào đợt mà probe có thể chạy và có dung lượng. Kênh xuống là 46% số đợt, kênh lên là 13%. Đây là ước lượng thô, chưa kiểm với mã libwebrtc.
- **Phần chưa làm theo brief.** Chưa tách theo nguyên nhân và chưa có nguồn thứ hai.
- **Phân tích ngoài luật.** Mọi phân tích QoE, dung lượng theo đợt và lối thoát đều làm sau khi đã thấy kết quả tỉ số. Chúng là phân tích thêm.

## Đính chính sau audit của Codex (10/12/2026, 19:05)
Audit độc lập ở `audit/REPORT.md` tái lập run1 khớp byte 3/3 và khớp 65/65 đợt. Audit cũng chỉ ra ba chỗ trong báo cáo này cần sửa. Nội dung phía trên giữ nguyên để làm lịch sử.
1. **Câu "kênh xuống không có overuse ở mọi cell" sai cho cell 15 MHz.** Ở cell này có 14/28 đợt kênh xuống bắt đầu từ overuse. Câu đó chỉ đúng cho các cell đã đếm trước khi dữ liệu 15 MHz tải xong.
2. **Số đợt theo hướng ở mục 3 thừa một đợt kênh lên ở mỗi cell.** Đợt thừa nằm ngoài miền OWD. Cell 100 MHz thực chất chỉ có số từ một phiên (0423).
3. **Tỉ số 24,97 phần lớn là T_app tính bằng giây.** Sàn 1 s chặn mẫu số ở 48/58 đợt. Vì vậy tỉ số không đo trực tiếp độ khuếch đại của một sự cố vô tuyến.
