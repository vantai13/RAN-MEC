# R1B · Nhật ký thử nghiệm

Giờ trên máy từ log thực thi. Mỗi dòng ghi phạm vi đã chạy và việc tiếp theo.

| Thời điểm | Thử | Kết quả | Tiếp theo |
|---|---|---|---|
| 08/12 21:16 | Copy p3m, tests, runs và các script screen M10, chạy pytest trước sửa | 39/74 qua, 35/74 lỗi vì root dữ liệu tương đối của bản copy | Khai báo P3M_WORKSPACE trỏ read-only sang M10 |
| 08/12 21:17 | pytest tại bản sao với đúng root dữ liệu | 74/74 qua trong 53,31 s | Tách deadline scoring và scheduling |
| 08/12 21:18 | Pilot premise EDF-drop G4 long-hold, tải 1,1, 4 rival XR, UMi, seed 49000, đủ 4 offset | 2,075 CPU-s/đơn vị, 2,601 s wall cho 1 design × 1 seed × 4 offset | Chạy premise đầy đủ 100 design × 10 seed, 3 worker |
| 08/12 21:23 | Lượt premise đầu dừng khi hết quota | Log báo 300/1.000 đơn vị. Giữ nguyên `results/premise_full.csv` | Theo dõi lượt do Claude khởi động lại |
| 08/12 21:24 | Claude restarted after Codex quota | Cùng lệnh, 3 worker, ghi vào `results/premise_full_run2.csv` và `.log` | Chờ mã `exit=` rồi phân tích theo generator |
| 08/12 21:40 | Chấm premise S0 và S2 EDF-drop ở tải 0,9 và 1,1 | exit=0, 1.000/1.000 design–seed, 16.000 dòng, đủ 800 cell. Trong 170 loss cell, gain ≥0,5 ở G1 1/1, G3 0/88, G4 16/17, G6 21/64. Gain trung bình ở 100/200 ms lần lượt G1 0,633/1,246, G3 −0,266/−0,391, G4 0,118/0,127, G6 0,353/0,792 frame/cutover | Tune đối chứng S0/S0w, thử S1, S3, S4 và hai reformulation |
| 08/12 21:45 | Fit, tune, explore và oracle pilot theo 6 design UMi, tải 1,1, 4 rival | 4/4 lệnh exit 0. CPU-s lần lượt 35,885; 395,944; 72,405; 68,047. 8/8 loss cell G6 đạt ngưỡng ở pilot một seed, dùng để kiểm pipeline | Dùng lưới local compact, lập RUNPLAN cho lưới đầy đủ |
| 08/12 21:47 | Toàn bộ pytest bản sao và 9 test mixed-clock/gate/hold và reformulation | 83/83 pass trong 74,00 s | Fit train theo 2 anchor mỗi generator và 10 seed |
| 08/12 21:48 | Fit S0/S2 trên cùng 10 cấu hình scheduler | 60/60 cặp design và train seed, 2.400 dòng, 213,149 CPU-s và 73,250 s wall | Tune c_CN, stale-edge, window, gate và early hold trên cặp train đã giữ |
| 08/12 21:48 | Rescore premise và dự đoán theo tải và số đối thủ | 8.000/8.000 cặp đầu vào đủ. 0/8 CI tăng tải nằm hoàn toàn trên 0, 0/8 CI tăng số rival nằm hoàn toàn trên 0 | Kiểm lại dự đoán với tune và các ô đối chứng G2/G5 |
| 08/12 21:50 | Kiểm độc lập premise, định nghĩa clock, điều kiện gate/hold và oracle pilot | 38/170 loss cell premise vượt 0,5. Oracle pilot 0/980 vi phạm bound. Review lưu ý mục tiêu fit chính là số frame đúng hạn lúc cutover và cần chấm frontier tại số rival đạt thực tế | Chấm envelope nội suy của các điểm baseline đã chạy, thêm sensitivity khi tune theo loss |
| 08/12 21:57 | Tune local compact của S0, S0w, S1–S4, RC0, RC2 và RG | 60/60 cặp train, 31.520 dòng, 1.420,988 CPU-s và 482,895 s wall | Chấm oracle hai seed và chạy explore 24 design × 10 seed |
| 08/12 21:58 | Oracle release-clock ở 6 design UMi tải 1,1, 4 rival và 2 seed explore | 12/12 cặp design và seed, exit 0, 42,794 CPU-s và 15,486 s wall | Xác minh cận theo từng dòng từ CSV oracle |
| 08/12 22:08 | Explore compact, ba mục tiêu chọn policy, hai cửa sổ và bốn CN cộng CN đã tune | 240/240 cặp design và seed, 59.400 dòng, 1.972,739 CPU-s, 670,624 s wall, exit 0 | Chấm CSV và đối chiếu frontier |
| 08/12 22:09 | Chấm explore và sửa trường tải trống khi capacity bằng 0 | Lượt đầu exit 1, lượt lại exit 0. Giữ 14/240 cặp có trường tải không xác định trong các phép chấm loss và CI | Đối chiếu độc lập raw và lựa chọn policy |
| 08/12 22:10 | Pytest toàn bộ bản sao và scorer | 85/85 đạt trong 49,17 s | Chạy lại explore với thứ tự ưu tiên loss trên đúng thiết kế và seed |
| 08/12 22:12 | Rescore độc lập explore, sửa đồng hạng frontier và chạy test mục tiêu | 59.400 hàng và 1.470 lựa chọn train khớp. Giữ nguyên verdict, phân tách 9/46 điểm so được trong dải rival và 9/46 điểm chỉ trội ngoài dải ở CN cố định | Chốt sau sensitivity theo loss |
| 08/12 22:18 | Sensitivity đổi thứ tự tune sang loss dưới sàn rival, giữ nguyên seed | 240/240 cặp, 19.800 dòng, 1.375,120 CPU-s, 467,588 s wall. Đạt trực tiếp 12/50 ở CN cố định, 2/10 ở CN đã tune. Cả hai witness G6 200 ms giữ nguyên gain | Chốt REFORM cho S4 ở G6 hold dài |
