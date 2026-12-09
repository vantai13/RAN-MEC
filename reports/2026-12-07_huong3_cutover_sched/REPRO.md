# Tái lập Paper 3 v06 trên WSL
Doan Van Tai. Môi trường đã chạy dùng ns-3.47 tại /home/vantai/research/simulators/ns-3-dev và GCC C++23. Các source sửa theo GPL giữ header gốc. Bản build kết nối động dùng các bản ns-3 library đã có. Python 3.12, các script capture và score chỉ dùng thư viện chuẩn.

Để chấm lại truth mà không mô phỏng thêm, tại thư mục này chạy:

    python3 audit_native.py shared gated expiry

Để replay mô hình:

    sha256sum -c ablation.sha256
    python3 ablate.py
    python3 frontier.py
    python3 app_frontier.py
    python3 route_clock.py

Score chính lưu ở mỗi thư mục nhánh dưới dạng dev_results.json hoặc truth_results.json. Manifest lưu đường dẫn, seed, điều kiện và SHA-256 của raw CSV. Mỗi thư mục raw có thêm manifest.sha256 và scored.jsonl. Kiểm riêng ở từng nhánh bằng sha256sum -c lock.sha256 và sha256sum -c truth.sha256. Thư mục native có dev, chưa có truth panel. Capture run dùng thư mục output mới và từ chối ghi đè để bảo toàn lần chạy đã khóa. Nếu cần chạy lại trên máy khác, sao chép source package và các lock vào bản làm việc, build theo build.sh và ghi receipt riêng cho bộ binary tại máy đó. Vòng này không chạy GCP.
