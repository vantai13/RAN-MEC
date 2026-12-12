**D3b đã hoàn tất.** Đã ghép đủ **1.105 regime ở 16 s và 1.105 regime ở 64 s**, với **8.840 hàng arm duy nhất**, rồi đối chiếu với D3 ở 4 s.

### Kết quả chính

| Đại lượng | 4 s | 16 s | 64 s |
|---|---:|---:|---:|
| S0331 quality regret, frame đúng hạn/s | 17,227 | 17,187 | 17,152 |
| S0798 site regret, frame đúng hạn/s | 5,286 | 1,784 | 0,565 |
| S0798 miss ở site gần | 91,19% | 97,03% | 99,06% |
| R² ngoài fold của sai số miss theo hai trục tải | 0,9075 | 0,9071 | 0,9063 |

- **S0331 giữ quality regret lớn.** CI 95% ở 64 s là 16,968–17,313 frame/s. **S0798 giảm site regret khoảng 89%**, còn 0,565 frame/s với CI 95% 0,351–0,829. Theo ước lượng điểm, mức này dưới 1% FPS danh định, nhưng CI vẫn đi qua ngưỡng.
- **Hai ca AR đổi chiều lợi thế quality theo CI.** Ở S0599, chênh lệch frame đúng hạn của 4 Mbps trừ 8 Mbps đi từ **+6,59 xuống −2,83 điểm phần trăm FPS**. Ở S0959, chênh lệch đi từ **+3,16 xuống −5,46 điểm**.
- **342 regime XR và 81 ô lưới gaming** giữ cả hai regret bằng 0 ở cả ba độ dài, đồng thời near offered miss 100%. Độ chính xác của miss giảm khi số phiên độc lập ít hơn. Chỉ **146/1.105** regime đạt mục tiêu CI dưới 1 điểm phần trăm ở đủ bốn arm tại 64 s, so với **977/1.105** tại 4 s.

### Chạy và kiểm chứng

Đã chạy `driver.py unittest`, `collect_long`, `verify_release` và `analyze_long` bằng `python3 -IB`, rồi kiểm SHA-256. **7/7 test và 72/72 ca parity D3–D3b đạt.** Cả **15/15** phép đối chiếu liên máy khớp mảng theo session. Colab khớp byte với GCP. Sai khác lớn nhất trên Kaggle là **1,82 × 10⁻¹² ms** ở latency trung bình do phép cộng số thực.

| Máy | CPU-s gồm build | Wall chạy shard |
|---|---:|---:|
| GCP, gồm pilot thành công | 20.496,66 | 11:23 sweep + 00:31 pilot |
| Colab | 7.006,51 | 05:01 |
| Kaggle 1 | 1.197,959 | 05:09 |
| Kaggle 2 | 1.274,860 | 05:30 |
| Kaggle 3 | 615,404 | 02:40 |
| Kaggle 4 | 1.215,559 | 05:15 |

Tổng các lượt hoàn tất là **31.806,95 CPU-s**, dưới trần 120.000. Wall toàn sweep là **20:59**, peak RSS tiến trình là **147.464 KiB**. Colab dùng **0,57 CU** và phiên đã đóng. GCP giữ nguyên trạng thái chạy.

Lần đổi tài khoản báo `Your access token could not be refreshed because you have since logged out or signed in to another account`. Kaggle gặp `StopIteration` và `run_shard.sh: line 28: /usr/bin/time: No such file or directory`. Colab gặp `WebSocketConnectionClosedException: socket is already closed.` Các lỗi đã được phục hồi và lưu trong nhật ký. Sweep GCP ban đầu chạy xuyên qua lần đổi tài khoản.

### Tệp bàn giao

- [Báo cáo tiếng Việt](/home/vantai/brainstorm_idea/r2/reports/2026-12-11_p3_discovery/D3b/REPORT.md) · [PHENOMENA.csv](/home/vantai/brainstorm_idea/r2/reports/2026-12-11_p3_discovery/D3b/PHENOMENA.csv) · [Quy ước thí nghiệm](/home/vantai/brainstorm_idea/r2/reports/2026-12-11_p3_discovery/D3b/CHOICES.md)
- [Kết quả theo arm](/home/vantai/papers/r2/p3disc/D3b/results/arms_long.csv) · [Manifest máy](/home/vantai/papers/r2/p3disc/D3b/results/server_manifest.csv) · [Nhật ký sự kiện](/home/vantai/papers/r2/p3disc/D3b/results/server_events.csv)
- [Mã ghép kết quả](/home/vantai/papers/r2/p3disc/D3b/collect_long.py) · [Mã phân tích](/home/vantai/papers/r2/p3disc/D3b/analyze_long.py) · [Log kiểm cuối](/home/vantai/papers/r2/p3disc/D3b/logs/final_qa.log) · [SHA256SUMS](/home/vantai/papers/r2/p3disc/D3b/SHA256SUMS)

Bản đồ sai số miss giữ R² gần 0,907 khi kéo dài phiên, còn regret thay đổi theo regime. Cơ chế đổi chiều ở S0599 vẫn cần phép đo đồng bộ giữa UL và hàng đợi GPU trên hệ thống thật.