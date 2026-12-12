Đã hoàn tất X2 trên tham chiếu v1. Chấm **3.462 regime, 13.848 arm và 862.340 session ghép cặp** từ dữ liệu đã lưu. Danh mục giữ đủ 141 ô D3c thiếu outcome vì tải GPU mục tiêu thấp hơn sàn của thiết kế.

| Kết quả chính | Số đo |
|---|---|
| Tier thấp tối ưu theo point hoặc CI ghép cặp chưa phân biệt được với tier cao | **1.004/1.105** ở D3 4 s, **1.015/1.105** ở D3b 16 s, **1.016/1.105** ở D3b 64 s và **120/147** ở D3c |
| SLO miss ≤1% | Oracle báo bất khả thi ở **3.462/3.462** regime. Q0 bỏ sót **212** ca, Q1 bỏ sót **199**, Q2 báo bất khả thi toàn bộ |
| SLO miss ≤10% | Q2 từ chối toàn bộ **20–21/1.105** regime mà oracle point cho phép trong mỗi bộ D3/D3b |
| Regret FPS trung bình ở D3c, có fallback low | Q0 **2,398** [2,389–2,409], Q1 **0,682** [0,675–0,689], Q2 **0,331** [0,326–0,337] frame/s, CI 95% |

Q1 giảm regret FPS nhưng vẫn bỏ sót nhiều ca bất khả thi. Kết quả Q2 ở ngưỡng 1% đến từ việc từ chối toàn bộ. Ngưỡng 1% dùng neo 3GPP cho packet RAN khi áp sang frame E2E.

**Kiểm chứng.** Đã chạy `score.py`, `test_score.py` và `verify_results.py` bằng `python3 -I -B`. **10/10 test PASS**, Q0 khớp `quality_m` và `site_m` trên **13.840/13.840** dòng có nhãn, và bộ kiểm CSV đếm lại **62.316 quyết định**. Lượt đầu gặp `ValueError: could not convert string to float: ''` do CSV XR thiếu trường E2E. Đã khôi phục đầu vào từ thiết kế D3 gốc và chạy lại thành công. Laptop dùng **40,17 CPU-s, 40,18 giây wall** cho lượt chấm cuối và **121,51 CPU-s, 123,16 giây wall** cho cả ba lượt chấm.

**X1 chưa có `READY_FOR_X2`** tại lúc chốt. Báo cáo có lệnh chấm v1/v2 trên cùng code sau khi X1 phát hành kết quả.

- [Báo cáo tiếng Việt](/home/vantai/brainstorm_idea/r2/reports/2026-12-11_p3_e2/X2/REPORT.md) · [CHOICES đã khóa](/home/vantai/brainstorm_idea/r2/reports/2026-12-11_p3_e2/X2/CHOICES.md)
- [Bảng SLO theo app và band tải](/home/vantai/papers/r2/p3e2/X2/results/slo_summary.csv) · [Mã chấm](/home/vantai/papers/r2/p3e2/X2/score.py) · [Log](/home/vantai/papers/r2/p3e2/X2/logs/score.log) · [SHA256SUMS](/home/vantai/papers/r2/p3e2/X2/SHA256SUMS)