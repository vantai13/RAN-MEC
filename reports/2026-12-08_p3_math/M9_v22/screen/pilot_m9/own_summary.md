**Người thực hiện** Codex (job M9, theo brief do Claude soạn). Tác giả chưa đọc.

# M9 · Headroom tại điểm riêng

Cờ sàng lọc cần `H_switch` thấp nhất qua các mức đạt ít nhất 10 pp và cận dưới RBG dương ở cả W=200 và W=100 ms. Khi oracle chỉ có cận, dùng đầu dưới để xác nhận ngưỡng. Stop rule của PROBLEM_v2 dùng đánh giá toàn lượt ở cùng mức competitor.

**Cờ sàng lọc** 0/6 cell.

| Cell | W (ms) | Mức | Cặp test | c_ctrl | c_cut | H_fixed (pp) | H_switch (pp) | H_switch RBG (pp) |
|---|---:|---|---:|---|---|---:|---:|---:|
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=20, 1.1 / 4, arrival | 200 | I0 | 10 | EXP-rule-2@1 | EXP-rule-2@1 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=20, 1.1 / 4, arrival | 200 | I0+C | 10 | LEND-RR-fixed-priority-0@4 | LEND-RR-fixed-priority-0@8 | +8.53 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=20, 1.1 / 4, arrival | 200 | I1 | 10 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=20, 1.1 / 4, arrival | 200 | I2 | 10 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=20, 1.1 / 4, arrival | 200 | E | 10 | E/dedup/EDF-drop-530@0.5 | E/dedup/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=20, 1.1 / 4, arrival | 200 | all | 10 | E/dedup/EDF-drop-530@0.5 | E/dedup/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=20, 1.1 / 4, arrival | 100 | I0 | 10 | EXP-rule-2@1 | EXP-rule-2@1 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=20, 1.1 / 4, arrival | 100 | I0+C | 10 | LEND-RR-fixed-priority-0@4 | LEND-RR-fixed-priority-0@8 | +15.94 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=20, 1.1 / 4, arrival | 100 | I1 | 10 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=20, 1.1 / 4, arrival | 100 | I2 | 10 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=20, 1.1 / 4, arrival | 100 | E | 10 | E/dedup/EDF-drop-530@0.5 | E/dedup/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=20, 1.1 / 4, arrival | 100 | all | 10 | E/dedup/EDF-drop-530@0.5 | E/dedup/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_macro_vr_g3 G3 g3_break_ms=159, 1.1 / 4, arrival | 200 | I0 | 10 | EXP-rule-2@4 | EXP-rule-2@4 | -1.56 | -1.56 | -1.56 |
| urban_macro_vr_g3 G3 g3_break_ms=159, 1.1 / 4, arrival | 200 | I0+C | 10 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@4 | -15.62 | -15.62 | [-15.62, -9.38] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 1.1 / 4, arrival | 200 | I1 | 10 | EDF-drop-530@1 | EDF-drop-530@1 | -0.78 | -0.78 | [-1.56, +0.00] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 1.1 / 4, arrival | 200 | I2 | 10 | PLAN-MPC-mean-delay2@4 | PLAN-MPC-mean-delay2@4 | -1.56 | -1.56 | [-1.56, -0.78] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 1.1 / 4, arrival | 200 | E | 10 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@1 | -0.78 | -0.78 | [-1.56, +0.00] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 1.1 / 4, arrival | 200 | all | 10 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@1 | -0.78 | -0.78 | [-1.56, +0.00] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 1.1 / 4, arrival | 100 | I0 | 10 | EXP-rule-2@4 | EXP-rule-2@4 | -1.47 | -1.47 | -1.47 |
| urban_macro_vr_g3 G3 g3_break_ms=159, 1.1 / 4, arrival | 100 | I0+C | 10 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -22.06 | -22.06 | [-22.06, -20.59] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 1.1 / 4, arrival | 100 | I1 | 10 | EDF-drop-530@1 | EDF-drop-530@1 | -2.94 | -2.94 | [-2.94, -1.47] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 1.1 / 4, arrival | 100 | I2 | 10 | PLAN-MPC-mean-delay2@4 | PLAN-MPC-mean-delay2@4 | -1.47 | -1.47 | [-1.47, +0.00] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 1.1 / 4, arrival | 100 | E | 10 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@1 | -2.94 | -2.94 | [-2.94, -1.47] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 1.1 / 4, arrival | 100 | all | 10 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@1 | -2.94 | -2.94 | [-2.94, -1.47] |
| urban_macro_vr_g3 G4 long-hold, 1.1 / 4, arrival | 200 | I0 | 10 | EXP-rule-2@4 | EXP-rule-2@8 | +1.88 | +0.62 | [-3.12, +0.62] |
| urban_macro_vr_g3 G4 long-hold, 1.1 / 4, arrival | 200 | I0+C | 10 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@4 | +1.25 | -1.25 | [-6.88, +4.38] |
| urban_macro_vr_g3 G4 long-hold, 1.1 / 4, arrival | 200 | I1 | 10 | EDF-drop-530@1 | EDF-drop-530@1 | +2.50 | +2.50 | [-0.62, +3.12] |
| urban_macro_vr_g3 G4 long-hold, 1.1 / 4, arrival | 200 | I2 | 10 | PLAN-MPC-mean-delay2@4 | PLAN-MPC-mean-delay2@4 | +4.38 | +4.38 | [+0.62, +5.00] |
| urban_macro_vr_g3 G4 long-hold, 1.1 / 4, arrival | 200 | E | 10 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@1 | +2.50 | +2.50 | [-0.62, +3.12] |
| urban_macro_vr_g3 G4 long-hold, 1.1 / 4, arrival | 200 | all | 10 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@1 | +2.50 | +2.50 | [-0.62, +3.12] |
| urban_macro_vr_g3 G4 long-hold, 1.1 / 4, arrival | 100 | I0 | 10 | EXP-rule-2@4 | EXP-rule-2@8 | +3.00 | +1.00 | [-5.00, +1.00] |
| urban_macro_vr_g3 G4 long-hold, 1.1 / 4, arrival | 100 | I0+C | 10 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@4 | +3.00 | +0.00 | [-10.00, +5.00] |
| urban_macro_vr_g3 G4 long-hold, 1.1 / 4, arrival | 100 | I1 | 10 | EDF-drop-530@1 | EDF-drop-530@1 | +4.00 | +4.00 | [-1.00, +5.00] |
| urban_macro_vr_g3 G4 long-hold, 1.1 / 4, arrival | 100 | I2 | 10 | PLAN-MPC-mean-delay2@4 | PLAN-MPC-mean-delay2@4 | +7.00 | +7.00 | [+1.00, +8.00] |
| urban_macro_vr_g3 G4 long-hold, 1.1 / 4, arrival | 100 | E | 10 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@1 | +4.00 | +4.00 | [-1.00, +5.00] |
| urban_macro_vr_g3 G4 long-hold, 1.1 / 4, arrival | 100 | all | 10 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@1 | +4.00 | +4.00 | [-1.00, +5.00] |
| urban_macro_vr_g3 G4 long-hold, 1.1 / 4, release | 200 | I0 | 10 | EXP-rule-2@4 | EXP-rule-2@4 | +1.88 | +1.88 | [-1.25, +5.00] |
| urban_macro_vr_g3 G4 long-hold, 1.1 / 4, release | 200 | I0+C | 10 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@4 | -5.00 | -7.50 | [-10.62, +1.88] |
| urban_macro_vr_g3 G4 long-hold, 1.1 / 4, release | 200 | I1 | 10 | EDF-drop-530@1 | EDF-drop-530@1 | +0.00 | +0.00 | [-3.12, +3.12] |
| urban_macro_vr_g3 G4 long-hold, 1.1 / 4, release | 200 | I2 | 10 | PLAN-MPC-mean-delay2@2 | PLAN-MPC-mean-delay2@2 | +0.00 | +0.00 | [-3.12, +3.12] |
| urban_macro_vr_g3 G4 long-hold, 1.1 / 4, release | 200 | E | 10 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@1 | +0.00 | +0.00 | [-3.12, +3.12] |
| urban_macro_vr_g3 G4 long-hold, 1.1 / 4, release | 200 | all | 10 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@1 | +0.00 | +0.00 | [-3.12, +3.12] |
| urban_macro_vr_g3 G4 long-hold, 1.1 / 4, release | 100 | I0 | 10 | EXP-rule-2@4 | EXP-rule-2@4 | +3.00 | +3.00 | [+1.00, +5.00] |
| urban_macro_vr_g3 G4 long-hold, 1.1 / 4, release | 100 | I0+C | 10 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@4 | -8.00 | -10.00 | [-12.00, -2.00] |
| urban_macro_vr_g3 G4 long-hold, 1.1 / 4, release | 100 | I1 | 10 | EDF-drop-530@1 | EDF-drop-530@1 | +0.00 | +0.00 | [-2.00, +2.00] |
| urban_macro_vr_g3 G4 long-hold, 1.1 / 4, release | 100 | I2 | 10 | PLAN-MPC-mean-delay2@2 | PLAN-MPC-mean-delay2@2 | +0.00 | +0.00 | [-2.00, +2.00] |
| urban_macro_vr_g3 G4 long-hold, 1.1 / 4, release | 100 | E | 10 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@1 | +0.00 | +0.00 | [-2.00, +2.00] |
| urban_macro_vr_g3 G4 long-hold, 1.1 / 4, release | 100 | all | 10 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@1 | +0.00 | +0.00 | [-2.00, +2.00] |
| urban_macro_vr_g3 G4 long-hold, 0.9 / 1, arrival | 200 | I0 | 10 | EXP-rule-2@1 | EXP-rule-2@1 | +1.88 | +1.88 | [-1.88, +3.12] |
| urban_macro_vr_g3 G4 long-hold, 0.9 / 1, arrival | 200 | I0+C | 10 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +1.88 | +1.88 | [-2.50, +3.12] |
| urban_macro_vr_g3 G4 long-hold, 0.9 / 1, arrival | 200 | I1 | 10 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +3.75 | +3.75 | [+0.00, +3.75] |
| urban_macro_vr_g3 G4 long-hold, 0.9 / 1, arrival | 200 | I2 | 10 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +3.75 | +3.75 | [+0.00, +3.75] |
| urban_macro_vr_g3 G4 long-hold, 0.9 / 1, arrival | 200 | E | 10 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +3.75 | +3.75 | [+0.00, +3.75] |
| urban_macro_vr_g3 G4 long-hold, 0.9 / 1, arrival | 200 | all | 10 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +3.75 | +3.75 | [+0.00, +3.75] |
| urban_macro_vr_g3 G4 long-hold, 0.9 / 1, arrival | 100 | I0 | 10 | EXP-rule-2@1 | EXP-rule-2@1 | +3.00 | +3.00 | [-3.00, +5.00] |
| urban_macro_vr_g3 G4 long-hold, 0.9 / 1, arrival | 100 | I0+C | 10 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +3.00 | +3.00 | [-3.00, +5.00] |
| urban_macro_vr_g3 G4 long-hold, 0.9 / 1, arrival | 100 | I1 | 10 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +6.00 | +6.00 | [+0.00, +6.00] |
| urban_macro_vr_g3 G4 long-hold, 0.9 / 1, arrival | 100 | I2 | 10 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +6.00 | +6.00 | [+0.00, +6.00] |
| urban_macro_vr_g3 G4 long-hold, 0.9 / 1, arrival | 100 | E | 10 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +6.00 | +6.00 | [+0.00, +6.00] |
| urban_macro_vr_g3 G4 long-hold, 0.9 / 1, arrival | 100 | all | 10 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +6.00 | +6.00 | [+0.00, +6.00] |
| urban_macro_vr_g3 G5 g5_intra_ratio=3, 1.1 / 4, arrival | 200 | I0 | 10 | EXP-rule-2@4 | EXP-rule-2@4 | +1.56 | +1.56 | [+0.00, +1.56] |
| urban_macro_vr_g3 G5 g5_intra_ratio=3, 1.1 / 4, arrival | 200 | I0+C | 10 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@4 | -1.56 | -4.69 | [-7.03, +1.56] |
| urban_macro_vr_g3 G5 g5_intra_ratio=3, 1.1 / 4, arrival | 200 | I1 | 10 | EDF-drop-530@1 | EDF-drop-530@1 | +0.78 | +0.78 | [-1.56, +1.56] |
| urban_macro_vr_g3 G5 g5_intra_ratio=3, 1.1 / 4, arrival | 200 | I2 | 10 | PLAN-MPC-mean-delay2@4 | PLAN-MPC-mean-delay2@4 | +1.56 | +1.56 | [-0.78, +2.34] |
| urban_macro_vr_g3 G5 g5_intra_ratio=3, 1.1 / 4, arrival | 200 | E | 10 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@1 | +0.78 | +0.78 | [-1.56, +1.56] |
| urban_macro_vr_g3 G5 g5_intra_ratio=3, 1.1 / 4, arrival | 200 | all | 10 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@1 | +0.78 | +0.78 | [-1.56, +1.56] |
| urban_macro_vr_g3 G5 g5_intra_ratio=3, 1.1 / 4, arrival | 100 | I0 | 10 | EXP-rule-2@4 | EXP-rule-2@4 | +2.94 | +2.94 | [+0.00, +2.94] |
| urban_macro_vr_g3 G5 g5_intra_ratio=3, 1.1 / 4, arrival | 100 | I0+C | 10 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@4 | -1.47 | -5.88 | [-10.29, -4.41] |
| urban_macro_vr_g3 G5 g5_intra_ratio=3, 1.1 / 4, arrival | 100 | I1 | 10 | EDF-drop-530@1 | EDF-drop-530@1 | +1.47 | +1.47 | [-2.94, +2.94] |
| urban_macro_vr_g3 G5 g5_intra_ratio=3, 1.1 / 4, arrival | 100 | I2 | 10 | PLAN-MPC-mean-delay2@4 | PLAN-MPC-mean-delay2@4 | +2.94 | +2.94 | [-1.47, +4.41] |
| urban_macro_vr_g3 G5 g5_intra_ratio=3, 1.1 / 4, arrival | 100 | E | 10 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@1 | +1.47 | +1.47 | [-2.94, +2.94] |
| urban_macro_vr_g3 G5 g5_intra_ratio=3, 1.1 / 4, arrival | 100 | all | 10 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@1 | +1.47 | +1.47 | [-2.94, +2.94] |
