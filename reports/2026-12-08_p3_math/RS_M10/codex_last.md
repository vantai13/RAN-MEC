Đã đối soát độc lập **592/592 cell M10**, với 6 seed train và 6 seed test mỗi cell. **802.752/802.752 trường** trong `own_summary.csv` và **20.128/20.128 trường** trong `deadline_sanity.csv` khớp production. Checksum raw cũng khớp.

| Cell được `H_fixed` gắn cờ | Tải | Min `H_fixed` (pp) | Min cận dưới RBG (pp) |
|---|---:|---:|---:|
| `5ab691eac918abf4` | 0,7 | 15,38 / 14,29 | 1,28 / 2,38 |
| `3d902646c68353b0` | 0,9 | 10,26 / 14,29 | 5,13 / 7,14 |

Hai cell đều là **G1 max-gap, release clock, UMa VR, 4 đối thủ**. Các cặp số theo thứ tự **W=200 / W=100 ms**, trên **78 / 42 protected frame offered**. `H_switch` gắn cờ **0/592**. Cả hai metric có cùng **4/592 cell đạt ≥5 pp** ở cả hai cửa sổ.

Sanity tại I1 `c_ctrl` xác nhận cutover có nhiều protected frame đúng hạn hơn control ở **71/592 cell** tại W=200 và **59/592 cell** tại W=100. Hai điểm oracle LP để lại khoảng headroom ở một cell ngoài danh sách gắn cờ. Tiêu chí stop rule tại cùng mức competitor và hiệu quả chuyển cấu hình giữ trạng thái tại `t_c` vẫn chưa được xác nhận.

Đã chạy `python3 -B RS_M10/rescore.py` và `python3 -B RS_M10/compare.py`. Kiểm tra bổ sung trên 200 panel tổng hợp và đối chiếu từng byte hai CSV đều **PASS**.

- [Báo cáo đầy đủ](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_math/RS_M10/REPORT.md) · [Mã rescore](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_math/RS_M10/rescore.py) · [Log kiểm chứng](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_math/RS_M10/checks.log)
- [Danh sách cell qua ngưỡng](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_math/RS_M10/screening_hits.csv) · [Bảng phân phối](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_math/RS_M10/distribution.csv) · [Số liệu đối chiếu JSON](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_math/RS_M10/comparison_metrics.json) · [Manifest production](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_math/M10_v23/screen/production_m10/s6/manifest.jsonl)