Đã hoàn tất rà soát độc lập **X2 v1 và K1** theo brief R7. [Báo cáo chi tiết](/home/vantai/brainstorm_idea/r2/reports/2026-12-11_p3_e2/R7/REVIEW.md)

**X2 v1.** Khóa SHA-256 có trước lượt chấm đầu theo log và dấu thời gian. Q0 tái lập **13.840/13.840** nhãn tier và cùng số nhãn site. Khớp **62.316/62.316** quyết định SLO ở q = 1%, 5%, 10%. Tier thấp tối ưu theo point hoặc chưa tách được với tier cao ở CI ghép trong **1.004/1.105**, **1.015/1.105**, **1.016/1.105** và **120/147** regime. Bảng X2 đảo hai số gaming 64 s. Số đúng là **341 low thắng, 81 hòa**.

| D3c, 147 regime | Regret, frame/s [CI 95%] |
|---|---:|
| Q0 | 2,398 [2,389–2,409] |
| Q1 | 0,682 [0,675–0,689] |
| Q2 với fallback low | 0,331 [0,326–0,337] |

Q2 báo infeasible ở cả **3.462** regime. Khi thực thi quyết định đó bằng 0 FPS, regret D3c là **11,358 [11,347–11,369] frame/s**. Mốc 99% của 3GPP có phạm vi packet trên chặng radio. Với frame đầu cuối, q=1% chỉ có cơ sở để dùng trong phân tích độ nhạy.

**K1.** Kiểm 21 cặp ứng viên–nguồn, seed **917023**. Có **15 VERIFIED, 5 WRONG LOCATOR, 1 WRONG CLAIM**. Cả **5 DOI** trong mẫu khớp. Giữ verdict của cả tám ứng viên. Với M2, SMEC xác nhận drop thượng nguồn làm giảm tải CPU. Hiện tượng đảo thứ hạng hai bitrate theo thời lượng trên GPU quá tải mới được quan sát trong mô phỏng. [SMEC §7.2](https://www.usenix.org/system/files/nsdi26-zhang-xiao.pdf#page=11)

**Chạy và kiểm chứng.** Đã đối chiếu các lượt `python3 -I -B` chạy `recompute.py`, `check_k1.py`, `finish_checks.py` và `test_review.py`. PASS **9/9 test** và **58/58 checksum R7**. Laptop dùng **33,44 CPU-s / 51,49 giây wall** cho các lệnh có đo. GCP dùng **0 CPU-s / 0 giây wall**. Lượt rescore đầu thoát mã 1 vì lệch 48 cận CI do thứ tự draw. Lượt kiểm K1 đầu báo `KeyError: 'topic'`. Cả hai lượt sau đều thành công. [Mã và log](/home/vantai/papers/r2/p3e2/R7) · [CSV/JSON](/home/vantai/papers/r2/p3e2/R7/results) · [Quy ước đã khóa](/home/vantai/brainstorm_idea/r2/reports/2026-12-11_p3_e2/R7/CHOICES.md)