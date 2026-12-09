**Người thực hiện** Codex (job M6, theo brief do Claude soạn). Tác giả chưa đọc.

Đã hoàn thành runner, aggregator và kế hoạch chạy E3 screening. **Pilot hoàn tất 4/4 cell, mỗi cell có 10 cặp control–cutover.** Manifest production có **264 cell × 10 seed**. Dự toán từ pilot là **4,09–5,50 phút trên 32 vCPU** với hiệu suất giả định 90%, nên giữ 10 seed. Full screening chưa chạy. [Báo cáo](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_math/M6_screen/REPORT.md) · [Lệnh chạy VM](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_math/M6_screen/RUNPLAN.md)

| Pilot, W = 200 ms | Protected I1 đúng hạn, control → cutover | Competitor đúng hạn, control → cutover | Frame I1 mất mỗi cutover |
|---|---:|---:|---:|
| G1, path 6/3 ms | 129/129 → 129/129 | 130/130 → 130/130 | 0,0 |
| G2, overlap 20 ms | 129/129 → 129/129 | 414/520 → 399/520 | 0,0 |
| G3, gián đoạn 159 ms | 61/128 → 18/128 | 381/505 → 391/505 | 4,3 |
| G5, I/P = 3 | 61/128 → 56/128 | 381/505 → 381/505 | 0,5 |

Ở W = 100 ms, số frame mất mỗi cutover lần lượt là **0,0 / 0,0 / 2,9 / 0,5**. Với G3, cả 43 frame I1 chuyển từ đúng hạn sang trễ ở W = 200 ms đều hết hạn tại nguồn. Pilot có **207 điểm frontier giải bằng MILP và 272 điểm đạt trần số frame offered**, trên tổng 479 điểm. Bốn cell pilot chưa đủ để kiểm quy tắc headroom 10 điểm phần trăm trên toàn lưới. [Bảng kết quả](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_math/M6_screen/screen_summary.csv) · [Raw JSON](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_math/M6_screen/pilot)

Đã chạy `screen.py manifest`, `screen.py pilot --workers 4 --seeds 10`, `aggregate.py` và `pytest`. M6 **PASS 11/11**, regression M5 **PASS 28/28**, resume nhận **4/4 checkpoint**. Đối soát độc lập từ raw khớp **1.600 trường**. M6 dùng M5 ở chế độ chỉ đọc, gồm quy ước giữ PDB tại ingress trước pacing để so với oracle. [Mã runner](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_math/M6_screen/screen.py) · [Aggregator](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_math/M6_screen/aggregate.py) · [Manifest](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_math/M6_screen/manifest.jsonl) · [Log](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_math/M6_screen/logs)