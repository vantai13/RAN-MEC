# Tái lập chẩn đoán và cải tiến Shared50
Doan Van Tai, 07/12/2026. Source và raw trong thư mục này, bản build ns-3.47 đã được dùng tại /home/vantai/research/simulators/ns-3-dev. Hai source gốc scheduler/PHY giữ attribution GPL. Tổng thời gian mỗi batch < 20 phút và chạy local.

- Hậu kiểm v06: python3 diagnose.py (đọc raw của Shared, gated, expiry).
- Khám phá: vào native, chạy bash build.sh trên bản làm việc mới, tạo checksum input của bản build, python3 capture.py dev --workers 8, rồi python3 score.py dev. 54 ca mới khi mở nhánh + hai seed đã biết lỗi (756087, 766051). dev_summary.py tách hai nhóm.
- Truth hỗn hợp: vào native và kiểm sha256sum -c lock.sha256 và sha256sum -c truth.sha256. Lệnh thực tế python3 capture.py truth --workers 8, sau khi raw ghi xong chạy python3 score.py truth. Về thư mục này chạy python3 audit_recovery.py native truth.
- Stress: lệnh tương tự ở stress. So SHA của binary và partial.so trong stress với native. Chạy python3 audit_recovery.py stress truth.
- PHY witness: NS_LOG='LteSpectrumPhy=level_debug|prefix_time' với đúng tham số run 766051, sau đó kiểm ba files phy/*.csv byte-match với native/dev/055_<arm>.csv.
- Các thư mục truth cũ giữ raw bất biến. Để tái lập trên máy khác, chạy trong bản sao làm việc và lưu receipt mới tương ứng binary. Mỗi manifest kèm hashes của raw và IDs seed. Các dev/truth verdict không dùng chung seed.

Hai baseline cùng Burst7 đọc cùng plan và ngưỡng backlog với phương án delay3. Mọi ca dùng đồng nhất 12 ms từ app release tới RLC reassembly và tối đa 5% miss, kể cả từ chối.
