**Người thực hiện** Codex (job M7, theo brief do Claude soạn). Tác giả chưa đọc.

# E3 screening · Cửa sổ quanh cutover

Tính từ raw từng seed. Mỗi ô policy ghi **mất protected/ca** và **competitor met control → cutover** (tổng theo seed). Số âm biểu thị cutover có thêm frame đúng hạn.

| Band tải thực | Cấu hình | Generator | Tải danh định / rivals | W (ms) | Seed | Đạt sàn I1 | Protected / competitor offered mỗi nhánh | I0 | I0+C | I1 | I2 | E | Oracle mất tại sàn chung | Headroom tại sàn chung (frame / pp) | Cùng số met I1 (cặp / pp) |
|---|---|---|---:|---:|---:|---:|---:|---|---|---|---|---|---|---|---|
| [1.0,1.1) | n78_smec_tdd_cg_g2_g4 | G2 g2_overlap_ms=20 | 1.1 / 4 | 200 | 5 | 3/5 | 65 / 262 (mean 13.00 / 52.40) | — | — | 0.000; 206 → 198 | 0.000; 207 → 201 | 0.000; 200 → 200 | 0.000 | 0.000 / 0.000 | 0/5 / — |
| [1.0,1.1) | n78_smec_tdd_cg_g2_g4 | G2 g2_overlap_ms=20 | 1.1 / 4 | 100 | 5 | 3/5 | 35 / 142 (mean 7.00 / 28.40) | — | — | 0.000; 112 → 106 | 0.000; 113 → 107 | 0.000; 111 → 111 | 0.000 | 0.000 / 0.000 | 0/5 / — |
| [1.0,1.1) | urban_macro_vr_g3 | G3 g3_break_ms=159 | 1.1 / 4 | 200 | 7 | 3/7 | 90 / 355 (mean 12.86 / 50.71) | — | — | 5.143; 257 → 268 | — | 4.286; 257 → 266 | 8.333 | -5.333 / -41.026 | 3/7 / -21.053 |
| [1.0,1.1) | urban_macro_vr_g3 | G3 g3_break_ms=159 | 1.1 / 4 | 100 | 7 | 3/7 | 48 / 185 (mean 6.86 / 26.43) | — | — | 3.429; 135 → 136 | — | 3.429; 135 → 136 | 5.333 | -3.333 / -47.619 | 6/7 / -29.268 |
| [1.0,1.1) | urban_macro_vr_g3 | G4 long-hold | 1.1 / 4 | 200 | 7 | 3/7 | 112 / 452 (mean 16.00 / 64.57) | — | — | 2.429; 321 → 326 | — | — | 1.333 | 1.667 / 10.417 | 4/7 / 9.375 |
| [1.0,1.1) | urban_macro_vr_g3 | G4 long-hold | 1.1 / 4 | 100 | 7 | 3/7 | 70 / 282 (mean 10.00 / 40.29) | — | — | 2.429; 198 → 203 | — | — | 1.333 | 1.667 / 16.667 | 4/7 / 15.000 |
| [1.0,1.1) | urban_macro_vr_g3 | G5 g5_intra_ratio=3 | 1.1 / 4 | 200 | 7 | 3/7 | 90 / 355 (mean 12.86 / 50.71) | — | — | 0.571; 258 → 258 | — | — | 0.667 | -0.333 / -2.564 | 7/7 / 0.000 |
| [1.0,1.1) | urban_macro_vr_g3 | G5 g5_intra_ratio=3 | 1.1 / 4 | 100 | 7 | 3/7 | 48 / 185 (mean 6.86 / 26.43) | — | — | 0.571; 135 → 135 | — | — | 0.667 | -0.333 / -4.762 | 7/7 / 0.000 |
| >=1.1 | n78_smec_tdd_cg_g2_g4 | G2 g2_overlap_ms=20 | 1.1 / 4 | 200 | 5 | 4/5 | 64 / 258 (mean 12.80 / 51.60) | — | — | 0.000; 208 → 201 | 0.000; 208 → 201 | 0.000; 201 → 201 | 0.000 | 0.000 / 0.000 | 1/5 / 0.000 |
| >=1.1 | n78_smec_tdd_cg_g2_g4 | G2 g2_overlap_ms=20 | 1.1 / 4 | 100 | 5 | 2/5 | 34 / 137 (mean 6.80 / 27.40) | — | — | 0.000; 110 → 104 | 0.000; 110 → 104 | 0.000; 106 → 106 | 0.000 | 0.000 / 0.000 | 1/5 / 0.000 |
| >=1.1 | urban_macro_vr_g3 | G3 g3_break_ms=159 | 1.1 / 4 | 200 | 3 | 2/3 | 38 / 150 (mean 12.67 / 50.00) | — | — | 2.667; 123 → 123 | — | 1.000; 123 → 123 | 4.500 | -4.500 / -34.615 | 3/3 / -23.684 |
| >=1.1 | urban_macro_vr_g3 | G3 g3_break_ms=159 | 1.1 / 4 | 100 | 3 | 2/3 | 20 / 79 (mean 6.67 / 26.33) | — | — | 1.667; 64 → 64 | — | 1.667; 64 → 64 | 2.500 | -2.500 / -35.714 | 3/3 / -25.000 |
| >=1.1 | urban_macro_vr_g3 | G4 long-hold | 1.1 / 4 | 200 | 3 | 2/3 | 48 / 192 (mean 16.00 / 64.00) | — | — | 3.333; 154 → 154 | — | — | 1.500 | 2.500 / 15.625 | 3/3 / 12.500 |
| >=1.1 | urban_macro_vr_g3 | G4 long-hold | 1.1 / 4 | 100 | 3 | 2/3 | 30 / 121 (mean 10.00 / 40.33) | — | — | 3.333; 95 → 95 | — | — | 1.500 | 2.500 / 25.000 | 3/3 / 20.000 |
| >=1.1 | urban_macro_vr_g3 | G5 g5_intra_ratio=3 | 1.1 / 4 | 200 | 3 | 2/3 | 38 / 150 (mean 12.67 / 50.00) | — | — | 0.333; 123 → 123 | — | — | 0.500 | -0.500 / -3.846 | 3/3 / 0.000 |
| >=1.1 | urban_macro_vr_g3 | G5 g5_intra_ratio=3 | 1.1 / 4 | 100 | 3 | 2/3 | 20 / 79 (mean 6.67 / 26.33) | — | — | 0.333; 64 → 64 | — | — | 0.500 | -0.500 / -7.143 | 3/3 / 0.000 |

Sàn competitor được chốt trên train. Headroom tại sàn chung dùng cặp test đạt cùng mục tiêu C ở cả hai nhánh; policy và oracle được chấm với cùng C, còn số met thực tế được lưu riêng. Bảng báo thêm độ nhạy khi hai nhánh đạt đúng cùng số met. Dấu — biểu thị thiếu cặp, mẫu số hoặc policy đủ điều kiện trên train. Chẩn đoán channel là thiếu dung lượng khi một UE được toàn cell trong mô hình nới lỏng, gồm cả slot TDD không DL.

- W=200 ms, thiếu cặp I1 theo sàn chung ở 0/4 cell và 0/8 dòng cell–band.
- W=200 ms, thiếu cặp I1 theo cùng số met ở 0/4 cell và 1/8 dòng cell–band.
- W=100 ms, thiếu cặp I1 theo sàn chung ở 0/4 cell và 0/8 dòng cell–band.
- W=100 ms, thiếu cặp I1 theo cùng số met ở 0/4 cell và 1/8 dòng cell–band.

## Protected met ở control và missed ở cutover theo nguyên nhân

| Band tải thực | Cấu hình | Generator | Tải / rivals | W (ms) | I0 | I0+C | I1 | I2 | E |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|
| [1.0,1.1) | n78_smec_tdd_cg_g2_g4 | G2 g2_overlap_ms=20 | 1.1 / 4 | 200 | — | — | 0/0/0/0 | 0/0/0/0 | 0/0/0/0 |
| [1.0,1.1) | n78_smec_tdd_cg_g2_g4 | G2 g2_overlap_ms=20 | 1.1 / 4 | 100 | — | — | 0/0/0/0 | 0/0/0/0 | 0/0/0/0 |
| [1.0,1.1) | urban_macro_vr_g3 | G3 g3_break_ms=159 | 1.1 / 4 | 200 | — | — | 35/1/0/0 | — | 35/0/0/0 |
| [1.0,1.1) | urban_macro_vr_g3 | G3 g3_break_ms=159 | 1.1 / 4 | 100 | — | — | 24/0/0/0 | — | 24/0/0/0 |
| [1.0,1.1) | urban_macro_vr_g3 | G4 long-hold | 1.1 / 4 | 200 | — | — | 0/14/3/0 | — | — |
| [1.0,1.1) | urban_macro_vr_g3 | G4 long-hold | 1.1 / 4 | 100 | — | — | 0/14/3/0 | — | — |
| [1.0,1.1) | urban_macro_vr_g3 | G5 g5_intra_ratio=3 | 1.1 / 4 | 200 | — | — | 0/2/2/0 | — | — |
| [1.0,1.1) | urban_macro_vr_g3 | G5 g5_intra_ratio=3 | 1.1 / 4 | 100 | — | — | 0/2/2/0 | — | — |
| >=1.1 | n78_smec_tdd_cg_g2_g4 | G2 g2_overlap_ms=20 | 1.1 / 4 | 200 | — | — | 0/0/0/0 | 0/0/0/0 | 0/0/0/0 |
| >=1.1 | n78_smec_tdd_cg_g2_g4 | G2 g2_overlap_ms=20 | 1.1 / 4 | 100 | — | — | 0/0/0/0 | 0/0/0/0 | 0/0/0/0 |
| >=1.1 | urban_macro_vr_g3 | G3 g3_break_ms=159 | 1.1 / 4 | 200 | — | — | 8/0/0/0 | — | 8/0/0/0 |
| >=1.1 | urban_macro_vr_g3 | G3 g3_break_ms=159 | 1.1 / 4 | 100 | — | — | 5/0/0/0 | — | 5/0/0/0 |
| >=1.1 | urban_macro_vr_g3 | G4 long-hold | 1.1 / 4 | 200 | — | — | 0/9/1/0 | — | — |
| >=1.1 | urban_macro_vr_g3 | G4 long-hold | 1.1 / 4 | 100 | — | — | 0/9/1/0 | — | — |
| >=1.1 | urban_macro_vr_g3 | G5 g5_intra_ratio=3 | 1.1 / 4 | 200 | — | — | 0/1/0/0 | — | — |
| >=1.1 | urban_macro_vr_g3 | G5 g5_intra_ratio=3 | 1.1 / 4 | 100 | — | — | 0/1/0/0 | — | — |

Thứ tự trong mỗi ô là source expiry / RAN queue hoặc scheduling / channel / path-delay.
