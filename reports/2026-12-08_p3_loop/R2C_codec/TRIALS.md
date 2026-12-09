# Nhật ký thử · R2C

Doan Van Tai phụ trách. Codex thực hiện theo brief R2C.

| Giờ ICT 08/12/2026 | Thử | Kết quả | Tiếp theo |
|---|---|---|---|
| 23:09 | Test bản copy M10 đúng danh mục code | unittest discover báo 0 test; pytest chạy 74, 39 đạt, 35 lỗi thiếu path/cấu hình | Giữ log gốc, trỏ fixture về M10 chỉ đọc. |
| 23:10 | Kiểm prior theo L141/L168/L143/L173/L195/L093/L024 rồi các nguồn thích nghi và tiêu chuẩn | Chưa xác nhận KILL by prior; phân biệt PSI và PSIHI theo TS 23.501 | Mô hình G3 và discard theo PSI. |
| 23:15 | Pytest M10 copy cùng fixture gốc | 74/74 đạt trong 44,65 s | Chạy test cơ chế. |
| 23:17 | Pilot gồm UMa và n78, 4 rival, tải 1,0, 90 fps, I/P 6, RTT 60 ms | 198 episode, 49,11 s wall, 60,14 CPU-s | Kiểm cận chi phí và tăng tốc EDF queue view. |
| 23:17 | Test mới vòng đầu | 5/7 đạt; footer rate ledger giới hạn quá nhỏ và fixture lực cấp phát thiếu PRB | Sửa dung lượng hạch toán và fixture. |
| 23:18 | Kiểm hồi quy sau sửa | 7/7 đạt, gồm độc lập deadline, L=0, 7/114 ms và cohort invariant | Pilot lại. |
| 23:20 | Pilot lại với queue view gộp adjacent BE | 198 episode, 44,68 s wall, 57,60 CPU-s; cell nặng 44,11 CPU-s/99 episode | Tính cỡ tuning lưới nhỏ. |
| 23:22 | Tune EDF v1 trên 360 cell-seed train | 1.800 episode, 94,52 s wall và 278,47 CPU-s | Giữ như pilot phụ. |
| 23:24 | Independent review và dừng premise train v1 | Review xác nhận B0+PSI và B3+PSI đi sai nhánh. Dừng 154/710 cell-seed đã flush, CSV partial giữ nguyên. Cửa sổ 114+W ms còn thiếu refresh K=12 | Sửa phân loại arm, mở cả hai cửa sổ theo max thời gian chuyển đổi. |
| 23:25 | Pytest sau sửa dispatch và cửa sổ | 7/7 đạt, gồm assert B3+PSI vẫn mất 114 ms và cửa sổ dài qua 12 chu kỳ frame | Pilot lại hai cell nặng. |
| 23:26 | Pilot v2 có shared control và OR trên menu | 200 episode, 43,04 s wall và 58,37 CPU-s | Tune lại EDF theo cửa sổ v2. |
| 23:28 | Tune EDF v2 trên 36 RF cell × 10 seed × 5 weight | 1.800 episode, 122,00 s wall, 358,96 CPU-s | Run premise train v2 trên 71/972 physical cell. |
| 23:31 | Đối chiếu CSV pilot v2 với invariant | 404/404 dòng đúng cohort/cận. B3 và B3+PSI cùng 114 ms và 5.410.400 B. UMa W100 B0 met 24/28, usable 4/28. n78 W100 B0 28/28 ở cả hai chỉ số | Giữ pilot chỉ để kiểm cơ chế. |
| 23:33 | Khóa design method local trước khi đọc held-out premise | 18 physical cell từ 71, hai RF condition mỗi profile × tải, phủ 2 cadence và 2 loại rival. Nếu dự toán bước method quá 20 phút thì dùng method-core 9 physical cell. | M1 mean, reform p25, reform grant share và cặp PSI cùng triplet. |
| 23:34 | Premise train v2 gặp assert ở phần bù bitrate | 290/710 cặp hoàn chỉnh, 8.120 dòng đã flush. Ca kế là UMa tải 0,7, bốn rival, 60 fps, I/P 6, GoP60, RTT 10 ms, seed 18000. Giới hạn 128 frame hạch toán quá thấp với số I-frame phục hồi thực tế. | Giữ dữ liệu gốc. Dùng 256 frame hạch toán, không đổi quyết định encode hoặc cấp phát đã ghi. |
| 23:35 | Pytest v3 và khôi phục train | 7/7 test đạt, CLI tái sử dụng 290/710 cặp v2 đã đủ 14 arm × 2 W. Các trường trước trigger chỉ có ở phần raw mới, tuning dùng usable/rival/chi phí. | Chạy nốt train và toàn bộ held-out bước premise bằng schema mới. |
| 23:42 | Premise train v3 hoàn tất | 710/710 cặp, 9.940 episode, 1.875,13 CPU-s gồm phần khôi phục. Kiểm 8.120/8.120 dòng chuyển từ v2 khớp ngoài footer. | Held-out với seed 28000–28009. |
| 23:48 | Premise test v3 và kiểm raw | 5.690 episode, 414,71 s wall. 32/134 ô khả thi dưới ngưỡng ΔL. 89/134 loss cell gần OR theo menu, 0/134 gần cận ngoài. Không kích hoạt KILL premise. | Chạy method-local. |
| 23:49 | Bắt đầu method-local | Timing của 180 cặp tương ứng dự báo 2.784,65 CPU-s và 1.074,08 s wall, gồm hệ số overhead. 82 cấu hình/cặp train, 18 physical cell cố định. | Train M1/M2, baseline PSI và hai reform. |
