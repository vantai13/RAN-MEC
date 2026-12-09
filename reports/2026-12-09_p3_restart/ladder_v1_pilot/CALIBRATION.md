# Hiệu chuẩn blocking time từ EdgeWarp

Ngày 09/12/2026. Doan Van Tai phụ trách nghiên cứu. Artifact do Codex thực hiện theo brief L_LADDER.

Blocking time đo từ lúc bắt đầu handover 5G tới khi hoàn tất di trú state, theo §6.4.1. Cột sai số chia cho thời gian gốc của cùng ô. Bảng dùng số 82,4 ms in trong Table 4. Phần văn bản của bài ghi 82,3 ms cho cùng hàng. [EdgeWarp, §6.4.1 và Table 4](https://doi.org/10.1145/3769102.3770610).

| Profile | Dynamic / toàn bộ | Cold gốc → mô hình (ms), sai số | EdgeWarp gốc → mô hình (ms), sai số | ±10% |
|---|---:|---:|---:|---|
| CarMap 2,3 MB | 4,1% | 82,4 → 82,60, 0,24% | 6,8 → 6,81, 0,17% | PASS |
| CarMap 4,3 MB | 47,1% | 134,2 → 132,70, 1,12% | 45,5 → 44,02, 3,25% | PASS |
| CarMap 5,4 MB | 57,3% | 158,9 → 160,26, 0,85% | 62,8 → 64,61, 2,89% | PASS |

Hàm cũ `edgewarp_calibration` dùng cùng tốc độ và overhead cho hai đường truyền. Khi thay ba cặp trung bình vào hàm cũ, overhead lần lượt xấp xỉ 3,57, −33,48 và −66,12 ms. Ngay cả lấy biên dung sai có lợi nhất ở hàng 5,4 MB, tỷ số thời gian EdgeWarp/cold tối đa là `(1,1 × 62,8)/(0,9 × 158,9) = 0,483`, dưới tỷ lệ byte còn lại 0,573. Một tốc độ và overhead chung không âm vì vậy không thể qua kiểm tra. EdgeWarp §4.4 và §6.4.1 mô tả đường sync qua Redis đã sửa, nên mô hình dùng hai đường xử lý hiệu dụng. Tốc độ là từ fit trên cả ba hàng, mỗi pha có overhead riêng và cận link chung.

Ở 1 Gb/s, cold dùng 24,985 ms cố định và 39,920 MB/s hiệu dụng. Đường EdgeWarp dùng 2,670 ms và 52,457 MB/s. Thời gian trên mỗi MB bằng thời gian tuần tự hóa trên link cộng chi phí xử lý theo byte, lần lượt 17,050 và 11,063 ms/MB ngoài link. Fit tính trung bình của 97/100 hint đúng ở lead 100 ms và 3/100 lượt fallback cold như mô tả ngay sau Table 4. Tỷ lệ theo từng lớp Fig. 9 chỉ được dùng trong ladder. Số trước làm tròn slot dùng cho kiểm Table 4, thời gian dùng trong replay làm tròn lên slot 0,5 ms.

Đây là fit 3/3 hàng trên chính dữ liệu hiệu chuẩn. Các tham số được ngoại suy sang EMP và app mô phỏng. Với EMP 0,46 MB và 100% dynamic, phiên bản static-only theo brief phải gửi toàn bộ 0,46 MB lúc handover. Chỉ riêng truyền ở 1 Gb/s đã cần 3,68 ms. Table 5 đo 0,04 ms khi dùng đồng bộ theo key của prototype. Mô hình này không tái lập hàng EMP, và không được dùng để suy ra EdgeWarp nguyên bản có downtime như profile EMP của pilot.

[Code hiệu chuẩn](code/p3m/ladder_calibration.py) · [CSV số gốc và fit](pilot/calibration.csv) · [Log tham số](pilot/calibration.log)
