**Người soạn** Claude, 10/12/2026. Lane G0-P. Output `G0/P_premise/` và dữ liệu ở `~/papers/r2/rediscovery/datasets/` (thư mục rỗng mới cho mỗi nguồn). Đọc `briefs/BRIEF_COMMON.md`, `briefs/BRIEF_G0_COMMON.md`, rồi `V1_check/DATASETS.md`.

# G0-P. Kiểm tiền đề H-AMP trên dữ liệu công khai

## Luật bỏ đã khóa trước (không được đổi)
Với mỗi lần GCC báo overuse hoặc target giảm ít nhất 20% trong 1 s (gọi là sự cố, mốc t0 là lúc bắt đầu):
- T_net là thời điểm trễ một chiều của gói về dưới trung vị 10 s trước t0 cộng 20 ms, tính từ t0.
- T_app là thời điểm target bitrate về 90% mức trung bình 5 s trước t0, tính từ t0. Nếu chưa về trước sự cố kế tiếp hoặc hết phiên thì ghi là kiểm duyệt phải (right-censored), không bỏ.
- Bóng hồi là các khoảng target dưới 90% mức trước sự cố trong khi dung lượng khả dụng ước lượng vượt target ít nhất 1,5 lần.
- **H-AMP bị bỏ nếu** trung vị T_app/T_net dưới 2, **hoặc** phần thời gian phiên nằm trong bóng hồi dưới 5%, ở **cả hai** cell T-Mobile thương mại. Nếu không ước lượng được dung lượng khả dụng, báo NOT_EVALUABLE cho vế thứ hai và chỉ áp vế thứ nhất.
Ghi rõ mọi lựa chọn chi tiết bạn phải tự đặt (ví dụ cách ghép thời gian, cách ước lượng dung lượng từ PRB và MCS), lý do, và chạy thêm một phân tích độ nhạy cho mỗi lựa chọn đó. Lựa chọn chính phải ghi trong `G0/P_premise/CHOICES.md` **trước** khi tính T_app và T_net trên toàn bộ dữ liệu.

## Việc phải làm
1. **Lấy dữ liệu Domino.** Repo GitHub `PrincetonUniversity/Domino-IMC` và bản Princeton Data Commons DOI 10.34770/wrnz-fz39. Nếu trang Princeton chặn truy cập tự động, thử API hoặc đường tải trực tiếp được công bố. Không vượt cơ chế chặn bằng cách giả trình duyệt. Nếu không lấy được thì ghi rõ và dùng phần có trong repo. Giới hạn tổng dung lượng tải 10 GB. Vượt thì dừng và báo.
2. **Tái lập một kết quả của Domino** trước mọi phân tích mới. Ưu tiên phát biểu ở §6.2 (pha tăng của GCC cần hơn 30 s để về mức trước sự cố, đường hồi nhanh chỉ ở khoảng 1% số bất thường), hoặc ví dụ Hình 21 (đường truyền hồi ở giây 2,8, video về 30 FPS ở giây 4,6). Dùng mã của Domino nếu có, ghi số của bài, số tính lại và chênh lệch.
3. **Áp luật bỏ** theo từng cell (T-Mobile FDD 15 MHz, T-Mobile TDD 100 MHz, hai cell riêng Amarisoft và Mosolabs báo riêng), theo hướng UL và DL nếu có. Báo số sự cố, phân phối T_app, T_net, T_app/T_net (P25, P50, P75, P90), số ca kiểm duyệt phải, phần thời gian bóng hồi, và kết luận theo luật.
4. **Tách theo nguyên nhân** nếu dữ liệu có nhãn hoặc tái tạo được nhãn của Domino (retransmission, cross-traffic, kênh xấu, RRC).
5. **Nguồn thứ hai nếu kịp.** Dataset uplink 4G/5G Lithuania (IEEE Access 2025, DOI 10.1109/ACCESS.2025.3554340, CSV tổng hợp có VMAF và KPI RAN theo giây) hoặc IMC22 Remote Piloting (có bảng `gcc` với target và state, `fps`, `handovers`). Tính đại lượng gần nhất với T_app/T_net và bóng hồi có thể tính được, ghi rõ khác biệt định nghĩa.
6. Script ở `G0/P_premise/code/`, kết quả ở `G0/P_premise/results/`, chạy được lại bằng một lệnh ghi trong REPORT.md. Có một kiểm độc lập nhỏ (ví dụ tính lại tay 5 sự cố ngẫu nhiên với seed 58000).

## REPORT.md
Mục 1 kết luận theo luật bỏ (một bảng). Mục 2 tái lập Domino. Mục 3 phân phối chi tiết. Mục 4 theo nguyên nhân. Mục 5 nguồn thứ hai. Mục 6 độ nhạy. Mục 7 giới hạn (đơn vị độc lập là phiên hay cell, không phải sự cố).
