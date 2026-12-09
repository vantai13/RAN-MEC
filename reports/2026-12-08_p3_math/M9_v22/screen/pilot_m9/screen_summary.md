**Người thực hiện** Codex (job M9, theo brief do Claude soạn). Tác giả chưa đọc.

# M9 · Bảng phụ theo quy tắc sàn competitor của M8

Mỗi dòng dùng toàn bộ test seed của cell. Cột headroom dùng các cặp đạt sàn ở cả hai nhánh.

| Cell | W (ms) | Sàn train | Mức | Policy và trọng số | Protected control → cutover | Competitor control → cutover | Hụt sàn | Headroom (frame/ca và pp) | Cận RBG (pp) | Cùng số competitor (cặp và pp) |
|---|---:|---:|---|---|---|---|---:|---|---|---|
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=20, 1.1 / 4, arrival | 200 | shed_w2_min 395/519 | I0 | — | — | — | — | — | — | — |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=20, 1.1 / 4, arrival | 200 | shed_w2_min 395/519 | I0+C | — | — | — | — | — | — | — |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=20, 1.1 / 4, arrival | 200 | shed_w2_min 395/519 | I1 | EDF-drop-530@8 | 129 → 129 / 129 | 413 → 400 / 520 | 2/10 | +0.00 · +0.00 | [+0.00; +0.00] | 1/10 · +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=20, 1.1 / 4, arrival | 200 | shed_w2_min 395/519 | I2 | PLAN-MPC-mean-delay2@1 | 129 → 129 / 129 | 415 → 402 / 520 | 2/10 | +0.00 · +0.00 | [+0.00; +0.00] | 1/10 · +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=20, 1.1 / 4, arrival | 200 | shed_w2_min 395/519 | **E** | E/dedup/EDF-drop-530@1 | 129 → 129 / 129 | 414 → 414 / 520 | 1/10 | +0.00 · +0.00 | [+0.00; +0.00] | 10/10 · +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=20, 1.1 / 4, arrival | 200 | edf_w1_control 418/519 | I0 | — | — | — | — | — | — | — |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=20, 1.1 / 4, arrival | 200 | edf_w1_control 418/519 | I0+C | — | — | — | — | — | — | — |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=20, 1.1 / 4, arrival | 200 | edf_w1_control 418/519 | I1 | — | — | — | — | — | — | — |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=20, 1.1 / 4, arrival | 200 | edf_w1_control 418/519 | I2 | — | — | — | — | — | — | — |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=20, 1.1 / 4, arrival | 200 | edf_w1_control 418/519 | **E** | E/dedup/EDF-drop-530@1 | 129 → 129 / 129 | 414 → 414 / 520 | 5/10 | +0.00 · +0.00 | [+0.00; +0.00] | 10/10 · +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=20, 1.1 / 4, arrival | 100 | shed_w2_min 211/281 | I0 | — | — | — | — | — | — | — |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=20, 1.1 / 4, arrival | 100 | shed_w2_min 211/281 | I0+C | — | — | — | — | — | — | — |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=20, 1.1 / 4, arrival | 100 | shed_w2_min 211/281 | I1 | EDF-drop-530@8 | 69 → 69 / 69 | 220 → 208 / 279 | 7/10 | +0.00 · +0.00 | [+0.00; +0.00] | 1/10 · +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=20, 1.1 / 4, arrival | 100 | shed_w2_min 211/281 | I2 | PLAN-MPC-mean-delay2@1 | 69 → 69 / 69 | 223 → 211 / 279 | 5/10 | +0.00 · +0.00 | [+0.00; +0.00] | 1/10 · +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=20, 1.1 / 4, arrival | 100 | shed_w2_min 211/281 | **E** | E/dedup/EDF-drop-530@1 | 69 → 69 / 69 | 222 → 222 / 279 | 2/10 | +0.00 · +0.00 | [+0.00; +0.00] | 10/10 · +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=20, 1.1 / 4, arrival | 100 | edf_w1_control 230/281 | I0 | — | — | — | — | — | — | — |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=20, 1.1 / 4, arrival | 100 | edf_w1_control 230/281 | I0+C | — | — | — | — | — | — | — |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=20, 1.1 / 4, arrival | 100 | edf_w1_control 230/281 | I1 | — | — | — | — | — | — | — |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=20, 1.1 / 4, arrival | 100 | edf_w1_control 230/281 | I2 | — | — | — | — | — | — | — |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=20, 1.1 / 4, arrival | 100 | edf_w1_control 230/281 | **E** | E/dedup/EDF-drop-530@1 | 69 → 69 / 69 | 222 → 222 / 279 | 6/10 | +0.00 · +0.00 | [+0.00; +0.00] | 10/10 · +0.00 |
| urban_macro_vr_g3 G3 g3_break_ms=159, 1.1 / 4, arrival | 200 | shed_w2_min 429/504 | I0 | — | — | — | — | — | — | — |
| urban_macro_vr_g3 G3 g3_break_ms=159, 1.1 / 4, arrival | 200 | shed_w2_min 429/504 | I0+C | — | — | — | — | — | — | — |
| urban_macro_vr_g3 G3 g3_break_ms=159, 1.1 / 4, arrival | 200 | shed_w2_min 429/504 | I1 | shed-16@2 | 62 → 18 / 128 | 380 → 391 / 505 | 5/10 | -5.00 · -38.46 | [-38.46; -26.15] | 6/10 · -22.37 |
| urban_macro_vr_g3 G3 g3_break_ms=159, 1.1 / 4, arrival | 200 | shed_w2_min 429/504 | I2 | — | — | — | — | — | — | — |
| urban_macro_vr_g3 G3 g3_break_ms=159, 1.1 / 4, arrival | 200 | shed_w2_min 429/504 | **E** | E/pace-2x/shed-16@2 | 62 → 29 / 128 | 380 → 389 / 505 | 5/10 | -7.00 · -53.85 | [-53.85; -41.54] | 4/10 · -43.14 |
| urban_macro_vr_g3 G3 g3_break_ms=159, 1.1 / 4, arrival | 200 | edf_w1_control 395/504 | I0 | — | — | — | — | — | — | — |
| urban_macro_vr_g3 G3 g3_break_ms=159, 1.1 / 4, arrival | 200 | edf_w1_control 395/504 | I0+C | — | — | — | — | — | — | — |
| urban_macro_vr_g3 G3 g3_break_ms=159, 1.1 / 4, arrival | 200 | edf_w1_control 395/504 | **I1** | EDF-drop-530@1 | 103 → 32 / 128 | 361 → 389 / 505 | 6/10 | -0.25 · -1.92 | [-1.92; -1.92] | 4/10 · -1.96 |
| urban_macro_vr_g3 G3 g3_break_ms=159, 1.1 / 4, arrival | 200 | edf_w1_control 395/504 | I2 | PLAN-MPC-mean-delay2@8 | 102 → 32 / 128 | 363 → 388 / 505 | 6/10 | -0.50 · -3.85 | [-3.85; -3.85] | 4/10 · -3.92 |
| urban_macro_vr_g3 G3 g3_break_ms=159, 1.1 / 4, arrival | 200 | edf_w1_control 395/504 | E | E/stale/EDF-drop-530@1 | 103 → 32 / 128 | 361 → 389 / 505 | 6/10 | -0.25 · -1.92 | [-1.92; -1.92] | 4/10 · -1.96 |
| urban_macro_vr_g3 G3 g3_break_ms=159, 1.1 / 4, arrival | 100 | shed_w2_min 225/266 | I0 | — | — | — | — | — | — | — |
| urban_macro_vr_g3 G3 g3_break_ms=159, 1.1 / 4, arrival | 100 | shed_w2_min 225/266 | I0+C | — | — | — | — | — | — | — |
| urban_macro_vr_g3 G3 g3_break_ms=159, 1.1 / 4, arrival | 100 | shed_w2_min 225/266 | **I1** | shed-16@8 | 33 → 4 / 68 | 199 → 200 / 264 | 5/10 | -3.00 · -42.86 | [-42.86; -25.71] | 9/10 · -27.87 |
| urban_macro_vr_g3 G3 g3_break_ms=159, 1.1 / 4, arrival | 100 | shed_w2_min 225/266 | I2 | — | — | — | — | — | — | — |
| urban_macro_vr_g3 G3 g3_break_ms=159, 1.1 / 4, arrival | 100 | shed_w2_min 225/266 | E | E/stale/shed-16@8 | 33 → 4 / 68 | 199 → 200 / 264 | 5/10 | -3.00 · -42.86 | [-42.86; -25.71] | 9/10 · -27.87 |
| urban_macro_vr_g3 G3 g3_break_ms=159, 1.1 / 4, arrival | 100 | edf_w1_control 210/266 | I0 | — | — | — | — | — | — | — |
| urban_macro_vr_g3 G3 g3_break_ms=159, 1.1 / 4, arrival | 100 | edf_w1_control 210/266 | I0+C | — | — | — | — | — | — | — |
| urban_macro_vr_g3 G3 g3_break_ms=159, 1.1 / 4, arrival | 100 | edf_w1_control 210/266 | I1 | EDF-drop-530@8 | 53 → 7 / 68 | 187 → 199 / 264 | 6/10 | +0.00 · +0.00 | [+0.00; +0.00] | 5/10 · +0.00 |
| urban_macro_vr_g3 G3 g3_break_ms=159, 1.1 / 4, arrival | 100 | edf_w1_control 210/266 | **I2** | PLAN-MPC-mean-delay2@8 | 51 → 6 / 68 | 190 → 199 / 264 | 6/10 | -0.25 · -3.57 | [-3.57; -3.57] | 6/10 · -2.50 |
| urban_macro_vr_g3 G3 g3_break_ms=159, 1.1 / 4, arrival | 100 | edf_w1_control 210/266 | E | E/stale/EDF-drop-530@8 | 53 → 7 / 68 | 187 → 199 / 264 | 6/10 | +0.00 · +0.00 | [+0.00; +0.00] | 5/10 · +0.00 |
| urban_macro_vr_g3 G4 long-hold, 1.1 / 4, arrival | 200 | shed_w2_min 532/638 | I0 | — | — | — | — | — | — | — |
| urban_macro_vr_g3 G4 long-hold, 1.1 / 4, arrival | 200 | shed_w2_min 532/638 | I0+C | — | — | — | — | — | — | — |
| urban_macro_vr_g3 G4 long-hold, 1.1 / 4, arrival | 200 | shed_w2_min 532/638 | **I1** | shed-16@2 | 97 → 70 / 160 | 475 → 480 / 644 | 5/10 | +2.00 · +12.50 | [-3.75; +22.50] | 7/10 · +10.71 |
| urban_macro_vr_g3 G4 long-hold, 1.1 / 4, arrival | 200 | shed_w2_min 532/638 | I2 | — | — | — | — | — | — | — |
| urban_macro_vr_g3 G4 long-hold, 1.1 / 4, arrival | 200 | shed_w2_min 532/638 | E | E/stale/shed-16@2 | 97 → 70 / 160 | 475 → 480 / 644 | 5/10 | +2.00 · +12.50 | [-3.75; +22.50] | 7/10 · +10.71 |
| urban_macro_vr_g3 G4 long-hold, 1.1 / 4, arrival | 200 | edf_w1_control 503/638 | I0 | — | — | — | — | — | — | — |
| urban_macro_vr_g3 G4 long-hold, 1.1 / 4, arrival | 200 | edf_w1_control 503/638 | I0+C | — | — | — | — | — | — | — |
| urban_macro_vr_g3 G4 long-hold, 1.1 / 4, arrival | 200 | edf_w1_control 503/638 | I1 | shed-16@4 | 97 → 71 / 160 | 474 → 479 / 644 | 5/10 | +2.00 · +12.50 | [+5.00; +22.50] | 5/10 · +8.75 |
| urban_macro_vr_g3 G4 long-hold, 1.1 / 4, arrival | 200 | edf_w1_control 503/638 | I2 | — | — | — | — | — | — | — |
| urban_macro_vr_g3 G4 long-hold, 1.1 / 4, arrival | 200 | edf_w1_control 503/638 | **E** | E/pace-always/shed-16@0.5 | 131 → 110 / 160 | 462 → 460 / 644 | 6/10 | +2.25 · +14.06 | [+9.38; +14.06] | 5/10 · +5.00 |
| urban_macro_vr_g3 G4 long-hold, 1.1 / 4, arrival | 100 | shed_w2_min 328/400 | I0 | — | — | — | — | — | — | — |
| urban_macro_vr_g3 G4 long-hold, 1.1 / 4, arrival | 100 | shed_w2_min 328/400 | I0+C | — | — | — | — | — | — | — |
| urban_macro_vr_g3 G4 long-hold, 1.1 / 4, arrival | 100 | shed_w2_min 328/400 | **I1** | shed-16@4 | 69 → 43 / 100 | 292 → 297 / 403 | 5/10 | +2.00 · +20.00 | [+6.00; +32.00] | 5/10 · +14.00 |
| urban_macro_vr_g3 G4 long-hold, 1.1 / 4, arrival | 100 | shed_w2_min 328/400 | I2 | — | — | — | — | — | — | — |
| urban_macro_vr_g3 G4 long-hold, 1.1 / 4, arrival | 100 | shed_w2_min 328/400 | E | E/stale/shed-16@4 | 69 → 43 / 100 | 292 → 297 / 403 | 5/10 | +2.00 · +20.00 | [+6.00; +32.00] | 5/10 · +14.00 |
| urban_macro_vr_g3 G4 long-hold, 1.1 / 4, arrival | 100 | edf_w1_control 317/400 | I0 | — | — | — | — | — | — | — |
| urban_macro_vr_g3 G4 long-hold, 1.1 / 4, arrival | 100 | edf_w1_control 317/400 | I0+C | — | — | — | — | — | — | — |
| urban_macro_vr_g3 G4 long-hold, 1.1 / 4, arrival | 100 | edf_w1_control 317/400 | I1 | shed-16@8 | 69 → 43 / 100 | 290 → 297 / 403 | 5/10 | +2.00 · +20.00 | [+8.00; +32.00] | 5/10 · +14.00 |
| urban_macro_vr_g3 G4 long-hold, 1.1 / 4, arrival | 100 | edf_w1_control 317/400 | I2 | — | — | — | — | — | — | — |
| urban_macro_vr_g3 G4 long-hold, 1.1 / 4, arrival | 100 | edf_w1_control 317/400 | **E** | E/pace-always/shed-16@0.5 | 82 → 61 / 100 | 286 → 284 / 403 | 6/10 | +2.25 · +22.50 | [+12.50; +22.50] | 5/10 · +8.00 |
| urban_macro_vr_g3 G4 long-hold, 1.1 / 4, release | 200 | shed_w2_min 530/638 | I0 | — | — | — | — | — | — | — |
| urban_macro_vr_g3 G4 long-hold, 1.1 / 4, release | 200 | shed_w2_min 530/638 | I0+C | — | — | — | — | — | — | — |
| urban_macro_vr_g3 G4 long-hold, 1.1 / 4, release | 200 | shed_w2_min 530/638 | **I1** | shed-16@2 | 59 → 44 / 160 | 474 → 477 / 644 | 5/10 | -0.80 · -5.00 | [-21.25; +13.75] | 9/10 · -6.25 |
| urban_macro_vr_g3 G4 long-hold, 1.1 / 4, release | 200 | shed_w2_min 530/638 | I2 | — | — | — | — | — | — | — |
| urban_macro_vr_g3 G4 long-hold, 1.1 / 4, release | 200 | shed_w2_min 530/638 | E | E/stale/shed-16@2 | 59 → 44 / 160 | 474 → 477 / 644 | 5/10 | -0.80 · -5.00 | [-21.25; +13.75] | 9/10 · -6.25 |
| urban_macro_vr_g3 G4 long-hold, 1.1 / 4, release | 200 | edf_w1_control 517/638 | I0 | — | — | — | — | — | — | — |
| urban_macro_vr_g3 G4 long-hold, 1.1 / 4, release | 200 | edf_w1_control 517/638 | I0+C | — | — | — | — | — | — | — |
| urban_macro_vr_g3 G4 long-hold, 1.1 / 4, release | 200 | edf_w1_control 517/638 | **I1** | EDF-drop-530@1 | 105 → 79 / 160 | 464 → 470 / 644 | 6/10 | +0.00 · +0.00 | [-3.12; +3.12] | 7/10 · +0.00 |
| urban_macro_vr_g3 G4 long-hold, 1.1 / 4, release | 200 | edf_w1_control 517/638 | I2 | — | — | — | — | — | — | — |
| urban_macro_vr_g3 G4 long-hold, 1.1 / 4, release | 200 | edf_w1_control 517/638 | E | E/stale/EDF-drop-530@1 | 105 → 79 / 160 | 464 → 470 / 644 | 6/10 | +0.00 · +0.00 | [-3.12; +3.12] | 7/10 · +0.00 |
| urban_macro_vr_g3 G4 long-hold, 1.1 / 4, release | 100 | shed_w2_min 329/400 | I0 | — | — | — | — | — | — | — |
| urban_macro_vr_g3 G4 long-hold, 1.1 / 4, release | 100 | shed_w2_min 329/400 | I0+C | — | — | — | — | — | — | — |
| urban_macro_vr_g3 G4 long-hold, 1.1 / 4, release | 100 | shed_w2_min 329/400 | **I1** | shed-16@2 | 37 → 22 / 100 | 292 → 295 / 403 | 5/10 | -0.80 · -8.00 | [-12.00; +8.00] | 9/10 · -10.00 |
| urban_macro_vr_g3 G4 long-hold, 1.1 / 4, release | 100 | shed_w2_min 329/400 | I2 | — | — | — | — | — | — | — |
| urban_macro_vr_g3 G4 long-hold, 1.1 / 4, release | 100 | shed_w2_min 329/400 | E | E/stale/shed-16@2 | 37 → 22 / 100 | 292 → 295 / 403 | 5/10 | -0.80 · -8.00 | [-12.00; +8.00] | 9/10 · -10.00 |
| urban_macro_vr_g3 G4 long-hold, 1.1 / 4, release | 100 | edf_w1_control 324/400 | I0 | — | — | — | — | — | — | — |
| urban_macro_vr_g3 G4 long-hold, 1.1 / 4, release | 100 | edf_w1_control 324/400 | I0+C | — | — | — | — | — | — | — |
| urban_macro_vr_g3 G4 long-hold, 1.1 / 4, release | 100 | edf_w1_control 324/400 | I1 | EDF-drop-530@2 | 64 → 38 / 100 | 290 → 295 / 403 | 6/10 | +0.00 · +0.00 | [+0.00; +0.00] | 7/10 · +0.00 |
| urban_macro_vr_g3 G4 long-hold, 1.1 / 4, release | 100 | edf_w1_control 324/400 | **I2** | PLAN-MPC-mean-delay2@2 | 63 → 37 / 100 | 290 → 295 / 403 | 6/10 | +0.00 · +0.00 | [+0.00; +0.00] | 7/10 · +0.00 |
| urban_macro_vr_g3 G4 long-hold, 1.1 / 4, release | 100 | edf_w1_control 324/400 | E | E/stale/EDF-drop-530@2 | 64 → 38 / 100 | 290 → 295 / 403 | 6/10 | +0.00 · +0.00 | [+0.00; +0.00] | 7/10 · +0.00 |
| urban_macro_vr_g3 G4 long-hold, 0.9 / 1, arrival | 200 | shed_w2_min 138/157 | I0 | — | — | — | — | — | — | — |
| urban_macro_vr_g3 G4 long-hold, 0.9 / 1, arrival | 200 | shed_w2_min 138/157 | I0+C | — | — | — | — | — | — | — |
| urban_macro_vr_g3 G4 long-hold, 0.9 / 1, arrival | 200 | shed_w2_min 138/157 | I1 | shed-16@8 | 98 → 72 / 160 | 120 → 118 / 162 | 3/10 | +1.86 · +11.61 | [+4.46; +11.61] | 8/10 · +10.16 |
| urban_macro_vr_g3 G4 long-hold, 0.9 / 1, arrival | 200 | shed_w2_min 138/157 | I2 | — | — | — | — | — | — | — |
| urban_macro_vr_g3 G4 long-hold, 0.9 / 1, arrival | 200 | shed_w2_min 138/157 | **E** | E/pace-always/shed-16@8 | 132 → 112 / 160 | 120 → 115 / 162 | 3/10 | +1.71 · +10.71 | [+3.57; +10.71] | 6/10 · +8.33 |
| urban_macro_vr_g3 G4 long-hold, 0.9 / 1, arrival | 200 | edf_w1_control 139/157 | I0 | — | — | — | — | — | — | — |
| urban_macro_vr_g3 G4 long-hold, 0.9 / 1, arrival | 200 | edf_w1_control 139/157 | I0+C | — | — | — | — | — | — | — |
| urban_macro_vr_g3 G4 long-hold, 0.9 / 1, arrival | 200 | edf_w1_control 139/157 | I1 | — | — | — | — | — | — | — |
| urban_macro_vr_g3 G4 long-hold, 0.9 / 1, arrival | 200 | edf_w1_control 139/157 | I2 | — | — | — | — | — | — | — |
| urban_macro_vr_g3 G4 long-hold, 0.9 / 1, arrival | 200 | edf_w1_control 139/157 | E | — | — | — | — | — | — | — |
| urban_macro_vr_g3 G4 long-hold, 0.9 / 1, arrival | 100 | shed_w2_min 88/99 | I0 | — | — | — | — | — | — | — |
| urban_macro_vr_g3 G4 long-hold, 0.9 / 1, arrival | 100 | shed_w2_min 88/99 | **I0+C** | LEND-RR-fixed-priority-0@2 | 75 → 66 / 100 | 78 → 74 / 101 | 3/10 | +0.14 · +1.43 | [-10.00; +1.43] | 8/10 · +1.25 |
| urban_macro_vr_g3 G4 long-hold, 0.9 / 1, arrival | 100 | shed_w2_min 88/99 | I1 | shed-16@8 | 69 → 43 / 100 | 78 → 76 / 101 | 3/10 | +1.86 · +18.57 | [+7.14; +18.57] | 8/10 · +16.25 |
| urban_macro_vr_g3 G4 long-hold, 0.9 / 1, arrival | 100 | shed_w2_min 88/99 | I2 | — | — | — | — | — | — | — |
| urban_macro_vr_g3 G4 long-hold, 0.9 / 1, arrival | 100 | shed_w2_min 88/99 | E | E/pace-always/shed-16@8 | 83 → 63 / 100 | 78 → 73 / 101 | 3/10 | +1.71 · +17.14 | [+5.71; +17.14] | 6/10 · +13.33 |
| urban_macro_vr_g3 G4 long-hold, 0.9 / 1, arrival | 100 | edf_w1_control 88/99 | I0 | — | — | — | — | — | — | — |
| urban_macro_vr_g3 G4 long-hold, 0.9 / 1, arrival | 100 | edf_w1_control 88/99 | **I0+C** | LEND-RR-fixed-priority-0@2 | 75 → 66 / 100 | 78 → 74 / 101 | 3/10 | +0.14 · +1.43 | [-10.00; +1.43] | 8/10 · +1.25 |
| urban_macro_vr_g3 G4 long-hold, 0.9 / 1, arrival | 100 | edf_w1_control 88/99 | I1 | shed-16@8 | 69 → 43 / 100 | 78 → 76 / 101 | 3/10 | +1.86 · +18.57 | [+7.14; +18.57] | 8/10 · +16.25 |
| urban_macro_vr_g3 G4 long-hold, 0.9 / 1, arrival | 100 | edf_w1_control 88/99 | I2 | — | — | — | — | — | — | — |
| urban_macro_vr_g3 G4 long-hold, 0.9 / 1, arrival | 100 | edf_w1_control 88/99 | E | E/pace-always/shed-16@8 | 83 → 63 / 100 | 78 → 73 / 101 | 3/10 | +1.71 · +17.14 | [+5.71; +17.14] | 6/10 · +13.33 |
| urban_macro_vr_g3 G5 g5_intra_ratio=3, 1.1 / 4, arrival | 200 | shed_w2_min 429/504 | I0 | — | — | — | — | — | — | — |
| urban_macro_vr_g3 G5 g5_intra_ratio=3, 1.1 / 4, arrival | 200 | shed_w2_min 429/504 | I0+C | — | — | — | — | — | — | — |
| urban_macro_vr_g3 G5 g5_intra_ratio=3, 1.1 / 4, arrival | 200 | shed_w2_min 429/504 | **I1** | shed-16@2 | 61 → 56 / 128 | 381 → 381 / 505 | 5/10 | -0.40 · -3.08 | [-13.85; +9.23] | 10/10 · +0.00 |
| urban_macro_vr_g3 G5 g5_intra_ratio=3, 1.1 / 4, arrival | 200 | shed_w2_min 429/504 | I2 | — | — | — | — | — | — | — |
| urban_macro_vr_g3 G5 g5_intra_ratio=3, 1.1 / 4, arrival | 200 | shed_w2_min 429/504 | E | E/stale/shed-16@2 | 61 → 56 / 128 | 381 → 381 / 505 | 5/10 | -0.40 · -3.08 | [-13.85; +9.23] | 10/10 · +0.00 |
| urban_macro_vr_g3 G5 g5_intra_ratio=3, 1.1 / 4, arrival | 200 | edf_w1_control 396/504 | I0 | — | — | — | — | — | — | — |
| urban_macro_vr_g3 G5 g5_intra_ratio=3, 1.1 / 4, arrival | 200 | edf_w1_control 396/504 | I0+C | — | — | — | — | — | — | — |
| urban_macro_vr_g3 G5 g5_intra_ratio=3, 1.1 / 4, arrival | 200 | edf_w1_control 396/504 | **I1** | EDF-drop-530@1 | 102 → 96 / 128 | 362 → 366 / 505 | 6/10 | -0.25 · -1.92 | [-1.92; -1.92] | 8/10 · +1.96 |
| urban_macro_vr_g3 G5 g5_intra_ratio=3, 1.1 / 4, arrival | 200 | edf_w1_control 396/504 | I2 | PLAN-MPC-mean-delay2@8 | 101 → 94 / 128 | 364 → 367 / 505 | 6/10 | +0.00 · +0.00 | [+0.00; +0.00] | 8/10 · +1.96 |
| urban_macro_vr_g3 G5 g5_intra_ratio=3, 1.1 / 4, arrival | 200 | edf_w1_control 396/504 | E | E/stale/EDF-drop-530@1 | 102 → 96 / 128 | 362 → 366 / 505 | 6/10 | -0.25 · -1.92 | [-1.92; -1.92] | 8/10 · +1.96 |
| urban_macro_vr_g3 G5 g5_intra_ratio=3, 1.1 / 4, arrival | 100 | shed_w2_min 225/266 | I0 | — | — | — | — | — | — | — |
| urban_macro_vr_g3 G5 g5_intra_ratio=3, 1.1 / 4, arrival | 100 | shed_w2_min 225/266 | I0+C | — | — | — | — | — | — | — |
| urban_macro_vr_g3 G5 g5_intra_ratio=3, 1.1 / 4, arrival | 100 | shed_w2_min 225/266 | **I1** | shed-16@8 | 33 → 28 / 68 | 199 → 199 / 264 | 5/10 | -0.40 · -5.71 | [-20.00; +11.43] | 10/10 · +0.00 |
| urban_macro_vr_g3 G5 g5_intra_ratio=3, 1.1 / 4, arrival | 100 | shed_w2_min 225/266 | I2 | — | — | — | — | — | — | — |
| urban_macro_vr_g3 G5 g5_intra_ratio=3, 1.1 / 4, arrival | 100 | shed_w2_min 225/266 | E | E/stale/shed-16@8 | 33 → 28 / 68 | 199 → 199 / 264 | 5/10 | -0.40 · -5.71 | [-20.00; +11.43] | 10/10 · +0.00 |
| urban_macro_vr_g3 G5 g5_intra_ratio=3, 1.1 / 4, arrival | 100 | edf_w1_control 210/266 | I0 | — | — | — | — | — | — | — |
| urban_macro_vr_g3 G5 g5_intra_ratio=3, 1.1 / 4, arrival | 100 | edf_w1_control 210/266 | I0+C | — | — | — | — | — | — | — |
| urban_macro_vr_g3 G5 g5_intra_ratio=3, 1.1 / 4, arrival | 100 | edf_w1_control 210/266 | I1 | EDF-drop-530@8 | 53 → 46 / 68 | 187 → 190 / 264 | 6/10 | +0.00 · +0.00 | [+0.00; +0.00] | 9/10 · +3.28 |
| urban_macro_vr_g3 G5 g5_intra_ratio=3, 1.1 / 4, arrival | 100 | edf_w1_control 210/266 | **I2** | PLAN-MPC-mean-delay2@8 | 51 → 44 / 68 | 190 → 192 / 264 | 6/10 | +0.00 · +0.00 | [+0.00; +0.00] | 9/10 · +3.28 |
| urban_macro_vr_g3 G5 g5_intra_ratio=3, 1.1 / 4, arrival | 100 | edf_w1_control 210/266 | E | E/stale/EDF-drop-530@8 | 53 → 46 / 68 | 187 → 190 / 264 | 6/10 | +0.00 · +0.00 | [+0.00; +0.00] | 9/10 · +3.28 |
