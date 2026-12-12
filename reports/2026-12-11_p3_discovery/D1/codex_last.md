## A. Đã thực hiện

Hoàn thành quét D1 trên 5 nguồn. Đã tái sử dụng hồ sơ SMEC L1, chuẩn hóa dữ liệu, đọc tay ít nhất 5 hàng mỗi nguồn và lập bản đồ 75.314 dòng theo điều kiện đo. Báo cáo ghi 17 hiện tượng, gồm cả các vùng ít hiệu ứng.

## B. Đã chạy và kiểm tra

Đã chạy `python3 -I -B` với `build.py`, `analyze.py`, `verify.py` và `diagnostics.py`. **9/9 test PASS**, kiểm SHA-256 đạt cho 76 đầu ra và 28 đầu vào. Test tỷ số Remote Piloting từng phát hiện sai số do trừ timestamp epoch cho khoảng dưới 1 ms. Đã sửa bằng cột duration gốc và chạy lại.

Các bước chính dùng **109,79 CPU-s**, tổng các lượt có đo thời gian là **736,78 CPU-s** trên laptop.

## C. Kết quả chính

- **SMEC AR Dallas-Busy** có **8.861/9.012 frame trượt 100 ms**. Chuỗi dài nhất là **737 frame**, tương đương **24,57 s** ở 30 FPS danh định. Trong phép đối chiếu Hình 1 của bài, Dallas và Nanjing khớp khi làm tròn, còn Seoul tính lại **46,21%** so với **47%** công bố.
- **Wheels** có tỷ số harm/HO **120,31×** chỉ khi dịch mốc radio **+100 ms**. Với clock gốc, 0/5 HO đủ điều kiện để tính tỷ số. **Remote Piloting** ghép được 30 HO với SCReAM, nhưng khoảng báo hiệu trung vị chỉ **0,252 ms** trong khi RTT lấy mẫu mỗi **200 ms**. Hai nguồn chưa xác nhận mức khuếch đại QoS do radio.
- **WebRTC Vilnius** có chênh VMAF gộp **−30,65 điểm** ở một nhóm RSRP LTE mạnh hơn. Khi xét riêng các bin có tốc độ lớn hơn 0, chênh lệch giữa hai nhóm RSRP đổi dấu.
- **Vùng ít hiệu ứng.** GPU stress nhẹ tại Nanjing tăng miss 100 ms **0,67 điểm phần trăm**, CI 95% **−2,87 đến +3,49**. Steam có **0/189** bước bitrate giảm ít nhất 30%, dù **16/192** giây có drop frame.

## D. Kết quả lưu ở đâu

- [Báo cáo](/home/vantai/brainstorm_idea/r2/reports/2026-12-11_p3_discovery/D1/REPORT.md) · [PHENOMENA.csv](/home/vantai/brainstorm_idea/r2/reports/2026-12-11_p3_discovery/D1/PHENOMENA.csv) · [Quy ước phân tích](/home/vantai/brainstorm_idea/r2/reports/2026-12-11_p3_discovery/D1/CHOICES.md)
- [Mã phân tích](/home/vantai/papers/r2/p3disc/D1/analyze.py) · [Cấu hình](/home/vantai/papers/r2/p3disc/D1/config.json) · [Raw CSV](/home/vantai/papers/r2/p3disc/D1/raw) · [Log test](/home/vantai/papers/r2/p3disc/D1/verify.log) · [SHA256SUMS](/home/vantai/papers/r2/p3disc/D1/SHA256SUMS)

## E. Kết luận

Đã xác nhận các chuỗi trượt deadline dài trong SMEC. Vị trí nút thắt ở phiên Dallas-Busy và mức khuếch đại từ radio sang ứng dụng vẫn chưa phân giải. Phép đo tiếp theo là ghi thời điểm radio phục hồi, năng lực truyền sau sự kiện và FPS render trên **cùng một đồng hồ trong một phiên WebRTC thương mại**.