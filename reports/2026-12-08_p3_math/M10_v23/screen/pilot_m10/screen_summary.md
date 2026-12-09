**Người thực hiện** Codex (job M10, theo brief do Claude soạn). Tác giả chưa đọc.

# M10 · Bảng phụ theo quy tắc sàn competitor của M8

Mỗi dòng dùng toàn bộ test seed của cell. Cột headroom dùng các cặp đạt sàn ở cả hai nhánh.

| Cell | W (ms) | Sàn train | Mức | Policy và trọng số | Protected control → cutover | Competitor control → cutover | Hụt sàn | Headroom (frame/ca và pp) | Cận RBG (pp) | Cùng số competitor (cặp và pp) |
|---|---:|---:|---|---|---|---|---:|---|---|---|
| urban_macro_vr_g3 G1 max-gap, 0.7 / 4, arrival | 200 | shed_w2_min 440/504 | I0 | — | — | — | — | — | — | — |
| urban_macro_vr_g3 G1 max-gap, 0.7 / 4, arrival | 200 | shed_w2_min 440/504 | I0+C | — | — | — | — | — | — | — |
| urban_macro_vr_g3 G1 max-gap, 0.7 / 4, arrival | 200 | shed_w2_min 440/504 | **I1** | EDF-drop-530@1 | 100 → 100 / 128 | 443 → 442 / 505 | 4/10 | +0.00 · +0.00 | [-3.95; +2.63] | 5/10 · -1.56 |
| urban_macro_vr_g3 G1 max-gap, 0.7 / 4, arrival | 200 | shed_w2_min 440/504 | I2 | PLAN-MPC-mean-delay2@8 | 100 → 96 / 128 | 443 → 445 / 505 | 3/10 | +0.29 · +2.25 | [-1.12; +4.49] | 7/10 · +2.22 |
| urban_macro_vr_g3 G1 max-gap, 0.7 / 4, arrival | 200 | shed_w2_min 440/504 | E | E/stale/EDF-drop-530@1 | 100 → 100 / 128 | 443 → 442 / 505 | 4/10 | +0.00 · +0.00 | [-3.95; +2.63] | 5/10 · -1.56 |
| urban_macro_vr_g3 G1 max-gap, 0.7 / 4, arrival | 200 | edf_w1_control 444/504 | I0 | — | — | — | — | — | — | — |
| urban_macro_vr_g3 G1 max-gap, 0.7 / 4, arrival | 200 | edf_w1_control 444/504 | I0+C | — | — | — | — | — | — | — |
| urban_macro_vr_g3 G1 max-gap, 0.7 / 4, arrival | 200 | edf_w1_control 444/504 | I1 | EDF-drop-530@0.5 | 94 → 90 / 128 | 449 → 451 / 505 | 3/10 | +0.71 · +5.62 | [-3.37; +13.48] | 6/10 · +2.60 |
| urban_macro_vr_g3 G1 max-gap, 0.7 / 4, arrival | 200 | edf_w1_control 444/504 | **I2** | PLAN-MPC-mean-delay2@1 | 98 → 93 / 128 | 446 → 449 / 505 | 4/10 | +1.00 · +7.89 | [-2.63; +15.79] | 6/10 · +2.60 |
| urban_macro_vr_g3 G1 max-gap, 0.7 / 4, arrival | 200 | edf_w1_control 444/504 | E | E/stale/EDF-drop-530@0.5 | 94 → 90 / 128 | 449 → 451 / 505 | 3/10 | +0.71 · +5.62 | [-3.37; +13.48] | 6/10 · +2.60 |
| urban_macro_vr_g3 G1 max-gap, 0.7 / 4, arrival | 100 | shed_w2_min 237/266 | I0 | — | — | — | — | — | — | — |
| urban_macro_vr_g3 G1 max-gap, 0.7 / 4, arrival | 100 | shed_w2_min 237/266 | I0+C | — | — | — | — | — | — | — |
| urban_macro_vr_g3 G1 max-gap, 0.7 / 4, arrival | 100 | shed_w2_min 237/266 | **I1** | EDF-drop-530@1 | 50 → 51 / 68 | 235 → 231 / 264 | 3/10 | +0.00 · +0.00 | [-8.51; +6.38] | 7/10 · -2.13 |
| urban_macro_vr_g3 G1 max-gap, 0.7 / 4, arrival | 100 | shed_w2_min 237/266 | I2 | PLAN-MPC-mean-delay2@8 | 49 → 49 / 68 | 235 → 233 / 264 | 3/10 | +0.00 · +0.00 | [-8.51; +6.38] | 8/10 · +1.85 |
| urban_macro_vr_g3 G1 max-gap, 0.7 / 4, arrival | 100 | shed_w2_min 237/266 | E | E/stale/EDF-drop-530@1 | 50 → 51 / 68 | 235 → 231 / 264 | 3/10 | +0.00 · +0.00 | [-8.51; +6.38] | 7/10 · -2.13 |
| urban_macro_vr_g3 G1 max-gap, 0.7 / 4, arrival | 100 | edf_w1_control 240/266 | I0 | — | — | — | — | — | — | — |
| urban_macro_vr_g3 G1 max-gap, 0.7 / 4, arrival | 100 | edf_w1_control 240/266 | I0+C | — | — | — | — | — | — | — |
| urban_macro_vr_g3 G1 max-gap, 0.7 / 4, arrival | 100 | edf_w1_control 240/266 | **I1** | EDF-drop-530@1 | 50 → 51 / 68 | 235 → 231 / 264 | 3/10 | +0.00 · +0.00 | [-8.51; +6.38] | 7/10 · -2.13 |
| urban_macro_vr_g3 G1 max-gap, 0.7 / 4, arrival | 100 | edf_w1_control 240/266 | I2 | PLAN-MPC-mean-delay2@1 | 50 → 47 / 68 | 236 → 235 / 264 | 3/10 | +0.43 · +6.38 | [-2.13; +12.77] | 7/10 · +2.13 |
| urban_macro_vr_g3 G1 max-gap, 0.7 / 4, arrival | 100 | edf_w1_control 240/266 | E | E/stale/EDF-drop-530@1 | 50 → 51 / 68 | 235 → 231 / 264 | 3/10 | +0.00 · +0.00 | [-8.51; +6.38] | 7/10 · -2.13 |
| urban_macro_vr_g3 G1 nominal, 0.7 / 1, arrival | 200 | shed_w2_min 110/124 | I0 | — | — | — | — | — | — | — |
| urban_macro_vr_g3 G1 nominal, 0.7 / 1, arrival | 200 | shed_w2_min 110/124 | I0+C | — | — | — | — | — | — | — |
| urban_macro_vr_g3 G1 nominal, 0.7 / 1, arrival | 200 | shed_w2_min 110/124 | **I1** | EDF-drop-530@8 | 104 → 103 / 128 | 127 → 127 / 127 | 0/10 | -0.10 · -0.78 | [-1.56; +0.78] | 10/10 · -0.78 |
| urban_macro_vr_g3 G1 nominal, 0.7 / 1, arrival | 200 | shed_w2_min 110/124 | I2 | PLAN-MPC-mean-delay2@8 | 104 → 103 / 128 | 127 → 127 / 127 | 0/10 | -0.10 · -0.78 | [-1.56; +0.78] | 10/10 · -0.78 |
| urban_macro_vr_g3 G1 nominal, 0.7 / 1, arrival | 200 | shed_w2_min 110/124 | E | E/stale/EDF-drop-530@8 | 104 → 103 / 128 | 127 → 127 / 127 | 0/10 | -0.10 · -0.78 | [-1.56; +0.78] | 10/10 · -0.78 |
| urban_macro_vr_g3 G1 nominal, 0.7 / 1, arrival | 200 | edf_w1_control 110/124 | I0 | — | — | — | — | — | — | — |
| urban_macro_vr_g3 G1 nominal, 0.7 / 1, arrival | 200 | edf_w1_control 110/124 | I0+C | — | — | — | — | — | — | — |
| urban_macro_vr_g3 G1 nominal, 0.7 / 1, arrival | 200 | edf_w1_control 110/124 | **I1** | EDF-drop-530@8 | 104 → 103 / 128 | 127 → 127 / 127 | 0/10 | -0.10 · -0.78 | [-1.56; +0.78] | 10/10 · -0.78 |
| urban_macro_vr_g3 G1 nominal, 0.7 / 1, arrival | 200 | edf_w1_control 110/124 | I2 | PLAN-MPC-mean-delay2@8 | 104 → 103 / 128 | 127 → 127 / 127 | 0/10 | -0.10 · -0.78 | [-1.56; +0.78] | 10/10 · -0.78 |
| urban_macro_vr_g3 G1 nominal, 0.7 / 1, arrival | 200 | edf_w1_control 110/124 | E | E/stale/EDF-drop-530@8 | 104 → 103 / 128 | 127 → 127 / 127 | 0/10 | -0.10 · -0.78 | [-1.56; +0.78] | 10/10 · -0.78 |
| urban_macro_vr_g3 G1 nominal, 0.7 / 1, arrival | 100 | shed_w2_min 59/66 | I0 | PF-default@4 | 51 → 52 / 68 | 66 → 66 / 66 | 0/10 | -0.20 · -2.94 | [-4.41; -1.47] | 10/10 · -2.94 |
| urban_macro_vr_g3 G1 nominal, 0.7 / 1, arrival | 100 | shed_w2_min 59/66 | I0+C | LEND-RR-fixed-priority-0@1 | 50 → 51 / 68 | 66 → 66 / 66 | 0/10 | -0.20 · -2.94 | [-4.41; -1.47] | 10/10 · -2.94 |
| urban_macro_vr_g3 G1 nominal, 0.7 / 1, arrival | 100 | shed_w2_min 59/66 | **I1** | EDF-drop-530@8 | 53 → 52 / 68 | 66 → 66 / 66 | 0/10 | +0.00 · +0.00 | [-1.47; +1.47] | 10/10 · +0.00 |
| urban_macro_vr_g3 G1 nominal, 0.7 / 1, arrival | 100 | shed_w2_min 59/66 | I2 | PLAN-MPC-mean-delay2@8 | 53 → 52 / 68 | 66 → 66 / 66 | 0/10 | +0.00 · +0.00 | [-1.47; +1.47] | 10/10 · +0.00 |
| urban_macro_vr_g3 G1 nominal, 0.7 / 1, arrival | 100 | shed_w2_min 59/66 | E | E/stale/EDF-drop-530@8 | 53 → 52 / 68 | 66 → 66 / 66 | 0/10 | +0.00 · +0.00 | [-1.47; +1.47] | 10/10 · +0.00 |
| urban_macro_vr_g3 G1 nominal, 0.7 / 1, arrival | 100 | edf_w1_control 59/66 | I0 | PF-default@4 | 51 → 52 / 68 | 66 → 66 / 66 | 0/10 | -0.20 · -2.94 | [-4.41; -1.47] | 10/10 · -2.94 |
| urban_macro_vr_g3 G1 nominal, 0.7 / 1, arrival | 100 | edf_w1_control 59/66 | I0+C | LEND-RR-fixed-priority-0@1 | 50 → 51 / 68 | 66 → 66 / 66 | 0/10 | -0.20 · -2.94 | [-4.41; -1.47] | 10/10 · -2.94 |
| urban_macro_vr_g3 G1 nominal, 0.7 / 1, arrival | 100 | edf_w1_control 59/66 | **I1** | EDF-drop-530@8 | 53 → 52 / 68 | 66 → 66 / 66 | 0/10 | +0.00 · +0.00 | [-1.47; +1.47] | 10/10 · +0.00 |
| urban_macro_vr_g3 G1 nominal, 0.7 / 1, arrival | 100 | edf_w1_control 59/66 | I2 | PLAN-MPC-mean-delay2@8 | 53 → 52 / 68 | 66 → 66 / 66 | 0/10 | +0.00 · +0.00 | [-1.47; +1.47] | 10/10 · +0.00 |
| urban_macro_vr_g3 G1 nominal, 0.7 / 1, arrival | 100 | edf_w1_control 59/66 | E | E/stale/EDF-drop-530@8 | 53 → 52 / 68 | 66 → 66 / 66 | 0/10 | +0.00 · +0.00 | [-1.47; +1.47] | 10/10 · +0.00 |
| urban_macro_vr_g3 G4 long-hold, 1.1 / 4, arrival | 200 | shed_w2_min 539/638 | I0 | — | — | — | — | — | — | — |
| urban_macro_vr_g3 G4 long-hold, 1.1 / 4, arrival | 200 | shed_w2_min 539/638 | I0+C | — | — | — | — | — | — | — |
| urban_macro_vr_g3 G4 long-hold, 1.1 / 4, arrival | 200 | shed_w2_min 539/638 | **I1** | shed-16@2 | 76 → 70 / 160 | 479 → 480 / 644 | 5/10 | -0.20 · -1.25 | [-17.50; +11.25] | 7/10 · +0.00 |
| urban_macro_vr_g3 G4 long-hold, 1.1 / 4, arrival | 200 | shed_w2_min 539/638 | I2 | — | — | — | — | — | — | — |
| urban_macro_vr_g3 G4 long-hold, 1.1 / 4, arrival | 200 | shed_w2_min 539/638 | E | E/stale/shed-16@2 | 76 → 70 / 160 | 479 → 480 / 644 | 5/10 | -0.20 · -1.25 | [-17.50; +11.25] | 7/10 · +0.00 |
| urban_macro_vr_g3 G4 long-hold, 1.1 / 4, arrival | 200 | edf_w1_control 504/638 | I0 | — | — | — | — | — | — | — |
| urban_macro_vr_g3 G4 long-hold, 1.1 / 4, arrival | 200 | edf_w1_control 504/638 | I0+C | — | — | — | — | — | — | — |
| urban_macro_vr_g3 G4 long-hold, 1.1 / 4, arrival | 200 | edf_w1_control 504/638 | I1 | shed-16@4 | 76 → 71 / 160 | 479 → 479 / 644 | 5/10 | -0.20 · -1.25 | [-8.75; +11.25] | 7/10 · -0.89 |
| urban_macro_vr_g3 G4 long-hold, 1.1 / 4, arrival | 200 | edf_w1_control 504/638 | I2 | — | — | — | — | — | — | — |
| urban_macro_vr_g3 G4 long-hold, 1.1 / 4, arrival | 200 | edf_w1_control 504/638 | **E** | E/pace-2x/shed-16@8 | 78 → 105 / 160 | 477 → 466 / 644 | 6/10 | -6.00 · -37.50 | [-42.19; -37.50] | 3/10 · +2.08 |
| urban_macro_vr_g3 G4 long-hold, 1.1 / 4, arrival | 100 | shed_w2_min 335/400 | I0 | — | — | — | — | — | — | — |
| urban_macro_vr_g3 G4 long-hold, 1.1 / 4, arrival | 100 | shed_w2_min 335/400 | I0+C | — | — | — | — | — | — | — |
| urban_macro_vr_g3 G4 long-hold, 1.1 / 4, arrival | 100 | shed_w2_min 335/400 | **I1** | shed-16@8 | 49 → 43 / 100 | 297 → 297 / 403 | 5/10 | -0.20 · -2.00 | [-18.00; +16.00] | 7/10 · +0.00 |
| urban_macro_vr_g3 G4 long-hold, 1.1 / 4, arrival | 100 | shed_w2_min 335/400 | I2 | — | — | — | — | — | — | — |
| urban_macro_vr_g3 G4 long-hold, 1.1 / 4, arrival | 100 | shed_w2_min 335/400 | E | E/stale/shed-16@8 | 49 → 43 / 100 | 297 → 297 / 403 | 5/10 | -0.20 · -2.00 | [-18.00; +16.00] | 7/10 · +0.00 |
| urban_macro_vr_g3 G4 long-hold, 1.1 / 4, arrival | 100 | edf_w1_control 318/400 | I0 | — | — | — | — | — | — | — |
| urban_macro_vr_g3 G4 long-hold, 1.1 / 4, arrival | 100 | edf_w1_control 318/400 | I0+C | — | — | — | — | — | — | — |
| urban_macro_vr_g3 G4 long-hold, 1.1 / 4, arrival | 100 | edf_w1_control 318/400 | I1 | shed-16@8 | 49 → 43 / 100 | 297 → 297 / 403 | 5/10 | -0.20 · -2.00 | [-14.00; +14.00] | 7/10 · +0.00 |
| urban_macro_vr_g3 G4 long-hold, 1.1 / 4, arrival | 100 | edf_w1_control 318/400 | I2 | — | — | — | — | — | — | — |
| urban_macro_vr_g3 G4 long-hold, 1.1 / 4, arrival | 100 | edf_w1_control 318/400 | **E** | E/pace-always/shed-16@0.5 | 75 → 61 / 100 | 289 → 284 / 403 | 6/10 | +1.75 · +17.50 | [+7.50; +17.50] | 5/10 · +6.00 |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 1.1 / 4, arrival | 200 | shed_w2_min 399/504 | I0 | — | — | — | — | — | — | — |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 1.1 / 4, arrival | 200 | shed_w2_min 399/504 | I0+C | — | — | — | — | — | — | — |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 1.1 / 4, arrival | 200 | shed_w2_min 399/504 | **I1** | shed-16@2 | 62 → 62 / 128 | 367 → 365 / 505 | 6/10 | +0.25 · +1.92 | [-17.31; +21.15] | 7/10 · +0.00 |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 1.1 / 4, arrival | 200 | shed_w2_min 399/504 | I2 | — | — | — | — | — | — | — |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 1.1 / 4, arrival | 200 | shed_w2_min 399/504 | E | E/stale/shed-16@2 | 62 → 62 / 128 | 367 → 365 / 505 | 6/10 | +0.25 · +1.92 | [-17.31; +21.15] | 7/10 · +0.00 |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 1.1 / 4, arrival | 200 | edf_w1_control 387/504 | I0 | — | — | — | — | — | — | — |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 1.1 / 4, arrival | 200 | edf_w1_control 387/504 | I0+C | — | — | — | — | — | — | — |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 1.1 / 4, arrival | 200 | edf_w1_control 387/504 | I1 | shed-16@2 | 62 → 62 / 128 | 367 → 365 / 505 | 6/10 | +0.25 · +1.92 | [-17.31; +19.23] | 7/10 · +0.00 |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 1.1 / 4, arrival | 200 | edf_w1_control 387/504 | I2 | — | — | — | — | — | — | — |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 1.1 / 4, arrival | 200 | edf_w1_control 387/504 | **E** | E/pace-always/shed-16@2 | 100 → 96 / 128 | 356 → 356 / 505 | 7/10 | +0.00 · +0.00 | [-2.56; +5.13] | 10/10 · +2.34 |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 1.1 / 4, arrival | 100 | shed_w2_min 212/266 | I0 | — | — | — | — | — | — | — |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 1.1 / 4, arrival | 100 | shed_w2_min 212/266 | I0+C | — | — | — | — | — | — | — |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 1.1 / 4, arrival | 100 | shed_w2_min 212/266 | I1 | shed-16@8 | 31 → 33 / 68 | 190 → 189 / 264 | 7/10 | -0.67 · -9.52 | [-14.29; +0.00] | 7/10 · +2.08 |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 1.1 / 4, arrival | 100 | shed_w2_min 212/266 | I2 | — | — | — | — | — | — | — |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 1.1 / 4, arrival | 100 | shed_w2_min 212/266 | **E** | E/pace-2x/shed-16@8 | 31 → 45 / 68 | 190 → 186 / 264 | 7/10 | -2.00 · -28.57 | [-33.33; -19.05] | 7/10 · -20.83 |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 1.1 / 4, arrival | 100 | edf_w1_control 205/266 | I0 | — | — | — | — | — | — | — |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 1.1 / 4, arrival | 100 | edf_w1_control 205/266 | I0+C | — | — | — | — | — | — | — |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 1.1 / 4, arrival | 100 | edf_w1_control 205/266 | I1 | shed-16@8 | 31 → 33 / 68 | 190 → 189 / 264 | 6/10 | -0.50 · -7.41 | [-18.52; +7.41] | 7/10 · +2.08 |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 1.1 / 4, arrival | 100 | edf_w1_control 205/266 | I2 | — | — | — | — | — | — | — |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 1.1 / 4, arrival | 100 | edf_w1_control 205/266 | **E** | E/pace-always/shed-16@2 | 50 → 47 / 68 | 185 → 185 / 264 | 8/10 | +0.00 · +0.00 | [-7.14; +7.14] | 10/10 · +4.41 |
