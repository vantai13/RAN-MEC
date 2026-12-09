**Đã hoàn thành brief B.** Tôi viết báo cáo và danh mục xếp hạng, bổ sung nhật ký tìm kiếm, đồng thời tái sử dụng bốn bản tải từ các lượt trước. Thư mục `B_datasets/claude/` không có trong workspace. [Báo cáo](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_ranmec_lever/B_datasets/REPORT.md) · [Danh mục dataset](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_ranmec_lever/B_datasets/DATASETS.md) · [Nhật ký tìm kiếm](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_ranmec_lever/B_datasets/SEARCH_LOG.md)

### Kết quả trên mẫu Cloud Gaming

| Thành phần, n = 200 | p50 | p95 | p99 |
|---|---:|---:|---:|
| Tương tác đầu-cuối | 137,68 ms | 192,23 ms | 199,65 ms |
| Mạng theo widget của nền tảng | 26,48 ms | 46,85 ms | 50,44 ms |
| Phần còn lại ở client và server | 110,41 ms | 157,50 ms | 166,64 ms |

Ở mốc QoE **100 ms**, **189/200 (94,5%)** quan sát bị trễ. Khi đặt độ trễ mạng bằng 0 và giữ phần còn lại cố định, **120/200 (60,0%)** vẫn trễ. Cả **69** quan sát chuyển sang đạt đều thuộc nhóm game console qua cloud. Nhóm mobile cloud gaming vẫn trễ **100/100**. Đây là số liệu mô tả của mẫu công bố, dưới giả định phần dư cố định. [CSV kết quả](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_ranmec_lever/B_datasets/first_look/latency_summary.csv) · [Bài NSDI ’25, §2]((https://www.usenix.org/system/files/nsdi25-li-yang.pdf#page=4))

### Kiểm chứng và kết luận

Tôi chạy `python3 B_datasets/code/first_look.py` với CSV gốc và thư mục đầu ra tạm, sau đó chạy `python3 B_datasets/code/verify_outputs.py B_datasets/first_look`. **PASS** kiểm tra toàn vẹn **4/4** tệp tải và tính lại **22/22** nhóm. CSV và JSON tái lập khớp từng byte. Một lượt rà độc lập xác nhận số liệu và cách diễn giải. [Dữ liệu gốc](/home/vantai/papers/r2/ranmec/datasets/) · [Cấu hình JSON](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_ranmec_lever/B_datasets/first_look/analysis_metadata.json) · [Log tái lập](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_ranmec_lever/B_datasets/first_look/reproduction.log) · [Log kiểm chứng](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_ranmec_lever/B_datasets/first_look/verification.log)

**Cặp dùng ngay là SMEC + Cloud Gaming** để đối chiếu các thành phần độ trễ. Cặp này thiếu kết quả cho các quyết định thay thế trên cùng request, nên **chưa đánh giá được ngưỡng +10 điểm phần trăm** so với chính sách đơn giản tốt nhất. IoT–MEC là ứng viên ưu tiên cho phép thử chọn server, nhưng Zenodo trả HTTP 403 khi tải dữ liệu và khóa nối request vẫn chưa được xác minh. [Log tải dữ liệu](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_ranmec_lever/B_datasets/first_look/download_followup.log)