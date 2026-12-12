Đã hoàn tất X1 và tạo [READY_FOR_X2](/home/vantai/papers/r2/p3e2/X1/results/READY_FOR_X2). Kết quả gồm **147/147 ô lưới khả thi** cho H và H+S, **1.024/1.024 regime Sobol** ở 16 s và **10.752 dòng arm**. Bảy test Python đạt, V0 khớp bit **960/960 vector** đối chiếu, và các checksum đã được xác minh sau `rsync`.

| Phép đo | V0 | H | S | H+S |
|---|---:|---:|---:|---:|
| M1 · Quality regret AR110, frame/s | 21,14 | 28,88 | 21,12 | 28,83 |
| M2 · S0599, chênh 4−8 Mbps tại 64 s, pp FPS | −2,83 | +0,61 | +21,47 | +31,04 |
| M2 · S0959, chênh 4−8 Mbps tại 64 s, pp FPS | −5,46 | +0,69 | +21,15 | +22,28 |
| M3 · Miss S0583 tại 4 s, gate dự báo 100% | 5,64% | 2,40% | 5,44% | 2,04% |
| M5 · Miss tải thấp A030060, 8 Mbps | 37,83% | 2,11% | 37,83% | 2,09% |
| Site regret AR094, frame/s | 0,161 | 0 | 0,204 | 0,207 |

**M1 và M3 vẫn xuất hiện trong mô phỏng.** H làm regret tại AR110 tăng **7,74 frame/s**, CI 95% từ **7,52 đến 7,98**, dù số ô AR có regret dương giảm từ 56 xuống 28. **M2 mất đảo dấu ở tải gốc** khi bật riêng H hoặc S. **M5 giảm chủ yếu nhờ H**, với UL loss từ **14.034 xuống 2 trên 38.400 frame**. Các kết quả còn chờ R6 kiểm độc lập và đối chiếu với đo đạc trên mạng thật.

**Tính toán.** Laptop dùng **303,57 CPU-s**, wall **224,39 s**. GCP dùng **38.804,32 CPU-s**, wall **1.309,39 s**. Tổng **39.107,89 CPU-s**, dưới trần 40.000. GCP lưu 1.424 checkpoint và laptop hoàn tất 96 checkpoint còn thiếu bằng cùng cấu hình và seed. [Manifest thời gian](/home/vantai/papers/r2/p3e2/X1/results/server_manifest.csv) · [Lệnh đã chạy](/home/vantai/brainstorm_idea/r2/reports/2026-12-11_p3_e2/X1/COMMANDS.md)

Các lỗi đã xử lý gồm `/usr/bin/python3: No module named pip`, `ERROR: Can not perform a '--user' install. User site-packages are disabled for this Python.` và `concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.` Hai lần SSH timeout và lỗi đường dẫn khi hợp nhất được ghi nguyên văn trong báo cáo. [Báo cáo và CI đầy đủ](/home/vantai/brainstorm_idea/r2/reports/2026-12-11_p3_e2/X1/REPORT.md)

[Mã mô phỏng](/home/vantai/papers/r2/p3e2/X1/slot.cc) · [Cấu hình đã khóa](/home/vantai/brainstorm_idea/r2/reports/2026-12-11_p3_e2/X1/CHOICES.md) · [Arm CSV](/home/vantai/papers/r2/p3e2/X1/results/arms_v2.csv) · [Regret CSV](/home/vantai/papers/r2/p3e2/X1/results/regret_v2.csv) · [Log kiểm chứng](/home/vantai/papers/r2/p3e2/X1/logs/audit.log) · [SHA256SUMS](/home/vantai/papers/r2/p3e2/X1/SHA256SUMS)