Đã hoàn tất X2 trên **2.688 panel X1 v2**, gồm H, H+S, các panel flip và witness. Có **2.568 cặp v1/v2** ghép đủ seed ở tải gốc. Phần v1 trong báo cáo và 11 tệp raw v1 đều khớp SHA-256 gốc.

### Kết quả chính

| Tập ghép | Tier thấp tối ưu hoặc CI chứa 0, v1 → v2 | Số regime đạt SLO 1%, point | Số regime đạt SLO 1%, conservative |
|---|---:|---:|---:|
| Sobol 16 s, H | 934/1.024 → **1.024/1.024** | 0 → **49** | 0 → **45** |
| D3c 64 s, H | 120/147 → **147/147** | 0 → **20** | 0 → **18** |
| D3c 64 s, H+S | 120/147 → **147/147** | 0 → **21** | 0 → **18** |

Trên Sobol 16 s với H, ở q=1% theo point, Q0/Q1/Q2 lần lượt có **28/21/49 lỗi trên 1.024 regime**, so với **60/57/0** ở v1. Q2 từ chối cả 49 regime khả thi. Với fallback low, regret FPS của Q0/Q1/Q2 dưới H lần lượt là **0,164 / 0,024 / 0,000 frame đúng hạn/s**.

Ở A030060, H giảm miss của tier 8 Mbps từ **37,83% xuống 2,11%**. Chênh lệch ghép seed là **−35,72 điểm phần trăm** [CI 95% −36,16 đến −35,23]. Số frame mất UL giảm từ **14.034 xuống 2** trên 38.400 frame. Kết quả xác nhận độ nhạy với luật HARQ trong benchmark. Khả năng lặp lại trên mạng thật còn bỏ ngỏ.

### Chạy và kiểm chứng

Đã chạy `python3 -I -B` với `test_score.py`, `score.py --x1 … --out results_with_x1`, `verify_results.py` và `verify_v2.py`. **PASS 11/11 unit test**, đối chiếu **110.700 quyết định** và **168 panel flip**. Lượt chấm hoàn tất dùng **183,86 CPU-s / 184,20 giây wall** trên laptop. Tổng các bước đo khi tiếp tục là **258,82 CPU-s / 289,70 giây wall cộng theo bước**. GCP dùng **0 CPU-s**, số lượt mô phỏng mới bằng **0**.

Hai lỗi đã xử lý là `ValueError: Zero offered in a saved session: D3c_64s/X0026` và `KeyError: 'q'`. Lượt trước dừng với `ERROR: Your workspace is out of credits. Ask your workspace owner to refill in order to continue.`

[Báo cáo tiếng Việt](/home/vantai/brainstorm_idea/r2/reports/2026-12-11_p3_e2/X2/REPORT.md#v2) · [Bảng tier v1/v2](/home/vantai/papers/r2/p3e2/X2/results_with_x1/quality_side_by_side.csv) · [SLO 1%, 5%, 10% và regret theo app, tải, CI](/home/vantai/papers/r2/p3e2/X2/results_with_x1/slo_side_by_side.csv) · [Mã chấm](/home/vantai/papers/r2/p3e2/X2/score.py) · [Log chạy](/home/vantai/papers/r2/p3e2/X2/logs/score_v2.log) · [SHA256SUMS](/home/vantai/papers/r2/p3e2/X2/SHA256SUMS)