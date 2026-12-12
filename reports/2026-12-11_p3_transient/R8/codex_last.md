Đã hoàn thành [review R8](/home/vantai/brainstorm_idea/r2/reports/2026-12-11_p3_transient/R8/REVIEW.md). FIFO độc lập tái tạo kết quả T1 ở **18/18 phiên**. Gate V1 vẫn **FAIL**, với **0/3 cell và 1/9 phiên held-out** qua ngưỡng.

| Phiên held-out | Sai số p50 | Sai số p95 | Sai số p99 | Spearman ρ |
|---|---:|---:|---:|---:|
| Amarisoft 0501 | 16,66% | 20,93% | 26,58% | 0,814 |
| T-Mobile 100 MHz 0508 | 12,41% | 109,48% | 300,25% | 0,702 |
| T-Mobile 15 MHz 0509 | 5,64% | 1.098,60% | 6.108,92% | 0,392 |

- **Thiếu TBS** khớp ở **7.083/15.549 cửa sổ 1 giây**, tổng **1.329.222.436 B** thiếu. Tính lại từ log radio và hai tap cho 0508, 0509 và 0501 cũng khớp. Nguồn gốc thiếu hụt trên T-Mobile vẫn chưa xác định.
- **Amarisoft 0421** có **91 giây đầu không có dòng PUSCH**. Rotation liên quan bắt đầu lúc **15:00:26 EDT**, còn mốc **15:23:55** của T1 thuộc file sau. Khi chỉ chấm đoạn có PUSCH, sai số p95 là **38,83%**. Đây là kết quả hậu kiểm, gate vẫn giữ theo toàn phiên.
- **CellReplay V2** tái tạo probe dùng để lập trace. Hai giá trị đọc lại từ Hình 10 khớp trong dung sai **0,5 ms**. Cấu hình paper dùng **F = 5 ms cho T-Mobile** và **7 ms cho Verizon**. [CellReplay, Bảng 2](https://www.usenix.org/system/files/nsdi25-sentosa.pdf#page=18)

Đã chạy `sha256sum -c` trên hai manifest T1, các script tái tính V1, phân tích log gốc, đọc Hình 10 và `test_review.py`. **137/137 mục T1** khớp checksum, **5/5 test** qua. Lượt chính dùng **126,46 CPU-s** và **180,62 s wall cộng theo lệnh**. Tính cả các lượt chạy lại đã đo là **250,68 CPU-s** và **304,90 s wall cộng theo lệnh**.

Lượt so đầu báo `held-out MISMATCH` do khác ký tự phân cách trong nhãn split. Đã sửa bộ so và chạy lại. Các lệnh dò hoặc xem trước báo `/bin/bash: line 2: rg: command not found`, `gzip: stdout: Broken pipe` và `cut: write error: Broken pipe`. Các phép đọc đầy đủ hoàn tất.

[Mã R8](/home/vantai/papers/r2/p3tr/R8/) · [Log và số liệu](/home/vantai/papers/r2/p3tr/R8/raw/) · [SHA256SUMS](/home/vantai/brainstorm_idea/r2/reports/2026-12-11_p3_transient/R8/SHA256SUMS)