# Tái lập SYS5

Doan Van Tai · 08/12/2026. Nguồn native nằm trong thư mục `native/`. Baseline LTE reuse `partial.so` từ SYS4, có hash trong `lock.sha256`. Native module mới dùng phiên bản ns-3.47 tại `~/research/simulators/ns-3-dev`, cùng fading EPA/EVA từ SYS4. Code gốc, manuscript v07 và SYS4 được giữ riêng. Các lệnh chạy trong thư mục chứa báo cáo.

## Lệnh thực hiện

```bash
bash build_native.sh
python3 control.py
python3 capture.py pilot
python3 score.py pilot
bash run.sh dev
bash run.sh eval
python3 diagnostics.py
```

Runner tạo thư mục output mới bằng exclusive creation và ghi một SHA-256 cho từng raw trace trong mỗi manifest. Các thư mục `pilot`, `dev` và `eval` đã có kết quả. Khi chấm lại, dùng trực tiếp các manifest. Lệnh build trên hệ phụ thuộc compiler hoặc linker có thể thay hash binary. Không chạy build đè binary đã khóa chỉ để chấm lại kết quả.

```bash
sha256sum -c lock.sha256
sha256sum -c calibration.sha256
python3 score.py dev
python3 score.py eval
python3 diagnostics.py
python3 smec_screen.py
python3 independent.py pilot dev eval --output independent_replay.json
```

Lượt chạy đã dùng 8 workers trên máy local. Pilot đo tính đúng của clock, ID và prefix. `control.py` lấy SYS4 stock và SYS5 không có service time mới, cùng tham số LTE. Ở cả hai, app timestamp bằng tx timestamp nên kết quả được đối chiếu mà không cần đổi deadline. `score.py` đọc độc lập từng link ứng dụng và đánh giá action set đồng nhất trong mỗi radio family. `diagnostics.py` chỉ tách điểm chứng minh và timing sau run, dùng mã đã khóa để tính chính thức. Kết quả calibration lưu riêng trước eval. Hash v07 xác minh qua `ARTIFACTS.sha256` trong thư mục bài.
