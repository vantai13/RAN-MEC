# R2B · Nhật ký thử nghiệm

Mỗi dòng ghi giờ máy ICT theo log hoặc thứ tự thực hiện nếu bước đọc không có đồng hồ riêng.

| Thời điểm | Đã thử | Kết quả | Bước tiếp |
|---|---|---|---|
| 23:09 | Sao chép code M10, chạy pytest trước khi sửa | 39 đạt, 35 lỗi do thiếu cấu hình/đường dẫn fixture ngoài job | Nạp input gốc chỉ đọc qua `P3M_WORKSPACE` như R1B |
| 23:09–23:12 | Đọc S1/S2/S3 và nguồn trực tiếp, tìm CSM full text | Chưa xác nhận trùng cả hai điều kiện R2B. CSM mới đọc abstract, ghi DOI | Dựng phép thử trên RAN EDF-drop |
| Trước pilot | M10 + phần G6/S4 và test từ R1B, input gốc qua env | 83/83 pytest đạt trong 45,66 s | Thêm replay, dual copies và fence |
| Pilot 1 | 3 cell, mỗi cell 1 train và 1 explore seed, có 50 MB ở 1 và 10 Gb/s | 189 slot run, 29,69 s wall. Rà soát đối chiếu cohort 150/150 dòng, 72/120 dòng phương pháp lệch overlap thực, 6/6 gain dương ở các dòng lệch overlap | Thêm lựa chọn fixed-cap ownership/dedup, manifest 1 ms, tách OR chỉ dual-exec khỏi envelope có B1 |
| Pilot 2 | 3 cell với fixed-cap mạnh hơn và readiness cv=0 cố định | 440 slot run, 99,74 s wall. CPU-s theo cell 7,62 / 25,51 / 65,79, mỗi cell 1 train và 1 explore seed | Chia local thành tranche nhỏ, lên RUNPLAN cho grid đầy đủ |
| Smoke v1 | 8 test R2B, kiểm control, oracle, fallback, dedup và causal fence | 7/8 đạt. Một assertion tự giả định có frame phát trong khoảng giữ 0 GPU-ms, seed này không có frame ở đó | Bỏ assertion ngoài yêu cầu reduction, giữ kiểm soát zero loss và test case dual-copy riêng |
| 23:28 | Chạy lại toàn bộ test pipeline sau sửa assertion | 91/91 pytest đạt trong 81,01 s | Dùng bộ test đạt để chấm tranche |
| 23:28 | Chấm trước 3 cell đã ghi checkpoint của premise core | 27/30 cặp seed attainable, 0/14.280 lần kiểm oracle đảo cận; 1/1 loss cell có OR gain <0,5 tại cả 5 ngân sách ở mỗi W | Chờ đủ cell core, giữ số preview ngoài verdict |
| 23:39 | Chấm 11 cell premise, đủ 8 cell source-anchored | 97/110 cặp seed attainable. Ở mỗi W, 4/4 loss cell source-anchored và 3/3 loss cell sensitivity đã chấm có OR gain dưới 0,5 ở cả 5 ngân sách | Hoàn tất còn lại ở core và chạy phương pháp trên cụm reviewer, hold sweep và warm sensitivity |
| 23:39 | Chỉnh đối chứng H=0 trước panel phương pháp | M1 và M2 đều đi thẳng khi H=0, không giữ sàn chờ marker ngầm. Sửa không đổi arm nào của phép thử premise trước đó | Chạy test reduction H=0 cùng test suite |
| 23:41 | Audit độc lập checkpoint 11 cell bằng phân số trên CSV | Khớp 1.100 dòng chọn baseline, 32.640 dòng cohort/control và 53.220 bất đẳng thức oracle. Gain lớn nhất source-anchored 1/3 frame ở cả hai W. Tái phân bổ witness qua seed theo trần trung bình danh nghĩa 5 GPU-ms tìm 5/9 frame ở 2 cell CV=1 nhưng fixed arm dùng trung bình 0 hoặc 1 GPU-ms | Thêm rescore mean-only rõ ngân sách thực và đưa BE vào phép kiểm fairness |
| 23:49 | Hoàn tất premise core 3 shard | 14/14 cell, 123/140 cặp seed attainable, 0/64.780 lần đảo cận oracle. 4/4 loss cell source-anchored và 5/5 loss cell sensitivity dưới 0,5 ở cả 5 ngân sách và hai W | Kiểm online và độ nhạy H/X |
| 23:50 | Reviewer full gồm M1, M2, M2q, M2e | 8/8 cell, 72/80 cặp đạt tải. Ở mỗi W, cả 4 phương án có 0/4 loss cell với CI gain dương. M2 và các reform mỗi phương án có 5/40 điểm budget × cell với CI dương, tất cả ngoài loss cell khi ghép baseline cùng ngân sách train | Đọc cùng với frontier, tiếp tục sweep H/X |
| 23:51 | Chạy lại toàn bộ M10, R1B và R2B, gồm case H=0 | 92/92 pytest đạt trong 76,23 s | Dùng test và kiểm raw độc lập để chấm cuối |
