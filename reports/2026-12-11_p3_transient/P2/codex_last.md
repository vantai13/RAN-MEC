**P2 đã hoàn tất.** Ở T-Mobile driving, ρ_GPU = 0,8 và deadline E2E 100 ms, ảnh hưởng lên UE good vẫn còn khi base delay thay đổi theo thời gian trên cùng lịch PDO. Với send-all + FIFO, U1 có **1.925/49.105 frame trễ (3,920%)**, so với **619/49.105 (1,261%)** ở C-load.

| Uplink | Remainder so với C-load, pp [CI 95%] |
|---|---:|
| U0 · Base giữ theo epoch | +3,560 [1,307; 6,753] |
| U1 · Base thay đổi theo thời gian | +2,660 [0,766; 5,191] |
| U2 · Một epoch, heavy PDO từ đầu | +2,570 [0,690; 5,083] |

- **Nguồn burst.** Với U1 send-all, **629/1.675 burst (37,6%)** trùng khoảng heavy không có PDO ≥50 ms. Trong toàn bộ **47.415 burst**, không có burst nào bắt đầu trong epoch có base giữ trên 100 ms. Trace chưa xác nhận được mất sóng hoặc handover thực tế.
- **Dạng arrival.** C-smooth gỡ **100,0%** remainder U1. Phép này giữ deadline gốc và đưa **1.886** arrival vốn qua hạn UL về trước hạn. C-respace chỉ gỡ **11,3%**, dù đã dời **2.919/49.099** arrival mobile.
- **Server escape.** Trên U1, priority và round-robin hạ remainder xuống **+0,177** và **+0,175 pp**. Mobile miss tăng từ **9,79%** với FIFO lên **10,52%** và **10,18%**. Tổng đúng hạn của hai UE tăng từ **91.480** lên **92.464** và **92.542**.

**Kiểm chứng và thời gian.** `bash build.sh`, ba bộ test C++, `python3 -I test_edge.py`, hai bước replay/GPU, `summarize.py` và `verify.py` đều **PASS**. Đã đối chiếu **432/432** ô U0 với P1, **96/96** ô C-load với R11 và kiểm đủ **21.600** ô arm. Chuỗi chạy có đủ số đo dùng **653,44 CPU-s / 203,12 wall-s**. Lượt GPU đầu thiếu CPU của worker và mất thêm **132,84 wall-s**. Lượt đo lại ghi đủ CPU và cho cả bốn CSV trùng SHA-256.

Các lỗi thao tác đã xử lý gồm `rg: command not found`, `ls: cannot access '/home/vantai/papers/r2/p3tr/P1/parsed': No such file or directory`, `sha256sum: P2/CHOICES.sha256: No such file or directory` và `SyntaxError: Unexpected identifier 'Bỏ'`. Các lỗi này không làm hỏng lượt test hay experiment.

**Hiện vật.** [Báo cáo tiếng Việt](/home/vantai/brainstorm_idea/r2/reports/2026-12-11_p3_transient/P2/REPORT.md) · [Cấu hình đã khóa](/home/vantai/brainstorm_idea/r2/reports/2026-12-11_p3_transient/P2/CHOICES.md) · [Mã replay](/home/vantai/papers/r2/p3tr/P2/p2.cpp) · [CSV kết quả](/home/vantai/papers/r2/p3tr/P2/raw/contrasts.csv) · [Log kiểm chứng](/home/vantai/papers/r2/p3tr/P2/logs/verify.log) · [SHA-256 dữ liệu thô](/home/vantai/papers/r2/p3tr/P2/raw/SHA256SUMS)