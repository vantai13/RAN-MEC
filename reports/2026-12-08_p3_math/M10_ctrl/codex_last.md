Đã hoàn tất M10 trong `M10_v23`. Arrival clock dùng ingress từ trace gốc của từng nhánh để tính deadline. Scheduler, pacing, edge action và oracle dùng chung deadline trong nhánh tương ứng. [Báo cáo](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_math/M10_v23/REPORT.md) · [Vị trí sửa và kiểm thử](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_math/M10_v23/FIXES.md)

**Kiểm chứng:** `pytest` qua **74/74** bài. Pilot hoàn tất **4/4 cell**, mỗi cell có 10 seed train và 10 seed test. Ở cả W=100 và W=200 ms, **0/4 cell** có cutover đạt nhiều protected frame đúng hạn hơn control khi giữ cùng cấu hình I1 đã chọn trên train. [Log pytest](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_math/M10_v23/logs/pytest_final.log) · [Rà soát độc lập](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_math/M10_v23/logs/independent_review.log)

| Ca arrival, W=200 ms | M9 production, 6 seed | M10 pilot, 10 seed |
|---|---:|---:|
| G1 max-gap | 3 → 52 / 78 | 101 → 101 / 128 |
| G1 nominal | 45 → 68 / 78 | 104 → 103 / 128 |
| G4 stress | 87 → 74 / 96 | 130 → 122 / 160 |
| G6 hold 5 ms | 46 → 64 / 78 | 104 → 104 / 128 |

Mỗi ô ghi số frame đúng hạn **control → cutover / tổng frame**. Hai lượt dùng tập seed khác nhau. Riêng G4, đối chiếu hai pilot với cùng 10 seed và cùng scheduler cho thấy control đổi từ **135 xuống 130/160**, còn cutover đạt **122/160** ở cả hai phiên bản. [CSV đối chiếu](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_math/M10_v23/screen/pilot_m10/compare_m9.csv) · [Log G4 cùng seed](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_math/M10_v23/screen/pilot_m10/g4_same_seed_check.log)

Lệnh cloud đã qua `bash -n`. Lưới có **592 cell**, đủ hai clock cho mọi generator, **6+6 seed**, giữ `time_limit=None` và dự toán **99,55 phút** trên `n2-highcpu-32`. Full screening chưa chạy, nên nhận định về protected met hiện giới hạn ở bốn ca pilot arrival. [RUNPLAN.md](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_math/M10_v23/screen/RUNPLAN.md) · [Manifest](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_math/M10_v23/screen/production_manifest_6.jsonl)