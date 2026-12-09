**Người thực hiện** Codex (job M9, theo brief do Claude soạn). Tác giả chưa đọc.

# M9 · Headroom tại điểm riêng

Cờ sàng lọc cần `H_switch` thấp nhất qua các mức đạt ít nhất 10 pp và cận dưới RBG dương ở cả W=200 và W=100 ms. Khi oracle chỉ có cận, dùng đầu dưới để xác nhận ngưỡng. Stop rule của PROBLEM_v2 dùng đánh giá toàn lượt ở cùng mức competitor.

**Cờ sàng lọc** 0/448 cell.

| Cell | W (ms) | Mức | Cặp test | c_ctrl | c_cut | H_fixed (pp) | H_switch (pp) | H_switch RBG (pp) |
|---|---:|---|---:|---|---|---:|---:|---:|
| n78_smec_tdd_cg_g2_g4 G1 nominal, 1.1 / 1, arrival | 200 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G1 nominal, 1.1 / 1, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@0.5 | LEND-RR-fixed-priority-0@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G1 nominal, 1.1 / 1, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G1 nominal, 1.1 / 1, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G1 nominal, 1.1 / 1, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G1 nominal, 1.1 / 1, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G1 nominal, 1.1 / 1, arrival | 100 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G1 nominal, 1.1 / 1, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@0.5 | LEND-RR-fixed-priority-0@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G1 nominal, 1.1 / 1, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G1 nominal, 1.1 / 1, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G1 nominal, 1.1 / 1, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G1 nominal, 1.1 / 1, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G1 max-gap, 1.1 / 4, arrival | 200 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G1 max-gap, 1.1 / 4, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -1.28 | -1.28 | -1.28 |
| n78_smec_tdd_cg_g2_g4 G1 max-gap, 1.1 / 4, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G1 max-gap, 1.1 / 4, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | -1.28 | -1.28 | -1.28 |
| n78_smec_tdd_cg_g2_g4 G1 max-gap, 1.1 / 4, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G1 max-gap, 1.1 / 4, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G1 max-gap, 1.1 / 4, arrival | 100 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G1 max-gap, 1.1 / 4, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G1 max-gap, 1.1 / 4, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G1 max-gap, 1.1 / 4, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G1 max-gap, 1.1 / 4, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G1 max-gap, 1.1 / 4, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=20, 0.7 / 4, arrival | 200 | I0 | 6 | EXP-rule-2@2 | EXP-rule-2@2 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=20, 0.7 / 4, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@1 | LEND-RR-fixed-priority-0@1 | -3.85 | -3.85 | -3.85 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=20, 0.7 / 4, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=20, 0.7 / 4, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=20, 0.7 / 4, arrival | 200 | E | 6 | E/dedup/EDF-drop-530@0.5 | E/dedup/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=20, 0.7 / 4, arrival | 200 | all | 6 | E/dedup/EDF-drop-530@0.5 | E/dedup/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=20, 0.7 / 4, arrival | 100 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@1 | +9.52 | +9.52 | +9.52 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=20, 0.7 / 4, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@0.5 | LEND-RR-fixed-priority-0@0.5 | -4.76 | -4.76 | -4.76 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=20, 0.7 / 4, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=20, 0.7 / 4, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=20, 0.7 / 4, arrival | 100 | E | 6 | E/dedup/EDF-drop-530@0.5 | E/dedup/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=20, 0.7 / 4, arrival | 100 | all | 6 | E/dedup/EDF-drop-530@0.5 | E/dedup/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=5, 0.7 / 1, arrival | 200 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=5, 0.7 / 1, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@0.5 | LEND-RR-fixed-priority-0@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=5, 0.7 / 1, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=5, 0.7 / 1, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=5, 0.7 / 1, arrival | 200 | E | 6 | E/dedup/EDF-drop-530@0.5 | E/dedup/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=5, 0.7 / 1, arrival | 200 | all | 6 | E/dedup/EDF-drop-530@0.5 | E/dedup/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=5, 0.7 / 1, arrival | 100 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=5, 0.7 / 1, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@0.5 | LEND-RR-fixed-priority-0@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=5, 0.7 / 1, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=5, 0.7 / 1, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=5, 0.7 / 1, arrival | 100 | E | 6 | E/dedup/EDF-drop-530@0.5 | E/dedup/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=5, 0.7 / 1, arrival | 100 | all | 6 | E/dedup/EDF-drop-530@0.5 | E/dedup/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 0.9 / 4, release | 200 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@4 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 0.9 / 4, release | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@4 | LEND-RR-fixed-priority-0@4 | +1.28 | +1.28 | +1.28 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 0.9 / 4, release | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@1 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 0.9 / 4, release | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@2 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 0.9 / 4, release | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@1 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 0.9 / 4, release | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@1 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 0.9 / 4, release | 100 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@0.5 | -2.38 | -2.38 | [-2.38, +0.00] |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 0.9 / 4, release | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@2 | LEND-RR-fixed-priority-0@2 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 0.9 / 4, release | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 0.9 / 4, release | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 0.9 / 4, release | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 0.9 / 4, release | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 0.9 / 4, arrival | 200 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@1 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 0.9 / 4, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@4 | LEND-RR-fixed-priority-0@4 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 0.9 / 4, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 0.9 / 4, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 0.9 / 4, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 0.9 / 4, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 0.9 / 4, arrival | 100 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@0.5 | -2.38 | -2.38 | -2.38 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 0.9 / 4, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@2 | LEND-RR-fixed-priority-0@2 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 0.9 / 4, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 0.9 / 4, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 0.9 / 4, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 0.9 / 4, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 0.9 / 1, release | 200 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@1 | +1.28 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 0.9 / 1, release | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@0.5 | LEND-RR-fixed-priority-0@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 0.9 / 1, release | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 0.9 / 1, release | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 0.9 / 1, release | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 0.9 / 1, release | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 0.9 / 1, release | 100 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@1 | +2.38 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 0.9 / 1, release | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@0.5 | LEND-RR-fixed-priority-0@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 0.9 / 1, release | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 0.9 / 1, release | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 0.9 / 1, release | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 0.9 / 1, release | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 0.9 / 1, arrival | 200 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 0.9 / 1, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@0.5 | LEND-RR-fixed-priority-0@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 0.9 / 1, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 0.9 / 1, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 0.9 / 1, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 0.9 / 1, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 0.9 / 1, arrival | 100 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 0.9 / 1, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@0.5 | LEND-RR-fixed-priority-0@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 0.9 / 1, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 0.9 / 1, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 0.9 / 1, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 0.9 / 1, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 0.7 / 1, release | 200 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@0.5 | +2.53 | +2.53 | [+1.27, +2.53] |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 0.7 / 1, release | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@0.5 | LEND-RR-fixed-priority-0@0.5 | +2.53 | +2.53 | [+1.27, +2.53] |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 0.7 / 1, release | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +1.27 | +1.27 | [+0.00, +1.27] |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 0.7 / 1, release | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +1.27 | +1.27 | [+0.00, +1.27] |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 0.7 / 1, release | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +1.27 | +1.27 | [+0.00, +1.27] |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 0.7 / 1, release | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +1.27 | +1.27 | [+0.00, +1.27] |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 0.7 / 1, release | 100 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@0.5 | +4.65 | +4.65 | [+2.33, +4.65] |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 0.7 / 1, release | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@0.5 | LEND-RR-fixed-priority-0@0.5 | +4.65 | +4.65 | [+2.33, +4.65] |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 0.7 / 1, release | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +2.33 | +2.33 | [+0.00, +2.33] |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 0.7 / 1, release | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +2.33 | +2.33 | [+0.00, +2.33] |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 0.7 / 1, release | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +2.33 | +2.33 | [+0.00, +2.33] |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 0.7 / 1, release | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +2.33 | +2.33 | [+0.00, +2.33] |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 0.7 / 1, arrival | 200 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 0.7 / 1, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@0.5 | LEND-RR-fixed-priority-0@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 0.7 / 1, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 0.7 / 1, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 0.7 / 1, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 0.7 / 1, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 0.7 / 1, arrival | 100 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 0.7 / 1, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@0.5 | LEND-RR-fixed-priority-0@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 0.7 / 1, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 0.7 / 1, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 0.7 / 1, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 0.7 / 1, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 0.9 / 4, arrival | 200 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@1 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 0.9 / 4, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@4 | LEND-RR-fixed-priority-0@8 | +5.21 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 0.9 / 4, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 0.9 / 4, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 0.9 / 4, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 0.9 / 4, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 0.9 / 4, arrival | 100 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@0.5 | +1.67 | +1.67 | [+0.00, +1.67] |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 0.9 / 4, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@2 | LEND-RR-fixed-priority-0@8 | +6.67 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 0.9 / 4, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 0.9 / 4, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 0.9 / 4, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 0.9 / 4, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 0.9 / 4, release | 200 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@1 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 0.9 / 4, release | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@4 | LEND-RR-fixed-priority-0@8 | +3.12 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 0.9 / 4, release | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 0.9 / 4, release | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 0.9 / 4, release | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 0.9 / 4, release | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 0.9 / 4, release | 100 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@0.5 | +0.00 | +0.00 | [+0.00, +1.67] |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 0.9 / 4, release | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@2 | LEND-RR-fixed-priority-0@8 | +3.33 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 0.9 / 4, release | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 0.9 / 4, release | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 0.9 / 4, release | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 0.9 / 4, release | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=3, 1.0 / 4, arrival | 200 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@1 | +6.41 | +2.56 | +2.56 |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=3, 1.0 / 4, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@4 | LEND-RR-fixed-priority-0@4 | +7.69 | +7.69 | +7.69 |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=3, 1.0 / 4, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=3, 1.0 / 4, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=3, 1.0 / 4, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=3, 1.0 / 4, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=3, 1.0 / 4, arrival | 100 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@1 | +11.90 | +4.76 | +4.76 |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=3, 1.0 / 4, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@2 | LEND-RR-fixed-priority-0@2 | +14.29 | +14.29 | +14.29 |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=3, 1.0 / 4, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=3, 1.0 / 4, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=3, 1.0 / 4, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=3, 1.0 / 4, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=2, 1.0 / 1, arrival | 200 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=2, 1.0 / 1, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@0.5 | LEND-RR-fixed-priority-0@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=2, 1.0 / 1, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=2, 1.0 / 1, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=2, 1.0 / 1, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=2, 1.0 / 1, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=2, 1.0 / 1, arrival | 100 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=2, 1.0 / 1, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@0.5 | LEND-RR-fixed-priority-0@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=2, 1.0 / 1, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=2, 1.0 / 1, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=2, 1.0 / 1, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=2, 1.0 / 1, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 1.1 / 4, release | 200 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@1 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 1.1 / 4, release | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@4 | LEND-RR-fixed-priority-0@8 | +7.69 | +1.28 | +1.28 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 1.1 / 4, release | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 1.1 / 4, release | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 1.1 / 4, release | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 1.1 / 4, release | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 1.1 / 4, release | 100 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@1 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 1.1 / 4, release | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@4 | LEND-RR-fixed-priority-0@8 | +14.29 | +2.38 | +2.38 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 1.1 / 4, release | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 1.1 / 4, release | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 1.1 / 4, release | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 1.1 / 4, release | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 1.1 / 1, release | 200 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@1 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 1.1 / 1, release | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@0.5 | LEND-RR-fixed-priority-0@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 1.1 / 1, release | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 1.1 / 1, release | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 1.1 / 1, release | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 1.1 / 1, release | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 1.1 / 1, release | 100 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 1.1 / 1, release | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@0.5 | LEND-RR-fixed-priority-0@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 1.1 / 1, release | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 1.1 / 1, release | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 1.1 / 1, release | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 1.1 / 1, release | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 1.1 / 4, arrival | 200 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@1 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 1.1 / 4, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@4 | LEND-RR-fixed-priority-0@8 | +7.69 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 1.1 / 4, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 1.1 / 4, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 1.1 / 4, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 1.1 / 4, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 1.1 / 4, arrival | 100 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@1 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 1.1 / 4, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@2 | LEND-RR-fixed-priority-0@8 | +11.90 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 1.1 / 4, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 1.1 / 4, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 1.1 / 4, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 1.1 / 4, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 1.1 / 1, arrival | 200 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 1.1 / 1, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@0.5 | LEND-RR-fixed-priority-0@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 1.1 / 1, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 1.1 / 1, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 1.1 / 1, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 1.1 / 1, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 1.1 / 1, arrival | 100 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 1.1 / 1, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@0.5 | LEND-RR-fixed-priority-0@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 1.1 / 1, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 1.1 / 1, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 1.1 / 1, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 1.1 / 1, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_macro_vr_g3 G1 nominal, 0.9 / 4, arrival | 200 | I0 | 6 | EXP-rule-2@2 | EXP-rule-2@2 | -3.85 | -3.85 | [-5.13, +0.00] |
| urban_macro_vr_g3 G1 nominal, 0.9 / 4, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -2.56 | -2.56 | [-3.85, +1.28] |
| urban_macro_vr_g3 G1 nominal, 0.9 / 4, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@1 | +3.85 | -3.85 | [-7.69, +2.56] |
| urban_macro_vr_g3 G1 nominal, 0.9 / 4, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | [-8.97, +7.69] |
| urban_macro_vr_g3 G1 nominal, 0.9 / 4, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@1 | +5.13 | -2.56 | [-6.41, +3.85] |
| urban_macro_vr_g3 G1 nominal, 0.9 / 4, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@1 | +5.13 | -2.56 | [-6.41, +3.85] |
| urban_macro_vr_g3 G1 nominal, 0.9 / 4, arrival | 100 | I0 | 6 | EXP-rule-2@2 | EXP-rule-2@2 | -4.76 | -4.76 | [-7.14, +0.00] |
| urban_macro_vr_g3 G1 nominal, 0.9 / 4, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -9.52 | -9.52 | [-11.90, -2.38] |
| urban_macro_vr_g3 G1 nominal, 0.9 / 4, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | [-9.52, +9.52] |
| urban_macro_vr_g3 G1 nominal, 0.9 / 4, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | [-9.52, +9.52] |
| urban_macro_vr_g3 G1 nominal, 0.9 / 4, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +2.38 | +2.38 | [-7.14, +11.90] |
| urban_macro_vr_g3 G1 nominal, 0.9 / 4, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +2.38 | +2.38 | [-7.14, +11.90] |
| urban_macro_vr_g3 G1 max-gap, 1.0 / 1, arrival | 200 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@1 | +2.56 | +2.56 | [+1.28, +2.56] |
| urban_macro_vr_g3 G1 max-gap, 1.0 / 1, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@1 | LEND-RR-fixed-priority-0@4 | +24.36 | +7.69 | [+6.41, +7.69] |
| urban_macro_vr_g3 G1 max-gap, 1.0 / 1, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +1.28 | +1.28 | [+0.00, +1.28] |
| urban_macro_vr_g3 G1 max-gap, 1.0 / 1, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +1.28 | +1.28 | [+0.00, +1.28] |
| urban_macro_vr_g3 G1 max-gap, 1.0 / 1, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/stale/EDF-drop-530@0.5 | +2.56 | +1.28 | [+0.00, +1.28] |
| urban_macro_vr_g3 G1 max-gap, 1.0 / 1, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/stale/EDF-drop-530@0.5 | +2.56 | +1.28 | [+0.00, +1.28] |
| urban_macro_vr_g3 G1 max-gap, 1.0 / 1, arrival | 100 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@0.5 | +2.38 | +2.38 | [+0.00, +2.38] |
| urban_macro_vr_g3 G1 max-gap, 1.0 / 1, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@1 | LEND-RR-fixed-priority-0@4 | +28.57 | +9.52 | [+7.14, +9.52] |
| urban_macro_vr_g3 G1 max-gap, 1.0 / 1, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +2.38 | +2.38 | [+0.00, +2.38] |
| urban_macro_vr_g3 G1 max-gap, 1.0 / 1, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +2.38 | +2.38 | [+0.00, +2.38] |
| urban_macro_vr_g3 G1 max-gap, 1.0 / 1, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/pace-2x/EDF-drop-530@0.5 | +4.76 | +4.76 | [+2.38, +4.76] |
| urban_macro_vr_g3 G1 max-gap, 1.0 / 1, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/pace-2x/EDF-drop-530@0.5 | +4.76 | +4.76 | [+2.38, +4.76] |
| urban_macro_vr_g3 G2 g2_overlap_ms=5, 1.0 / 4, arrival | 200 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | +1.28 | +1.28 | [+0.00, +2.56] |
| urban_macro_vr_g3 G2 g2_overlap_ms=5, 1.0 / 4, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -2.56 | -2.56 | [-5.13, -1.28] |
| urban_macro_vr_g3 G2 g2_overlap_ms=5, 1.0 / 4, arrival | 200 | I1 | 6 | EDF-drop-530@1 | EDF-drop-530@1 | +1.28 | +1.28 | [-1.28, +2.56] |
| urban_macro_vr_g3 G2 g2_overlap_ms=5, 1.0 / 4, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +1.28 | +1.28 | [-3.85, +5.13] |
| urban_macro_vr_g3 G2 g2_overlap_ms=5, 1.0 / 4, arrival | 200 | E | 6 | E/dedup/EDF-drop-530@1 | E/dedup/EDF-drop-530@1 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_macro_vr_g3 G2 g2_overlap_ms=5, 1.0 / 4, arrival | 200 | all | 6 | E/dedup/EDF-drop-530@1 | E/dedup/EDF-drop-530@1 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_macro_vr_g3 G2 g2_overlap_ms=5, 1.0 / 4, arrival | 100 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@1 | +0.00 | +0.00 | [-4.76, +2.38] |
| urban_macro_vr_g3 G2 g2_overlap_ms=5, 1.0 / 4, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -2.38 | -2.38 | [-4.76, +0.00] |
| urban_macro_vr_g3 G2 g2_overlap_ms=5, 1.0 / 4, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +2.38 | +2.38 | [-2.38, +4.76] |
| urban_macro_vr_g3 G2 g2_overlap_ms=5, 1.0 / 4, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +2.38 | +2.38 | [-2.38, +4.76] |
| urban_macro_vr_g3 G2 g2_overlap_ms=5, 1.0 / 4, arrival | 100 | E | 6 | E/dedup/EDF-drop-530@0.5 | E/dedup/EDF-drop-530@0.5 | +0.00 | +0.00 | [-2.38, +2.38] |
| urban_macro_vr_g3 G2 g2_overlap_ms=5, 1.0 / 4, arrival | 100 | all | 6 | E/dedup/EDF-drop-530@0.5 | E/dedup/EDF-drop-530@0.5 | +0.00 | +0.00 | [-2.38, +2.38] |
| urban_macro_vr_g3 G2 g2_overlap_ms=20, 1.1 / 1, arrival | 200 | I0 | 6 | EXP-rule-2@2 | EXP-rule-2@2 | +5.13 | +5.13 | [+3.85, +6.41] |
| urban_macro_vr_g3 G2 g2_overlap_ms=20, 1.1 / 1, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +3.85 | +3.85 | [+2.56, +5.13] |
| urban_macro_vr_g3 G2 g2_overlap_ms=20, 1.1 / 1, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +5.13 | +5.13 | [+3.85, +6.41] |
| urban_macro_vr_g3 G2 g2_overlap_ms=20, 1.1 / 1, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +5.13 | +5.13 | [+3.85, +6.41] |
| urban_macro_vr_g3 G2 g2_overlap_ms=20, 1.1 / 1, arrival | 200 | E | 6 | E/dedup/EDF-drop-530@0.5 | E/dedup/EDF-drop-530@0.5 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_macro_vr_g3 G2 g2_overlap_ms=20, 1.1 / 1, arrival | 200 | all | 6 | E/dedup/EDF-drop-530@0.5 | E/dedup/EDF-drop-530@0.5 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_macro_vr_g3 G2 g2_overlap_ms=20, 1.1 / 1, arrival | 100 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@1 | +7.14 | +2.38 | [+0.00, +4.76] |
| urban_macro_vr_g3 G2 g2_overlap_ms=20, 1.1 / 1, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@4 | LEND-RR-fixed-priority-0@4 | -4.76 | -4.76 | [-7.14, -2.38] |
| urban_macro_vr_g3 G2 g2_overlap_ms=20, 1.1 / 1, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +9.52 | +9.52 | [+7.14, +11.90] |
| urban_macro_vr_g3 G2 g2_overlap_ms=20, 1.1 / 1, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +9.52 | +9.52 | [+7.14, +11.90] |
| urban_macro_vr_g3 G2 g2_overlap_ms=20, 1.1 / 1, arrival | 100 | E | 6 | E/dedup/EDF-drop-530@0.5 | E/dedup/EDF-drop-530@0.5 | +0.00 | +0.00 | [-2.38, +2.38] |
| urban_macro_vr_g3 G2 g2_overlap_ms=20, 1.1 / 1, arrival | 100 | all | 6 | E/dedup/EDF-drop-530@0.5 | E/dedup/EDF-drop-530@0.5 | +0.00 | +0.00 | [-2.38, +2.38] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 1.1 / 4, release | 200 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 1.1 / 4, release | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@4 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 1.1 / 4, release | 200 | I1 | 6 | EDF-drop-530@1 | EDF-drop-530@1 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 1.1 / 4, release | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | [-3.85, +3.85] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 1.1 / 4, release | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@1 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 1.1 / 4, release | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@1 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 1.1 / 4, release | 100 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | +0.00 | +0.00 | [-2.38, +2.38] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 1.1 / 4, release | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@4 | +0.00 | +0.00 | [-2.38, +2.38] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 1.1 / 4, release | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | [-4.76, +4.76] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 1.1 / 4, release | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | [-4.76, +4.76] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 1.1 / 4, release | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | [-4.76, +4.76] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 1.1 / 4, release | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | [-4.76, +4.76] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 0.7 / 1, release | 200 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@1 | -3.85 | -3.85 | [-3.85, -2.56] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 0.7 / 1, release | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -11.54 | -11.54 | [-11.54, -10.26] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 0.7 / 1, release | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | -2.56 | -2.56 | [-2.56, -1.28] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 0.7 / 1, release | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | -2.56 | -2.56 | [-2.56, -1.28] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 0.7 / 1, release | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -2.56 | -2.56 | [-2.56, -1.28] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 0.7 / 1, release | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -2.56 | -2.56 | [-2.56, -1.28] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 0.7 / 1, release | 100 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@1 | -2.38 | -2.38 | [-2.38, +0.00] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 0.7 / 1, release | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -11.90 | -11.90 | [-11.90, -9.52] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 0.7 / 1, release | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | -2.38 | -2.38 | [-2.38, +0.00] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 0.7 / 1, release | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | -2.38 | -2.38 | [-2.38, +0.00] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 0.7 / 1, release | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -2.38 | -2.38 | [-2.38, +0.00] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 0.7 / 1, release | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -2.38 | -2.38 | [-2.38, +0.00] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 0.7 / 1, arrival | 200 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@1 | -2.56 | -2.56 | [-2.56, -1.28] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 0.7 / 1, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -6.41 | -6.41 | [-6.41, -5.13] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 0.7 / 1, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | -1.28 | -1.28 | [-1.28, +0.00] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 0.7 / 1, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | -1.28 | -1.28 | [-1.28, +0.00] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 0.7 / 1, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -1.28 | -1.28 | [-1.28, +0.00] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 0.7 / 1, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -1.28 | -1.28 | [-1.28, +0.00] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 0.7 / 1, arrival | 100 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@0.5 | -4.76 | -4.76 | [-4.76, -2.38] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 0.7 / 1, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@2 | LEND-RR-fixed-priority-0@2 | -23.81 | -23.81 | [-23.81, -21.43] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 0.7 / 1, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | -2.38 | -2.38 | [-2.38, +0.00] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 0.7 / 1, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | -2.38 | -2.38 | [-2.38, +0.00] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 0.7 / 1, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -2.38 | -2.38 | [-2.38, +0.00] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 0.7 / 1, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -2.38 | -2.38 | [-2.38, +0.00] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 1.1 / 4, arrival | 200 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 1.1 / 4, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -1.28 | -1.28 | [-10.26, +15.38] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 1.1 / 4, arrival | 200 | I1 | 6 | EDF-drop-530@1 | EDF-drop-530@1 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 1.1 / 4, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 1.1 / 4, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@1 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 1.1 / 4, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@1 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 1.1 / 4, arrival | 100 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@1 | +0.00 | +0.00 | [-2.38, +2.38] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 1.1 / 4, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -2.38 | -2.38 | [-9.52, +11.90] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 1.1 / 4, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | [-2.38, +2.38] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 1.1 / 4, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | [-2.38, +2.38] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 1.1 / 4, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | [-2.38, +2.38] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 1.1 / 4, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | [-2.38, +2.38] |
| urban_macro_vr_g3 G4 nominal, 1.0 / 4, arrival | 200 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | +0.00 | +0.00 | [-2.53, +1.27] |
| urban_macro_vr_g3 G4 nominal, 1.0 / 4, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -3.80 | -3.80 | [-6.33, -3.80] |
| urban_macro_vr_g3 G4 nominal, 1.0 / 4, arrival | 200 | I1 | 6 | EDF-drop-530@1 | EDF-drop-530@1 | +2.53 | +2.53 | [+0.00, +2.53] |
| urban_macro_vr_g3 G4 nominal, 1.0 / 4, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@2 | +3.80 | +0.00 | [-2.53, +2.53] |
| urban_macro_vr_g3 G4 nominal, 1.0 / 4, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@1 | +2.53 | +2.53 | [+0.00, +2.53] |
| urban_macro_vr_g3 G4 nominal, 1.0 / 4, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@1 | +2.53 | +2.53 | [+0.00, +2.53] |
| urban_macro_vr_g3 G4 nominal, 1.0 / 4, arrival | 100 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@1 | -4.65 | -4.65 | [-9.30, -2.33] |
| urban_macro_vr_g3 G4 nominal, 1.0 / 4, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -4.65 | -4.65 | [-9.30, -4.65] |
| urban_macro_vr_g3 G4 nominal, 1.0 / 4, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@1 | +6.98 | +4.65 | [+0.00, +4.65] |
| urban_macro_vr_g3 G4 nominal, 1.0 / 4, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@2 | +6.98 | +4.65 | [+0.00, +4.65] |
| urban_macro_vr_g3 G4 nominal, 1.0 / 4, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@1 | +6.98 | +4.65 | [+0.00, +4.65] |
| urban_macro_vr_g3 G4 nominal, 1.0 / 4, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@1 | +6.98 | +4.65 | [+0.00, +4.65] |
| urban_macro_vr_g3 G4 long-hold, 0.9 / 1, release | 200 | I0 | 6 | EXP-rule-2@2 | EXP-rule-2@2 | +1.04 | +1.04 | [+0.00, +2.08] |
| urban_macro_vr_g3 G4 long-hold, 0.9 / 1, release | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -1.04 | -1.04 | [-2.08, +0.00] |
| urban_macro_vr_g3 G4 long-hold, 0.9 / 1, release | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | [-1.04, +1.04] |
| urban_macro_vr_g3 G4 long-hold, 0.9 / 1, release | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | [-1.04, +1.04] |
| urban_macro_vr_g3 G4 long-hold, 0.9 / 1, release | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | [-1.04, +1.04] |
| urban_macro_vr_g3 G4 long-hold, 0.9 / 1, release | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | [-1.04, +1.04] |
| urban_macro_vr_g3 G4 long-hold, 0.9 / 1, release | 100 | I0 | 6 | EXP-rule-2@2 | EXP-rule-2@2 | +1.67 | +1.67 | [+0.00, +3.33] |
| urban_macro_vr_g3 G4 long-hold, 0.9 / 1, release | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -1.67 | -1.67 | [-3.33, +0.00] |
| urban_macro_vr_g3 G4 long-hold, 0.9 / 1, release | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | [-1.67, +1.67] |
| urban_macro_vr_g3 G4 long-hold, 0.9 / 1, release | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | [-1.67, +1.67] |
| urban_macro_vr_g3 G4 long-hold, 0.9 / 1, release | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | [-1.67, +1.67] |
| urban_macro_vr_g3 G4 long-hold, 0.9 / 1, release | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | [-1.67, +1.67] |
| urban_macro_vr_g3 G4 long-hold, 0.9 / 1, arrival | 200 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@2 | -4.17 | -4.17 | [-5.21, -3.12] |
| urban_macro_vr_g3 G4 long-hold, 0.9 / 1, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -5.21 | -5.21 | [-6.25, -4.17] |
| urban_macro_vr_g3 G4 long-hold, 0.9 / 1, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | [-1.04, +1.04] |
| urban_macro_vr_g3 G4 long-hold, 0.9 / 1, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | [-1.04, +1.04] |
| urban_macro_vr_g3 G4 long-hold, 0.9 / 1, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | [-1.04, +1.04] |
| urban_macro_vr_g3 G4 long-hold, 0.9 / 1, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | [-1.04, +1.04] |
| urban_macro_vr_g3 G4 long-hold, 0.9 / 1, arrival | 100 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@2 | -10.00 | -13.33 | [-13.33, -11.67] |
| urban_macro_vr_g3 G4 long-hold, 0.9 / 1, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@2 | LEND-RR-fixed-priority-0@4 | -28.33 | -35.00 | [-40.00, -33.33] |
| urban_macro_vr_g3 G4 long-hold, 0.9 / 1, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | [-1.67, +1.67] |
| urban_macro_vr_g3 G4 long-hold, 0.9 / 1, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | [-1.67, +1.67] |
| urban_macro_vr_g3 G4 long-hold, 0.9 / 1, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | [-1.67, +1.67] |
| urban_macro_vr_g3 G4 long-hold, 0.9 / 1, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | [-1.67, +1.67] |
| urban_macro_vr_g3 G4 nominal, 1.0 / 4, release | 200 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | +0.00 | +0.00 | [-1.27, +1.27] |
| urban_macro_vr_g3 G4 nominal, 1.0 / 4, release | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@4 | -1.27 | -1.27 | [-2.53, +0.00] |
| urban_macro_vr_g3 G4 nominal, 1.0 / 4, release | 200 | I1 | 6 | EDF-drop-530@1 | EDF-drop-530@1 | +0.00 | +0.00 | [-1.27, +1.27] |
| urban_macro_vr_g3 G4 nominal, 1.0 / 4, release | 200 | I2 | 6 | PLAN-MPC-mean-delay2@1 | PLAN-MPC-mean-delay2@2 | +0.00 | +0.00 | [-3.80, +3.80] |
| urban_macro_vr_g3 G4 nominal, 1.0 / 4, release | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@1 | +0.00 | +0.00 | [-1.27, +1.27] |
| urban_macro_vr_g3 G4 nominal, 1.0 / 4, release | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@1 | +0.00 | +0.00 | [-1.27, +1.27] |
| urban_macro_vr_g3 G4 nominal, 1.0 / 4, release | 100 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | +0.00 | +0.00 | [-2.33, +2.33] |
| urban_macro_vr_g3 G4 nominal, 1.0 / 4, release | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -2.33 | -2.33 | [-4.65, +0.00] |
| urban_macro_vr_g3 G4 nominal, 1.0 / 4, release | 100 | I1 | 6 | EDF-drop-530@1 | EDF-drop-530@1 | +0.00 | +0.00 | [-2.33, +2.33] |
| urban_macro_vr_g3 G4 nominal, 1.0 / 4, release | 100 | I2 | 6 | PLAN-MPC-mean-delay2@1 | PLAN-MPC-mean-delay2@2 | +0.00 | +0.00 | [-4.65, +4.65] |
| urban_macro_vr_g3 G4 nominal, 1.0 / 4, release | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@1 | +0.00 | +0.00 | [-2.33, +2.33] |
| urban_macro_vr_g3 G4 nominal, 1.0 / 4, release | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@1 | +0.00 | +0.00 | [-2.33, +2.33] |
| urban_macro_vr_g3 G4 long-hold-240, 1.0 / 1, arrival | 200 | I0 | 6 | EXP-rule-2@2 | EXP-rule-2@2 | +0.00 | +0.00 | [-7.29, +1.04] |
| urban_macro_vr_g3 G4 long-hold-240, 1.0 / 1, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -1.04 | -1.04 | [-8.33, +0.00] |
| urban_macro_vr_g3 G4 long-hold-240, 1.0 / 1, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +6.25 | +6.25 | [-1.04, +7.29] |
| urban_macro_vr_g3 G4 long-hold-240, 1.0 / 1, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +6.25 | +6.25 | [-1.04, +7.29] |
| urban_macro_vr_g3 G4 long-hold-240, 1.0 / 1, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +6.25 | +6.25 | [-1.04, +7.29] |
| urban_macro_vr_g3 G4 long-hold-240, 1.0 / 1, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +6.25 | +6.25 | [-1.04, +7.29] |
| urban_macro_vr_g3 G4 long-hold-240, 1.0 / 1, arrival | 100 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@0.5 | -3.33 | -3.33 | [-15.00, -1.67] |
| urban_macro_vr_g3 G4 long-hold-240, 1.0 / 1, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@2 | LEND-RR-fixed-priority-0@8 | -31.67 | -40.00 | [-51.67, -38.33] |
| urban_macro_vr_g3 G4 long-hold-240, 1.0 / 1, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +10.00 | +10.00 | [-1.67, +11.67] |
| urban_macro_vr_g3 G4 long-hold-240, 1.0 / 1, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +10.00 | +10.00 | [-1.67, +11.67] |
| urban_macro_vr_g3 G4 long-hold-240, 1.0 / 1, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +10.00 | +10.00 | [-1.67, +11.67] |
| urban_macro_vr_g3 G4 long-hold-240, 1.0 / 1, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +10.00 | +10.00 | [-1.67, +11.67] |
| urban_macro_vr_g3 G4 long-hold-240, 1.0 / 1, release | 200 | I0 | 6 | EXP-rule-2@2 | EXP-rule-2@2 | +0.00 | +0.00 | [-1.04, +1.04] |
| urban_macro_vr_g3 G4 long-hold-240, 1.0 / 1, release | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -3.12 | -3.12 | [-4.17, -2.08] |
| urban_macro_vr_g3 G4 long-hold-240, 1.0 / 1, release | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +1.04 | +1.04 | [+0.00, +2.08] |
| urban_macro_vr_g3 G4 long-hold-240, 1.0 / 1, release | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +1.04 | +1.04 | [+0.00, +2.08] |
| urban_macro_vr_g3 G4 long-hold-240, 1.0 / 1, release | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +1.04 | +1.04 | [+0.00, +2.08] |
| urban_macro_vr_g3 G4 long-hold-240, 1.0 / 1, release | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +1.04 | +1.04 | [+0.00, +2.08] |
| urban_macro_vr_g3 G4 long-hold-240, 1.0 / 1, release | 100 | I0 | 6 | EXP-rule-2@2 | EXP-rule-2@2 | +0.00 | +0.00 | [-1.67, +1.67] |
| urban_macro_vr_g3 G4 long-hold-240, 1.0 / 1, release | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -5.00 | -5.00 | [-6.67, -3.33] |
| urban_macro_vr_g3 G4 long-hold-240, 1.0 / 1, release | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | [-1.67, +1.67] |
| urban_macro_vr_g3 G4 long-hold-240, 1.0 / 1, release | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | [-1.67, +1.67] |
| urban_macro_vr_g3 G4 long-hold-240, 1.0 / 1, release | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | [-1.67, +1.67] |
| urban_macro_vr_g3 G4 long-hold-240, 1.0 / 1, release | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | [-1.67, +1.67] |
| urban_macro_vr_g3 G5 g5_intra_ratio=3, 0.9 / 1, arrival | 200 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@1 | -1.28 | -1.28 | [-1.28, +0.00] |
| urban_macro_vr_g3 G5 g5_intra_ratio=3, 0.9 / 1, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -2.56 | -2.56 | [-2.56, -1.28] |
| urban_macro_vr_g3 G5 g5_intra_ratio=3, 0.9 / 1, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | -1.28 | -1.28 | [-1.28, +0.00] |
| urban_macro_vr_g3 G5 g5_intra_ratio=3, 0.9 / 1, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | -1.28 | -1.28 | [-1.28, +0.00] |
| urban_macro_vr_g3 G5 g5_intra_ratio=3, 0.9 / 1, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -1.28 | -1.28 | [-1.28, +0.00] |
| urban_macro_vr_g3 G5 g5_intra_ratio=3, 0.9 / 1, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -1.28 | -1.28 | [-1.28, +0.00] |
| urban_macro_vr_g3 G5 g5_intra_ratio=3, 0.9 / 1, arrival | 100 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@0.5 | -4.76 | -4.76 | [-4.76, -2.38] |
| urban_macro_vr_g3 G5 g5_intra_ratio=3, 0.9 / 1, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@2 | LEND-RR-fixed-priority-0@2 | -28.57 | -28.57 | [-28.57, -26.19] |
| urban_macro_vr_g3 G5 g5_intra_ratio=3, 0.9 / 1, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | -2.38 | -2.38 | [-2.38, +0.00] |
| urban_macro_vr_g3 G5 g5_intra_ratio=3, 0.9 / 1, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | -2.38 | -2.38 | [-2.38, +0.00] |
| urban_macro_vr_g3 G5 g5_intra_ratio=3, 0.9 / 1, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -2.38 | -2.38 | [-2.38, +0.00] |
| urban_macro_vr_g3 G5 g5_intra_ratio=3, 0.9 / 1, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -2.38 | -2.38 | [-2.38, +0.00] |
| urban_macro_vr_g3 G5 g5_intra_ratio=2, 0.7 / 4, arrival | 200 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | -1.28 | -1.28 | [-1.28, +0.00] |
| urban_macro_vr_g3 G5 g5_intra_ratio=2, 0.7 / 4, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -2.56 | -2.56 | [-2.56, -1.28] |
| urban_macro_vr_g3 G5 g5_intra_ratio=2, 0.7 / 4, arrival | 200 | I1 | 6 | EDF-drop-530@1 | EDF-drop-530@1 | -1.28 | -1.28 | [-1.28, +0.00] |
| urban_macro_vr_g3 G5 g5_intra_ratio=2, 0.7 / 4, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | -3.85 | -3.85 | [-3.85, -2.56] |
| urban_macro_vr_g3 G5 g5_intra_ratio=2, 0.7 / 4, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@1 | -1.28 | -1.28 | [-1.28, +0.00] |
| urban_macro_vr_g3 G5 g5_intra_ratio=2, 0.7 / 4, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@1 | -1.28 | -1.28 | [-1.28, +0.00] |
| urban_macro_vr_g3 G5 g5_intra_ratio=2, 0.7 / 4, arrival | 100 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@1 | -2.38 | -2.38 | [-2.38, +0.00] |
| urban_macro_vr_g3 G5 g5_intra_ratio=2, 0.7 / 4, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@4 | -4.76 | -7.14 | [-7.14, -4.76] |
| urban_macro_vr_g3 G5 g5_intra_ratio=2, 0.7 / 4, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | -7.14 | -7.14 | [-7.14, -4.76] |
| urban_macro_vr_g3 G5 g5_intra_ratio=2, 0.7 / 4, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | -7.14 | -7.14 | [-7.14, -4.76] |
| urban_macro_vr_g3 G5 g5_intra_ratio=2, 0.7 / 4, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -7.14 | -7.14 | [-7.14, -4.76] |
| urban_macro_vr_g3 G5 g5_intra_ratio=2, 0.7 / 4, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -7.14 | -7.14 | [-7.14, -4.76] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 0.9 / 4, release | 200 | I0 | 6 | EXP-rule-2@2 | EXP-rule-2@2 | +2.56 | +2.56 | [+1.28, +2.56] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 0.9 / 4, release | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@4 | +14.10 | +16.67 | [+15.38, +16.67] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 0.9 / 4, release | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +8.97 | +8.97 | [+7.69, +8.97] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 0.9 / 4, release | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +10.26 | +10.26 | [+8.97, +10.26] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 0.9 / 4, release | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +8.97 | +8.97 | [+7.69, +8.97] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 0.9 / 4, release | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +8.97 | +8.97 | [+7.69, +8.97] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 0.9 / 4, release | 100 | I0 | 6 | EXP-rule-2@2 | EXP-rule-2@2 | +4.76 | +4.76 | [+2.38, +4.76] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 0.9 / 4, release | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@2 | LEND-RR-fixed-priority-0@4 | +21.43 | +19.05 | [+16.67, +19.05] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 0.9 / 4, release | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +2.38 | +2.38 | [+0.00, +2.38] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 0.9 / 4, release | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +4.76 | +4.76 | [+2.38, +4.76] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 0.9 / 4, release | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +2.38 | +2.38 | [+0.00, +2.38] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 0.9 / 4, release | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +2.38 | +2.38 | [+0.00, +2.38] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 1.0 / 1, arrival | 200 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@2 | -5.13 | -8.97 | [-8.97, -7.69] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 1.0 / 1, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -16.67 | -16.67 | [-16.67, -15.38] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 1.0 / 1, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | -1.28 | -1.28 | [-1.28, +0.00] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 1.0 / 1, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | -1.28 | -1.28 | [-1.28, +0.00] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 1.0 / 1, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -1.28 | -1.28 | [-1.28, +0.00] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 1.0 / 1, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -1.28 | -1.28 | [-1.28, +0.00] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 1.0 / 1, arrival | 100 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@1 | -11.90 | -11.90 | [-11.90, -9.52] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 1.0 / 1, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -26.19 | -26.19 | [-26.19, -23.81] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 1.0 / 1, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | -2.38 | -2.38 | [-2.38, +0.00] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 1.0 / 1, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | -2.38 | -2.38 | [-2.38, +0.00] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 1.0 / 1, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -2.38 | -2.38 | [-2.38, +0.00] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 1.0 / 1, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -2.38 | -2.38 | [-2.38, +0.00] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 1.0 / 1, release | 200 | I0 | 6 | EXP-rule-2@2 | EXP-rule-2@2 | +2.56 | +2.56 | [+1.28, +2.56] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 1.0 / 1, release | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +12.82 | +12.82 | [+11.54, +12.82] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 1.0 / 1, release | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +1.28 | +1.28 | [+0.00, +1.28] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 1.0 / 1, release | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +1.28 | +1.28 | [+0.00, +1.28] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 1.0 / 1, release | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +1.28 | +1.28 | [+0.00, +1.28] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 1.0 / 1, release | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +1.28 | +1.28 | [+0.00, +1.28] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 1.0 / 1, release | 100 | I0 | 6 | EXP-rule-2@2 | EXP-rule-2@2 | +4.76 | +4.76 | [+2.38, +4.76] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 1.0 / 1, release | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +7.14 | +7.14 | [+4.76, +7.14] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 1.0 / 1, release | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +2.38 | +2.38 | [+0.00, +2.38] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 1.0 / 1, release | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +2.38 | +2.38 | [+0.00, +2.38] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 1.0 / 1, release | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +2.38 | +2.38 | [+0.00, +2.38] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 1.0 / 1, release | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +2.38 | +2.38 | [+0.00, +2.38] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 0.9 / 4, arrival | 200 | I0 | 6 | EXP-rule-2@8 | EXP-rule-2@8 | -2.56 | -2.56 | [-3.85, +0.00] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 0.9 / 4, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -5.13 | -5.13 | [-6.41, -2.56] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 0.9 / 4, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | -1.28 | -1.28 | [-2.56, +2.56] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 0.9 / 4, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | -5.13 | -5.13 | [-6.41, -1.28] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 0.9 / 4, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -1.28 | -1.28 | [-2.56, +2.56] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 0.9 / 4, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -1.28 | -1.28 | [-2.56, +2.56] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 0.9 / 4, arrival | 100 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@1 | -11.90 | -11.90 | [-14.29, -4.76] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 0.9 / 4, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -14.29 | -14.29 | [-16.67, -9.52] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 0.9 / 4, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | -4.76 | -4.76 | [-7.14, +2.38] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 0.9 / 4, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | -4.76 | -4.76 | [-7.14, +2.38] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 0.9 / 4, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -4.76 | -4.76 | [-7.14, +2.38] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 0.9 / 4, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -4.76 | -4.76 | [-7.14, +2.38] |
| urban_micro_cg_g1 G1 nominal, 0.7 / 1, arrival | 200 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@2 | +2.56 | -8.97 | [-11.54, -3.85] |
| urban_micro_cg_g1 G1 nominal, 0.7 / 1, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@2 | LEND-RR-fixed-priority-0@8 | -8.97 | -12.82 | [-15.38, -7.69] |
| urban_micro_cg_g1 G1 nominal, 0.7 / 1, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G1 nominal, 0.7 / 1, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G1 nominal, 0.7 / 1, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G1 nominal, 0.7 / 1, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G1 nominal, 0.7 / 1, arrival | 100 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@0.5 | -2.38 | -2.38 | -2.38 |
| urban_micro_cg_g1 G1 nominal, 0.7 / 1, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@2 | LEND-RR-fixed-priority-0@2 | -11.90 | -11.90 | -11.90 |
| urban_micro_cg_g1 G1 nominal, 0.7 / 1, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G1 nominal, 0.7 / 1, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G1 nominal, 0.7 / 1, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G1 nominal, 0.7 / 1, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G1 max-gap, 0.7 / 4, arrival | 200 | I0 | 6 | EXP-rule-2@8 | EXP-rule-2@8 | +1.28 | +1.28 | [+1.28, +3.85] |
| urban_micro_cg_g1 G1 max-gap, 0.7 / 4, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -8.97 | -8.97 | [-8.97, -6.41] |
| urban_micro_cg_g1 G1 max-gap, 0.7 / 4, arrival | 200 | I1 | 6 | EDF-drop-530@2 | EDF-drop-530@8 | -2.56 | -2.56 | [-2.56, +0.00] |
| urban_micro_cg_g1 G1 max-gap, 0.7 / 4, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@2 | PLAN-MPC-mean-delay2@0.5 | +0.00 | -1.28 | [-2.56, +2.56] |
| urban_micro_cg_g1 G1 max-gap, 0.7 / 4, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@2 | E/pace-2x/EDF-drop-530@8 | -1.28 | -2.56 | [-2.56, +0.00] |
| urban_micro_cg_g1 G1 max-gap, 0.7 / 4, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@2 | E/pace-2x/EDF-drop-530@8 | -1.28 | -2.56 | [-2.56, +0.00] |
| urban_micro_cg_g1 G1 max-gap, 0.7 / 4, arrival | 100 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | -2.38 | -2.38 | -2.38 |
| urban_micro_cg_g1 G1 max-gap, 0.7 / 4, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -4.76 | -4.76 | -4.76 |
| urban_micro_cg_g1 G1 max-gap, 0.7 / 4, arrival | 100 | I1 | 6 | EDF-drop-530@2 | EDF-drop-530@8 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G1 max-gap, 0.7 / 4, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@2 | PLAN-MPC-mean-delay2@0.5 | +4.76 | +4.76 | [+2.38, +4.76] |
| urban_micro_cg_g1 G1 max-gap, 0.7 / 4, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@2 | E/pace-2x/EDF-drop-530@8 | +2.38 | +0.00 | +0.00 |
| urban_micro_cg_g1 G1 max-gap, 0.7 / 4, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@2 | E/pace-2x/EDF-drop-530@8 | +2.38 | +0.00 | +0.00 |
| urban_micro_cg_g1 G2 g2_overlap_ms=5, 0.9 / 1, arrival | 200 | I0 | 6 | EXP-rule-2@2 | EXP-rule-2@2 | +1.28 | +1.28 | +1.28 |
| urban_micro_cg_g1 G2 g2_overlap_ms=5, 0.9 / 1, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +1.28 | +1.28 | +1.28 |
| urban_micro_cg_g1 G2 g2_overlap_ms=5, 0.9 / 1, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G2 g2_overlap_ms=5, 0.9 / 1, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G2 g2_overlap_ms=5, 0.9 / 1, arrival | 200 | E | 6 | E/dedup/EDF-drop-530@0.5 | E/dedup/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G2 g2_overlap_ms=5, 0.9 / 1, arrival | 200 | all | 6 | E/dedup/EDF-drop-530@0.5 | E/dedup/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G2 g2_overlap_ms=5, 0.9 / 1, arrival | 100 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@2 | +2.38 | +2.38 | +2.38 |
| urban_micro_cg_g1 G2 g2_overlap_ms=5, 0.9 / 1, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +2.38 | +2.38 | +2.38 |
| urban_micro_cg_g1 G2 g2_overlap_ms=5, 0.9 / 1, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G2 g2_overlap_ms=5, 0.9 / 1, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G2 g2_overlap_ms=5, 0.9 / 1, arrival | 100 | E | 6 | E/dedup/EDF-drop-530@0.5 | E/dedup/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G2 g2_overlap_ms=5, 0.9 / 1, arrival | 100 | all | 6 | E/dedup/EDF-drop-530@0.5 | E/dedup/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G2 g2_overlap_ms=20, 0.9 / 4, arrival | 200 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | +6.41 | +6.41 | +6.41 |
| urban_micro_cg_g1 G2 g2_overlap_ms=20, 0.9 / 4, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +2.56 | +2.56 | +2.56 |
| urban_micro_cg_g1 G2 g2_overlap_ms=20, 0.9 / 4, arrival | 200 | I1 | 6 | EDF-drop-530@4 | EDF-drop-530@4 | +1.28 | +1.28 | +1.28 |
| urban_micro_cg_g1 G2 g2_overlap_ms=20, 0.9 / 4, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@2 | PLAN-MPC-mean-delay2@2 | +1.28 | +1.28 | +1.28 |
| urban_micro_cg_g1 G2 g2_overlap_ms=20, 0.9 / 4, arrival | 200 | E | 6 | E/dedup/EDF-drop-530@4 | E/dedup/EDF-drop-530@4 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G2 g2_overlap_ms=20, 0.9 / 4, arrival | 200 | all | 6 | E/dedup/EDF-drop-530@4 | E/dedup/EDF-drop-530@4 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G2 g2_overlap_ms=20, 0.9 / 4, arrival | 100 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | +11.90 | +11.90 | +11.90 |
| urban_micro_cg_g1 G2 g2_overlap_ms=20, 0.9 / 4, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +4.76 | +4.76 | +4.76 |
| urban_micro_cg_g1 G2 g2_overlap_ms=20, 0.9 / 4, arrival | 100 | I1 | 6 | EDF-drop-530@4 | EDF-drop-530@4 | +2.38 | +2.38 | +2.38 |
| urban_micro_cg_g1 G2 g2_overlap_ms=20, 0.9 / 4, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@2 | PLAN-MPC-mean-delay2@2 | +2.38 | +2.38 | +2.38 |
| urban_micro_cg_g1 G2 g2_overlap_ms=20, 0.9 / 4, arrival | 100 | E | 6 | E/dedup/EDF-drop-530@4 | E/dedup/EDF-drop-530@4 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G2 g2_overlap_ms=20, 0.9 / 4, arrival | 100 | all | 6 | E/dedup/EDF-drop-530@4 | E/dedup/EDF-drop-530@4 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=7, 1.0 / 1, arrival | 200 | I0 | 6 | EXP-rule-2@2 | EXP-rule-2@2 | +0.00 | +0.00 | [-5.13, +0.00] |
| urban_micro_cg_g1 G3 g3_break_ms=7, 1.0 / 1, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +0.00 | +0.00 | [-5.13, +0.00] |
| urban_micro_cg_g1 G3 g3_break_ms=7, 1.0 / 1, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=7, 1.0 / 1, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=7, 1.0 / 1, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=7, 1.0 / 1, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=7, 1.0 / 1, arrival | 100 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@1 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=7, 1.0 / 1, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=7, 1.0 / 1, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=7, 1.0 / 1, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=7, 1.0 / 1, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=7, 1.0 / 1, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=7, 1.0 / 1, release | 200 | I0 | 6 | EXP-rule-2@2 | EXP-rule-2@2 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_micro_cg_g1 G3 g3_break_ms=7, 1.0 / 1, release | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_micro_cg_g1 G3 g3_break_ms=7, 1.0 / 1, release | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_micro_cg_g1 G3 g3_break_ms=7, 1.0 / 1, release | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_micro_cg_g1 G3 g3_break_ms=7, 1.0 / 1, release | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_micro_cg_g1 G3 g3_break_ms=7, 1.0 / 1, release | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_micro_cg_g1 G3 g3_break_ms=7, 1.0 / 1, release | 100 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@1 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=7, 1.0 / 1, release | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=7, 1.0 / 1, release | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=7, 1.0 / 1, release | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=7, 1.0 / 1, release | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=7, 1.0 / 1, release | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=159, 1.0 / 4, release | 200 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | -1.28 | -1.28 | [-2.56, +0.00] |
| urban_micro_cg_g1 G3 g3_break_ms=159, 1.0 / 4, release | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -23.08 | -23.08 | [-24.36, -21.79] |
| urban_micro_cg_g1 G3 g3_break_ms=159, 1.0 / 4, release | 200 | I1 | 6 | EDF-drop-530@8 | EDF-drop-530@8 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_micro_cg_g1 G3 g3_break_ms=159, 1.0 / 4, release | 200 | I2 | 6 | PLAN-MPC-mean-delay2@1 | PLAN-MPC-mean-delay2@1 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_micro_cg_g1 G3 g3_break_ms=159, 1.0 / 4, release | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@8 | E/delay-path-difference/EDF-drop-530@8 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_micro_cg_g1 G3 g3_break_ms=159, 1.0 / 4, release | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@8 | E/delay-path-difference/EDF-drop-530@8 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_micro_cg_g1 G3 g3_break_ms=159, 1.0 / 4, release | 100 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=159, 1.0 / 4, release | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -33.33 | -33.33 | -33.33 |
| urban_micro_cg_g1 G3 g3_break_ms=159, 1.0 / 4, release | 100 | I1 | 6 | EDF-drop-530@8 | EDF-drop-530@8 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=159, 1.0 / 4, release | 100 | I2 | 6 | PLAN-MPC-mean-delay2@1 | PLAN-MPC-mean-delay2@1 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=159, 1.0 / 4, release | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@8 | E/delay-path-difference/EDF-drop-530@8 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=159, 1.0 / 4, release | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@8 | E/delay-path-difference/EDF-drop-530@8 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=159, 1.0 / 4, arrival | 200 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | -1.28 | -1.28 | -1.28 |
| urban_micro_cg_g1 G3 g3_break_ms=159, 1.0 / 4, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -23.08 | -23.08 | -23.08 |
| urban_micro_cg_g1 G3 g3_break_ms=159, 1.0 / 4, arrival | 200 | I1 | 6 | EDF-drop-530@4 | EDF-drop-530@4 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=159, 1.0 / 4, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@2 | PLAN-MPC-mean-delay2@2 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=159, 1.0 / 4, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@4 | E/delay-path-difference/EDF-drop-530@4 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=159, 1.0 / 4, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@4 | E/delay-path-difference/EDF-drop-530@4 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=159, 1.0 / 4, arrival | 100 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=159, 1.0 / 4, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -33.33 | -33.33 | -33.33 |
| urban_micro_cg_g1 G3 g3_break_ms=159, 1.0 / 4, arrival | 100 | I1 | 6 | EDF-drop-530@4 | EDF-drop-530@4 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=159, 1.0 / 4, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@2 | PLAN-MPC-mean-delay2@2 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=159, 1.0 / 4, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@4 | E/delay-path-difference/EDF-drop-530@4 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=159, 1.0 / 4, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@4 | E/delay-path-difference/EDF-drop-530@4 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G4 nominal, 0.9 / 1, arrival | 200 | I0 | 6 | EXP-rule-2@2 | EXP-rule-2@2 | +2.53 | +2.53 | +2.53 |
| urban_micro_cg_g1 G4 nominal, 0.9 / 1, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +2.53 | +2.53 | +2.53 |
| urban_micro_cg_g1 G4 nominal, 0.9 / 1, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G4 nominal, 0.9 / 1, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G4 nominal, 0.9 / 1, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G4 nominal, 0.9 / 1, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G4 nominal, 0.9 / 1, arrival | 100 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@1 | +6.98 | +6.98 | +6.98 |
| urban_micro_cg_g1 G4 nominal, 0.9 / 1, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +4.65 | +4.65 | +4.65 |
| urban_micro_cg_g1 G4 nominal, 0.9 / 1, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G4 nominal, 0.9 / 1, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G4 nominal, 0.9 / 1, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G4 nominal, 0.9 / 1, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G4 long-hold, 0.7 / 4, release | 200 | I0 | 6 | EXP-rule-2@8 | EXP-rule-2@8 | +3.12 | +3.12 | [+2.08, +4.17] |
| urban_micro_cg_g1 G4 long-hold, 0.7 / 4, release | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +3.12 | +3.12 | [+2.08, +4.17] |
| urban_micro_cg_g1 G4 long-hold, 0.7 / 4, release | 200 | I1 | 6 | EDF-drop-530@8 | EDF-drop-530@8 | +0.00 | +0.00 | [-1.04, +1.04] |
| urban_micro_cg_g1 G4 long-hold, 0.7 / 4, release | 200 | I2 | 6 | PLAN-MPC-mean-delay2@4 | PLAN-MPC-mean-delay2@4 | -1.04 | -1.04 | [-3.12, +2.08] |
| urban_micro_cg_g1 G4 long-hold, 0.7 / 4, release | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@8 | E/delay-path-difference/EDF-drop-530@8 | +0.00 | +0.00 | [-1.04, +1.04] |
| urban_micro_cg_g1 G4 long-hold, 0.7 / 4, release | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@8 | E/delay-path-difference/EDF-drop-530@8 | +0.00 | +0.00 | [-1.04, +1.04] |
| urban_micro_cg_g1 G4 long-hold, 0.7 / 4, release | 100 | I0 | 6 | EXP-rule-2@8 | EXP-rule-2@8 | +5.00 | +5.00 | +5.00 |
| urban_micro_cg_g1 G4 long-hold, 0.7 / 4, release | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +5.00 | +5.00 | +5.00 |
| urban_micro_cg_g1 G4 long-hold, 0.7 / 4, release | 100 | I1 | 6 | EDF-drop-530@8 | EDF-drop-530@8 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G4 long-hold, 0.7 / 4, release | 100 | I2 | 6 | PLAN-MPC-mean-delay2@4 | PLAN-MPC-mean-delay2@4 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G4 long-hold, 0.7 / 4, release | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@8 | E/delay-path-difference/EDF-drop-530@8 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G4 long-hold, 0.7 / 4, release | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@8 | E/delay-path-difference/EDF-drop-530@8 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G4 long-hold, 0.7 / 4, arrival | 200 | I0 | 6 | EXP-rule-2@8 | EXP-rule-2@8 | +7.29 | +7.29 | [+5.21, +7.29] |
| urban_micro_cg_g1 G4 long-hold, 0.7 / 4, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +13.54 | +13.54 | [+11.46, +13.54] |
| urban_micro_cg_g1 G4 long-hold, 0.7 / 4, arrival | 200 | I1 | 6 | EDF-drop-530@8 | EDF-drop-530@8 | +2.08 | +2.08 | [+0.00, +2.08] |
| urban_micro_cg_g1 G4 long-hold, 0.7 / 4, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@4 | PLAN-MPC-mean-delay2@4 | +3.12 | +3.12 | [-1.04, +5.21] |
| urban_micro_cg_g1 G4 long-hold, 0.7 / 4, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@8 | E/delay-path-difference/EDF-drop-530@8 | +2.08 | +2.08 | [+0.00, +2.08] |
| urban_micro_cg_g1 G4 long-hold, 0.7 / 4, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@8 | E/delay-path-difference/EDF-drop-530@8 | +2.08 | +2.08 | [+0.00, +2.08] |
| urban_micro_cg_g1 G4 long-hold, 0.7 / 4, arrival | 100 | I0 | 6 | EXP-rule-2@8 | EXP-rule-2@8 | +11.67 | +11.67 | [+8.33, +11.67] |
| urban_micro_cg_g1 G4 long-hold, 0.7 / 4, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +21.67 | +21.67 | [+18.33, +21.67] |
| urban_micro_cg_g1 G4 long-hold, 0.7 / 4, arrival | 100 | I1 | 6 | EDF-drop-530@8 | EDF-drop-530@8 | +3.33 | +3.33 | [+0.00, +3.33] |
| urban_micro_cg_g1 G4 long-hold, 0.7 / 4, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@4 | PLAN-MPC-mean-delay2@4 | +5.00 | +5.00 | [+0.00, +5.00] |
| urban_micro_cg_g1 G4 long-hold, 0.7 / 4, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@8 | E/delay-path-difference/EDF-drop-530@8 | +3.33 | +3.33 | [+0.00, +3.33] |
| urban_micro_cg_g1 G4 long-hold, 0.7 / 4, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@8 | E/delay-path-difference/EDF-drop-530@8 | +3.33 | +3.33 | [+0.00, +3.33] |
| urban_micro_cg_g1 G4 nominal, 0.9 / 1, release | 200 | I0 | 6 | EXP-rule-2@2 | EXP-rule-2@2 | +2.53 | +2.53 | [+1.27, +3.80] |
| urban_micro_cg_g1 G4 nominal, 0.9 / 1, release | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +5.06 | +5.06 | [+3.80, +6.33] |
| urban_micro_cg_g1 G4 nominal, 0.9 / 1, release | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | [-1.27, +1.27] |
| urban_micro_cg_g1 G4 nominal, 0.9 / 1, release | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | [-1.27, +1.27] |
| urban_micro_cg_g1 G4 nominal, 0.9 / 1, release | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | [-1.27, +1.27] |
| urban_micro_cg_g1 G4 nominal, 0.9 / 1, release | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | [-1.27, +1.27] |
| urban_micro_cg_g1 G4 nominal, 0.9 / 1, release | 100 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@1 | +6.98 | +6.98 | [+4.65, +6.98] |
| urban_micro_cg_g1 G4 nominal, 0.9 / 1, release | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +9.30 | +9.30 | +9.30 |
| urban_micro_cg_g1 G4 nominal, 0.9 / 1, release | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G4 nominal, 0.9 / 1, release | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G4 nominal, 0.9 / 1, release | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G4 nominal, 0.9 / 1, release | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G5 g5_intra_ratio=3, 1.1 / 4, arrival | 200 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G5 g5_intra_ratio=3, 1.1 / 4, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -3.85 | -3.85 | -3.85 |
| urban_micro_cg_g1 G5 g5_intra_ratio=3, 1.1 / 4, arrival | 200 | I1 | 6 | EDF-drop-530@4 | EDF-drop-530@4 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G5 g5_intra_ratio=3, 1.1 / 4, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@4 | PLAN-MPC-mean-delay2@4 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G5 g5_intra_ratio=3, 1.1 / 4, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@4 | E/delay-path-difference/EDF-drop-530@4 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G5 g5_intra_ratio=3, 1.1 / 4, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@4 | E/delay-path-difference/EDF-drop-530@4 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G5 g5_intra_ratio=3, 1.1 / 4, arrival | 100 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G5 g5_intra_ratio=3, 1.1 / 4, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -7.14 | -7.14 | -7.14 |
| urban_micro_cg_g1 G5 g5_intra_ratio=3, 1.1 / 4, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G5 g5_intra_ratio=3, 1.1 / 4, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G5 g5_intra_ratio=3, 1.1 / 4, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G5 g5_intra_ratio=3, 1.1 / 4, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G5 g5_intra_ratio=2, 1.1 / 1, arrival | 200 | I0 | 6 | EXP-rule-2@2 | EXP-rule-2@2 | +5.13 | +5.13 | +5.13 |
| urban_micro_cg_g1 G5 g5_intra_ratio=2, 1.1 / 1, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +6.41 | +6.41 | +6.41 |
| urban_micro_cg_g1 G5 g5_intra_ratio=2, 1.1 / 1, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G5 g5_intra_ratio=2, 1.1 / 1, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G5 g5_intra_ratio=2, 1.1 / 1, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G5 g5_intra_ratio=2, 1.1 / 1, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G5 g5_intra_ratio=2, 1.1 / 1, arrival | 100 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@2 | +9.52 | +9.52 | +9.52 |
| urban_micro_cg_g1 G5 g5_intra_ratio=2, 1.1 / 1, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +11.90 | +11.90 | +11.90 |
| urban_micro_cg_g1 G5 g5_intra_ratio=2, 1.1 / 1, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G5 g5_intra_ratio=2, 1.1 / 1, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G5 g5_intra_ratio=2, 1.1 / 1, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G5 g5_intra_ratio=2, 1.1 / 1, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 0.7 / 1, release | 200 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@1 | +3.85 | +3.85 | [+2.56, +5.13] |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 0.7 / 1, release | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@4 | LEND-RR-fixed-priority-0@8 | -3.85 | -3.85 | [-5.13, -2.56] |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 0.7 / 1, release | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | -3.85 | -3.85 | [-5.13, -2.56] |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 0.7 / 1, release | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | -2.56 | -2.56 | [-3.85, -1.28] |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 0.7 / 1, release | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -3.85 | -3.85 | [-5.13, -2.56] |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 0.7 / 1, release | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -3.85 | -3.85 | [-5.13, -2.56] |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 0.7 / 1, release | 100 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@1 | -9.52 | -28.57 | -28.57 |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 0.7 / 1, release | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@4 | LEND-RR-fixed-priority-0@4 | -11.90 | -11.90 | -11.90 |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 0.7 / 1, release | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | -7.14 | -7.14 | -7.14 |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 0.7 / 1, release | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | -4.76 | -4.76 | -4.76 |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 0.7 / 1, release | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -7.14 | -7.14 | -7.14 |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 0.7 / 1, release | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -7.14 | -7.14 | -7.14 |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 0.7 / 1, arrival | 200 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@1 | +6.41 | -8.97 | -8.97 |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 0.7 / 1, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@4 | LEND-RR-fixed-priority-0@8 | -1.28 | -1.28 | -1.28 |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 0.7 / 1, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 0.7 / 1, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 0.7 / 1, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 0.7 / 1, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 0.7 / 1, arrival | 100 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@0.5 | +4.76 | +4.76 | +4.76 |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 0.7 / 1, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@4 | LEND-RR-fixed-priority-0@4 | -4.76 | -4.76 | -4.76 |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 0.7 / 1, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 0.7 / 1, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 0.7 / 1, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 0.7 / 1, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 0.7 / 4, arrival | 200 | I0 | 6 | EXP-rule-2@8 | EXP-rule-2@8 | +6.41 | +6.41 | +6.41 |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 0.7 / 4, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +8.97 | +8.97 | [+7.69, +8.97] |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 0.7 / 4, arrival | 200 | I1 | 6 | EDF-drop-530@1 | EDF-drop-530@1 | +1.28 | +1.28 | [-1.28, +7.69] |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 0.7 / 4, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@2 | PLAN-MPC-mean-delay2@2 | +1.28 | +1.28 | [-1.28, +3.85] |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 0.7 / 4, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@1 | +1.28 | +1.28 | [-1.28, +7.69] |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 0.7 / 4, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@1 | +1.28 | +1.28 | [-1.28, +7.69] |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 0.7 / 4, arrival | 100 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | +7.14 | +7.14 | +7.14 |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 0.7 / 4, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +9.52 | +9.52 | +9.52 |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 0.7 / 4, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | -4.76 | -4.76 | -4.76 |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 0.7 / 4, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | -9.52 | -9.52 | -9.52 |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 0.7 / 4, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -4.76 | -4.76 | -4.76 |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 0.7 / 4, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -4.76 | -4.76 | -4.76 |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 0.7 / 4, release | 200 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | +8.97 | +8.97 | [+7.69, +10.26] |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 0.7 / 4, release | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +6.41 | +6.41 | [+5.13, +7.69] |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 0.7 / 4, release | 200 | I1 | 6 | EDF-drop-530@2 | EDF-drop-530@2 | +1.28 | +1.28 | [-1.28, +2.56] |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 0.7 / 4, release | 200 | I2 | 6 | PLAN-MPC-mean-delay2@1 | PLAN-MPC-mean-delay2@4 | -2.56 | -5.13 | [-7.69, +6.41] |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 0.7 / 4, release | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@2 | E/delay-path-difference/EDF-drop-530@2 | +1.28 | +1.28 | [-1.28, +2.56] |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 0.7 / 4, release | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@2 | E/delay-path-difference/EDF-drop-530@2 | +1.28 | +1.28 | [-1.28, +2.56] |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 0.7 / 4, release | 100 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@4 | +2.38 | -7.14 | [-7.14, -2.38] |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 0.7 / 4, release | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +2.38 | +2.38 | +2.38 |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 0.7 / 4, release | 100 | I1 | 6 | EDF-drop-530@2 | EDF-drop-530@2 | -4.76 | -4.76 | [-4.76, +0.00] |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 0.7 / 4, release | 100 | I2 | 6 | PLAN-MPC-mean-delay2@1 | PLAN-MPC-mean-delay2@1 | -9.52 | -9.52 | [-11.90, +4.76] |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 0.7 / 4, release | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@2 | E/delay-path-difference/EDF-drop-530@2 | -4.76 | -4.76 | [-4.76, +0.00] |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 0.7 / 4, release | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@2 | E/delay-path-difference/EDF-drop-530@2 | -4.76 | -4.76 | [-4.76, +0.00] |
| n78_smec_tdd_cg_g2_g4 G1 nominal, 1.1 / 4, arrival | 200 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@1 | -1.28 | -3.85 | -3.85 |
| n78_smec_tdd_cg_g2_g4 G1 nominal, 1.1 / 4, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@4 | LEND-RR-fixed-priority-0@4 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G1 nominal, 1.1 / 4, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G1 nominal, 1.1 / 4, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G1 nominal, 1.1 / 4, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G1 nominal, 1.1 / 4, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G1 nominal, 1.1 / 4, arrival | 100 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@1 | -2.38 | -7.14 | -7.14 |
| n78_smec_tdd_cg_g2_g4 G1 nominal, 1.1 / 4, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@2 | LEND-RR-fixed-priority-0@2 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G1 nominal, 1.1 / 4, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G1 nominal, 1.1 / 4, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G1 nominal, 1.1 / 4, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G1 nominal, 1.1 / 4, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G1 max-gap, 0.7 / 1, arrival | 200 | I0 | 6 | EXP-rule-2@2 | EXP-rule-2@2 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G1 max-gap, 0.7 / 1, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@4 | LEND-RR-fixed-priority-0@4 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G1 max-gap, 0.7 / 1, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G1 max-gap, 0.7 / 1, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G1 max-gap, 0.7 / 1, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G1 max-gap, 0.7 / 1, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G1 max-gap, 0.7 / 1, arrival | 100 | I0 | 6 | EXP-rule-2@2 | EXP-rule-2@2 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G1 max-gap, 0.7 / 1, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@2 | LEND-RR-fixed-priority-0@2 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G1 max-gap, 0.7 / 1, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G1 max-gap, 0.7 / 1, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G1 max-gap, 0.7 / 1, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G1 max-gap, 0.7 / 1, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=20, 0.9 / 1, arrival | 200 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=20, 0.9 / 1, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@0.5 | LEND-RR-fixed-priority-0@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=20, 0.9 / 1, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=20, 0.9 / 1, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=20, 0.9 / 1, arrival | 200 | E | 6 | E/dedup/EDF-drop-530@0.5 | E/dedup/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=20, 0.9 / 1, arrival | 200 | all | 6 | E/dedup/EDF-drop-530@0.5 | E/dedup/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=20, 0.9 / 1, arrival | 100 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=20, 0.9 / 1, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@0.5 | LEND-RR-fixed-priority-0@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=20, 0.9 / 1, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=20, 0.9 / 1, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=20, 0.9 / 1, arrival | 100 | E | 6 | E/dedup/EDF-drop-530@0.5 | E/dedup/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=20, 0.9 / 1, arrival | 100 | all | 6 | E/dedup/EDF-drop-530@0.5 | E/dedup/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=5, 0.7 / 4, arrival | 200 | I0 | 6 | EXP-rule-2@2 | EXP-rule-2@2 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=5, 0.7 / 4, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@1 | LEND-RR-fixed-priority-0@1 | -3.85 | -3.85 | -3.85 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=5, 0.7 / 4, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=5, 0.7 / 4, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=5, 0.7 / 4, arrival | 200 | E | 6 | E/dedup/EDF-drop-530@0.5 | E/dedup/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=5, 0.7 / 4, arrival | 200 | all | 6 | E/dedup/EDF-drop-530@0.5 | E/dedup/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=5, 0.7 / 4, arrival | 100 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@1 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=5, 0.7 / 4, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@0.5 | LEND-RR-fixed-priority-0@0.5 | -16.67 | -16.67 | -16.67 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=5, 0.7 / 4, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=5, 0.7 / 4, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=5, 0.7 / 4, arrival | 100 | E | 6 | E/dedup/EDF-drop-530@0.5 | E/dedup/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=5, 0.7 / 4, arrival | 100 | all | 6 | E/dedup/EDF-drop-530@0.5 | E/dedup/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 1.0 / 1, release | 200 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@2 | +1.28 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 1.0 / 1, release | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@0.5 | LEND-RR-fixed-priority-0@1 | +1.28 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 1.0 / 1, release | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@1 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 1.0 / 1, release | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 1.0 / 1, release | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@1 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 1.0 / 1, release | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@1 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 1.0 / 1, release | 100 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 1.0 / 1, release | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@0.5 | LEND-RR-fixed-priority-0@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 1.0 / 1, release | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 1.0 / 1, release | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 1.0 / 1, release | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 1.0 / 1, release | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 0.9 / 4, arrival | 200 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@1 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 0.9 / 4, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@4 | LEND-RR-fixed-priority-0@4 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 0.9 / 4, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 0.9 / 4, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 0.9 / 4, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 0.9 / 4, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 0.9 / 4, arrival | 100 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 0.9 / 4, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@2 | LEND-RR-fixed-priority-0@2 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 0.9 / 4, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 0.9 / 4, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 0.9 / 4, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 0.9 / 4, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 1.0 / 1, arrival | 200 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 1.0 / 1, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@0.5 | LEND-RR-fixed-priority-0@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 1.0 / 1, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 1.0 / 1, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 1.0 / 1, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 1.0 / 1, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 1.0 / 1, arrival | 100 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 1.0 / 1, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@0.5 | LEND-RR-fixed-priority-0@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 1.0 / 1, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 1.0 / 1, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 1.0 / 1, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 1.0 / 1, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 0.9 / 4, release | 200 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@1 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 0.9 / 4, release | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@4 | LEND-RR-fixed-priority-0@4 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 0.9 / 4, release | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 0.9 / 4, release | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 0.9 / 4, release | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 0.9 / 4, release | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 0.9 / 4, release | 100 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@0.5 | +2.38 | +2.38 | [-2.38, +4.76] |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 0.9 / 4, release | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@2 | LEND-RR-fixed-priority-0@2 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 0.9 / 4, release | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 0.9 / 4, release | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 0.9 / 4, release | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 0.9 / 4, release | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 0.7 / 4, release | 200 | I0 | 6 | EXP-rule-2@2 | EXP-rule-2@2 | +2.53 | +2.53 | [+1.27, +2.53] |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 0.7 / 4, release | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@1 | LEND-RR-fixed-priority-0@1 | -2.53 | -2.53 | [-3.80, -2.53] |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 0.7 / 4, release | 200 | I1 | 6 | EDF-drop-530@1 | EDF-drop-530@1 | +1.27 | +1.27 | [-3.80, +5.06] |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 0.7 / 4, release | 200 | I2 | 6 | PLAN-MPC-mean-delay2@1 | PLAN-MPC-mean-delay2@1 | +2.53 | +2.53 | [-2.53, +5.06] |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 0.7 / 4, release | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@1 | +1.27 | +1.27 | [-3.80, +5.06] |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 0.7 / 4, release | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@1 | +1.27 | +1.27 | [-3.80, +5.06] |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 0.7 / 4, release | 100 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@1 | +2.33 | +2.33 | [+0.00, +2.33] |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 0.7 / 4, release | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@0.5 | LEND-RR-fixed-priority-0@0.5 | -11.63 | -11.63 | [-13.95, -11.63] |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 0.7 / 4, release | 100 | I1 | 6 | EDF-drop-530@1 | EDF-drop-530@1 | +2.33 | +2.33 | [+0.00, +2.33] |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 0.7 / 4, release | 100 | I2 | 6 | PLAN-MPC-mean-delay2@1 | PLAN-MPC-mean-delay2@1 | +2.33 | +2.33 | [+0.00, +2.33] |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 0.7 / 4, release | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@1 | +2.33 | +2.33 | [+0.00, +2.33] |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 0.7 / 4, release | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@1 | +2.33 | +2.33 | [+0.00, +2.33] |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 1.0 / 1, release | 200 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 1.0 / 1, release | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@0.5 | LEND-RR-fixed-priority-0@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 1.0 / 1, release | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 1.0 / 1, release | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 1.0 / 1, release | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 1.0 / 1, release | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 1.0 / 1, release | 100 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 1.0 / 1, release | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@0.5 | LEND-RR-fixed-priority-0@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 1.0 / 1, release | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 1.0 / 1, release | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 1.0 / 1, release | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 1.0 / 1, release | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 0.7 / 4, arrival | 200 | I0 | 6 | EXP-rule-2@2 | EXP-rule-2@2 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 0.7 / 4, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@1 | LEND-RR-fixed-priority-0@1 | -3.80 | -3.80 | -3.80 |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 0.7 / 4, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 0.7 / 4, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 0.7 / 4, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 0.7 / 4, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 0.7 / 4, arrival | 100 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@1 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 0.7 / 4, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@0.5 | LEND-RR-fixed-priority-0@0.5 | -16.28 | -16.28 | -16.28 |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 0.7 / 4, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 0.7 / 4, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 0.7 / 4, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 0.7 / 4, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 1.0 / 1, arrival | 200 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 1.0 / 1, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@0.5 | LEND-RR-fixed-priority-0@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 1.0 / 1, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 1.0 / 1, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 1.0 / 1, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 1.0 / 1, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 1.0 / 1, arrival | 100 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 1.0 / 1, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@0.5 | LEND-RR-fixed-priority-0@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 1.0 / 1, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 1.0 / 1, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 1.0 / 1, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 1.0 / 1, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=2, 1.0 / 4, arrival | 200 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@1 | +2.56 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=2, 1.0 / 4, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@4 | LEND-RR-fixed-priority-0@8 | +6.41 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=2, 1.0 / 4, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=2, 1.0 / 4, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=2, 1.0 / 4, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=2, 1.0 / 4, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=2, 1.0 / 4, arrival | 100 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@1 | +4.76 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=2, 1.0 / 4, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@2 | LEND-RR-fixed-priority-0@8 | +11.90 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=2, 1.0 / 4, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=2, 1.0 / 4, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=2, 1.0 / 4, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=2, 1.0 / 4, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=3, 1.1 / 1, arrival | 200 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@1 | +5.13 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=3, 1.1 / 1, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@0.5 | LEND-RR-fixed-priority-0@4 | +7.69 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=3, 1.1 / 1, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=3, 1.1 / 1, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=3, 1.1 / 1, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=3, 1.1 / 1, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=3, 1.1 / 1, arrival | 100 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@1 | +9.52 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=3, 1.1 / 1, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@0.5 | LEND-RR-fixed-priority-0@4 | +14.29 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=3, 1.1 / 1, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=3, 1.1 / 1, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=3, 1.1 / 1, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=3, 1.1 / 1, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 1.1 / 4, release | 200 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@1 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 1.1 / 4, release | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@4 | LEND-RR-fixed-priority-0@8 | +1.28 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 1.1 / 4, release | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 1.1 / 4, release | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 1.1 / 4, release | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 1.1 / 4, release | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 1.1 / 4, release | 100 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@1 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 1.1 / 4, release | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@4 | LEND-RR-fixed-priority-0@8 | +2.38 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 1.1 / 4, release | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 1.1 / 4, release | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 1.1 / 4, release | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 1.1 / 4, release | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 0.7 / 1, release | 200 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 0.7 / 1, release | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@0.5 | LEND-RR-fixed-priority-0@1 | +1.28 | +1.28 | +1.28 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 0.7 / 1, release | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 0.7 / 1, release | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 0.7 / 1, release | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 0.7 / 1, release | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 0.7 / 1, release | 100 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 0.7 / 1, release | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@0.5 | LEND-RR-fixed-priority-0@1 | +2.38 | +2.38 | +2.38 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 0.7 / 1, release | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 0.7 / 1, release | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 0.7 / 1, release | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 0.7 / 1, release | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 0.7 / 1, arrival | 200 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 0.7 / 1, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@0.5 | LEND-RR-fixed-priority-0@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 0.7 / 1, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 0.7 / 1, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 0.7 / 1, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 0.7 / 1, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 0.7 / 1, arrival | 100 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 0.7 / 1, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@0.5 | LEND-RR-fixed-priority-0@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 0.7 / 1, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 0.7 / 1, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 0.7 / 1, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 0.7 / 1, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 1.1 / 4, arrival | 200 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@1 | -1.28 | -2.56 | -2.56 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 1.1 / 4, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@4 | LEND-RR-fixed-priority-0@4 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 1.1 / 4, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 1.1 / 4, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 1.1 / 4, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 1.1 / 4, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 1.1 / 4, arrival | 100 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@0.5 | -2.38 | -2.38 | -2.38 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 1.1 / 4, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@2 | LEND-RR-fixed-priority-0@2 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 1.1 / 4, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 1.1 / 4, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 1.1 / 4, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 1.1 / 4, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_macro_vr_g3 G1 nominal, 1.0 / 1, arrival | 200 | I0 | 6 | EXP-rule-2@2 | EXP-rule-2@2 | -2.56 | -2.56 | [-3.85, +0.00] |
| urban_macro_vr_g3 G1 nominal, 1.0 / 1, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -16.67 | -16.67 | [-17.95, -14.10] |
| urban_macro_vr_g3 G1 nominal, 1.0 / 1, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | -2.56 | -2.56 | [-3.85, +0.00] |
| urban_macro_vr_g3 G1 nominal, 1.0 / 1, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | -2.56 | -2.56 | [-3.85, +0.00] |
| urban_macro_vr_g3 G1 nominal, 1.0 / 1, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -1.28 | -1.28 | [-2.56, +1.28] |
| urban_macro_vr_g3 G1 nominal, 1.0 / 1, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -1.28 | -1.28 | [-2.56, +1.28] |
| urban_macro_vr_g3 G1 nominal, 1.0 / 1, arrival | 100 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@1 | -9.52 | -9.52 | [-11.90, -4.76] |
| urban_macro_vr_g3 G1 nominal, 1.0 / 1, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -23.81 | -23.81 | [-26.19, -19.05] |
| urban_macro_vr_g3 G1 nominal, 1.0 / 1, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | -4.76 | -4.76 | [-7.14, +0.00] |
| urban_macro_vr_g3 G1 nominal, 1.0 / 1, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | -4.76 | -4.76 | [-7.14, +0.00] |
| urban_macro_vr_g3 G1 nominal, 1.0 / 1, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -2.38 | -2.38 | [-4.76, +2.38] |
| urban_macro_vr_g3 G1 nominal, 1.0 / 1, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -2.38 | -2.38 | [-4.76, +2.38] |
| urban_macro_vr_g3 G1 max-gap, 1.0 / 4, arrival | 200 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@1 | +15.38 | +3.85 | [+2.56, +3.85] |
| urban_macro_vr_g3 G1 max-gap, 1.0 / 4, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@4 | LEND-RR-fixed-priority-0@4 | +33.33 | +33.33 | [+32.05, +33.33] |
| urban_macro_vr_g3 G1 max-gap, 1.0 / 4, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +10.26 | +10.26 | [+8.97, +10.26] |
| urban_macro_vr_g3 G1 max-gap, 1.0 / 4, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +10.26 | +10.26 | [+8.97, +10.26] |
| urban_macro_vr_g3 G1 max-gap, 1.0 / 4, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/stale/EDF-drop-530@0.5 | +10.26 | +10.26 | [+8.97, +10.26] |
| urban_macro_vr_g3 G1 max-gap, 1.0 / 4, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/stale/EDF-drop-530@0.5 | +10.26 | +10.26 | [+8.97, +10.26] |
| urban_macro_vr_g3 G1 max-gap, 1.0 / 4, arrival | 100 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@1 | +19.05 | +4.76 | [+2.38, +4.76] |
| urban_macro_vr_g3 G1 max-gap, 1.0 / 4, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@4 | LEND-RR-fixed-priority-0@4 | +38.10 | +38.10 | [+35.71, +38.10] |
| urban_macro_vr_g3 G1 max-gap, 1.0 / 4, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +14.29 | +14.29 | [+11.90, +14.29] |
| urban_macro_vr_g3 G1 max-gap, 1.0 / 4, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +14.29 | +14.29 | [+11.90, +14.29] |
| urban_macro_vr_g3 G1 max-gap, 1.0 / 4, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/pace-2x/EDF-drop-530@0.5 | +14.29 | +16.67 | [+14.29, +16.67] |
| urban_macro_vr_g3 G1 max-gap, 1.0 / 4, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/pace-2x/EDF-drop-530@0.5 | +14.29 | +16.67 | [+14.29, +16.67] |
| urban_macro_vr_g3 G2 g2_overlap_ms=20, 1.1 / 4, arrival | 200 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | +5.13 | +5.13 | [+3.85, +6.41] |
| urban_macro_vr_g3 G2 g2_overlap_ms=20, 1.1 / 4, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +1.28 | +1.28 | [-6.41, +17.95] |
| urban_macro_vr_g3 G2 g2_overlap_ms=20, 1.1 / 4, arrival | 200 | I1 | 6 | EDF-drop-530@1 | EDF-drop-530@1 | +6.41 | +6.41 | [+1.28, +7.69] |
| urban_macro_vr_g3 G2 g2_overlap_ms=20, 1.1 / 4, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +6.41 | +6.41 | [+2.56, +7.69] |
| urban_macro_vr_g3 G2 g2_overlap_ms=20, 1.1 / 4, arrival | 200 | E | 6 | E/dedup/EDF-drop-530@1 | E/dedup/EDF-drop-530@1 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_macro_vr_g3 G2 g2_overlap_ms=20, 1.1 / 4, arrival | 200 | all | 6 | E/dedup/EDF-drop-530@1 | E/dedup/EDF-drop-530@1 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_macro_vr_g3 G2 g2_overlap_ms=20, 1.1 / 4, arrival | 100 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@1 | +7.14 | +7.14 | [+4.76, +9.52] |
| urban_macro_vr_g3 G2 g2_overlap_ms=20, 1.1 / 4, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +2.38 | +2.38 | [-2.38, +16.67] |
| urban_macro_vr_g3 G2 g2_overlap_ms=20, 1.1 / 4, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +11.90 | +11.90 | [+4.76, +14.29] |
| urban_macro_vr_g3 G2 g2_overlap_ms=20, 1.1 / 4, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +11.90 | +11.90 | [+4.76, +14.29] |
| urban_macro_vr_g3 G2 g2_overlap_ms=20, 1.1 / 4, arrival | 100 | E | 6 | E/dedup/EDF-drop-530@0.5 | E/dedup/EDF-drop-530@0.5 | +0.00 | +0.00 | [-2.38, +2.38] |
| urban_macro_vr_g3 G2 g2_overlap_ms=20, 1.1 / 4, arrival | 100 | all | 6 | E/dedup/EDF-drop-530@0.5 | E/dedup/EDF-drop-530@0.5 | +0.00 | +0.00 | [-2.38, +2.38] |
| urban_macro_vr_g3 G2 g2_overlap_ms=5, 1.1 / 1, arrival | 200 | I0 | 6 | EXP-rule-2@2 | EXP-rule-2@2 | +1.28 | +1.28 | [+0.00, +2.56] |
| urban_macro_vr_g3 G2 g2_overlap_ms=5, 1.1 / 1, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +1.28 | +1.28 | [+0.00, +2.56] |
| urban_macro_vr_g3 G2 g2_overlap_ms=5, 1.1 / 1, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +1.28 | +1.28 | [+0.00, +2.56] |
| urban_macro_vr_g3 G2 g2_overlap_ms=5, 1.1 / 1, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +1.28 | +1.28 | [+0.00, +2.56] |
| urban_macro_vr_g3 G2 g2_overlap_ms=5, 1.1 / 1, arrival | 200 | E | 6 | E/dedup/EDF-drop-530@0.5 | E/dedup/EDF-drop-530@0.5 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_macro_vr_g3 G2 g2_overlap_ms=5, 1.1 / 1, arrival | 200 | all | 6 | E/dedup/EDF-drop-530@0.5 | E/dedup/EDF-drop-530@0.5 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_macro_vr_g3 G2 g2_overlap_ms=5, 1.1 / 1, arrival | 100 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@1 | +2.38 | -4.76 | [-7.14, -2.38] |
| urban_macro_vr_g3 G2 g2_overlap_ms=5, 1.1 / 1, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@4 | LEND-RR-fixed-priority-0@4 | -9.52 | -9.52 | [-11.90, -7.14] |
| urban_macro_vr_g3 G2 g2_overlap_ms=5, 1.1 / 1, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +2.38 | +2.38 | [+0.00, +4.76] |
| urban_macro_vr_g3 G2 g2_overlap_ms=5, 1.1 / 1, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +2.38 | +2.38 | [+0.00, +4.76] |
| urban_macro_vr_g3 G2 g2_overlap_ms=5, 1.1 / 1, arrival | 100 | E | 6 | E/dedup/EDF-drop-530@0.5 | E/dedup/EDF-drop-530@0.5 | +0.00 | +0.00 | [-2.38, +2.38] |
| urban_macro_vr_g3 G2 g2_overlap_ms=5, 1.1 / 1, arrival | 100 | all | 6 | E/dedup/EDF-drop-530@0.5 | E/dedup/EDF-drop-530@0.5 | +0.00 | +0.00 | [-2.38, +2.38] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 0.7 / 1, arrival | 200 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@1 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 0.7 / 1, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 0.7 / 1, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 0.7 / 1, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 0.7 / 1, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 0.7 / 1, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 0.7 / 1, arrival | 100 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@0.5 | +0.00 | +0.00 | [-2.38, +2.38] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 0.7 / 1, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@2 | LEND-RR-fixed-priority-0@2 | -14.29 | -14.29 | [-16.67, -11.90] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 0.7 / 1, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | [-2.38, +2.38] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 0.7 / 1, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | [-2.38, +2.38] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 0.7 / 1, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | [-2.38, +2.38] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 0.7 / 1, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | [-2.38, +2.38] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 0.7 / 1, release | 200 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@2 | +0.00 | -2.56 | [-3.85, -1.28] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 0.7 / 1, release | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -1.28 | -1.28 | [-2.56, +0.00] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 0.7 / 1, release | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 0.7 / 1, release | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 0.7 / 1, release | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 0.7 / 1, release | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 0.7 / 1, release | 100 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@2 | +0.00 | +0.00 | [-2.38, +2.38] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 0.7 / 1, release | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -2.38 | -2.38 | [-4.76, +0.00] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 0.7 / 1, release | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | [-2.38, +2.38] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 0.7 / 1, release | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | [-2.38, +2.38] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 0.7 / 1, release | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | [-2.38, +2.38] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 0.7 / 1, release | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | [-2.38, +2.38] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 0.7 / 4, arrival | 200 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | -2.56 | -2.56 | [-2.56, -1.28] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 0.7 / 4, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -17.95 | -17.95 | [-17.95, -16.67] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 0.7 / 4, arrival | 200 | I1 | 6 | EDF-drop-530@1 | EDF-drop-530@1 | -1.28 | -1.28 | [-1.28, +0.00] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 0.7 / 4, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | -10.26 | -10.26 | [-10.26, -8.97] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 0.7 / 4, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@1 | -1.28 | -1.28 | [-1.28, +0.00] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 0.7 / 4, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@1 | -1.28 | -1.28 | [-1.28, +0.00] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 0.7 / 4, arrival | 100 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@1 | -4.76 | -4.76 | [-4.76, -2.38] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 0.7 / 4, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -21.43 | -21.43 | [-21.43, -19.05] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 0.7 / 4, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | -9.52 | -9.52 | [-9.52, -7.14] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 0.7 / 4, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | -19.05 | -19.05 | [-19.05, -16.67] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 0.7 / 4, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -9.52 | -9.52 | [-9.52, -7.14] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 0.7 / 4, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -9.52 | -9.52 | [-9.52, -7.14] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 0.7 / 4, release | 200 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | -1.28 | -1.28 | [-1.28, +0.00] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 0.7 / 4, release | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -17.95 | -17.95 | [-17.95, -16.67] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 0.7 / 4, release | 200 | I1 | 6 | EDF-drop-530@1 | EDF-drop-530@1 | -1.28 | -1.28 | [-1.28, +0.00] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 0.7 / 4, release | 200 | I2 | 6 | PLAN-MPC-mean-delay2@1 | PLAN-MPC-mean-delay2@1 | -3.85 | -3.85 | [-3.85, -2.56] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 0.7 / 4, release | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@1 | -1.28 | -1.28 | [-1.28, +0.00] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 0.7 / 4, release | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@1 | -1.28 | -1.28 | [-1.28, +0.00] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 0.7 / 4, release | 100 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | -2.38 | -2.38 | [-2.38, +0.00] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 0.7 / 4, release | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -21.43 | -21.43 | [-21.43, -19.05] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 0.7 / 4, release | 100 | I1 | 6 | EDF-drop-530@1 | EDF-drop-530@1 | -2.38 | -2.38 | [-2.38, +0.00] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 0.7 / 4, release | 100 | I2 | 6 | PLAN-MPC-mean-delay2@1 | PLAN-MPC-mean-delay2@1 | -4.76 | -4.76 | [-4.76, -2.38] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 0.7 / 4, release | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@1 | -2.38 | -2.38 | [-2.38, +0.00] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 0.7 / 4, release | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@1 | -2.38 | -2.38 | [-2.38, +0.00] |
| urban_macro_vr_g3 G4 long-hold-240, 1.0 / 4, arrival | 200 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | +0.00 | +0.00 | [-6.25, +1.04] |
| urban_macro_vr_g3 G4 long-hold-240, 1.0 / 4, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -11.46 | -11.46 | [-18.75, -10.42] |
| urban_macro_vr_g3 G4 long-hold-240, 1.0 / 4, arrival | 200 | I1 | 6 | EDF-drop-530@8 | EDF-drop-530@8 | +6.25 | +6.25 | [+0.00, +7.29] |
| urban_macro_vr_g3 G4 long-hold-240, 1.0 / 4, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +6.25 | +6.25 | [-2.08, +9.38] |
| urban_macro_vr_g3 G4 long-hold-240, 1.0 / 4, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@8 | E/delay-path-difference/EDF-drop-530@8 | +6.25 | +6.25 | [+0.00, +7.29] |
| urban_macro_vr_g3 G4 long-hold-240, 1.0 / 4, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@8 | E/delay-path-difference/EDF-drop-530@8 | +6.25 | +6.25 | [+0.00, +7.29] |
| urban_macro_vr_g3 G4 long-hold-240, 1.0 / 4, arrival | 100 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@1 | -8.33 | -8.33 | [-18.33, -6.67] |
| urban_macro_vr_g3 G4 long-hold-240, 1.0 / 4, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@4 | -16.67 | -18.33 | [-28.33, -16.67] |
| urban_macro_vr_g3 G4 long-hold-240, 1.0 / 4, arrival | 100 | I1 | 6 | EDF-drop-530@8 | EDF-drop-530@8 | +10.00 | +10.00 | [+0.00, +11.67] |
| urban_macro_vr_g3 G4 long-hold-240, 1.0 / 4, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +10.00 | +10.00 | [-1.67, +11.67] |
| urban_macro_vr_g3 G4 long-hold-240, 1.0 / 4, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@8 | E/delay-path-difference/EDF-drop-530@8 | +10.00 | +10.00 | [+0.00, +11.67] |
| urban_macro_vr_g3 G4 long-hold-240, 1.0 / 4, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@8 | E/delay-path-difference/EDF-drop-530@8 | +10.00 | +10.00 | [+0.00, +11.67] |
| urban_macro_vr_g3 G4 long-hold, 0.9 / 4, release | 200 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@8 | +1.04 | +1.04 | [+0.00, +2.08] |
| urban_macro_vr_g3 G4 long-hold, 0.9 / 4, release | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@4 | -6.25 | -6.25 | [-7.29, -5.21] |
| urban_macro_vr_g3 G4 long-hold, 0.9 / 4, release | 200 | I1 | 6 | EDF-drop-530@8 | EDF-drop-530@8 | +0.00 | +0.00 | [-1.04, +1.04] |
| urban_macro_vr_g3 G4 long-hold, 0.9 / 4, release | 200 | I2 | 6 | PLAN-MPC-mean-delay2@1 | PLAN-MPC-mean-delay2@1 | +0.00 | +0.00 | [-1.04, +1.04] |
| urban_macro_vr_g3 G4 long-hold, 0.9 / 4, release | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@8 | E/delay-path-difference/EDF-drop-530@8 | +0.00 | +0.00 | [-1.04, +1.04] |
| urban_macro_vr_g3 G4 long-hold, 0.9 / 4, release | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@8 | E/delay-path-difference/EDF-drop-530@8 | +0.00 | +0.00 | [-1.04, +1.04] |
| urban_macro_vr_g3 G4 long-hold, 0.9 / 4, release | 100 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@8 | +1.67 | +1.67 | [+0.00, +3.33] |
| urban_macro_vr_g3 G4 long-hold, 0.9 / 4, release | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -10.00 | -10.00 | [-11.67, -8.33] |
| urban_macro_vr_g3 G4 long-hold, 0.9 / 4, release | 100 | I1 | 6 | EDF-drop-530@8 | EDF-drop-530@8 | +0.00 | +0.00 | [-1.67, +1.67] |
| urban_macro_vr_g3 G4 long-hold, 0.9 / 4, release | 100 | I2 | 6 | PLAN-MPC-mean-delay2@1 | PLAN-MPC-mean-delay2@1 | +0.00 | +0.00 | [-1.67, +1.67] |
| urban_macro_vr_g3 G4 long-hold, 0.9 / 4, release | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@8 | E/delay-path-difference/EDF-drop-530@8 | +0.00 | +0.00 | [-1.67, +1.67] |
| urban_macro_vr_g3 G4 long-hold, 0.9 / 4, release | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@8 | E/delay-path-difference/EDF-drop-530@8 | +0.00 | +0.00 | [-1.67, +1.67] |
| urban_macro_vr_g3 G4 long-hold, 0.9 / 4, arrival | 200 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | -4.17 | -4.17 | [-5.21, -3.12] |
| urban_macro_vr_g3 G4 long-hold, 0.9 / 4, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -8.33 | -8.33 | [-12.50, -7.29] |
| urban_macro_vr_g3 G4 long-hold, 0.9 / 4, arrival | 200 | I1 | 6 | EDF-drop-530@1 | EDF-drop-530@1 | +0.00 | +0.00 | [-2.08, +2.08] |
| urban_macro_vr_g3 G4 long-hold, 0.9 / 4, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | [-3.12, +2.08] |
| urban_macro_vr_g3 G4 long-hold, 0.9 / 4, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@1 | +0.00 | +0.00 | [-2.08, +2.08] |
| urban_macro_vr_g3 G4 long-hold, 0.9 / 4, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@1 | +0.00 | +0.00 | [-2.08, +2.08] |
| urban_macro_vr_g3 G4 long-hold, 0.9 / 4, arrival | 100 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@4 | -8.33 | -11.67 | [-11.67, -10.00] |
| urban_macro_vr_g3 G4 long-hold, 0.9 / 4, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@4 | -13.33 | -16.67 | [-20.00, -15.00] |
| urban_macro_vr_g3 G4 long-hold, 0.9 / 4, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | [-3.33, +1.67] |
| urban_macro_vr_g3 G4 long-hold, 0.9 / 4, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | [-3.33, +1.67] |
| urban_macro_vr_g3 G4 long-hold, 0.9 / 4, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | [-3.33, +1.67] |
| urban_macro_vr_g3 G4 long-hold, 0.9 / 4, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | [-3.33, +1.67] |
| urban_macro_vr_g3 G4 long-hold-240, 1.0 / 4, release | 200 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | +0.00 | +0.00 | [-1.04, +1.04] |
| urban_macro_vr_g3 G4 long-hold-240, 1.0 / 4, release | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@4 | -5.21 | -6.25 | [-7.29, -5.21] |
| urban_macro_vr_g3 G4 long-hold-240, 1.0 / 4, release | 200 | I1 | 6 | EDF-drop-530@1 | EDF-drop-530@1 | +0.00 | +0.00 | [-1.04, +1.04] |
| urban_macro_vr_g3 G4 long-hold-240, 1.0 / 4, release | 200 | I2 | 6 | PLAN-MPC-mean-delay2@1 | PLAN-MPC-mean-delay2@2 | +0.00 | +0.00 | [-3.12, +3.12] |
| urban_macro_vr_g3 G4 long-hold-240, 1.0 / 4, release | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@1 | +0.00 | +0.00 | [-1.04, +1.04] |
| urban_macro_vr_g3 G4 long-hold-240, 1.0 / 4, release | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@1 | +0.00 | +0.00 | [-1.04, +1.04] |
| urban_macro_vr_g3 G4 long-hold-240, 1.0 / 4, release | 100 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | +0.00 | +0.00 | [-1.67, +1.67] |
| urban_macro_vr_g3 G4 long-hold-240, 1.0 / 4, release | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -8.33 | -8.33 | [-10.00, -6.67] |
| urban_macro_vr_g3 G4 long-hold-240, 1.0 / 4, release | 100 | I1 | 6 | EDF-drop-530@1 | EDF-drop-530@1 | +0.00 | +0.00 | [-1.67, +1.67] |
| urban_macro_vr_g3 G4 long-hold-240, 1.0 / 4, release | 100 | I2 | 6 | PLAN-MPC-mean-delay2@1 | PLAN-MPC-mean-delay2@2 | +0.00 | +0.00 | [-3.33, +3.33] |
| urban_macro_vr_g3 G4 long-hold-240, 1.0 / 4, release | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@1 | +0.00 | +0.00 | [-1.67, +1.67] |
| urban_macro_vr_g3 G4 long-hold-240, 1.0 / 4, release | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@1 | +0.00 | +0.00 | [-1.67, +1.67] |
| urban_macro_vr_g3 G4 nominal, 1.1 / 1, arrival | 200 | I0 | 6 | EXP-rule-2@2 | EXP-rule-2@2 | +0.00 | +0.00 | [-2.53, +1.27] |
| urban_macro_vr_g3 G4 nominal, 1.1 / 1, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -1.27 | -1.27 | [-3.80, +0.00] |
| urban_macro_vr_g3 G4 nominal, 1.1 / 1, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +1.27 | +1.27 | [-1.27, +2.53] |
| urban_macro_vr_g3 G4 nominal, 1.1 / 1, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +1.27 | +1.27 | [-1.27, +2.53] |
| urban_macro_vr_g3 G4 nominal, 1.1 / 1, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +1.27 | +1.27 | [-1.27, +2.53] |
| urban_macro_vr_g3 G4 nominal, 1.1 / 1, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +1.27 | +1.27 | [-1.27, +2.53] |
| urban_macro_vr_g3 G4 nominal, 1.1 / 1, arrival | 100 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@0.5 | -4.65 | -4.65 | [-9.30, -2.33] |
| urban_macro_vr_g3 G4 nominal, 1.1 / 1, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@4 | LEND-RR-fixed-priority-0@4 | -13.95 | -13.95 | [-18.60, -11.63] |
| urban_macro_vr_g3 G4 nominal, 1.1 / 1, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +2.33 | +2.33 | [-2.33, +4.65] |
| urban_macro_vr_g3 G4 nominal, 1.1 / 1, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +2.33 | +2.33 | [-2.33, +4.65] |
| urban_macro_vr_g3 G4 nominal, 1.1 / 1, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +2.33 | +2.33 | [-2.33, +4.65] |
| urban_macro_vr_g3 G4 nominal, 1.1 / 1, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +2.33 | +2.33 | [-2.33, +4.65] |
| urban_macro_vr_g3 G4 nominal, 1.1 / 1, release | 200 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@1 | +0.00 | +0.00 | [-1.27, +1.27] |
| urban_macro_vr_g3 G4 nominal, 1.1 / 1, release | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -1.27 | -1.27 | [-2.53, +0.00] |
| urban_macro_vr_g3 G4 nominal, 1.1 / 1, release | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | [-1.27, +1.27] |
| urban_macro_vr_g3 G4 nominal, 1.1 / 1, release | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | [-1.27, +1.27] |
| urban_macro_vr_g3 G4 nominal, 1.1 / 1, release | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | [-1.27, +1.27] |
| urban_macro_vr_g3 G4 nominal, 1.1 / 1, release | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | [-1.27, +1.27] |
| urban_macro_vr_g3 G4 nominal, 1.1 / 1, release | 100 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@1 | +0.00 | +0.00 | [-2.33, +2.33] |
| urban_macro_vr_g3 G4 nominal, 1.1 / 1, release | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -2.33 | -2.33 | [-4.65, +0.00] |
| urban_macro_vr_g3 G4 nominal, 1.1 / 1, release | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | [-2.33, +2.33] |
| urban_macro_vr_g3 G4 nominal, 1.1 / 1, release | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | [-2.33, +2.33] |
| urban_macro_vr_g3 G4 nominal, 1.1 / 1, release | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | [-2.33, +2.33] |
| urban_macro_vr_g3 G4 nominal, 1.1 / 1, release | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | [-2.33, +2.33] |
| urban_macro_vr_g3 G5 g5_intra_ratio=2, 0.9 / 1, arrival | 200 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@1 | -1.28 | -1.28 | [-1.28, +0.00] |
| urban_macro_vr_g3 G5 g5_intra_ratio=2, 0.9 / 1, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -2.56 | -2.56 | [-2.56, -1.28] |
| urban_macro_vr_g3 G5 g5_intra_ratio=2, 0.9 / 1, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | -1.28 | -1.28 | [-1.28, +0.00] |
| urban_macro_vr_g3 G5 g5_intra_ratio=2, 0.9 / 1, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | -1.28 | -1.28 | [-1.28, +0.00] |
| urban_macro_vr_g3 G5 g5_intra_ratio=2, 0.9 / 1, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -1.28 | -1.28 | [-1.28, +0.00] |
| urban_macro_vr_g3 G5 g5_intra_ratio=2, 0.9 / 1, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -1.28 | -1.28 | [-1.28, +0.00] |
| urban_macro_vr_g3 G5 g5_intra_ratio=2, 0.9 / 1, arrival | 100 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@1 | -2.38 | -7.14 | [-7.14, -4.76] |
| urban_macro_vr_g3 G5 g5_intra_ratio=2, 0.9 / 1, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@2 | LEND-RR-fixed-priority-0@4 | -26.19 | -30.95 | [-30.95, -28.57] |
| urban_macro_vr_g3 G5 g5_intra_ratio=2, 0.9 / 1, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | -2.38 | -2.38 | [-2.38, +0.00] |
| urban_macro_vr_g3 G5 g5_intra_ratio=2, 0.9 / 1, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | -2.38 | -2.38 | [-2.38, +0.00] |
| urban_macro_vr_g3 G5 g5_intra_ratio=2, 0.9 / 1, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -2.38 | -2.38 | [-2.38, +0.00] |
| urban_macro_vr_g3 G5 g5_intra_ratio=2, 0.9 / 1, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -2.38 | -2.38 | [-2.38, +0.00] |
| urban_macro_vr_g3 G5 g5_intra_ratio=3, 0.9 / 4, arrival | 200 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | -1.28 | -1.28 | [-1.28, +0.00] |
| urban_macro_vr_g3 G5 g5_intra_ratio=3, 0.9 / 4, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -6.41 | -6.41 | [-6.41, -5.13] |
| urban_macro_vr_g3 G5 g5_intra_ratio=3, 0.9 / 4, arrival | 200 | I1 | 6 | EDF-drop-530@1 | EDF-drop-530@1 | -1.28 | -1.28 | [-2.56, +1.28] |
| urban_macro_vr_g3 G5 g5_intra_ratio=3, 0.9 / 4, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | -3.85 | -3.85 | [-5.13, -1.28] |
| urban_macro_vr_g3 G5 g5_intra_ratio=3, 0.9 / 4, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@1 | -1.28 | -1.28 | [-2.56, +1.28] |
| urban_macro_vr_g3 G5 g5_intra_ratio=3, 0.9 / 4, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@1 | -1.28 | -1.28 | [-2.56, +1.28] |
| urban_macro_vr_g3 G5 g5_intra_ratio=3, 0.9 / 4, arrival | 100 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@1 | -4.76 | -4.76 | [-4.76, -2.38] |
| urban_macro_vr_g3 G5 g5_intra_ratio=3, 0.9 / 4, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -11.90 | -11.90 | [-11.90, -9.52] |
| urban_macro_vr_g3 G5 g5_intra_ratio=3, 0.9 / 4, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | -7.14 | -7.14 | [-7.14, -4.76] |
| urban_macro_vr_g3 G5 g5_intra_ratio=3, 0.9 / 4, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | -7.14 | -7.14 | [-7.14, -4.76] |
| urban_macro_vr_g3 G5 g5_intra_ratio=3, 0.9 / 4, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -7.14 | -7.14 | [-7.14, -4.76] |
| urban_macro_vr_g3 G5 g5_intra_ratio=3, 0.9 / 4, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -7.14 | -7.14 | [-7.14, -4.76] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 1.0 / 1, release | 200 | I0 | 6 | EXP-rule-2@2 | EXP-rule-2@2 | +1.28 | +1.28 | [+0.00, +1.28] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 1.0 / 1, release | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +12.82 | +12.82 | [+11.54, +12.82] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 1.0 / 1, release | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +2.56 | +2.56 | [+1.28, +2.56] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 1.0 / 1, release | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +2.56 | +2.56 | [+1.28, +2.56] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 1.0 / 1, release | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +2.56 | +2.56 | [+1.28, +2.56] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 1.0 / 1, release | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +2.56 | +2.56 | [+1.28, +2.56] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 1.0 / 1, release | 100 | I0 | 6 | EXP-rule-2@2 | EXP-rule-2@2 | +2.38 | +2.38 | [+0.00, +2.38] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 1.0 / 1, release | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +7.14 | +7.14 | [+4.76, +7.14] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 1.0 / 1, release | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +2.38 | +2.38 | [+0.00, +2.38] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 1.0 / 1, release | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +2.38 | +2.38 | [+0.00, +2.38] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 1.0 / 1, release | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +2.38 | +2.38 | [+0.00, +2.38] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 1.0 / 1, release | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +2.38 | +2.38 | [+0.00, +2.38] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 1.0 / 1, arrival | 200 | I0 | 6 | EXP-rule-2@2 | EXP-rule-2@2 | -3.85 | -3.85 | [-5.13, -1.28] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 1.0 / 1, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -17.95 | -17.95 | [-19.23, -15.38] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 1.0 / 1, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | -2.56 | -2.56 | [-3.85, +1.28] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 1.0 / 1, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | -2.56 | -2.56 | [-3.85, +1.28] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 1.0 / 1, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -2.56 | -2.56 | [-3.85, +1.28] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 1.0 / 1, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -2.56 | -2.56 | [-3.85, +1.28] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 1.0 / 1, arrival | 100 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@1 | -19.05 | -19.05 | [-21.43, -11.90] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 1.0 / 1, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -26.19 | -26.19 | [-28.57, -21.43] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 1.0 / 1, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | -2.38 | -2.38 | [-4.76, +2.38] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 1.0 / 1, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | -2.38 | -2.38 | [-4.76, +2.38] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 1.0 / 1, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -2.38 | -2.38 | [-4.76, +2.38] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 1.0 / 1, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -2.38 | -2.38 | [-4.76, +2.38] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 1.0 / 4, arrival | 200 | I0 | 6 | EXP-rule-2@2 | EXP-rule-2@4 | -3.85 | -3.85 | [-3.85, -2.56] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 1.0 / 4, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@4 | -1.28 | -1.28 | [-1.28, +0.00] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 1.0 / 4, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@1 | -1.28 | -2.56 | [-2.56, -1.28] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 1.0 / 4, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | -2.56 | -2.56 | [-2.56, -1.28] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 1.0 / 4, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@1 | -1.28 | -2.56 | [-2.56, -1.28] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 1.0 / 4, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@1 | -1.28 | -2.56 | [-2.56, -1.28] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 1.0 / 4, arrival | 100 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@1 | -19.05 | -19.05 | [-19.05, -16.67] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 1.0 / 4, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@4 | -2.38 | -2.38 | [-2.38, +0.00] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 1.0 / 4, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | -4.76 | -4.76 | [-4.76, -2.38] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 1.0 / 4, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | -2.38 | -2.38 | [-2.38, +0.00] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 1.0 / 4, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -4.76 | -4.76 | [-4.76, -2.38] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 1.0 / 4, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -4.76 | -4.76 | [-4.76, -2.38] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 1.0 / 4, release | 200 | I0 | 6 | EXP-rule-2@2 | EXP-rule-2@8 | +2.56 | +2.56 | [+1.28, +2.56] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 1.0 / 4, release | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@2 | LEND-RR-fixed-priority-0@4 | +19.23 | +15.38 | [+12.82, +15.38] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 1.0 / 4, release | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@1 | +6.41 | +2.56 | [+0.00, +2.56] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 1.0 / 4, release | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +6.41 | +6.41 | [+2.56, +6.41] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 1.0 / 4, release | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@1 | +6.41 | +2.56 | [+0.00, +2.56] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 1.0 / 4, release | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@1 | +6.41 | +2.56 | [+0.00, +2.56] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 1.0 / 4, release | 100 | I0 | 6 | EXP-rule-2@2 | EXP-rule-2@8 | +4.76 | +4.76 | [+2.38, +4.76] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 1.0 / 4, release | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@0.5 | LEND-RR-fixed-priority-0@4 | +16.67 | +16.67 | [+11.90, +16.67] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 1.0 / 4, release | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@1 | +4.76 | +4.76 | [+0.00, +4.76] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 1.0 / 4, release | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +4.76 | +4.76 | [+0.00, +4.76] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 1.0 / 4, release | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@1 | +4.76 | +4.76 | [+0.00, +4.76] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 1.0 / 4, release | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@1 | +4.76 | +4.76 | [+0.00, +4.76] |
| urban_micro_cg_g1 G1 max-gap, 0.9 / 1, arrival | 200 | I0 | 6 | EXP-rule-2@2 | EXP-rule-2@2 | +1.28 | +1.28 | [+1.28, +3.85] |
| urban_micro_cg_g1 G1 max-gap, 0.9 / 1, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -14.10 | -14.10 | [-14.10, -11.54] |
| urban_micro_cg_g1 G1 max-gap, 0.9 / 1, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | -2.56 | -2.56 | [-2.56, +0.00] |
| urban_micro_cg_g1 G1 max-gap, 0.9 / 1, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | -2.56 | -2.56 | [-2.56, +0.00] |
| urban_micro_cg_g1 G1 max-gap, 0.9 / 1, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/pace-2x/EDF-drop-530@0.5 | -1.28 | -2.56 | [-2.56, +0.00] |
| urban_micro_cg_g1 G1 max-gap, 0.9 / 1, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/pace-2x/EDF-drop-530@0.5 | -1.28 | -2.56 | [-2.56, +0.00] |
| urban_micro_cg_g1 G1 max-gap, 0.9 / 1, arrival | 100 | I0 | 6 | EXP-rule-2@2 | EXP-rule-2@2 | +2.38 | +2.38 | +2.38 |
| urban_micro_cg_g1 G1 max-gap, 0.9 / 1, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -14.29 | -14.29 | -14.29 |
| urban_micro_cg_g1 G1 max-gap, 0.9 / 1, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G1 max-gap, 0.9 / 1, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G1 max-gap, 0.9 / 1, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/pace-2x/EDF-drop-530@0.5 | +2.38 | +0.00 | +0.00 |
| urban_micro_cg_g1 G1 max-gap, 0.9 / 1, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/pace-2x/EDF-drop-530@0.5 | +2.38 | +0.00 | +0.00 |
| urban_micro_cg_g1 G1 nominal, 0.7 / 4, arrival | 200 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | +5.13 | +5.13 | +5.13 |
| urban_micro_cg_g1 G1 nominal, 0.7 / 4, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +5.13 | +5.13 | +5.13 |
| urban_micro_cg_g1 G1 nominal, 0.7 / 4, arrival | 200 | I1 | 6 | EDF-drop-530@1 | EDF-drop-530@1 | +1.28 | +1.28 | [+0.00, +2.56] |
| urban_micro_cg_g1 G1 nominal, 0.7 / 4, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@1 | PLAN-MPC-mean-delay2@4 | -2.56 | -7.69 | [-8.97, -2.56] |
| urban_micro_cg_g1 G1 nominal, 0.7 / 4, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@1 | +1.28 | +1.28 | [+0.00, +2.56] |
| urban_micro_cg_g1 G1 nominal, 0.7 / 4, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@1 | +1.28 | +1.28 | [+0.00, +2.56] |
| urban_micro_cg_g1 G1 nominal, 0.7 / 4, arrival | 100 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | +4.76 | +4.76 | +4.76 |
| urban_micro_cg_g1 G1 nominal, 0.7 / 4, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +2.38 | +2.38 | +2.38 |
| urban_micro_cg_g1 G1 nominal, 0.7 / 4, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | -2.38 | -2.38 | [-16.67, +11.90] |
| urban_micro_cg_g1 G1 nominal, 0.7 / 4, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@4 | -4.76 | -16.67 | [-16.67, -9.52] |
| urban_micro_cg_g1 G1 nominal, 0.7 / 4, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -2.38 | -2.38 | [-16.67, +11.90] |
| urban_micro_cg_g1 G1 nominal, 0.7 / 4, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -2.38 | -2.38 | [-16.67, +11.90] |
| urban_micro_cg_g1 G2 g2_overlap_ms=20, 1.0 / 1, arrival | 200 | I0 | 6 | EXP-rule-2@2 | EXP-rule-2@2 | +6.41 | +6.41 | +6.41 |
| urban_micro_cg_g1 G2 g2_overlap_ms=20, 1.0 / 1, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +7.69 | +7.69 | +7.69 |
| urban_micro_cg_g1 G2 g2_overlap_ms=20, 1.0 / 1, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +1.28 | +1.28 | +1.28 |
| urban_micro_cg_g1 G2 g2_overlap_ms=20, 1.0 / 1, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +1.28 | +1.28 | +1.28 |
| urban_micro_cg_g1 G2 g2_overlap_ms=20, 1.0 / 1, arrival | 200 | E | 6 | E/dedup/EDF-drop-530@0.5 | E/dedup/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G2 g2_overlap_ms=20, 1.0 / 1, arrival | 200 | all | 6 | E/dedup/EDF-drop-530@0.5 | E/dedup/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G2 g2_overlap_ms=20, 1.0 / 1, arrival | 100 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@2 | +11.90 | +11.90 | +11.90 |
| urban_micro_cg_g1 G2 g2_overlap_ms=20, 1.0 / 1, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +14.29 | +14.29 | +14.29 |
| urban_micro_cg_g1 G2 g2_overlap_ms=20, 1.0 / 1, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +2.38 | +2.38 | +2.38 |
| urban_micro_cg_g1 G2 g2_overlap_ms=20, 1.0 / 1, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +2.38 | +2.38 | +2.38 |
| urban_micro_cg_g1 G2 g2_overlap_ms=20, 1.0 / 1, arrival | 100 | E | 6 | E/dedup/EDF-drop-530@0.5 | E/dedup/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G2 g2_overlap_ms=20, 1.0 / 1, arrival | 100 | all | 6 | E/dedup/EDF-drop-530@0.5 | E/dedup/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G2 g2_overlap_ms=5, 0.9 / 4, arrival | 200 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | +1.28 | +1.28 | +1.28 |
| urban_micro_cg_g1 G2 g2_overlap_ms=5, 0.9 / 4, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -1.28 | -1.28 | -1.28 |
| urban_micro_cg_g1 G2 g2_overlap_ms=5, 0.9 / 4, arrival | 200 | I1 | 6 | EDF-drop-530@4 | EDF-drop-530@4 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G2 g2_overlap_ms=5, 0.9 / 4, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@2 | PLAN-MPC-mean-delay2@2 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G2 g2_overlap_ms=5, 0.9 / 4, arrival | 200 | E | 6 | E/dedup/EDF-drop-530@4 | E/dedup/EDF-drop-530@4 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G2 g2_overlap_ms=5, 0.9 / 4, arrival | 200 | all | 6 | E/dedup/EDF-drop-530@4 | E/dedup/EDF-drop-530@4 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G2 g2_overlap_ms=5, 0.9 / 4, arrival | 100 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | +2.38 | +2.38 | +2.38 |
| urban_micro_cg_g1 G2 g2_overlap_ms=5, 0.9 / 4, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -2.38 | -2.38 | -2.38 |
| urban_micro_cg_g1 G2 g2_overlap_ms=5, 0.9 / 4, arrival | 100 | I1 | 6 | EDF-drop-530@4 | EDF-drop-530@4 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G2 g2_overlap_ms=5, 0.9 / 4, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@2 | PLAN-MPC-mean-delay2@2 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G2 g2_overlap_ms=5, 0.9 / 4, arrival | 100 | E | 6 | E/dedup/EDF-drop-530@4 | E/dedup/EDF-drop-530@4 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G2 g2_overlap_ms=5, 0.9 / 4, arrival | 100 | all | 6 | E/dedup/EDF-drop-530@4 | E/dedup/EDF-drop-530@4 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=159, 1.1 / 1, arrival | 200 | I0 | 6 | EXP-rule-2@2 | EXP-rule-2@2 | -1.28 | -1.28 | -1.28 |
| urban_micro_cg_g1 G3 g3_break_ms=159, 1.1 / 1, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -2.56 | -2.56 | -2.56 |
| urban_micro_cg_g1 G3 g3_break_ms=159, 1.1 / 1, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=159, 1.1 / 1, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=159, 1.1 / 1, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=159, 1.1 / 1, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=159, 1.1 / 1, arrival | 100 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@1 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=159, 1.1 / 1, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=159, 1.1 / 1, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=159, 1.1 / 1, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=159, 1.1 / 1, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=159, 1.1 / 1, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=7, 1.0 / 4, arrival | 200 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=7, 1.0 / 4, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=7, 1.0 / 4, arrival | 200 | I1 | 6 | EDF-drop-530@4 | EDF-drop-530@4 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=7, 1.0 / 4, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@2 | PLAN-MPC-mean-delay2@2 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=7, 1.0 / 4, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@4 | E/delay-path-difference/EDF-drop-530@4 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=7, 1.0 / 4, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@4 | E/delay-path-difference/EDF-drop-530@4 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=7, 1.0 / 4, arrival | 100 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=7, 1.0 / 4, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=7, 1.0 / 4, arrival | 100 | I1 | 6 | EDF-drop-530@4 | EDF-drop-530@4 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=7, 1.0 / 4, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@2 | PLAN-MPC-mean-delay2@2 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=7, 1.0 / 4, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@4 | E/delay-path-difference/EDF-drop-530@4 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=7, 1.0 / 4, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@4 | E/delay-path-difference/EDF-drop-530@4 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=7, 1.0 / 4, release | 200 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_micro_cg_g1 G3 g3_break_ms=7, 1.0 / 4, release | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -1.28 | -1.28 | [-2.56, +0.00] |
| urban_micro_cg_g1 G3 g3_break_ms=7, 1.0 / 4, release | 200 | I1 | 6 | EDF-drop-530@8 | EDF-drop-530@8 | +1.28 | +1.28 | [+0.00, +2.56] |
| urban_micro_cg_g1 G3 g3_break_ms=7, 1.0 / 4, release | 200 | I2 | 6 | PLAN-MPC-mean-delay2@1 | PLAN-MPC-mean-delay2@1 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_micro_cg_g1 G3 g3_break_ms=7, 1.0 / 4, release | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@8 | E/delay-path-difference/EDF-drop-530@8 | +1.28 | +1.28 | [+0.00, +2.56] |
| urban_micro_cg_g1 G3 g3_break_ms=7, 1.0 / 4, release | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@8 | E/delay-path-difference/EDF-drop-530@8 | +1.28 | +1.28 | [+0.00, +2.56] |
| urban_micro_cg_g1 G3 g3_break_ms=7, 1.0 / 4, release | 100 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=7, 1.0 / 4, release | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -2.38 | -2.38 | -2.38 |
| urban_micro_cg_g1 G3 g3_break_ms=7, 1.0 / 4, release | 100 | I1 | 6 | EDF-drop-530@8 | EDF-drop-530@8 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=7, 1.0 / 4, release | 100 | I2 | 6 | PLAN-MPC-mean-delay2@1 | PLAN-MPC-mean-delay2@1 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=7, 1.0 / 4, release | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@8 | E/delay-path-difference/EDF-drop-530@8 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=7, 1.0 / 4, release | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@8 | E/delay-path-difference/EDF-drop-530@8 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=159, 1.1 / 1, release | 200 | I0 | 6 | EXP-rule-2@2 | EXP-rule-2@2 | -1.28 | -1.28 | [-2.56, +0.00] |
| urban_micro_cg_g1 G3 g3_break_ms=159, 1.1 / 1, release | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -2.56 | -2.56 | [-3.85, -1.28] |
| urban_micro_cg_g1 G3 g3_break_ms=159, 1.1 / 1, release | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_micro_cg_g1 G3 g3_break_ms=159, 1.1 / 1, release | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_micro_cg_g1 G3 g3_break_ms=159, 1.1 / 1, release | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_micro_cg_g1 G3 g3_break_ms=159, 1.1 / 1, release | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_micro_cg_g1 G3 g3_break_ms=159, 1.1 / 1, release | 100 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@1 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=159, 1.1 / 1, release | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=159, 1.1 / 1, release | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=159, 1.1 / 1, release | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=159, 1.1 / 1, release | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=159, 1.1 / 1, release | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G4 long-hold, 0.9 / 1, release | 200 | I0 | 6 | EXP-rule-2@2 | EXP-rule-2@2 | +4.17 | +4.17 | [+3.12, +5.21] |
| urban_micro_cg_g1 G4 long-hold, 0.9 / 1, release | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +5.21 | +5.21 | [+4.17, +6.25] |
| urban_micro_cg_g1 G4 long-hold, 0.9 / 1, release | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | [-1.04, +1.04] |
| urban_micro_cg_g1 G4 long-hold, 0.9 / 1, release | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | [-1.04, +1.04] |
| urban_micro_cg_g1 G4 long-hold, 0.9 / 1, release | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | [-1.04, +1.04] |
| urban_micro_cg_g1 G4 long-hold, 0.9 / 1, release | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | [-1.04, +1.04] |
| urban_micro_cg_g1 G4 long-hold, 0.9 / 1, release | 100 | I0 | 6 | EXP-rule-2@2 | EXP-rule-2@2 | +6.67 | +6.67 | +6.67 |
| urban_micro_cg_g1 G4 long-hold, 0.9 / 1, release | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +8.33 | +8.33 | +8.33 |
| urban_micro_cg_g1 G4 long-hold, 0.9 / 1, release | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G4 long-hold, 0.9 / 1, release | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G4 long-hold, 0.9 / 1, release | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G4 long-hold, 0.9 / 1, release | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G4 long-hold, 0.9 / 1, arrival | 200 | I0 | 6 | EXP-rule-2@2 | EXP-rule-2@2 | +8.33 | +8.33 | [+6.25, +8.33] |
| urban_micro_cg_g1 G4 long-hold, 0.9 / 1, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +13.54 | +13.54 | [+8.33, +13.54] |
| urban_micro_cg_g1 G4 long-hold, 0.9 / 1, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +1.04 | +1.04 | [+0.00, +1.04] |
| urban_micro_cg_g1 G4 long-hold, 0.9 / 1, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +1.04 | +1.04 | [+0.00, +1.04] |
| urban_micro_cg_g1 G4 long-hold, 0.9 / 1, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +1.04 | +1.04 | [+0.00, +1.04] |
| urban_micro_cg_g1 G4 long-hold, 0.9 / 1, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +1.04 | +1.04 | [+0.00, +1.04] |
| urban_micro_cg_g1 G4 long-hold, 0.9 / 1, arrival | 100 | I0 | 6 | EXP-rule-2@2 | EXP-rule-2@2 | +13.33 | +13.33 | [+10.00, +13.33] |
| urban_micro_cg_g1 G4 long-hold, 0.9 / 1, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +21.67 | +21.67 | [+13.33, +21.67] |
| urban_micro_cg_g1 G4 long-hold, 0.9 / 1, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +1.67 | +1.67 | [+0.00, +1.67] |
| urban_micro_cg_g1 G4 long-hold, 0.9 / 1, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +1.67 | +1.67 | [+0.00, +1.67] |
| urban_micro_cg_g1 G4 long-hold, 0.9 / 1, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +1.67 | +1.67 | [+0.00, +1.67] |
| urban_micro_cg_g1 G4 long-hold, 0.9 / 1, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +1.67 | +1.67 | [+0.00, +1.67] |
| urban_micro_cg_g1 G4 nominal, 0.9 / 4, arrival | 200 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | +1.27 | +1.27 | +1.27 |
| urban_micro_cg_g1 G4 nominal, 0.9 / 4, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G4 nominal, 0.9 / 4, arrival | 200 | I1 | 6 | EDF-drop-530@4 | EDF-drop-530@4 | +1.27 | +1.27 | [+0.00, +1.27] |
| urban_micro_cg_g1 G4 nominal, 0.9 / 4, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@2 | PLAN-MPC-mean-delay2@2 | +1.27 | +1.27 | [+0.00, +1.27] |
| urban_micro_cg_g1 G4 nominal, 0.9 / 4, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@4 | E/delay-path-difference/EDF-drop-530@4 | +1.27 | +1.27 | [+0.00, +1.27] |
| urban_micro_cg_g1 G4 nominal, 0.9 / 4, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@4 | E/delay-path-difference/EDF-drop-530@4 | +1.27 | +1.27 | [+0.00, +1.27] |
| urban_micro_cg_g1 G4 nominal, 0.9 / 4, arrival | 100 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | +2.33 | +2.33 | +2.33 |
| urban_micro_cg_g1 G4 nominal, 0.9 / 4, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G4 nominal, 0.9 / 4, arrival | 100 | I1 | 6 | EDF-drop-530@4 | EDF-drop-530@4 | +2.33 | +2.33 | [+0.00, +2.33] |
| urban_micro_cg_g1 G4 nominal, 0.9 / 4, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@2 | PLAN-MPC-mean-delay2@2 | +2.33 | +2.33 | [+0.00, +2.33] |
| urban_micro_cg_g1 G4 nominal, 0.9 / 4, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@4 | E/delay-path-difference/EDF-drop-530@4 | +2.33 | +2.33 | [+0.00, +2.33] |
| urban_micro_cg_g1 G4 nominal, 0.9 / 4, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@4 | E/delay-path-difference/EDF-drop-530@4 | +2.33 | +2.33 | [+0.00, +2.33] |
| urban_micro_cg_g1 G4 nominal, 0.9 / 4, release | 200 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | +1.27 | +1.27 | [+0.00, +2.53] |
| urban_micro_cg_g1 G4 nominal, 0.9 / 4, release | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +0.00 | +0.00 | [-1.27, +1.27] |
| urban_micro_cg_g1 G4 nominal, 0.9 / 4, release | 200 | I1 | 6 | EDF-drop-530@8 | EDF-drop-530@8 | +0.00 | +0.00 | [-1.27, +1.27] |
| urban_micro_cg_g1 G4 nominal, 0.9 / 4, release | 200 | I2 | 6 | PLAN-MPC-mean-delay2@1 | PLAN-MPC-mean-delay2@1 | +0.00 | +0.00 | [-2.53, +2.53] |
| urban_micro_cg_g1 G4 nominal, 0.9 / 4, release | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@8 | E/delay-path-difference/EDF-drop-530@8 | +0.00 | +0.00 | [-1.27, +1.27] |
| urban_micro_cg_g1 G4 nominal, 0.9 / 4, release | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@8 | E/delay-path-difference/EDF-drop-530@8 | +0.00 | +0.00 | [-1.27, +1.27] |
| urban_micro_cg_g1 G4 nominal, 0.9 / 4, release | 100 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | +2.33 | +2.33 | +2.33 |
| urban_micro_cg_g1 G4 nominal, 0.9 / 4, release | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G4 nominal, 0.9 / 4, release | 100 | I1 | 6 | EDF-drop-530@8 | EDF-drop-530@8 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G4 nominal, 0.9 / 4, release | 100 | I2 | 6 | PLAN-MPC-mean-delay2@1 | PLAN-MPC-mean-delay2@1 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G4 nominal, 0.9 / 4, release | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@8 | E/delay-path-difference/EDF-drop-530@8 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G4 nominal, 0.9 / 4, release | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@8 | E/delay-path-difference/EDF-drop-530@8 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G5 g5_intra_ratio=3, 0.7 / 1, arrival | 200 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@1 | +1.28 | +1.28 | +1.28 |
| urban_micro_cg_g1 G5 g5_intra_ratio=3, 0.7 / 1, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +1.28 | +1.28 | +1.28 |
| urban_micro_cg_g1 G5 g5_intra_ratio=3, 0.7 / 1, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G5 g5_intra_ratio=3, 0.7 / 1, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G5 g5_intra_ratio=3, 0.7 / 1, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G5 g5_intra_ratio=3, 0.7 / 1, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G5 g5_intra_ratio=3, 0.7 / 1, arrival | 100 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@1 | +2.38 | +2.38 | +2.38 |
| urban_micro_cg_g1 G5 g5_intra_ratio=3, 0.7 / 1, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@4 | LEND-RR-fixed-priority-0@4 | -4.76 | -4.76 | -4.76 |
| urban_micro_cg_g1 G5 g5_intra_ratio=3, 0.7 / 1, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G5 g5_intra_ratio=3, 0.7 / 1, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G5 g5_intra_ratio=3, 0.7 / 1, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G5 g5_intra_ratio=3, 0.7 / 1, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G5 g5_intra_ratio=2, 1.1 / 4, arrival | 200 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | +3.85 | +3.85 | +3.85 |
| urban_micro_cg_g1 G5 g5_intra_ratio=2, 1.1 / 4, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +1.28 | +1.28 | +1.28 |
| urban_micro_cg_g1 G5 g5_intra_ratio=2, 1.1 / 4, arrival | 200 | I1 | 6 | EDF-drop-530@4 | EDF-drop-530@4 | +1.28 | +1.28 | [+0.00, +1.28] |
| urban_micro_cg_g1 G5 g5_intra_ratio=2, 1.1 / 4, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@4 | PLAN-MPC-mean-delay2@4 | +1.28 | +1.28 | [+0.00, +1.28] |
| urban_micro_cg_g1 G5 g5_intra_ratio=2, 1.1 / 4, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@4 | E/delay-path-difference/EDF-drop-530@4 | +1.28 | +1.28 | [+0.00, +1.28] |
| urban_micro_cg_g1 G5 g5_intra_ratio=2, 1.1 / 4, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@4 | E/delay-path-difference/EDF-drop-530@4 | +1.28 | +1.28 | [+0.00, +1.28] |
| urban_micro_cg_g1 G5 g5_intra_ratio=2, 1.1 / 4, arrival | 100 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | +7.14 | +7.14 | +7.14 |
| urban_micro_cg_g1 G5 g5_intra_ratio=2, 1.1 / 4, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +2.38 | +2.38 | [+0.00, +2.38] |
| urban_micro_cg_g1 G5 g5_intra_ratio=2, 1.1 / 4, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +2.38 | +2.38 | [+0.00, +2.38] |
| urban_micro_cg_g1 G5 g5_intra_ratio=2, 1.1 / 4, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +2.38 | +2.38 | [+0.00, +2.38] |
| urban_micro_cg_g1 G5 g5_intra_ratio=2, 1.1 / 4, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +2.38 | +2.38 | [+0.00, +2.38] |
| urban_micro_cg_g1 G5 g5_intra_ratio=2, 1.1 / 4, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +2.38 | +2.38 | [+0.00, +2.38] |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 0.7 / 4, release | 200 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | +3.85 | +3.85 | [+2.56, +5.13] |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 0.7 / 4, release | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +1.28 | +1.28 | [+0.00, +3.85] |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 0.7 / 4, release | 200 | I1 | 6 | EDF-drop-530@2 | EDF-drop-530@4 | -1.28 | -2.56 | [-5.13, +2.56] |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 0.7 / 4, release | 200 | I2 | 6 | PLAN-MPC-mean-delay2@4 | PLAN-MPC-mean-delay2@4 | -1.28 | -1.28 | [-5.13, +5.13] |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 0.7 / 4, release | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@2 | E/delay-path-difference/EDF-drop-530@4 | -1.28 | -2.56 | [-5.13, +2.56] |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 0.7 / 4, release | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@2 | E/delay-path-difference/EDF-drop-530@4 | -1.28 | -2.56 | [-5.13, +2.56] |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 0.7 / 4, release | 100 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 0.7 / 4, release | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -4.76 | -4.76 | -4.76 |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 0.7 / 4, release | 100 | I1 | 6 | EDF-drop-530@1 | EDF-drop-530@4 | -2.38 | -2.38 | [-2.38, +0.00] |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 0.7 / 4, release | 100 | I2 | 6 | PLAN-MPC-mean-delay2@2 | PLAN-MPC-mean-delay2@2 | -4.76 | -4.76 | [-4.76, +2.38] |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 0.7 / 4, release | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@4 | -2.38 | -2.38 | [-2.38, +0.00] |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 0.7 / 4, release | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@4 | -2.38 | -2.38 | [-2.38, +0.00] |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 0.9 / 1, release | 200 | I0 | 6 | EXP-rule-2@1 | PF-default@4 | +10.26 | +16.67 | [+15.38, +17.95] |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 0.9 / 1, release | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +7.69 | +7.69 | [+6.41, +8.97] |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 0.9 / 1, release | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 0.9 / 1, release | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 0.9 / 1, release | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 0.9 / 1, release | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 0.9 / 1, release | 100 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@2 | +11.90 | +11.90 | +11.90 |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 0.9 / 1, release | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@4 | LEND-RR-fixed-priority-0@4 | -2.38 | -2.38 | -2.38 |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 0.9 / 1, release | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 0.9 / 1, release | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 0.9 / 1, release | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 0.9 / 1, release | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 0.9 / 1, arrival | 200 | I0 | 6 | EXP-rule-2@2 | PF-default@4 | +6.41 | +11.54 | +11.54 |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 0.9 / 1, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +7.69 | +7.69 | +7.69 |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 0.9 / 1, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 0.9 / 1, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 0.9 / 1, arrival | 200 | E | 6 | E/pace-always/EDF-drop-530@0.5 | E/pace-always/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 0.9 / 1, arrival | 200 | all | 6 | E/pace-always/EDF-drop-530@0.5 | E/pace-always/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 0.9 / 1, arrival | 100 | I0 | 6 | EXP-rule-2@2 | EXP-rule-2@2 | +9.52 | +9.52 | +9.52 |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 0.9 / 1, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@4 | LEND-RR-fixed-priority-0@4 | +2.38 | +2.38 | +2.38 |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 0.9 / 1, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 0.9 / 1, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 0.9 / 1, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 0.9 / 1, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 0.7 / 4, arrival | 200 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | +2.56 | +2.56 | [+2.56, +3.85] |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 0.7 / 4, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +10.26 | +10.26 | [+10.26, +11.54] |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 0.7 / 4, arrival | 200 | I1 | 6 | EDF-drop-530@2 | EDF-drop-530@4 | +0.00 | -2.56 | [-3.85, +1.28] |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 0.7 / 4, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@2 | PLAN-MPC-mean-delay2@4 | -1.28 | -2.56 | [-3.85, -1.28] |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 0.7 / 4, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@2 | E/delay-path-difference/EDF-drop-530@4 | +0.00 | -2.56 | [-3.85, +1.28] |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 0.7 / 4, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@2 | E/delay-path-difference/EDF-drop-530@4 | +0.00 | -2.56 | [-3.85, +1.28] |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 0.7 / 4, arrival | 100 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | +2.38 | +2.38 | +2.38 |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 0.7 / 4, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +9.52 | +9.52 | +9.52 |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 0.7 / 4, arrival | 100 | I1 | 6 | EDF-drop-530@2 | EDF-drop-530@4 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 0.7 / 4, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@2 | PLAN-MPC-mean-delay2@2 | -2.38 | -2.38 | -2.38 |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 0.7 / 4, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@2 | E/delay-path-difference/EDF-drop-530@4 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 0.7 / 4, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@2 | E/delay-path-difference/EDF-drop-530@4 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G1 nominal, 0.7 / 1, arrival | 200 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G1 nominal, 0.7 / 1, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@0.5 | LEND-RR-fixed-priority-0@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G1 nominal, 0.7 / 1, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G1 nominal, 0.7 / 1, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G1 nominal, 0.7 / 1, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G1 nominal, 0.7 / 1, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G1 nominal, 0.7 / 1, arrival | 100 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G1 nominal, 0.7 / 1, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@0.5 | LEND-RR-fixed-priority-0@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G1 nominal, 0.7 / 1, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G1 nominal, 0.7 / 1, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G1 nominal, 0.7 / 1, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G1 nominal, 0.7 / 1, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G1 max-gap, 0.7 / 4, arrival | 200 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | -2.56 | -2.56 | -2.56 |
| n78_smec_tdd_cg_g2_g4 G1 max-gap, 0.7 / 4, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@4 | LEND-RR-fixed-priority-0@4 | -2.56 | -2.56 | -2.56 |
| n78_smec_tdd_cg_g2_g4 G1 max-gap, 0.7 / 4, arrival | 200 | I1 | 6 | EDF-drop-530@1 | EDF-drop-530@1 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G1 max-gap, 0.7 / 4, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | -2.56 | -2.56 | -2.56 |
| n78_smec_tdd_cg_g2_g4 G1 max-gap, 0.7 / 4, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@1 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G1 max-gap, 0.7 / 4, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@1 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G1 max-gap, 0.7 / 4, arrival | 100 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | -4.76 | -4.76 | -4.76 |
| n78_smec_tdd_cg_g2_g4 G1 max-gap, 0.7 / 4, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@4 | LEND-RR-fixed-priority-0@4 | -2.38 | -2.38 | -2.38 |
| n78_smec_tdd_cg_g2_g4 G1 max-gap, 0.7 / 4, arrival | 100 | I1 | 6 | EDF-drop-530@1 | EDF-drop-530@1 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G1 max-gap, 0.7 / 4, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | -2.38 | -2.38 | -2.38 |
| n78_smec_tdd_cg_g2_g4 G1 max-gap, 0.7 / 4, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@1 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G1 max-gap, 0.7 / 4, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@1 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=20, 0.9 / 4, arrival | 200 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@1 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=20, 0.9 / 4, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@4 | LEND-RR-fixed-priority-0@8 | +5.13 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=20, 0.9 / 4, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=20, 0.9 / 4, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=20, 0.9 / 4, arrival | 200 | E | 6 | E/dedup/EDF-drop-530@0.5 | E/dedup/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=20, 0.9 / 4, arrival | 200 | all | 6 | E/dedup/EDF-drop-530@0.5 | E/dedup/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=20, 0.9 / 4, arrival | 100 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@0.5 | +7.14 | +7.14 | +7.14 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=20, 0.9 / 4, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@2 | LEND-RR-fixed-priority-0@8 | +7.14 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=20, 0.9 / 4, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=20, 0.9 / 4, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=20, 0.9 / 4, arrival | 100 | E | 6 | E/dedup/EDF-drop-530@0.5 | E/dedup/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=20, 0.9 / 4, arrival | 100 | all | 6 | E/dedup/EDF-drop-530@0.5 | E/dedup/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=5, 0.9 / 1, arrival | 200 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=5, 0.9 / 1, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@0.5 | LEND-RR-fixed-priority-0@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=5, 0.9 / 1, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=5, 0.9 / 1, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=5, 0.9 / 1, arrival | 200 | E | 6 | E/dedup/EDF-drop-530@0.5 | E/dedup/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=5, 0.9 / 1, arrival | 200 | all | 6 | E/dedup/EDF-drop-530@0.5 | E/dedup/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=5, 0.9 / 1, arrival | 100 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=5, 0.9 / 1, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@0.5 | LEND-RR-fixed-priority-0@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=5, 0.9 / 1, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=5, 0.9 / 1, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=5, 0.9 / 1, arrival | 100 | E | 6 | E/dedup/EDF-drop-530@0.5 | E/dedup/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=5, 0.9 / 1, arrival | 100 | all | 6 | E/dedup/EDF-drop-530@0.5 | E/dedup/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 1.0 / 1, arrival | 200 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 1.0 / 1, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@0.5 | LEND-RR-fixed-priority-0@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 1.0 / 1, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 1.0 / 1, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 1.0 / 1, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 1.0 / 1, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 1.0 / 1, arrival | 100 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 1.0 / 1, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@0.5 | LEND-RR-fixed-priority-0@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 1.0 / 1, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 1.0 / 1, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 1.0 / 1, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 1.0 / 1, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 1.0 / 1, release | 200 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@1 | +1.28 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 1.0 / 1, release | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@0.5 | LEND-RR-fixed-priority-0@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 1.0 / 1, release | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 1.0 / 1, release | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 1.0 / 1, release | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 1.0 / 1, release | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 1.0 / 1, release | 100 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@1 | +2.38 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 1.0 / 1, release | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@0.5 | LEND-RR-fixed-priority-0@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 1.0 / 1, release | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 1.0 / 1, release | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 1.0 / 1, release | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 1.0 / 1, release | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 1.0 / 4, release | 200 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@4 | +2.56 | +1.28 | +1.28 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 1.0 / 4, release | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@4 | LEND-RR-fixed-priority-0@4 | +1.28 | +1.28 | +1.28 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 1.0 / 4, release | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@1 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 1.0 / 4, release | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@2 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 1.0 / 4, release | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@1 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 1.0 / 4, release | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@1 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 1.0 / 4, release | 100 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 1.0 / 4, release | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@2 | LEND-RR-fixed-priority-0@2 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 1.0 / 4, release | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 1.0 / 4, release | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 1.0 / 4, release | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 1.0 / 4, release | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 1.0 / 4, arrival | 200 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 1.0 / 4, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@4 | LEND-RR-fixed-priority-0@4 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 1.0 / 4, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 1.0 / 4, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 1.0 / 4, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 1.0 / 4, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 1.0 / 4, arrival | 100 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 1.0 / 4, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@2 | LEND-RR-fixed-priority-0@2 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 1.0 / 4, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 1.0 / 4, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 1.0 / 4, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 1.0 / 4, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 0.9 / 1, arrival | 200 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 0.9 / 1, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@0.5 | LEND-RR-fixed-priority-0@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 0.9 / 1, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 0.9 / 1, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 0.9 / 1, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 0.9 / 1, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 0.9 / 1, arrival | 100 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 0.9 / 1, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@0.5 | LEND-RR-fixed-priority-0@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 0.9 / 1, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 0.9 / 1, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 0.9 / 1, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 0.9 / 1, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 0.9 / 1, release | 200 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@0.5 | +2.53 | +2.53 | [+1.27, +2.53] |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 0.9 / 1, release | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@0.5 | LEND-RR-fixed-priority-0@0.5 | +2.53 | +2.53 | [+1.27, +2.53] |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 0.9 / 1, release | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +1.27 | +1.27 | [+0.00, +1.27] |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 0.9 / 1, release | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +1.27 | +1.27 | [+0.00, +1.27] |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 0.9 / 1, release | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +1.27 | +1.27 | [+0.00, +1.27] |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 0.9 / 1, release | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +1.27 | +1.27 | [+0.00, +1.27] |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 0.9 / 1, release | 100 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@0.5 | +4.65 | +4.65 | [+2.33, +4.65] |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 0.9 / 1, release | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@0.5 | LEND-RR-fixed-priority-0@0.5 | +4.65 | +4.65 | [+2.33, +4.65] |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 0.9 / 1, release | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +2.33 | +2.33 | [+0.00, +2.33] |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 0.9 / 1, release | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +2.33 | +2.33 | [+0.00, +2.33] |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 0.9 / 1, release | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +2.33 | +2.33 | [+0.00, +2.33] |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 0.9 / 1, release | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +2.33 | +2.33 | [+0.00, +2.33] |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 1.0 / 4, arrival | 200 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@0.5 | +2.08 | +2.08 | +2.08 |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 1.0 / 4, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@4 | LEND-RR-fixed-priority-0@8 | +6.25 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 1.0 / 4, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 1.0 / 4, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 1.0 / 4, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 1.0 / 4, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 1.0 / 4, arrival | 100 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@0.5 | +1.67 | +1.67 | +1.67 |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 1.0 / 4, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@2 | LEND-RR-fixed-priority-0@8 | +8.33 | -1.67 | -1.67 |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 1.0 / 4, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 1.0 / 4, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 1.0 / 4, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 1.0 / 4, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 1.0 / 4, release | 200 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@0.5 | +2.08 | +2.08 | +2.08 |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 1.0 / 4, release | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@4 | LEND-RR-fixed-priority-0@8 | +4.17 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 1.0 / 4, release | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 1.0 / 4, release | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 1.0 / 4, release | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 1.0 / 4, release | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 1.0 / 4, release | 100 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@0.5 | +1.67 | +1.67 | +1.67 |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 1.0 / 4, release | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@2 | LEND-RR-fixed-priority-0@8 | +5.00 | -1.67 | -1.67 |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 1.0 / 4, release | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 1.0 / 4, release | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 1.0 / 4, release | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 1.0 / 4, release | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=3, 1.1 / 4, arrival | 200 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@1 | +1.28 | +1.28 | +1.28 |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=3, 1.1 / 4, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@4 | LEND-RR-fixed-priority-0@4 | +7.69 | +7.69 | +7.69 |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=3, 1.1 / 4, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=3, 1.1 / 4, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=3, 1.1 / 4, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=3, 1.1 / 4, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=3, 1.1 / 4, arrival | 100 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@1 | +16.67 | +2.38 | +2.38 |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=3, 1.1 / 4, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@2 | LEND-RR-fixed-priority-0@2 | +14.29 | +14.29 | +14.29 |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=3, 1.1 / 4, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=3, 1.1 / 4, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=3, 1.1 / 4, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=3, 1.1 / 4, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=2, 1.1 / 1, arrival | 200 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=2, 1.1 / 1, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@0.5 | LEND-RR-fixed-priority-0@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=2, 1.1 / 1, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=2, 1.1 / 1, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=2, 1.1 / 1, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=2, 1.1 / 1, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=2, 1.1 / 1, arrival | 100 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=2, 1.1 / 1, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@0.5 | LEND-RR-fixed-priority-0@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=2, 1.1 / 1, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=2, 1.1 / 1, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=2, 1.1 / 1, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=2, 1.1 / 1, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 0.7 / 1, arrival | 200 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 0.7 / 1, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@0.5 | LEND-RR-fixed-priority-0@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 0.7 / 1, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 0.7 / 1, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 0.7 / 1, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 0.7 / 1, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 0.7 / 1, arrival | 100 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 0.7 / 1, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@0.5 | LEND-RR-fixed-priority-0@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 0.7 / 1, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 0.7 / 1, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 0.7 / 1, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 0.7 / 1, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 0.7 / 4, arrival | 200 | I0 | 6 | EXP-rule-2@2 | EXP-rule-2@2 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 0.7 / 4, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@1 | LEND-RR-fixed-priority-0@1 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 0.7 / 4, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 0.7 / 4, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 0.7 / 4, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 0.7 / 4, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 0.7 / 4, arrival | 100 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@1 | +7.14 | +7.14 | +7.14 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 0.7 / 4, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@1 | LEND-RR-fixed-priority-0@1 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 0.7 / 4, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 0.7 / 4, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 0.7 / 4, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 0.7 / 4, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 0.7 / 4, release | 200 | I0 | 6 | EXP-rule-2@2 | EXP-rule-2@2 | -1.28 | -1.28 | -1.28 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 0.7 / 4, release | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@2 | LEND-RR-fixed-priority-0@2 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 0.7 / 4, release | 200 | I1 | 6 | EDF-drop-530@2 | EDF-drop-530@2 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 0.7 / 4, release | 200 | I2 | 6 | PLAN-MPC-mean-delay2@1 | PLAN-MPC-mean-delay2@1 | -2.56 | -2.56 | [-3.85, +2.56] |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 0.7 / 4, release | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@2 | E/delay-path-difference/EDF-drop-530@2 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 0.7 / 4, release | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@2 | E/delay-path-difference/EDF-drop-530@2 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 0.7 / 4, release | 100 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@1 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 0.7 / 4, release | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@1 | LEND-RR-fixed-priority-0@1 | -4.76 | -4.76 | -4.76 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 0.7 / 4, release | 100 | I1 | 6 | EDF-drop-530@1 | EDF-drop-530@1 | -2.38 | -2.38 | -2.38 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 0.7 / 4, release | 100 | I2 | 6 | PLAN-MPC-mean-delay2@1 | PLAN-MPC-mean-delay2@1 | -2.38 | -2.38 | [-2.38, +0.00] |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 0.7 / 4, release | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@1 | -2.38 | -2.38 | -2.38 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 0.7 / 4, release | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@1 | -2.38 | -2.38 | -2.38 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 0.7 / 1, release | 200 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 0.7 / 1, release | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@0.5 | LEND-RR-fixed-priority-0@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 0.7 / 1, release | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 0.7 / 1, release | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 0.7 / 1, release | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 0.7 / 1, release | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 0.7 / 1, release | 100 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 0.7 / 1, release | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@0.5 | LEND-RR-fixed-priority-0@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 0.7 / 1, release | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 0.7 / 1, release | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 0.7 / 1, release | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 0.7 / 1, release | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_macro_vr_g3 G1 max-gap, 1.1 / 1, arrival | 200 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@1 | +5.13 | +2.56 | [+1.28, +2.56] |
| urban_macro_vr_g3 G1 max-gap, 1.1 / 1, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@1 | LEND-RR-fixed-priority-0@8 | +25.64 | +1.28 | [-1.28, +1.28] |
| urban_macro_vr_g3 G1 max-gap, 1.1 / 1, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +1.28 | +1.28 | [+0.00, +1.28] |
| urban_macro_vr_g3 G1 max-gap, 1.1 / 1, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +1.28 | +1.28 | [+0.00, +1.28] |
| urban_macro_vr_g3 G1 max-gap, 1.1 / 1, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/stale/EDF-drop-530@0.5 | +2.56 | +1.28 | [+0.00, +1.28] |
| urban_macro_vr_g3 G1 max-gap, 1.1 / 1, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/stale/EDF-drop-530@0.5 | +2.56 | +1.28 | [+0.00, +1.28] |
| urban_macro_vr_g3 G1 max-gap, 1.1 / 1, arrival | 100 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@1 | +7.14 | +2.38 | [+0.00, +2.38] |
| urban_macro_vr_g3 G1 max-gap, 1.1 / 1, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@1 | LEND-RR-fixed-priority-0@8 | +28.57 | -2.38 | [-4.76, -2.38] |
| urban_macro_vr_g3 G1 max-gap, 1.1 / 1, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +2.38 | +2.38 | [+0.00, +2.38] |
| urban_macro_vr_g3 G1 max-gap, 1.1 / 1, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +2.38 | +2.38 | [+0.00, +2.38] |
| urban_macro_vr_g3 G1 max-gap, 1.1 / 1, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/pace-2x/EDF-drop-530@0.5 | +4.76 | +4.76 | [+2.38, +4.76] |
| urban_macro_vr_g3 G1 max-gap, 1.1 / 1, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/pace-2x/EDF-drop-530@0.5 | +4.76 | +4.76 | [+2.38, +4.76] |
| urban_macro_vr_g3 G1 nominal, 1.0 / 4, arrival | 200 | I0 | 6 | EXP-rule-2@2 | EXP-rule-2@4 | -5.13 | -5.13 | [-6.41, -1.28] |
| urban_macro_vr_g3 G1 nominal, 1.0 / 4, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@4 | +6.41 | +6.41 | [+5.13, +10.26] |
| urban_macro_vr_g3 G1 nominal, 1.0 / 4, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@1 | +1.28 | -3.85 | [-7.69, +2.56] |
| urban_macro_vr_g3 G1 nominal, 1.0 / 4, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | -2.56 | -2.56 | [-8.97, +5.13] |
| urban_macro_vr_g3 G1 nominal, 1.0 / 4, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@1 | +2.56 | -2.56 | [-6.41, +3.85] |
| urban_macro_vr_g3 G1 nominal, 1.0 / 4, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@1 | +2.56 | -2.56 | [-6.41, +3.85] |
| urban_macro_vr_g3 G1 nominal, 1.0 / 4, arrival | 100 | I0 | 6 | EXP-rule-2@2 | EXP-rule-2@2 | -7.14 | -7.14 | [-9.52, -2.38] |
| urban_macro_vr_g3 G1 nominal, 1.0 / 4, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@4 | +4.76 | +4.76 | [+2.38, +11.90] |
| urban_macro_vr_g3 G1 nominal, 1.0 / 4, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | -4.76 | -4.76 | [-11.90, +4.76] |
| urban_macro_vr_g3 G1 nominal, 1.0 / 4, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | -4.76 | -4.76 | [-11.90, +4.76] |
| urban_macro_vr_g3 G1 nominal, 1.0 / 4, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -2.38 | -2.38 | [-9.52, +7.14] |
| urban_macro_vr_g3 G1 nominal, 1.0 / 4, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -2.38 | -2.38 | [-9.52, +7.14] |
| urban_macro_vr_g3 G2 g2_overlap_ms=5, 1.1 / 4, arrival | 200 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | +1.28 | +1.28 | [+0.00, +2.56] |
| urban_macro_vr_g3 G2 g2_overlap_ms=5, 1.1 / 4, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -1.28 | -1.28 | [-10.26, +15.38] |
| urban_macro_vr_g3 G2 g2_overlap_ms=5, 1.1 / 4, arrival | 200 | I1 | 6 | EDF-drop-530@1 | EDF-drop-530@1 | +1.28 | +1.28 | [+0.00, +2.56] |
| urban_macro_vr_g3 G2 g2_overlap_ms=5, 1.1 / 4, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +1.28 | +1.28 | [+0.00, +2.56] |
| urban_macro_vr_g3 G2 g2_overlap_ms=5, 1.1 / 4, arrival | 200 | E | 6 | E/dedup/EDF-drop-530@1 | E/dedup/EDF-drop-530@1 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_macro_vr_g3 G2 g2_overlap_ms=5, 1.1 / 4, arrival | 200 | all | 6 | E/dedup/EDF-drop-530@1 | E/dedup/EDF-drop-530@1 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_macro_vr_g3 G2 g2_overlap_ms=5, 1.1 / 4, arrival | 100 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@1 | +2.38 | +2.38 | [+0.00, +4.76] |
| urban_macro_vr_g3 G2 g2_overlap_ms=5, 1.1 / 4, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -2.38 | -2.38 | [-9.52, +11.90] |
| urban_macro_vr_g3 G2 g2_overlap_ms=5, 1.1 / 4, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +2.38 | +2.38 | [+0.00, +4.76] |
| urban_macro_vr_g3 G2 g2_overlap_ms=5, 1.1 / 4, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +2.38 | +2.38 | [+0.00, +4.76] |
| urban_macro_vr_g3 G2 g2_overlap_ms=5, 1.1 / 4, arrival | 100 | E | 6 | E/dedup/EDF-drop-530@0.5 | E/dedup/EDF-drop-530@0.5 | +0.00 | +0.00 | [-2.38, +2.38] |
| urban_macro_vr_g3 G2 g2_overlap_ms=5, 1.1 / 4, arrival | 100 | all | 6 | E/dedup/EDF-drop-530@0.5 | E/dedup/EDF-drop-530@0.5 | +0.00 | +0.00 | [-2.38, +2.38] |
| urban_macro_vr_g3 G2 g2_overlap_ms=20, 0.7 / 1, arrival | 200 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@1 | +5.13 | +5.13 | [+3.85, +6.41] |
| urban_macro_vr_g3 G2 g2_overlap_ms=20, 0.7 / 1, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +3.85 | +3.85 | [+2.56, +5.13] |
| urban_macro_vr_g3 G2 g2_overlap_ms=20, 0.7 / 1, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +5.13 | +5.13 | [+3.85, +6.41] |
| urban_macro_vr_g3 G2 g2_overlap_ms=20, 0.7 / 1, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +5.13 | +5.13 | [+3.85, +6.41] |
| urban_macro_vr_g3 G2 g2_overlap_ms=20, 0.7 / 1, arrival | 200 | E | 6 | E/dedup/EDF-drop-530@0.5 | E/dedup/EDF-drop-530@0.5 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_macro_vr_g3 G2 g2_overlap_ms=20, 0.7 / 1, arrival | 200 | all | 6 | E/dedup/EDF-drop-530@0.5 | E/dedup/EDF-drop-530@0.5 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_macro_vr_g3 G2 g2_overlap_ms=20, 0.7 / 1, arrival | 100 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@1 | +9.52 | +7.14 | [+4.76, +9.52] |
| urban_macro_vr_g3 G2 g2_overlap_ms=20, 0.7 / 1, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@2 | LEND-RR-fixed-priority-0@4 | -9.52 | -9.52 | [-11.90, -7.14] |
| urban_macro_vr_g3 G2 g2_overlap_ms=20, 0.7 / 1, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +9.52 | +9.52 | [+7.14, +11.90] |
| urban_macro_vr_g3 G2 g2_overlap_ms=20, 0.7 / 1, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +9.52 | +9.52 | [+7.14, +11.90] |
| urban_macro_vr_g3 G2 g2_overlap_ms=20, 0.7 / 1, arrival | 100 | E | 6 | E/dedup/EDF-drop-530@0.5 | E/dedup/EDF-drop-530@0.5 | +0.00 | +0.00 | [-2.38, +2.38] |
| urban_macro_vr_g3 G2 g2_overlap_ms=20, 0.7 / 1, arrival | 100 | all | 6 | E/dedup/EDF-drop-530@0.5 | E/dedup/EDF-drop-530@0.5 | +0.00 | +0.00 | [-2.38, +2.38] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 0.9 / 1, arrival | 200 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@1 | -2.56 | -2.56 | [-2.56, +0.00] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 0.9 / 1, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -6.41 | -6.41 | [-6.41, -3.85] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 0.9 / 1, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | -1.28 | -1.28 | [-1.28, +0.00] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 0.9 / 1, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | -1.28 | -1.28 | [-1.28, +0.00] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 0.9 / 1, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -1.28 | -1.28 | [-1.28, +0.00] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 0.9 / 1, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -1.28 | -1.28 | [-1.28, +0.00] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 0.9 / 1, arrival | 100 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@0.5 | -7.14 | -7.14 | [-7.14, -4.76] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 0.9 / 1, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@2 | LEND-RR-fixed-priority-0@2 | -38.10 | -38.10 | [-38.10, -35.71] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 0.9 / 1, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | -2.38 | -2.38 | [-2.38, +0.00] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 0.9 / 1, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | -2.38 | -2.38 | [-2.38, +0.00] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 0.9 / 1, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -2.38 | -2.38 | [-2.38, +0.00] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 0.9 / 1, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -2.38 | -2.38 | [-2.38, +0.00] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 0.7 / 4, release | 200 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 0.7 / 4, release | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@4 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 0.7 / 4, release | 200 | I1 | 6 | EDF-drop-530@1 | EDF-drop-530@1 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 0.7 / 4, release | 200 | I2 | 6 | PLAN-MPC-mean-delay2@1 | PLAN-MPC-mean-delay2@1 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 0.7 / 4, release | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@1 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 0.7 / 4, release | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@1 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 0.7 / 4, release | 100 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | +0.00 | +0.00 | [-2.38, +2.38] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 0.7 / 4, release | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +0.00 | +0.00 | [-2.38, +2.38] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 0.7 / 4, release | 100 | I1 | 6 | EDF-drop-530@1 | EDF-drop-530@1 | +0.00 | +0.00 | [-2.38, +2.38] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 0.7 / 4, release | 100 | I2 | 6 | PLAN-MPC-mean-delay2@1 | PLAN-MPC-mean-delay2@1 | +0.00 | +0.00 | [-2.38, +2.38] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 0.7 / 4, release | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@1 | +0.00 | +0.00 | [-2.38, +2.38] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 0.7 / 4, release | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@1 | +0.00 | +0.00 | [-2.38, +2.38] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 0.7 / 4, arrival | 200 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 0.7 / 4, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +1.28 | +1.28 | [+0.00, +2.56] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 0.7 / 4, arrival | 200 | I1 | 6 | EDF-drop-530@1 | EDF-drop-530@1 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 0.7 / 4, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 0.7 / 4, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@1 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 0.7 / 4, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@1 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 0.7 / 4, arrival | 100 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@1 | +0.00 | +0.00 | [-2.38, +2.38] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 0.7 / 4, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@4 | +2.38 | +0.00 | [-2.38, +2.38] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 0.7 / 4, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | [-2.38, +2.38] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 0.7 / 4, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | [-2.38, +2.38] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 0.7 / 4, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | [-2.38, +2.38] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 0.7 / 4, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | [-2.38, +2.38] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 0.9 / 1, release | 200 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@1 | -3.85 | -3.85 | [-3.85, -2.56] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 0.9 / 1, release | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -10.26 | -10.26 | [-10.26, -8.97] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 0.9 / 1, release | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@8 | -2.56 | -2.56 | [-2.56, -1.28] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 0.9 / 1, release | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@4 | -2.56 | -2.56 | [-2.56, -1.28] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 0.9 / 1, release | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@8 | -2.56 | -2.56 | [-2.56, -1.28] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 0.9 / 1, release | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@8 | -2.56 | -2.56 | [-2.56, -1.28] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 0.9 / 1, release | 100 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@1 | -2.38 | -2.38 | [-2.38, +0.00] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 0.9 / 1, release | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -9.52 | -9.52 | [-9.52, -7.14] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 0.9 / 1, release | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | -2.38 | -2.38 | [-2.38, +0.00] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 0.9 / 1, release | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | -2.38 | -2.38 | [-2.38, +0.00] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 0.9 / 1, release | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -2.38 | -2.38 | [-2.38, +0.00] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 0.9 / 1, release | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -2.38 | -2.38 | [-2.38, +0.00] |
| urban_macro_vr_g3 G4 nominal, 1.1 / 4, release | 200 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@8 | +1.27 | +0.00 | [-1.27, +1.27] |
| urban_macro_vr_g3 G4 nominal, 1.1 / 4, release | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@4 | -1.27 | -1.27 | [-2.53, +0.00] |
| urban_macro_vr_g3 G4 nominal, 1.1 / 4, release | 200 | I1 | 6 | EDF-drop-530@1 | EDF-drop-530@8 | -1.27 | -1.27 | [-2.53, +1.27] |
| urban_macro_vr_g3 G4 nominal, 1.1 / 4, release | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@2 | +0.00 | +0.00 | [-3.80, +3.80] |
| urban_macro_vr_g3 G4 nominal, 1.1 / 4, release | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@8 | -1.27 | -1.27 | [-2.53, +1.27] |
| urban_macro_vr_g3 G4 nominal, 1.1 / 4, release | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@8 | -1.27 | -1.27 | [-2.53, +1.27] |
| urban_macro_vr_g3 G4 nominal, 1.1 / 4, release | 100 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@8 | +2.33 | +0.00 | [-2.33, +2.33] |
| urban_macro_vr_g3 G4 nominal, 1.1 / 4, release | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -2.33 | -2.33 | [-4.65, +0.00] |
| urban_macro_vr_g3 G4 nominal, 1.1 / 4, release | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@8 | +0.00 | -2.33 | [-4.65, +2.33] |
| urban_macro_vr_g3 G4 nominal, 1.1 / 4, release | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@2 | +0.00 | +0.00 | [-4.65, +4.65] |
| urban_macro_vr_g3 G4 nominal, 1.1 / 4, release | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@8 | +0.00 | -2.33 | [-4.65, +2.33] |
| urban_macro_vr_g3 G4 nominal, 1.1 / 4, release | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@8 | +0.00 | -2.33 | [-4.65, +2.33] |
| urban_macro_vr_g3 G4 nominal, 1.1 / 4, arrival | 200 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | +0.00 | +0.00 | [-2.53, +1.27] |
| urban_macro_vr_g3 G4 nominal, 1.1 / 4, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -2.53 | -2.53 | [-11.39, +10.13] |
| urban_macro_vr_g3 G4 nominal, 1.1 / 4, arrival | 200 | I1 | 6 | EDF-drop-530@1 | EDF-drop-530@8 | +2.53 | +2.53 | [+0.00, +2.53] |
| urban_macro_vr_g3 G4 nominal, 1.1 / 4, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +3.80 | +3.80 | [+1.27, +3.80] |
| urban_macro_vr_g3 G4 nominal, 1.1 / 4, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@8 | +2.53 | +2.53 | [+0.00, +2.53] |
| urban_macro_vr_g3 G4 nominal, 1.1 / 4, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@8 | +2.53 | +2.53 | [+0.00, +2.53] |
| urban_macro_vr_g3 G4 nominal, 1.1 / 4, arrival | 100 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@1 | +0.00 | +0.00 | [-4.65, +2.33] |
| urban_macro_vr_g3 G4 nominal, 1.1 / 4, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -4.65 | -4.65 | [-9.30, +6.98] |
| urban_macro_vr_g3 G4 nominal, 1.1 / 4, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@8 | +6.98 | +4.65 | [+0.00, +4.65] |
| urban_macro_vr_g3 G4 nominal, 1.1 / 4, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +6.98 | +6.98 | [+2.33, +6.98] |
| urban_macro_vr_g3 G4 nominal, 1.1 / 4, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@8 | +6.98 | +4.65 | [+0.00, +4.65] |
| urban_macro_vr_g3 G4 nominal, 1.1 / 4, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@8 | +6.98 | +4.65 | [+0.00, +4.65] |
| urban_macro_vr_g3 G4 long-hold, 1.0 / 1, arrival | 200 | I0 | 6 | EXP-rule-2@2 | EXP-rule-2@2 | -4.17 | -4.17 | [-5.21, -3.12] |
| urban_macro_vr_g3 G4 long-hold, 1.0 / 1, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -5.21 | -5.21 | [-6.25, -4.17] |
| urban_macro_vr_g3 G4 long-hold, 1.0 / 1, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | [-1.04, +1.04] |
| urban_macro_vr_g3 G4 long-hold, 1.0 / 1, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | [-1.04, +1.04] |
| urban_macro_vr_g3 G4 long-hold, 1.0 / 1, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | [-1.04, +1.04] |
| urban_macro_vr_g3 G4 long-hold, 1.0 / 1, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | [-1.04, +1.04] |
| urban_macro_vr_g3 G4 long-hold, 1.0 / 1, arrival | 100 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@2 | -8.33 | -13.33 | [-13.33, -11.67] |
| urban_macro_vr_g3 G4 long-hold, 1.0 / 1, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@2 | LEND-RR-fixed-priority-0@4 | -35.00 | -43.33 | [-48.33, -41.67] |
| urban_macro_vr_g3 G4 long-hold, 1.0 / 1, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | [+0.00, +1.67] |
| urban_macro_vr_g3 G4 long-hold, 1.0 / 1, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | [+0.00, +1.67] |
| urban_macro_vr_g3 G4 long-hold, 1.0 / 1, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | [+0.00, +1.67] |
| urban_macro_vr_g3 G4 long-hold, 1.0 / 1, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | [+0.00, +1.67] |
| urban_macro_vr_g3 G4 long-hold-240, 1.1 / 1, release | 200 | I0 | 6 | EXP-rule-2@2 | EXP-rule-2@2 | +0.00 | +0.00 | [-1.04, +1.04] |
| urban_macro_vr_g3 G4 long-hold-240, 1.1 / 1, release | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -3.12 | -3.12 | [-4.17, -2.08] |
| urban_macro_vr_g3 G4 long-hold-240, 1.1 / 1, release | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | [-1.04, +1.04] |
| urban_macro_vr_g3 G4 long-hold-240, 1.1 / 1, release | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | [-1.04, +1.04] |
| urban_macro_vr_g3 G4 long-hold-240, 1.1 / 1, release | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | [-1.04, +1.04] |
| urban_macro_vr_g3 G4 long-hold-240, 1.1 / 1, release | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | [-1.04, +1.04] |
| urban_macro_vr_g3 G4 long-hold-240, 1.1 / 1, release | 100 | I0 | 6 | EXP-rule-2@2 | EXP-rule-2@2 | +0.00 | +0.00 | [-1.67, +1.67] |
| urban_macro_vr_g3 G4 long-hold-240, 1.1 / 1, release | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -5.00 | -5.00 | [-6.67, -3.33] |
| urban_macro_vr_g3 G4 long-hold-240, 1.1 / 1, release | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | [-1.67, +1.67] |
| urban_macro_vr_g3 G4 long-hold-240, 1.1 / 1, release | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | [-1.67, +1.67] |
| urban_macro_vr_g3 G4 long-hold-240, 1.1 / 1, release | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | [-1.67, +1.67] |
| urban_macro_vr_g3 G4 long-hold-240, 1.1 / 1, release | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | [-1.67, +1.67] |
| urban_macro_vr_g3 G4 long-hold-240, 1.1 / 1, arrival | 200 | I0 | 6 | EXP-rule-2@2 | EXP-rule-2@2 | +0.00 | +0.00 | [-7.29, +1.04] |
| urban_macro_vr_g3 G4 long-hold-240, 1.1 / 1, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -1.04 | -1.04 | [-8.33, +0.00] |
| urban_macro_vr_g3 G4 long-hold-240, 1.1 / 1, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +6.25 | +6.25 | [-1.04, +7.29] |
| urban_macro_vr_g3 G4 long-hold-240, 1.1 / 1, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +6.25 | +6.25 | [-1.04, +7.29] |
| urban_macro_vr_g3 G4 long-hold-240, 1.1 / 1, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +6.25 | +6.25 | [-1.04, +7.29] |
| urban_macro_vr_g3 G4 long-hold-240, 1.1 / 1, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +6.25 | +6.25 | [-1.04, +7.29] |
| urban_macro_vr_g3 G4 long-hold-240, 1.1 / 1, arrival | 100 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@0.5 | -3.33 | -3.33 | [-15.00, -1.67] |
| urban_macro_vr_g3 G4 long-hold-240, 1.1 / 1, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@4 | LEND-RR-fixed-priority-0@8 | -16.67 | -23.33 | [-35.00, -21.67] |
| urban_macro_vr_g3 G4 long-hold-240, 1.1 / 1, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +10.00 | +10.00 | [-1.67, +11.67] |
| urban_macro_vr_g3 G4 long-hold-240, 1.1 / 1, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +10.00 | +10.00 | [-1.67, +11.67] |
| urban_macro_vr_g3 G4 long-hold-240, 1.1 / 1, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +10.00 | +10.00 | [-1.67, +11.67] |
| urban_macro_vr_g3 G4 long-hold-240, 1.1 / 1, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +10.00 | +10.00 | [-1.67, +11.67] |
| urban_macro_vr_g3 G4 long-hold, 1.0 / 1, release | 200 | I0 | 6 | EXP-rule-2@2 | EXP-rule-2@2 | +1.04 | +1.04 | [+0.00, +2.08] |
| urban_macro_vr_g3 G4 long-hold, 1.0 / 1, release | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -1.04 | -1.04 | [-2.08, +0.00] |
| urban_macro_vr_g3 G4 long-hold, 1.0 / 1, release | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +1.04 | +1.04 | [+0.00, +2.08] |
| urban_macro_vr_g3 G4 long-hold, 1.0 / 1, release | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +1.04 | +1.04 | [+0.00, +2.08] |
| urban_macro_vr_g3 G4 long-hold, 1.0 / 1, release | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +1.04 | +1.04 | [+0.00, +2.08] |
| urban_macro_vr_g3 G4 long-hold, 1.0 / 1, release | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +1.04 | +1.04 | [+0.00, +2.08] |
| urban_macro_vr_g3 G4 long-hold, 1.0 / 1, release | 100 | I0 | 6 | EXP-rule-2@2 | EXP-rule-2@2 | +1.67 | +1.67 | [+0.00, +3.33] |
| urban_macro_vr_g3 G4 long-hold, 1.0 / 1, release | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -1.67 | -1.67 | [-3.33, +0.00] |
| urban_macro_vr_g3 G4 long-hold, 1.0 / 1, release | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | [-1.67, +1.67] |
| urban_macro_vr_g3 G4 long-hold, 1.0 / 1, release | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | [-1.67, +1.67] |
| urban_macro_vr_g3 G4 long-hold, 1.0 / 1, release | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | [-1.67, +1.67] |
| urban_macro_vr_g3 G4 long-hold, 1.0 / 1, release | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | [-1.67, +1.67] |
| urban_macro_vr_g3 G5 g5_intra_ratio=2, 0.9 / 4, arrival | 200 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | -1.28 | -1.28 | [-1.28, +0.00] |
| urban_macro_vr_g3 G5 g5_intra_ratio=2, 0.9 / 4, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -5.13 | -5.13 | [-5.13, -3.85] |
| urban_macro_vr_g3 G5 g5_intra_ratio=2, 0.9 / 4, arrival | 200 | I1 | 6 | EDF-drop-530@1 | EDF-drop-530@1 | -1.28 | -1.28 | [-2.56, +1.28] |
| urban_macro_vr_g3 G5 g5_intra_ratio=2, 0.9 / 4, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | -3.85 | -3.85 | [-5.13, -1.28] |
| urban_macro_vr_g3 G5 g5_intra_ratio=2, 0.9 / 4, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@1 | -1.28 | -1.28 | [-2.56, +1.28] |
| urban_macro_vr_g3 G5 g5_intra_ratio=2, 0.9 / 4, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@1 | -1.28 | -1.28 | [-2.56, +1.28] |
| urban_macro_vr_g3 G5 g5_intra_ratio=2, 0.9 / 4, arrival | 100 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@1 | -4.76 | -4.76 | [-4.76, -2.38] |
| urban_macro_vr_g3 G5 g5_intra_ratio=2, 0.9 / 4, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -9.52 | -9.52 | [-9.52, -7.14] |
| urban_macro_vr_g3 G5 g5_intra_ratio=2, 0.9 / 4, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | -7.14 | -7.14 | [-7.14, -4.76] |
| urban_macro_vr_g3 G5 g5_intra_ratio=2, 0.9 / 4, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | -7.14 | -7.14 | [-7.14, -4.76] |
| urban_macro_vr_g3 G5 g5_intra_ratio=2, 0.9 / 4, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -7.14 | -7.14 | [-7.14, -4.76] |
| urban_macro_vr_g3 G5 g5_intra_ratio=2, 0.9 / 4, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -7.14 | -7.14 | [-7.14, -4.76] |
| urban_macro_vr_g3 G5 g5_intra_ratio=3, 1.0 / 1, arrival | 200 | I0 | 6 | EXP-rule-2@2 | EXP-rule-2@2 | -1.28 | -1.28 | [-1.28, +0.00] |
| urban_macro_vr_g3 G5 g5_intra_ratio=3, 1.0 / 1, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -2.56 | -2.56 | [-2.56, -1.28] |
| urban_macro_vr_g3 G5 g5_intra_ratio=3, 1.0 / 1, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | -1.28 | -1.28 | [-1.28, +0.00] |
| urban_macro_vr_g3 G5 g5_intra_ratio=3, 1.0 / 1, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | -1.28 | -1.28 | [-1.28, +0.00] |
| urban_macro_vr_g3 G5 g5_intra_ratio=3, 1.0 / 1, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -1.28 | -1.28 | [-1.28, +0.00] |
| urban_macro_vr_g3 G5 g5_intra_ratio=3, 1.0 / 1, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -1.28 | -1.28 | [-1.28, +0.00] |
| urban_macro_vr_g3 G5 g5_intra_ratio=3, 1.0 / 1, arrival | 100 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@0.5 | -7.14 | -7.14 | [-7.14, -4.76] |
| urban_macro_vr_g3 G5 g5_intra_ratio=3, 1.0 / 1, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@2 | LEND-RR-fixed-priority-0@2 | -40.48 | -40.48 | [-40.48, -38.10] |
| urban_macro_vr_g3 G5 g5_intra_ratio=3, 1.0 / 1, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | -2.38 | -2.38 | [-2.38, +0.00] |
| urban_macro_vr_g3 G5 g5_intra_ratio=3, 1.0 / 1, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | -2.38 | -2.38 | [-2.38, +0.00] |
| urban_macro_vr_g3 G5 g5_intra_ratio=3, 1.0 / 1, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -2.38 | -2.38 | [-2.38, +0.00] |
| urban_macro_vr_g3 G5 g5_intra_ratio=3, 1.0 / 1, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -2.38 | -2.38 | [-2.38, +0.00] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 1.1 / 1, release | 200 | I0 | 6 | EXP-rule-2@2 | EXP-rule-2@2 | +2.56 | +2.56 | [+1.28, +2.56] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 1.1 / 1, release | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +12.82 | +12.82 | [+11.54, +12.82] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 1.1 / 1, release | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +1.28 | +1.28 | [+0.00, +1.28] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 1.1 / 1, release | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +1.28 | +1.28 | [+0.00, +1.28] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 1.1 / 1, release | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +1.28 | +1.28 | [+0.00, +1.28] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 1.1 / 1, release | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +1.28 | +1.28 | [+0.00, +1.28] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 1.1 / 1, release | 100 | I0 | 6 | EXP-rule-2@2 | EXP-rule-2@2 | +4.76 | +4.76 | [+2.38, +4.76] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 1.1 / 1, release | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +7.14 | +7.14 | [+4.76, +7.14] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 1.1 / 1, release | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +2.38 | +2.38 | [+0.00, +2.38] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 1.1 / 1, release | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +2.38 | +2.38 | [+0.00, +2.38] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 1.1 / 1, release | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +2.38 | +2.38 | [+0.00, +2.38] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 1.1 / 1, release | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +2.38 | +2.38 | [+0.00, +2.38] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 1.0 / 4, arrival | 200 | I0 | 6 | EXP-rule-2@8 | EXP-rule-2@8 | -2.56 | -2.56 | [-3.85, +0.00] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 1.0 / 4, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@4 | +7.69 | +3.85 | [+1.28, +6.41] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 1.0 / 4, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | -5.13 | -5.13 | [-6.41, +1.28] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 1.0 / 4, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | -3.85 | -3.85 | [-5.13, +1.28] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 1.0 / 4, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -5.13 | -5.13 | [-6.41, +1.28] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 1.0 / 4, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -5.13 | -5.13 | [-6.41, +1.28] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 1.0 / 4, arrival | 100 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@1 | -19.05 | -19.05 | [-21.43, -11.90] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 1.0 / 4, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@4 | +0.00 | -2.38 | [-4.76, +2.38] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 1.0 / 4, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | -7.14 | -7.14 | [-9.52, +2.38] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 1.0 / 4, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | -7.14 | -7.14 | [-9.52, +2.38] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 1.0 / 4, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -7.14 | -7.14 | [-9.52, +2.38] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 1.0 / 4, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -7.14 | -7.14 | [-9.52, +2.38] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 1.0 / 4, release | 200 | I0 | 6 | EXP-rule-2@2 | EXP-rule-2@2 | +3.85 | +3.85 | [+2.56, +3.85] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 1.0 / 4, release | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@4 | +14.10 | +16.67 | [+15.38, +16.67] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 1.0 / 4, release | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +7.69 | +7.69 | [+6.41, +7.69] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 1.0 / 4, release | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +8.97 | +8.97 | [+7.69, +8.97] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 1.0 / 4, release | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +7.69 | +7.69 | [+6.41, +7.69] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 1.0 / 4, release | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +7.69 | +7.69 | [+6.41, +7.69] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 1.0 / 4, release | 100 | I0 | 6 | EXP-rule-2@2 | EXP-rule-2@2 | +4.76 | +4.76 | [+2.38, +4.76] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 1.0 / 4, release | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@4 | +16.67 | +19.05 | [+16.67, +19.05] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 1.0 / 4, release | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +2.38 | +2.38 | [+0.00, +2.38] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 1.0 / 4, release | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +4.76 | +4.76 | [+2.38, +4.76] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 1.0 / 4, release | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +2.38 | +2.38 | [+0.00, +2.38] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 1.0 / 4, release | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +2.38 | +2.38 | [+0.00, +2.38] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 1.1 / 1, arrival | 200 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@2 | -6.41 | -8.97 | [-8.97, -7.69] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 1.1 / 1, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -17.95 | -17.95 | [-17.95, -16.67] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 1.1 / 1, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | -1.28 | -1.28 | [-1.28, +0.00] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 1.1 / 1, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | -1.28 | -1.28 | [-1.28, +0.00] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 1.1 / 1, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -1.28 | -1.28 | [-1.28, +0.00] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 1.1 / 1, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -1.28 | -1.28 | [-1.28, +0.00] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 1.1 / 1, arrival | 100 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@1 | -14.29 | -14.29 | [-14.29, -11.90] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 1.1 / 1, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -26.19 | -26.19 | [-26.19, -23.81] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 1.1 / 1, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | -2.38 | -2.38 | [-2.38, +0.00] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 1.1 / 1, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | -2.38 | -2.38 | [-2.38, +0.00] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 1.1 / 1, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -2.38 | -2.38 | [-2.38, +0.00] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 1.1 / 1, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -2.38 | -2.38 | [-2.38, +0.00] |
| urban_micro_cg_g1 G1 max-gap, 0.9 / 4, arrival | 200 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | +1.28 | +1.28 | [+1.28, +3.85] |
| urban_micro_cg_g1 G1 max-gap, 0.9 / 4, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -14.10 | -14.10 | [-14.10, -11.54] |
| urban_micro_cg_g1 G1 max-gap, 0.9 / 4, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@8 | -2.56 | -5.13 | [-5.13, -2.56] |
| urban_micro_cg_g1 G1 max-gap, 0.9 / 4, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | -6.41 | -6.41 | [-7.69, +0.00] |
| urban_micro_cg_g1 G1 max-gap, 0.9 / 4, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/pace-2x/EDF-drop-530@8 | -1.28 | -5.13 | [-5.13, -2.56] |
| urban_micro_cg_g1 G1 max-gap, 0.9 / 4, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/pace-2x/EDF-drop-530@8 | -1.28 | -5.13 | [-5.13, -2.56] |
| urban_micro_cg_g1 G1 max-gap, 0.9 / 4, arrival | 100 | I0 | 6 | EXP-rule-2@2 | EXP-rule-2@2 | -2.38 | -2.38 | -2.38 |
| urban_micro_cg_g1 G1 max-gap, 0.9 / 4, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -9.52 | -9.52 | -9.52 |
| urban_micro_cg_g1 G1 max-gap, 0.9 / 4, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@8 | +2.38 | -2.38 | -2.38 |
| urban_micro_cg_g1 G1 max-gap, 0.9 / 4, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | -2.38 | -2.38 | [-4.76, +2.38] |
| urban_micro_cg_g1 G1 max-gap, 0.9 / 4, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/pace-2x/EDF-drop-530@8 | +4.76 | -2.38 | -2.38 |
| urban_micro_cg_g1 G1 max-gap, 0.9 / 4, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/pace-2x/EDF-drop-530@8 | +4.76 | -2.38 | -2.38 |
| urban_micro_cg_g1 G1 nominal, 0.9 / 1, arrival | 200 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@2 | +1.28 | +1.28 | [+1.28, +5.13] |
| urban_micro_cg_g1 G1 nominal, 0.9 / 1, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +1.28 | +1.28 | +1.28 |
| urban_micro_cg_g1 G1 nominal, 0.9 / 1, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G1 nominal, 0.9 / 1, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G1 nominal, 0.9 / 1, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G1 nominal, 0.9 / 1, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G1 nominal, 0.9 / 1, arrival | 100 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@1 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G1 nominal, 0.9 / 1, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@4 | LEND-RR-fixed-priority-0@4 | -11.90 | -11.90 | -11.90 |
| urban_micro_cg_g1 G1 nominal, 0.9 / 1, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G1 nominal, 0.9 / 1, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G1 nominal, 0.9 / 1, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G1 nominal, 0.9 / 1, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G2 g2_overlap_ms=20, 1.0 / 4, arrival | 200 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@8 | +6.41 | +6.41 | +6.41 |
| urban_micro_cg_g1 G2 g2_overlap_ms=20, 1.0 / 4, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +2.56 | +2.56 | +2.56 |
| urban_micro_cg_g1 G2 g2_overlap_ms=20, 1.0 / 4, arrival | 200 | I1 | 6 | EDF-drop-530@4 | EDF-drop-530@4 | +1.28 | +1.28 | +1.28 |
| urban_micro_cg_g1 G2 g2_overlap_ms=20, 1.0 / 4, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@2 | PLAN-MPC-mean-delay2@2 | +1.28 | +1.28 | +1.28 |
| urban_micro_cg_g1 G2 g2_overlap_ms=20, 1.0 / 4, arrival | 200 | E | 6 | E/dedup/EDF-drop-530@4 | E/dedup/EDF-drop-530@4 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G2 g2_overlap_ms=20, 1.0 / 4, arrival | 200 | all | 6 | E/dedup/EDF-drop-530@4 | E/dedup/EDF-drop-530@4 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G2 g2_overlap_ms=20, 1.0 / 4, arrival | 100 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | +11.90 | +11.90 | +11.90 |
| urban_micro_cg_g1 G2 g2_overlap_ms=20, 1.0 / 4, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +4.76 | +4.76 | +4.76 |
| urban_micro_cg_g1 G2 g2_overlap_ms=20, 1.0 / 4, arrival | 100 | I1 | 6 | EDF-drop-530@4 | EDF-drop-530@4 | +2.38 | +2.38 | +2.38 |
| urban_micro_cg_g1 G2 g2_overlap_ms=20, 1.0 / 4, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@2 | PLAN-MPC-mean-delay2@2 | +2.38 | +2.38 | +2.38 |
| urban_micro_cg_g1 G2 g2_overlap_ms=20, 1.0 / 4, arrival | 100 | E | 6 | E/dedup/EDF-drop-530@4 | E/dedup/EDF-drop-530@4 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G2 g2_overlap_ms=20, 1.0 / 4, arrival | 100 | all | 6 | E/dedup/EDF-drop-530@4 | E/dedup/EDF-drop-530@4 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G2 g2_overlap_ms=5, 1.0 / 1, arrival | 200 | I0 | 6 | EXP-rule-2@2 | EXP-rule-2@2 | +1.28 | +1.28 | +1.28 |
| urban_micro_cg_g1 G2 g2_overlap_ms=5, 1.0 / 1, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +1.28 | +1.28 | +1.28 |
| urban_micro_cg_g1 G2 g2_overlap_ms=5, 1.0 / 1, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G2 g2_overlap_ms=5, 1.0 / 1, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G2 g2_overlap_ms=5, 1.0 / 1, arrival | 200 | E | 6 | E/dedup/EDF-drop-530@0.5 | E/dedup/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G2 g2_overlap_ms=5, 1.0 / 1, arrival | 200 | all | 6 | E/dedup/EDF-drop-530@0.5 | E/dedup/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G2 g2_overlap_ms=5, 1.0 / 1, arrival | 100 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@2 | +2.38 | +2.38 | +2.38 |
| urban_micro_cg_g1 G2 g2_overlap_ms=5, 1.0 / 1, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +2.38 | +2.38 | +2.38 |
| urban_micro_cg_g1 G2 g2_overlap_ms=5, 1.0 / 1, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G2 g2_overlap_ms=5, 1.0 / 1, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G2 g2_overlap_ms=5, 1.0 / 1, arrival | 100 | E | 6 | E/dedup/EDF-drop-530@0.5 | E/dedup/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G2 g2_overlap_ms=5, 1.0 / 1, arrival | 100 | all | 6 | E/dedup/EDF-drop-530@0.5 | E/dedup/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=7, 1.1 / 1, arrival | 200 | I0 | 6 | EXP-rule-2@2 | EXP-rule-2@2 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=7, 1.1 / 1, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=7, 1.1 / 1, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=7, 1.1 / 1, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=7, 1.1 / 1, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=7, 1.1 / 1, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=7, 1.1 / 1, arrival | 100 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@2 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=7, 1.1 / 1, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=7, 1.1 / 1, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=7, 1.1 / 1, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=7, 1.1 / 1, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=7, 1.1 / 1, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=159, 1.1 / 4, release | 200 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | -2.56 | -2.56 | [-3.85, -1.28] |
| urban_micro_cg_g1 G3 g3_break_ms=159, 1.1 / 4, release | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -24.36 | -24.36 | [-25.64, -23.08] |
| urban_micro_cg_g1 G3 g3_break_ms=159, 1.1 / 4, release | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | -1.28 | -1.28 | [-2.56, +0.00] |
| urban_micro_cg_g1 G3 g3_break_ms=159, 1.1 / 4, release | 200 | I2 | 6 | PLAN-MPC-mean-delay2@8 | PLAN-MPC-mean-delay2@8 | +1.28 | +1.28 | [+0.00, +2.56] |
| urban_micro_cg_g1 G3 g3_break_ms=159, 1.1 / 4, release | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -1.28 | -1.28 | [-2.56, +0.00] |
| urban_micro_cg_g1 G3 g3_break_ms=159, 1.1 / 4, release | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -1.28 | -1.28 | [-2.56, +0.00] |
| urban_micro_cg_g1 G3 g3_break_ms=159, 1.1 / 4, release | 100 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | -2.38 | -2.38 | -2.38 |
| urban_micro_cg_g1 G3 g3_break_ms=159, 1.1 / 4, release | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -35.71 | -35.71 | -35.71 |
| urban_micro_cg_g1 G3 g3_break_ms=159, 1.1 / 4, release | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | -4.76 | -4.76 | -4.76 |
| urban_micro_cg_g1 G3 g3_break_ms=159, 1.1 / 4, release | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | -2.38 | -2.38 | -2.38 |
| urban_micro_cg_g1 G3 g3_break_ms=159, 1.1 / 4, release | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -4.76 | -4.76 | -4.76 |
| urban_micro_cg_g1 G3 g3_break_ms=159, 1.1 / 4, release | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -4.76 | -4.76 | -4.76 |
| urban_micro_cg_g1 G3 g3_break_ms=159, 1.1 / 4, arrival | 200 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | -2.56 | -2.56 | -2.56 |
| urban_micro_cg_g1 G3 g3_break_ms=159, 1.1 / 4, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -24.36 | -24.36 | -24.36 |
| urban_micro_cg_g1 G3 g3_break_ms=159, 1.1 / 4, arrival | 200 | I1 | 6 | EDF-drop-530@4 | EDF-drop-530@4 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=159, 1.1 / 4, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@4 | PLAN-MPC-mean-delay2@4 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=159, 1.1 / 4, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@4 | E/delay-path-difference/EDF-drop-530@4 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=159, 1.1 / 4, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@4 | E/delay-path-difference/EDF-drop-530@4 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=159, 1.1 / 4, arrival | 100 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | -2.38 | -2.38 | -2.38 |
| urban_micro_cg_g1 G3 g3_break_ms=159, 1.1 / 4, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -35.71 | -35.71 | -35.71 |
| urban_micro_cg_g1 G3 g3_break_ms=159, 1.1 / 4, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=159, 1.1 / 4, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=159, 1.1 / 4, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=159, 1.1 / 4, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=7, 1.1 / 1, release | 200 | I0 | 6 | EXP-rule-2@2 | EXP-rule-2@2 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_micro_cg_g1 G3 g3_break_ms=7, 1.1 / 1, release | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_micro_cg_g1 G3 g3_break_ms=7, 1.1 / 1, release | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_micro_cg_g1 G3 g3_break_ms=7, 1.1 / 1, release | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_micro_cg_g1 G3 g3_break_ms=7, 1.1 / 1, release | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_micro_cg_g1 G3 g3_break_ms=7, 1.1 / 1, release | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_micro_cg_g1 G3 g3_break_ms=7, 1.1 / 1, release | 100 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@2 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=7, 1.1 / 1, release | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=7, 1.1 / 1, release | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=7, 1.1 / 1, release | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=7, 1.1 / 1, release | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=7, 1.1 / 1, release | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G4 nominal, 1.0 / 1, release | 200 | I0 | 6 | EXP-rule-2@2 | EXP-rule-2@2 | +1.27 | +1.27 | [+0.00, +2.53] |
| urban_micro_cg_g1 G4 nominal, 1.0 / 1, release | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +5.06 | +5.06 | [+3.80, +6.33] |
| urban_micro_cg_g1 G4 nominal, 1.0 / 1, release | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | [-1.27, +1.27] |
| urban_micro_cg_g1 G4 nominal, 1.0 / 1, release | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | [-1.27, +1.27] |
| urban_micro_cg_g1 G4 nominal, 1.0 / 1, release | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | [-1.27, +1.27] |
| urban_micro_cg_g1 G4 nominal, 1.0 / 1, release | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | [-1.27, +1.27] |
| urban_micro_cg_g1 G4 nominal, 1.0 / 1, release | 100 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@1 | +6.98 | +6.98 | +6.98 |
| urban_micro_cg_g1 G4 nominal, 1.0 / 1, release | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +9.30 | +9.30 | +9.30 |
| urban_micro_cg_g1 G4 nominal, 1.0 / 1, release | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G4 nominal, 1.0 / 1, release | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G4 nominal, 1.0 / 1, release | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G4 nominal, 1.0 / 1, release | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G4 nominal, 1.0 / 1, arrival | 200 | I0 | 6 | EXP-rule-2@2 | EXP-rule-2@2 | +1.27 | +1.27 | [+0.00, +1.27] |
| urban_micro_cg_g1 G4 nominal, 1.0 / 1, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +2.53 | +2.53 | [+1.27, +2.53] |
| urban_micro_cg_g1 G4 nominal, 1.0 / 1, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G4 nominal, 1.0 / 1, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G4 nominal, 1.0 / 1, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G4 nominal, 1.0 / 1, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G4 nominal, 1.0 / 1, arrival | 100 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@1 | +6.98 | +6.98 | [+4.65, +6.98] |
| urban_micro_cg_g1 G4 nominal, 1.0 / 1, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +4.65 | +4.65 | [+2.33, +4.65] |
| urban_micro_cg_g1 G4 nominal, 1.0 / 1, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G4 nominal, 1.0 / 1, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G4 nominal, 1.0 / 1, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G4 nominal, 1.0 / 1, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G4 long-hold, 0.9 / 4, release | 200 | I0 | 6 | EXP-rule-2@8 | EXP-rule-2@8 | +3.12 | +3.12 | [+2.08, +4.17] |
| urban_micro_cg_g1 G4 long-hold, 0.9 / 4, release | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -4.17 | -4.17 | [-5.21, -3.12] |
| urban_micro_cg_g1 G4 long-hold, 0.9 / 4, release | 200 | I1 | 6 | EDF-drop-530@8 | EDF-drop-530@8 | +0.00 | +0.00 | [-1.04, +1.04] |
| urban_micro_cg_g1 G4 long-hold, 0.9 / 4, release | 200 | I2 | 6 | PLAN-MPC-mean-delay2@4 | PLAN-MPC-mean-delay2@4 | -1.04 | -1.04 | [-2.08, +0.00] |
| urban_micro_cg_g1 G4 long-hold, 0.9 / 4, release | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@8 | E/delay-path-difference/EDF-drop-530@8 | +0.00 | +0.00 | [-1.04, +1.04] |
| urban_micro_cg_g1 G4 long-hold, 0.9 / 4, release | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@8 | E/delay-path-difference/EDF-drop-530@8 | +0.00 | +0.00 | [-1.04, +1.04] |
| urban_micro_cg_g1 G4 long-hold, 0.9 / 4, release | 100 | I0 | 6 | EXP-rule-2@8 | EXP-rule-2@8 | +5.00 | +5.00 | +5.00 |
| urban_micro_cg_g1 G4 long-hold, 0.9 / 4, release | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -6.67 | -6.67 | -6.67 |
| urban_micro_cg_g1 G4 long-hold, 0.9 / 4, release | 100 | I1 | 6 | EDF-drop-530@8 | EDF-drop-530@8 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G4 long-hold, 0.9 / 4, release | 100 | I2 | 6 | PLAN-MPC-mean-delay2@4 | PLAN-MPC-mean-delay2@4 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G4 long-hold, 0.9 / 4, release | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@8 | E/delay-path-difference/EDF-drop-530@8 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G4 long-hold, 0.9 / 4, release | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@8 | E/delay-path-difference/EDF-drop-530@8 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G4 long-hold, 0.9 / 4, arrival | 200 | I0 | 6 | EXP-rule-2@8 | EXP-rule-2@8 | +7.29 | +7.29 | [+6.25, +7.29] |
| urban_micro_cg_g1 G4 long-hold, 0.9 / 4, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +6.25 | +6.25 | [+5.21, +6.25] |
| urban_micro_cg_g1 G4 long-hold, 0.9 / 4, arrival | 200 | I1 | 6 | EDF-drop-530@8 | EDF-drop-530@8 | +1.04 | +1.04 | [+0.00, +1.04] |
| urban_micro_cg_g1 G4 long-hold, 0.9 / 4, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@4 | PLAN-MPC-mean-delay2@4 | +2.08 | +2.08 | [+0.00, +2.08] |
| urban_micro_cg_g1 G4 long-hold, 0.9 / 4, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@8 | E/delay-path-difference/EDF-drop-530@8 | +1.04 | +1.04 | [+0.00, +1.04] |
| urban_micro_cg_g1 G4 long-hold, 0.9 / 4, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@8 | E/delay-path-difference/EDF-drop-530@8 | +1.04 | +1.04 | [+0.00, +1.04] |
| urban_micro_cg_g1 G4 long-hold, 0.9 / 4, arrival | 100 | I0 | 6 | EXP-rule-2@8 | EXP-rule-2@8 | +11.67 | +11.67 | [+10.00, +11.67] |
| urban_micro_cg_g1 G4 long-hold, 0.9 / 4, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +10.00 | +10.00 | [+8.33, +10.00] |
| urban_micro_cg_g1 G4 long-hold, 0.9 / 4, arrival | 100 | I1 | 6 | EDF-drop-530@8 | EDF-drop-530@8 | +1.67 | +1.67 | [+0.00, +1.67] |
| urban_micro_cg_g1 G4 long-hold, 0.9 / 4, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@4 | PLAN-MPC-mean-delay2@4 | +3.33 | +3.33 | [+0.00, +3.33] |
| urban_micro_cg_g1 G4 long-hold, 0.9 / 4, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@8 | E/delay-path-difference/EDF-drop-530@8 | +1.67 | +1.67 | [+0.00, +1.67] |
| urban_micro_cg_g1 G4 long-hold, 0.9 / 4, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@8 | E/delay-path-difference/EDF-drop-530@8 | +1.67 | +1.67 | [+0.00, +1.67] |
| urban_micro_cg_g1 G5 g5_intra_ratio=3, 0.7 / 4, arrival | 200 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | +1.28 | +1.28 | +1.28 |
| urban_micro_cg_g1 G5 g5_intra_ratio=3, 0.7 / 4, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G5 g5_intra_ratio=3, 0.7 / 4, arrival | 200 | I1 | 6 | EDF-drop-530@4 | EDF-drop-530@8 | +0.00 | -1.28 | -1.28 |
| urban_micro_cg_g1 G5 g5_intra_ratio=3, 0.7 / 4, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@2 | PLAN-MPC-mean-delay2@2 | -1.28 | -1.28 | [-3.85, +2.56] |
| urban_micro_cg_g1 G5 g5_intra_ratio=3, 0.7 / 4, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@4 | E/delay-path-difference/EDF-drop-530@8 | +0.00 | -1.28 | -1.28 |
| urban_micro_cg_g1 G5 g5_intra_ratio=3, 0.7 / 4, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@4 | E/delay-path-difference/EDF-drop-530@8 | +0.00 | -1.28 | -1.28 |
| urban_micro_cg_g1 G5 g5_intra_ratio=3, 0.7 / 4, arrival | 100 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | +2.38 | +2.38 | +2.38 |
| urban_micro_cg_g1 G5 g5_intra_ratio=3, 0.7 / 4, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G5 g5_intra_ratio=3, 0.7 / 4, arrival | 100 | I1 | 6 | EDF-drop-530@4 | EDF-drop-530@8 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G5 g5_intra_ratio=3, 0.7 / 4, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@2 | PLAN-MPC-mean-delay2@2 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G5 g5_intra_ratio=3, 0.7 / 4, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@4 | E/delay-path-difference/EDF-drop-530@8 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G5 g5_intra_ratio=3, 0.7 / 4, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@4 | E/delay-path-difference/EDF-drop-530@8 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G5 g5_intra_ratio=2, 0.7 / 1, arrival | 200 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@2 | +5.13 | +5.13 | +5.13 |
| urban_micro_cg_g1 G5 g5_intra_ratio=2, 0.7 / 1, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +6.41 | +6.41 | +6.41 |
| urban_micro_cg_g1 G5 g5_intra_ratio=2, 0.7 / 1, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G5 g5_intra_ratio=2, 0.7 / 1, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G5 g5_intra_ratio=2, 0.7 / 1, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G5 g5_intra_ratio=2, 0.7 / 1, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G5 g5_intra_ratio=2, 0.7 / 1, arrival | 100 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@2 | +9.52 | +9.52 | +9.52 |
| urban_micro_cg_g1 G5 g5_intra_ratio=2, 0.7 / 1, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@4 | LEND-RR-fixed-priority-0@4 | +4.76 | +4.76 | +4.76 |
| urban_micro_cg_g1 G5 g5_intra_ratio=2, 0.7 / 1, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G5 g5_intra_ratio=2, 0.7 / 1, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G5 g5_intra_ratio=2, 0.7 / 1, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G5 g5_intra_ratio=2, 0.7 / 1, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 0.9 / 1, release | 200 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@1 | +3.85 | +3.85 | [+2.56, +5.13] |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 0.9 / 1, release | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +2.56 | +2.56 | [+1.28, +3.85] |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 0.9 / 1, release | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 0.9 / 1, release | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 0.9 / 1, release | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 0.9 / 1, release | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 0.9 / 1, release | 100 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@1 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 0.9 / 1, release | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@4 | LEND-RR-fixed-priority-0@4 | -11.90 | -11.90 | -11.90 |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 0.9 / 1, release | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 0.9 / 1, release | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 0.9 / 1, release | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 0.9 / 1, release | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 0.9 / 1, arrival | 200 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@1 | +1.28 | +1.28 | +1.28 |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 0.9 / 1, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +1.28 | +1.28 | +1.28 |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 0.9 / 1, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 0.9 / 1, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 0.9 / 1, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 0.9 / 1, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 0.9 / 1, arrival | 100 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@1 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 0.9 / 1, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@4 | LEND-RR-fixed-priority-0@4 | -9.52 | -9.52 | -9.52 |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 0.9 / 1, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 0.9 / 1, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 0.9 / 1, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 0.9 / 1, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 0.9 / 4, release | 200 | I0 | 6 | EXP-rule-2@2 | EXP-rule-2@4 | +8.97 | +7.69 | [+6.41, +8.97] |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 0.9 / 4, release | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -6.41 | -6.41 | [-7.69, -5.13] |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 0.9 / 4, release | 200 | I1 | 6 | EDF-drop-530@1 | EDF-drop-530@1 | +0.00 | +0.00 | [-3.85, +2.56] |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 0.9 / 4, release | 200 | I2 | 6 | PLAN-MPC-mean-delay2@1 | PLAN-MPC-mean-delay2@4 | -3.85 | -3.85 | [-5.13, +5.13] |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 0.9 / 4, release | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@1 | +0.00 | +0.00 | [-3.85, +2.56] |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 0.9 / 4, release | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@1 | +0.00 | +0.00 | [-3.85, +2.56] |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 0.9 / 4, release | 100 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@4 | +9.52 | -2.38 | -2.38 |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 0.9 / 4, release | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -11.90 | -11.90 | -11.90 |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 0.9 / 4, release | 100 | I1 | 6 | EDF-drop-530@1 | EDF-drop-530@1 | -2.38 | -2.38 | [-4.76, +0.00] |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 0.9 / 4, release | 100 | I2 | 6 | PLAN-MPC-mean-delay2@1 | PLAN-MPC-mean-delay2@1 | -7.14 | -7.14 | [-7.14, +4.76] |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 0.9 / 4, release | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@1 | -2.38 | -2.38 | [-4.76, +0.00] |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 0.9 / 4, release | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@1 | -2.38 | -2.38 | [-4.76, +0.00] |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 0.9 / 4, arrival | 200 | I0 | 6 | EXP-rule-2@8 | EXP-rule-2@8 | +6.41 | +6.41 | +6.41 |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 0.9 / 4, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +6.41 | +6.41 | [+5.13, +6.41] |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 0.9 / 4, arrival | 200 | I1 | 6 | EDF-drop-530@1 | EDF-drop-530@1 | -1.28 | -1.28 | -1.28 |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 0.9 / 4, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | -2.56 | -2.56 | -2.56 |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 0.9 / 4, arrival | 200 | E | 6 | E/pace-always/EDF-drop-530@8 | E/pace-always/EDF-drop-530@8 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 0.9 / 4, arrival | 200 | all | 6 | E/pace-always/EDF-drop-530@8 | E/pace-always/EDF-drop-530@8 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 0.9 / 4, arrival | 100 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@8 | +9.52 | +9.52 | +9.52 |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 0.9 / 4, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +7.14 | +7.14 | [+4.76, +7.14] |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 0.9 / 4, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | -2.38 | -2.38 | -2.38 |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 0.9 / 4, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | -2.38 | -2.38 | -2.38 |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 0.9 / 4, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -2.38 | -2.38 | -2.38 |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 0.9 / 4, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -2.38 | -2.38 | -2.38 |
| n78_smec_tdd_cg_g2_g4 G1 max-gap, 0.9 / 1, arrival | 200 | I0 | 6 | EXP-rule-2@2 | EXP-rule-2@2 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G1 max-gap, 0.9 / 1, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@4 | LEND-RR-fixed-priority-0@4 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G1 max-gap, 0.9 / 1, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G1 max-gap, 0.9 / 1, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G1 max-gap, 0.9 / 1, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G1 max-gap, 0.9 / 1, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G1 max-gap, 0.9 / 1, arrival | 100 | I0 | 6 | EXP-rule-2@2 | EXP-rule-2@2 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G1 max-gap, 0.9 / 1, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@2 | LEND-RR-fixed-priority-0@2 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G1 max-gap, 0.9 / 1, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G1 max-gap, 0.9 / 1, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G1 max-gap, 0.9 / 1, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G1 max-gap, 0.9 / 1, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G1 nominal, 0.7 / 4, arrival | 200 | I0 | 6 | EXP-rule-2@2 | EXP-rule-2@2 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G1 nominal, 0.7 / 4, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@1 | LEND-RR-fixed-priority-0@1 | -1.28 | -1.28 | -1.28 |
| n78_smec_tdd_cg_g2_g4 G1 nominal, 0.7 / 4, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G1 nominal, 0.7 / 4, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G1 nominal, 0.7 / 4, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G1 nominal, 0.7 / 4, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G1 nominal, 0.7 / 4, arrival | 100 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@1 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G1 nominal, 0.7 / 4, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@1 | LEND-RR-fixed-priority-0@1 | -2.38 | -2.38 | -2.38 |
| n78_smec_tdd_cg_g2_g4 G1 nominal, 0.7 / 4, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G1 nominal, 0.7 / 4, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G1 nominal, 0.7 / 4, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G1 nominal, 0.7 / 4, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=20, 1.0 / 1, arrival | 200 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=20, 1.0 / 1, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@0.5 | LEND-RR-fixed-priority-0@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=20, 1.0 / 1, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=20, 1.0 / 1, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=20, 1.0 / 1, arrival | 200 | E | 6 | E/dedup/EDF-drop-530@0.5 | E/dedup/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=20, 1.0 / 1, arrival | 200 | all | 6 | E/dedup/EDF-drop-530@0.5 | E/dedup/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=20, 1.0 / 1, arrival | 100 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=20, 1.0 / 1, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@0.5 | LEND-RR-fixed-priority-0@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=20, 1.0 / 1, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=20, 1.0 / 1, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=20, 1.0 / 1, arrival | 100 | E | 6 | E/dedup/EDF-drop-530@0.5 | E/dedup/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=20, 1.0 / 1, arrival | 100 | all | 6 | E/dedup/EDF-drop-530@0.5 | E/dedup/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=5, 0.9 / 4, arrival | 200 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@1 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=5, 0.9 / 4, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@4 | LEND-RR-fixed-priority-0@8 | +1.28 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=5, 0.9 / 4, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=5, 0.9 / 4, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=5, 0.9 / 4, arrival | 200 | E | 6 | E/dedup/EDF-drop-530@0.5 | E/dedup/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=5, 0.9 / 4, arrival | 200 | all | 6 | E/dedup/EDF-drop-530@0.5 | E/dedup/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=5, 0.9 / 4, arrival | 100 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=5, 0.9 / 4, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@2 | LEND-RR-fixed-priority-0@8 | +2.38 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=5, 0.9 / 4, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=5, 0.9 / 4, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=5, 0.9 / 4, arrival | 100 | E | 6 | E/dedup/EDF-drop-530@0.5 | E/dedup/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=5, 0.9 / 4, arrival | 100 | all | 6 | E/dedup/EDF-drop-530@0.5 | E/dedup/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 1.0 / 4, arrival | 200 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 1.0 / 4, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@4 | LEND-RR-fixed-priority-0@4 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 1.0 / 4, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 1.0 / 4, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 1.0 / 4, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 1.0 / 4, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 1.0 / 4, arrival | 100 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 1.0 / 4, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@2 | LEND-RR-fixed-priority-0@2 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 1.0 / 4, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 1.0 / 4, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 1.0 / 4, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 1.0 / 4, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 1.1 / 1, arrival | 200 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 1.1 / 1, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@0.5 | LEND-RR-fixed-priority-0@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 1.1 / 1, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 1.1 / 1, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 1.1 / 1, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 1.1 / 1, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 1.1 / 1, arrival | 100 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 1.1 / 1, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@0.5 | LEND-RR-fixed-priority-0@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 1.1 / 1, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 1.1 / 1, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 1.1 / 1, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 1.1 / 1, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 1.0 / 4, release | 200 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@1 | +1.28 | +1.28 | +1.28 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 1.0 / 4, release | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@4 | LEND-RR-fixed-priority-0@4 | +1.28 | +1.28 | +1.28 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 1.0 / 4, release | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 1.0 / 4, release | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 1.0 / 4, release | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 1.0 / 4, release | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 1.0 / 4, release | 100 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@1 | +2.38 | +2.38 | +2.38 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 1.0 / 4, release | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@2 | LEND-RR-fixed-priority-0@2 | +2.38 | +2.38 | +2.38 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 1.0 / 4, release | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 1.0 / 4, release | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 1.0 / 4, release | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 1.0 / 4, release | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 1.1 / 1, release | 200 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@2 | +1.28 | +1.28 | +1.28 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 1.1 / 1, release | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@0.5 | LEND-RR-fixed-priority-0@1 | +1.28 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 1.1 / 1, release | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@1 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 1.1 / 1, release | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 1.1 / 1, release | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@1 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 1.1 / 1, release | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@1 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 1.1 / 1, release | 100 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 1.1 / 1, release | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@0.5 | LEND-RR-fixed-priority-0@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 1.1 / 1, release | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 1.1 / 1, release | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 1.1 / 1, release | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 1.1 / 1, release | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 0.9 / 4, release | 200 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@1 | +2.53 | +2.53 | [+1.27, +2.53] |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 0.9 / 4, release | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@4 | LEND-RR-fixed-priority-0@8 | +5.06 | +2.53 | [+1.27, +2.53] |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 0.9 / 4, release | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +1.27 | +1.27 | [+0.00, +1.27] |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 0.9 / 4, release | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +2.53 | +2.53 | [+1.27, +2.53] |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 0.9 / 4, release | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +1.27 | +1.27 | [+0.00, +1.27] |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 0.9 / 4, release | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +1.27 | +1.27 | [+0.00, +1.27] |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 0.9 / 4, release | 100 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@0.5 | +6.98 | +6.98 | [+2.33, +9.30] |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 0.9 / 4, release | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@2 | LEND-RR-fixed-priority-0@8 | +9.30 | +4.65 | [+2.33, +4.65] |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 0.9 / 4, release | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +2.33 | +2.33 | [+0.00, +2.33] |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 0.9 / 4, release | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +4.65 | +4.65 | [+2.33, +4.65] |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 0.9 / 4, release | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +2.33 | +2.33 | [+0.00, +2.33] |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 0.9 / 4, release | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +2.33 | +2.33 | [+0.00, +2.33] |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 1.1 / 1, release | 200 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 1.1 / 1, release | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@0.5 | LEND-RR-fixed-priority-0@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 1.1 / 1, release | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 1.1 / 1, release | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 1.1 / 1, release | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 1.1 / 1, release | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 1.1 / 1, release | 100 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 1.1 / 1, release | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@0.5 | LEND-RR-fixed-priority-0@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 1.1 / 1, release | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 1.1 / 1, release | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 1.1 / 1, release | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 1.1 / 1, release | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 0.9 / 4, arrival | 200 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@1 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 0.9 / 4, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@4 | LEND-RR-fixed-priority-0@8 | +1.27 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 0.9 / 4, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 0.9 / 4, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 0.9 / 4, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 0.9 / 4, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 0.9 / 4, arrival | 100 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 0.9 / 4, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@2 | LEND-RR-fixed-priority-0@8 | +2.33 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 0.9 / 4, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 0.9 / 4, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 0.9 / 4, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 0.9 / 4, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 1.1 / 1, arrival | 200 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 1.1 / 1, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@0.5 | LEND-RR-fixed-priority-0@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 1.1 / 1, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 1.1 / 1, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 1.1 / 1, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 1.1 / 1, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 1.1 / 1, arrival | 100 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 1.1 / 1, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@0.5 | LEND-RR-fixed-priority-0@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 1.1 / 1, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 1.1 / 1, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 1.1 / 1, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 1.1 / 1, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=2, 1.1 / 4, arrival | 200 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@1 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=2, 1.1 / 4, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@4 | LEND-RR-fixed-priority-0@8 | +7.69 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=2, 1.1 / 4, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=2, 1.1 / 4, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=2, 1.1 / 4, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=2, 1.1 / 4, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=2, 1.1 / 4, arrival | 100 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@1 | +7.14 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=2, 1.1 / 4, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@2 | LEND-RR-fixed-priority-0@8 | +14.29 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=2, 1.1 / 4, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=2, 1.1 / 4, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=2, 1.1 / 4, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=2, 1.1 / 4, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=3, 0.7 / 1, arrival | 200 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@0.5 | +2.56 | +2.56 | [+1.28, +2.56] |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=3, 0.7 / 1, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@0.5 | LEND-RR-fixed-priority-0@4 | +7.69 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=3, 0.7 / 1, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=3, 0.7 / 1, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=3, 0.7 / 1, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=3, 0.7 / 1, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=3, 0.7 / 1, arrival | 100 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@0.5 | +4.76 | +4.76 | [+2.38, +4.76] |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=3, 0.7 / 1, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@0.5 | LEND-RR-fixed-priority-0@4 | +14.29 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=3, 0.7 / 1, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=3, 0.7 / 1, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=3, 0.7 / 1, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=3, 0.7 / 1, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 0.7 / 4, release | 200 | I0 | 6 | EXP-rule-2@2 | EXP-rule-2@2 | -1.28 | -1.28 | -1.28 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 0.7 / 4, release | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@2 | LEND-RR-fixed-priority-0@2 | -1.28 | -1.28 | -1.28 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 0.7 / 4, release | 200 | I1 | 6 | EDF-drop-530@2 | EDF-drop-530@2 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 0.7 / 4, release | 200 | I2 | 6 | PLAN-MPC-mean-delay2@1 | PLAN-MPC-mean-delay2@1 | -2.56 | -2.56 | [-5.13, +2.56] |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 0.7 / 4, release | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@2 | E/delay-path-difference/EDF-drop-530@2 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 0.7 / 4, release | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@2 | E/delay-path-difference/EDF-drop-530@2 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 0.7 / 4, release | 100 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@1 | -2.38 | -2.38 | -2.38 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 0.7 / 4, release | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@1 | LEND-RR-fixed-priority-0@1 | -9.52 | -9.52 | -9.52 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 0.7 / 4, release | 100 | I1 | 6 | EDF-drop-530@1 | EDF-drop-530@1 | -2.38 | -2.38 | -2.38 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 0.7 / 4, release | 100 | I2 | 6 | PLAN-MPC-mean-delay2@1 | PLAN-MPC-mean-delay2@1 | -2.38 | -2.38 | [-2.38, +0.00] |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 0.7 / 4, release | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@1 | -2.38 | -2.38 | -2.38 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 0.7 / 4, release | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@1 | -2.38 | -2.38 | -2.38 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 0.9 / 1, arrival | 200 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 0.9 / 1, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@0.5 | LEND-RR-fixed-priority-0@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 0.9 / 1, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 0.9 / 1, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 0.9 / 1, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 0.9 / 1, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 0.9 / 1, arrival | 100 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 0.9 / 1, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@0.5 | LEND-RR-fixed-priority-0@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 0.9 / 1, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 0.9 / 1, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 0.9 / 1, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 0.9 / 1, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 0.7 / 4, arrival | 200 | I0 | 6 | EXP-rule-2@2 | EXP-rule-2@2 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 0.7 / 4, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@1 | LEND-RR-fixed-priority-0@1 | -1.28 | -1.28 | -1.28 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 0.7 / 4, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 0.7 / 4, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 0.7 / 4, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 0.7 / 4, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 0.7 / 4, arrival | 100 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@1 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 0.7 / 4, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@1 | LEND-RR-fixed-priority-0@1 | -2.38 | -2.38 | -2.38 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 0.7 / 4, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 0.7 / 4, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 0.7 / 4, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 0.7 / 4, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 0.9 / 1, release | 200 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 0.9 / 1, release | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@0.5 | LEND-RR-fixed-priority-0@1 | +1.28 | +1.28 | +1.28 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 0.9 / 1, release | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 0.9 / 1, release | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 0.9 / 1, release | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 0.9 / 1, release | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 0.9 / 1, release | 100 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 0.9 / 1, release | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@0.5 | LEND-RR-fixed-priority-0@1 | +2.38 | +2.38 | +2.38 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 0.9 / 1, release | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 0.9 / 1, release | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 0.9 / 1, release | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 0.9 / 1, release | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_macro_vr_g3 G1 nominal, 1.1 / 1, arrival | 200 | I0 | 6 | EXP-rule-2@2 | EXP-rule-2@2 | -2.56 | -2.56 | [-3.85, +0.00] |
| urban_macro_vr_g3 G1 nominal, 1.1 / 1, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -16.67 | -16.67 | [-17.95, -14.10] |
| urban_macro_vr_g3 G1 nominal, 1.1 / 1, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | -2.56 | -2.56 | [-3.85, +0.00] |
| urban_macro_vr_g3 G1 nominal, 1.1 / 1, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | -2.56 | -2.56 | [-3.85, +0.00] |
| urban_macro_vr_g3 G1 nominal, 1.1 / 1, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -1.28 | -1.28 | [-2.56, +1.28] |
| urban_macro_vr_g3 G1 nominal, 1.1 / 1, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -1.28 | -1.28 | [-2.56, +1.28] |
| urban_macro_vr_g3 G1 nominal, 1.1 / 1, arrival | 100 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@1 | -9.52 | -9.52 | [-11.90, -4.76] |
| urban_macro_vr_g3 G1 nominal, 1.1 / 1, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -23.81 | -23.81 | [-26.19, -19.05] |
| urban_macro_vr_g3 G1 nominal, 1.1 / 1, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | -4.76 | -4.76 | [-7.14, +0.00] |
| urban_macro_vr_g3 G1 nominal, 1.1 / 1, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | -4.76 | -4.76 | [-7.14, +0.00] |
| urban_macro_vr_g3 G1 nominal, 1.1 / 1, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -2.38 | -2.38 | [-4.76, +2.38] |
| urban_macro_vr_g3 G1 nominal, 1.1 / 1, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -2.38 | -2.38 | [-4.76, +2.38] |
| urban_macro_vr_g3 G1 max-gap, 1.1 / 4, arrival | 200 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@1 | +17.95 | +3.85 | [+2.56, +3.85] |
| urban_macro_vr_g3 G1 max-gap, 1.1 / 4, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@4 | LEND-RR-fixed-priority-0@4 | +35.90 | +35.90 | [+34.62, +35.90] |
| urban_macro_vr_g3 G1 max-gap, 1.1 / 4, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +7.69 | +7.69 | [+5.13, +7.69] |
| urban_macro_vr_g3 G1 max-gap, 1.1 / 4, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +7.69 | +7.69 | [+5.13, +7.69] |
| urban_macro_vr_g3 G1 max-gap, 1.1 / 4, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/stale/EDF-drop-530@0.5 | +7.69 | +7.69 | [+5.13, +7.69] |
| urban_macro_vr_g3 G1 max-gap, 1.1 / 4, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/stale/EDF-drop-530@0.5 | +7.69 | +7.69 | [+5.13, +7.69] |
| urban_macro_vr_g3 G1 max-gap, 1.1 / 4, arrival | 100 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@1 | +23.81 | +4.76 | [+2.38, +4.76] |
| urban_macro_vr_g3 G1 max-gap, 1.1 / 4, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@4 | LEND-RR-fixed-priority-0@4 | +42.86 | +42.86 | [+40.48, +42.86] |
| urban_macro_vr_g3 G1 max-gap, 1.1 / 4, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +9.52 | +9.52 | [+4.76, +9.52] |
| urban_macro_vr_g3 G1 max-gap, 1.1 / 4, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +9.52 | +9.52 | [+4.76, +9.52] |
| urban_macro_vr_g3 G1 max-gap, 1.1 / 4, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/pace-2x/EDF-drop-530@0.5 | +9.52 | +11.90 | [+9.52, +11.90] |
| urban_macro_vr_g3 G1 max-gap, 1.1 / 4, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/pace-2x/EDF-drop-530@0.5 | +9.52 | +11.90 | [+9.52, +11.90] |
| urban_macro_vr_g3 G2 g2_overlap_ms=5, 0.7 / 1, arrival | 200 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@1 | +1.28 | +1.28 | [+0.00, +2.56] |
| urban_macro_vr_g3 G2 g2_overlap_ms=5, 0.7 / 1, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +1.28 | +1.28 | [+0.00, +2.56] |
| urban_macro_vr_g3 G2 g2_overlap_ms=5, 0.7 / 1, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +1.28 | +1.28 | [+0.00, +2.56] |
| urban_macro_vr_g3 G2 g2_overlap_ms=5, 0.7 / 1, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +1.28 | +1.28 | [+0.00, +2.56] |
| urban_macro_vr_g3 G2 g2_overlap_ms=5, 0.7 / 1, arrival | 200 | E | 6 | E/dedup/EDF-drop-530@0.5 | E/dedup/EDF-drop-530@0.5 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_macro_vr_g3 G2 g2_overlap_ms=5, 0.7 / 1, arrival | 200 | all | 6 | E/dedup/EDF-drop-530@0.5 | E/dedup/EDF-drop-530@0.5 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_macro_vr_g3 G2 g2_overlap_ms=5, 0.7 / 1, arrival | 100 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@1 | +2.38 | +0.00 | [-2.38, +2.38] |
| urban_macro_vr_g3 G2 g2_overlap_ms=5, 0.7 / 1, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@2 | LEND-RR-fixed-priority-0@2 | -11.90 | -11.90 | [-14.29, -9.52] |
| urban_macro_vr_g3 G2 g2_overlap_ms=5, 0.7 / 1, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +2.38 | +2.38 | [+0.00, +4.76] |
| urban_macro_vr_g3 G2 g2_overlap_ms=5, 0.7 / 1, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +2.38 | +2.38 | [+0.00, +4.76] |
| urban_macro_vr_g3 G2 g2_overlap_ms=5, 0.7 / 1, arrival | 100 | E | 6 | E/dedup/EDF-drop-530@0.5 | E/dedup/EDF-drop-530@0.5 | +0.00 | +0.00 | [-2.38, +2.38] |
| urban_macro_vr_g3 G2 g2_overlap_ms=5, 0.7 / 1, arrival | 100 | all | 6 | E/dedup/EDF-drop-530@0.5 | E/dedup/EDF-drop-530@0.5 | +0.00 | +0.00 | [-2.38, +2.38] |
| urban_macro_vr_g3 G2 g2_overlap_ms=20, 0.7 / 4, arrival | 200 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | +5.13 | +5.13 | [+3.85, +6.41] |
| urban_macro_vr_g3 G2 g2_overlap_ms=20, 0.7 / 4, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@4 | +3.85 | +2.56 | [+1.28, +3.85] |
| urban_macro_vr_g3 G2 g2_overlap_ms=20, 0.7 / 4, arrival | 200 | I1 | 6 | EDF-drop-530@1 | EDF-drop-530@1 | +5.13 | +5.13 | [+3.85, +6.41] |
| urban_macro_vr_g3 G2 g2_overlap_ms=20, 0.7 / 4, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +2.56 | +2.56 | [+1.28, +3.85] |
| urban_macro_vr_g3 G2 g2_overlap_ms=20, 0.7 / 4, arrival | 200 | E | 6 | E/dedup/EDF-drop-530@1 | E/dedup/EDF-drop-530@1 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_macro_vr_g3 G2 g2_overlap_ms=20, 0.7 / 4, arrival | 200 | all | 6 | E/dedup/EDF-drop-530@1 | E/dedup/EDF-drop-530@1 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_macro_vr_g3 G2 g2_overlap_ms=20, 0.7 / 4, arrival | 100 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@1 | +9.52 | +9.52 | [+7.14, +11.90] |
| urban_macro_vr_g3 G2 g2_overlap_ms=20, 0.7 / 4, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@4 | +7.14 | +4.76 | [+2.38, +7.14] |
| urban_macro_vr_g3 G2 g2_overlap_ms=20, 0.7 / 4, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +4.76 | +4.76 | [+2.38, +7.14] |
| urban_macro_vr_g3 G2 g2_overlap_ms=20, 0.7 / 4, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +4.76 | +4.76 | [+2.38, +7.14] |
| urban_macro_vr_g3 G2 g2_overlap_ms=20, 0.7 / 4, arrival | 100 | E | 6 | E/dedup/EDF-drop-530@0.5 | E/dedup/EDF-drop-530@0.5 | +0.00 | +0.00 | [-2.38, +2.38] |
| urban_macro_vr_g3 G2 g2_overlap_ms=20, 0.7 / 4, arrival | 100 | all | 6 | E/dedup/EDF-drop-530@0.5 | E/dedup/EDF-drop-530@0.5 | +0.00 | +0.00 | [-2.38, +2.38] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 0.9 / 4, arrival | 200 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | -2.56 | -2.56 | [-2.56, -1.28] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 0.9 / 4, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -35.90 | -35.90 | [-35.90, -34.62] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 0.9 / 4, arrival | 200 | I1 | 6 | EDF-drop-530@1 | EDF-drop-530@1 | -2.56 | -2.56 | [-2.56, +0.00] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 0.9 / 4, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | -6.41 | -6.41 | [-6.41, -3.85] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 0.9 / 4, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@1 | -2.56 | -2.56 | [-2.56, +0.00] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 0.9 / 4, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@1 | -2.56 | -2.56 | [-2.56, +0.00] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 0.9 / 4, arrival | 100 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@1 | -4.76 | -4.76 | [-4.76, -2.38] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 0.9 / 4, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -50.00 | -50.00 | [-50.00, -47.62] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 0.9 / 4, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | -9.52 | -9.52 | [-9.52, -7.14] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 0.9 / 4, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | -9.52 | -9.52 | [-9.52, -7.14] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 0.9 / 4, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -9.52 | -9.52 | [-9.52, -7.14] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 0.9 / 4, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -9.52 | -9.52 | [-9.52, -7.14] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 0.9 / 1, release | 200 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@2 | +0.00 | -3.85 | [-5.13, -2.56] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 0.9 / 1, release | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 0.9 / 1, release | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 0.9 / 1, release | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 0.9 / 1, release | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 0.9 / 1, release | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 0.9 / 1, release | 100 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@2 | +0.00 | +0.00 | [-2.38, +2.38] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 0.9 / 1, release | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +0.00 | +0.00 | [-2.38, +2.38] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 0.9 / 1, release | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | [-2.38, +2.38] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 0.9 / 1, release | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | [-2.38, +2.38] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 0.9 / 1, release | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | [-2.38, +2.38] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 0.9 / 1, release | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | [-2.38, +2.38] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 0.9 / 4, release | 200 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | -1.28 | -1.28 | [-1.28, +0.00] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 0.9 / 4, release | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@4 | -19.23 | -19.23 | [-19.23, -17.95] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 0.9 / 4, release | 200 | I1 | 6 | EDF-drop-530@1 | EDF-drop-530@1 | -1.28 | -1.28 | [-1.28, +0.00] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 0.9 / 4, release | 200 | I2 | 6 | PLAN-MPC-mean-delay2@1 | PLAN-MPC-mean-delay2@1 | -3.85 | -3.85 | [-3.85, -2.56] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 0.9 / 4, release | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@1 | -1.28 | -1.28 | [-1.28, +0.00] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 0.9 / 4, release | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@1 | -1.28 | -1.28 | [-1.28, +0.00] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 0.9 / 4, release | 100 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | -2.38 | -2.38 | [-2.38, +0.00] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 0.9 / 4, release | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@4 | -21.43 | -21.43 | [-21.43, -19.05] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 0.9 / 4, release | 100 | I1 | 6 | EDF-drop-530@1 | EDF-drop-530@1 | -2.38 | -2.38 | [-2.38, +0.00] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 0.9 / 4, release | 100 | I2 | 6 | PLAN-MPC-mean-delay2@1 | PLAN-MPC-mean-delay2@1 | -4.76 | -4.76 | [-4.76, -2.38] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 0.9 / 4, release | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@1 | -2.38 | -2.38 | [-2.38, +0.00] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 0.9 / 4, release | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@1 | -2.38 | -2.38 | [-2.38, +0.00] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 0.9 / 1, arrival | 200 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@1 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 0.9 / 1, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 0.9 / 1, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 0.9 / 1, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 0.9 / 1, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 0.9 / 1, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 0.9 / 1, arrival | 100 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@0.5 | +0.00 | +0.00 | [-2.38, +2.38] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 0.9 / 1, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@2 | LEND-RR-fixed-priority-0@2 | -19.05 | -19.05 | [-21.43, -16.67] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 0.9 / 1, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | [-2.38, +2.38] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 0.9 / 1, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | [-2.38, +2.38] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 0.9 / 1, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | [-2.38, +2.38] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 0.9 / 1, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | [-2.38, +2.38] |
| urban_macro_vr_g3 G4 long-hold, 1.0 / 4, arrival | 200 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | -4.17 | -4.17 | [-5.21, -3.12] |
| urban_macro_vr_g3 G4 long-hold, 1.0 / 4, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -13.54 | -13.54 | [-19.79, -12.50] |
| urban_macro_vr_g3 G4 long-hold, 1.0 / 4, arrival | 200 | I1 | 6 | EDF-drop-530@1 | EDF-drop-530@1 | +0.00 | +0.00 | [-1.04, +1.04] |
| urban_macro_vr_g3 G4 long-hold, 1.0 / 4, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +1.04 | +1.04 | [-2.08, +4.17] |
| urban_macro_vr_g3 G4 long-hold, 1.0 / 4, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@1 | +0.00 | +0.00 | [-1.04, +1.04] |
| urban_macro_vr_g3 G4 long-hold, 1.0 / 4, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@1 | +0.00 | +0.00 | [-1.04, +1.04] |
| urban_macro_vr_g3 G4 long-hold, 1.0 / 4, arrival | 100 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@4 | -11.67 | -15.00 | [-15.00, -13.33] |
| urban_macro_vr_g3 G4 long-hold, 1.0 / 4, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@4 | -20.00 | -23.33 | [-30.00, -21.67] |
| urban_macro_vr_g3 G4 long-hold, 1.0 / 4, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +1.67 | +1.67 | [+1.67, +3.33] |
| urban_macro_vr_g3 G4 long-hold, 1.0 / 4, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +1.67 | +1.67 | [+1.67, +3.33] |
| urban_macro_vr_g3 G4 long-hold, 1.0 / 4, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +1.67 | +1.67 | [+1.67, +3.33] |
| urban_macro_vr_g3 G4 long-hold, 1.0 / 4, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +1.67 | +1.67 | [+1.67, +3.33] |
| urban_macro_vr_g3 G4 long-hold, 1.0 / 4, release | 200 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@8 | +1.04 | +1.04 | [+0.00, +2.08] |
| urban_macro_vr_g3 G4 long-hold, 1.0 / 4, release | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@4 | -6.25 | -6.25 | [-7.29, -5.21] |
| urban_macro_vr_g3 G4 long-hold, 1.0 / 4, release | 200 | I1 | 6 | EDF-drop-530@1 | EDF-drop-530@1 | +0.00 | +0.00 | [-1.04, +1.04] |
| urban_macro_vr_g3 G4 long-hold, 1.0 / 4, release | 200 | I2 | 6 | PLAN-MPC-mean-delay2@1 | PLAN-MPC-mean-delay2@2 | +0.00 | +0.00 | [-3.12, +3.12] |
| urban_macro_vr_g3 G4 long-hold, 1.0 / 4, release | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@1 | +0.00 | +0.00 | [-1.04, +1.04] |
| urban_macro_vr_g3 G4 long-hold, 1.0 / 4, release | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@1 | +0.00 | +0.00 | [-1.04, +1.04] |
| urban_macro_vr_g3 G4 long-hold, 1.0 / 4, release | 100 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@8 | +1.67 | +1.67 | [+0.00, +3.33] |
| urban_macro_vr_g3 G4 long-hold, 1.0 / 4, release | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@4 | -10.00 | -10.00 | [-11.67, -8.33] |
| urban_macro_vr_g3 G4 long-hold, 1.0 / 4, release | 100 | I1 | 6 | EDF-drop-530@1 | EDF-drop-530@1 | +0.00 | +0.00 | [-1.67, +1.67] |
| urban_macro_vr_g3 G4 long-hold, 1.0 / 4, release | 100 | I2 | 6 | PLAN-MPC-mean-delay2@1 | PLAN-MPC-mean-delay2@2 | +0.00 | +0.00 | [-3.33, +3.33] |
| urban_macro_vr_g3 G4 long-hold, 1.0 / 4, release | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@1 | +0.00 | +0.00 | [-1.67, +1.67] |
| urban_macro_vr_g3 G4 long-hold, 1.0 / 4, release | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@1 | +0.00 | +0.00 | [-1.67, +1.67] |
| urban_macro_vr_g3 G4 nominal, 0.7 / 1, arrival | 200 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@1 | +0.00 | +0.00 | [-2.53, +1.27] |
| urban_macro_vr_g3 G4 nominal, 0.7 / 1, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -1.27 | -1.27 | [-3.80, +0.00] |
| urban_macro_vr_g3 G4 nominal, 0.7 / 1, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +1.27 | +1.27 | [-1.27, +2.53] |
| urban_macro_vr_g3 G4 nominal, 0.7 / 1, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +1.27 | +1.27 | [-1.27, +2.53] |
| urban_macro_vr_g3 G4 nominal, 0.7 / 1, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +1.27 | +1.27 | [-1.27, +2.53] |
| urban_macro_vr_g3 G4 nominal, 0.7 / 1, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +1.27 | +1.27 | [-1.27, +2.53] |
| urban_macro_vr_g3 G4 nominal, 0.7 / 1, arrival | 100 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@0.5 | +0.00 | +0.00 | [-4.65, +2.33] |
| urban_macro_vr_g3 G4 nominal, 0.7 / 1, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@2 | LEND-RR-fixed-priority-0@2 | -16.28 | -16.28 | [-20.93, -13.95] |
| urban_macro_vr_g3 G4 nominal, 0.7 / 1, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +2.33 | +2.33 | [-2.33, +4.65] |
| urban_macro_vr_g3 G4 nominal, 0.7 / 1, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +2.33 | +2.33 | [-2.33, +4.65] |
| urban_macro_vr_g3 G4 nominal, 0.7 / 1, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +2.33 | +2.33 | [-2.33, +4.65] |
| urban_macro_vr_g3 G4 nominal, 0.7 / 1, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +2.33 | +2.33 | [-2.33, +4.65] |
| urban_macro_vr_g3 G4 long-hold-240, 1.1 / 4, release | 200 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | +1.04 | +1.04 | [+0.00, +2.08] |
| urban_macro_vr_g3 G4 long-hold-240, 1.1 / 4, release | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@4 | -5.21 | -6.25 | [-7.29, -5.21] |
| urban_macro_vr_g3 G4 long-hold-240, 1.1 / 4, release | 200 | I1 | 6 | EDF-drop-530@1 | EDF-drop-530@8 | -1.04 | -1.04 | [-2.08, +1.04] |
| urban_macro_vr_g3 G4 long-hold-240, 1.1 / 4, release | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@2 | -2.08 | -2.08 | [-5.21, +3.12] |
| urban_macro_vr_g3 G4 long-hold-240, 1.1 / 4, release | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@8 | -1.04 | -1.04 | [-2.08, +1.04] |
| urban_macro_vr_g3 G4 long-hold-240, 1.1 / 4, release | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@8 | -1.04 | -1.04 | [-2.08, +1.04] |
| urban_macro_vr_g3 G4 long-hold-240, 1.1 / 4, release | 100 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | +1.67 | +1.67 | [+0.00, +3.33] |
| urban_macro_vr_g3 G4 long-hold-240, 1.1 / 4, release | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -8.33 | -8.33 | [-10.00, -6.67] |
| urban_macro_vr_g3 G4 long-hold-240, 1.1 / 4, release | 100 | I1 | 6 | EDF-drop-530@1 | EDF-drop-530@8 | -1.67 | -1.67 | [-3.33, +1.67] |
| urban_macro_vr_g3 G4 long-hold-240, 1.1 / 4, release | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@2 | -3.33 | -3.33 | [-6.67, +1.67] |
| urban_macro_vr_g3 G4 long-hold-240, 1.1 / 4, release | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@8 | -1.67 | -1.67 | [-3.33, +1.67] |
| urban_macro_vr_g3 G4 long-hold-240, 1.1 / 4, release | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@8 | -1.67 | -1.67 | [-3.33, +1.67] |
| urban_macro_vr_g3 G4 long-hold-240, 1.1 / 4, arrival | 200 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | -1.04 | -1.04 | [-7.29, +0.00] |
| urban_macro_vr_g3 G4 long-hold-240, 1.1 / 4, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@4 | -10.42 | -12.50 | [-21.88, +0.00] |
| urban_macro_vr_g3 G4 long-hold-240, 1.1 / 4, arrival | 200 | I1 | 6 | EDF-drop-530@8 | EDF-drop-530@8 | +6.25 | +6.25 | [+0.00, +7.29] |
| urban_macro_vr_g3 G4 long-hold-240, 1.1 / 4, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +5.21 | +5.21 | [-1.04, +6.25] |
| urban_macro_vr_g3 G4 long-hold-240, 1.1 / 4, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@8 | E/delay-path-difference/EDF-drop-530@8 | +6.25 | +6.25 | [+0.00, +7.29] |
| urban_macro_vr_g3 G4 long-hold-240, 1.1 / 4, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@8 | E/delay-path-difference/EDF-drop-530@8 | +6.25 | +6.25 | [+0.00, +7.29] |
| urban_macro_vr_g3 G4 long-hold-240, 1.1 / 4, arrival | 100 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@1 | -6.67 | -6.67 | [-16.67, -5.00] |
| urban_macro_vr_g3 G4 long-hold-240, 1.1 / 4, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@4 | -16.67 | -18.33 | [-30.00, -16.67] |
| urban_macro_vr_g3 G4 long-hold-240, 1.1 / 4, arrival | 100 | I1 | 6 | EDF-drop-530@8 | EDF-drop-530@8 | +10.00 | +10.00 | [+0.00, +11.67] |
| urban_macro_vr_g3 G4 long-hold-240, 1.1 / 4, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +8.33 | +8.33 | [-1.67, +10.00] |
| urban_macro_vr_g3 G4 long-hold-240, 1.1 / 4, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@8 | E/delay-path-difference/EDF-drop-530@8 | +10.00 | +10.00 | [+0.00, +11.67] |
| urban_macro_vr_g3 G4 long-hold-240, 1.1 / 4, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@8 | E/delay-path-difference/EDF-drop-530@8 | +10.00 | +10.00 | [+0.00, +11.67] |
| urban_macro_vr_g3 G4 nominal, 0.7 / 1, release | 200 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@1 | +0.00 | +0.00 | [-1.27, +1.27] |
| urban_macro_vr_g3 G4 nominal, 0.7 / 1, release | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -1.27 | -1.27 | [-2.53, +0.00] |
| urban_macro_vr_g3 G4 nominal, 0.7 / 1, release | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | [-1.27, +1.27] |
| urban_macro_vr_g3 G4 nominal, 0.7 / 1, release | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | [-1.27, +1.27] |
| urban_macro_vr_g3 G4 nominal, 0.7 / 1, release | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | [-1.27, +1.27] |
| urban_macro_vr_g3 G4 nominal, 0.7 / 1, release | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | [-1.27, +1.27] |
| urban_macro_vr_g3 G4 nominal, 0.7 / 1, release | 100 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@1 | +0.00 | +0.00 | [-2.33, +2.33] |
| urban_macro_vr_g3 G4 nominal, 0.7 / 1, release | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -2.33 | -2.33 | [-4.65, +0.00] |
| urban_macro_vr_g3 G4 nominal, 0.7 / 1, release | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | [-2.33, +2.33] |
| urban_macro_vr_g3 G4 nominal, 0.7 / 1, release | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | [-2.33, +2.33] |
| urban_macro_vr_g3 G4 nominal, 0.7 / 1, release | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | [-2.33, +2.33] |
| urban_macro_vr_g3 G4 nominal, 0.7 / 1, release | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | [-2.33, +2.33] |
| urban_macro_vr_g3 G5 g5_intra_ratio=3, 1.0 / 4, arrival | 200 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | -1.28 | -1.28 | [-1.28, +0.00] |
| urban_macro_vr_g3 G5 g5_intra_ratio=3, 1.0 / 4, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -7.69 | -7.69 | [-7.69, -6.41] |
| urban_macro_vr_g3 G5 g5_intra_ratio=3, 1.0 / 4, arrival | 200 | I1 | 6 | EDF-drop-530@1 | EDF-drop-530@1 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_macro_vr_g3 G5 g5_intra_ratio=3, 1.0 / 4, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | [-2.56, +3.85] |
| urban_macro_vr_g3 G5 g5_intra_ratio=3, 1.0 / 4, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@1 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_macro_vr_g3 G5 g5_intra_ratio=3, 1.0 / 4, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@1 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_macro_vr_g3 G5 g5_intra_ratio=3, 1.0 / 4, arrival | 100 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@2 | -7.14 | -9.52 | [-9.52, -7.14] |
| urban_macro_vr_g3 G5 g5_intra_ratio=3, 1.0 / 4, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -11.90 | -11.90 | [-11.90, -9.52] |
| urban_macro_vr_g3 G5 g5_intra_ratio=3, 1.0 / 4, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | [+0.00, +2.38] |
| urban_macro_vr_g3 G5 g5_intra_ratio=3, 1.0 / 4, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | [+0.00, +2.38] |
| urban_macro_vr_g3 G5 g5_intra_ratio=3, 1.0 / 4, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | [+0.00, +2.38] |
| urban_macro_vr_g3 G5 g5_intra_ratio=3, 1.0 / 4, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | [+0.00, +2.38] |
| urban_macro_vr_g3 G5 g5_intra_ratio=2, 1.0 / 1, arrival | 200 | I0 | 6 | EXP-rule-2@2 | EXP-rule-2@2 | -1.28 | -1.28 | [-1.28, +0.00] |
| urban_macro_vr_g3 G5 g5_intra_ratio=2, 1.0 / 1, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -2.56 | -2.56 | [-2.56, -1.28] |
| urban_macro_vr_g3 G5 g5_intra_ratio=2, 1.0 / 1, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | -1.28 | -1.28 | [-1.28, +0.00] |
| urban_macro_vr_g3 G5 g5_intra_ratio=2, 1.0 / 1, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | -1.28 | -1.28 | [-1.28, +0.00] |
| urban_macro_vr_g3 G5 g5_intra_ratio=2, 1.0 / 1, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -1.28 | -1.28 | [-1.28, +0.00] |
| urban_macro_vr_g3 G5 g5_intra_ratio=2, 1.0 / 1, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -1.28 | -1.28 | [-1.28, +0.00] |
| urban_macro_vr_g3 G5 g5_intra_ratio=2, 1.0 / 1, arrival | 100 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@1 | -4.76 | -9.52 | [-9.52, -7.14] |
| urban_macro_vr_g3 G5 g5_intra_ratio=2, 1.0 / 1, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@2 | LEND-RR-fixed-priority-0@4 | -38.10 | -42.86 | [-42.86, -40.48] |
| urban_macro_vr_g3 G5 g5_intra_ratio=2, 1.0 / 1, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | -2.38 | -2.38 | [-2.38, +0.00] |
| urban_macro_vr_g3 G5 g5_intra_ratio=2, 1.0 / 1, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | -2.38 | -2.38 | [-2.38, +0.00] |
| urban_macro_vr_g3 G5 g5_intra_ratio=2, 1.0 / 1, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -2.38 | -2.38 | [-2.38, +0.00] |
| urban_macro_vr_g3 G5 g5_intra_ratio=2, 1.0 / 1, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -2.38 | -2.38 | [-2.38, +0.00] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 1.1 / 4, release | 200 | I0 | 6 | EXP-rule-2@2 | EXP-rule-2@8 | +2.56 | +2.56 | [+1.28, +2.56] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 1.1 / 4, release | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@4 | LEND-RR-fixed-priority-0@4 | +15.38 | +15.38 | [+14.10, +15.38] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 1.1 / 4, release | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@1 | +5.13 | +1.28 | [+0.00, +1.28] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 1.1 / 4, release | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@2 | +5.13 | +3.85 | [+1.28, +3.85] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 1.1 / 4, release | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@1 | +5.13 | +1.28 | [+0.00, +1.28] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 1.1 / 4, release | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@1 | +5.13 | +1.28 | [+0.00, +1.28] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 1.1 / 4, release | 100 | I0 | 6 | EXP-rule-2@2 | EXP-rule-2@8 | +4.76 | +4.76 | [+2.38, +4.76] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 1.1 / 4, release | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@0.5 | LEND-RR-fixed-priority-0@4 | +16.67 | +16.67 | [+14.29, +16.67] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 1.1 / 4, release | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@1 | +2.38 | +2.38 | [+0.00, +2.38] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 1.1 / 4, release | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@2 | +2.38 | +2.38 | [+0.00, +2.38] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 1.1 / 4, release | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@1 | +2.38 | +2.38 | [+0.00, +2.38] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 1.1 / 4, release | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@1 | +2.38 | +2.38 | [+0.00, +2.38] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 1.1 / 1, release | 200 | I0 | 6 | EXP-rule-2@2 | EXP-rule-2@2 | +1.28 | +1.28 | [+0.00, +1.28] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 1.1 / 1, release | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +11.54 | +11.54 | [+10.26, +11.54] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 1.1 / 1, release | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +2.56 | +2.56 | [+1.28, +2.56] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 1.1 / 1, release | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +2.56 | +2.56 | [+1.28, +2.56] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 1.1 / 1, release | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +2.56 | +2.56 | [+1.28, +2.56] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 1.1 / 1, release | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +2.56 | +2.56 | [+1.28, +2.56] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 1.1 / 1, release | 100 | I0 | 6 | EXP-rule-2@2 | EXP-rule-2@2 | +2.38 | +2.38 | [+0.00, +2.38] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 1.1 / 1, release | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +7.14 | +7.14 | [+4.76, +7.14] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 1.1 / 1, release | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +2.38 | +2.38 | [+0.00, +2.38] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 1.1 / 1, release | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +2.38 | +2.38 | [+0.00, +2.38] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 1.1 / 1, release | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +2.38 | +2.38 | [+0.00, +2.38] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 1.1 / 1, release | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +2.38 | +2.38 | [+0.00, +2.38] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 1.1 / 4, arrival | 200 | I0 | 6 | EXP-rule-2@2 | EXP-rule-2@4 | -1.28 | -2.56 | [-2.56, -1.28] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 1.1 / 4, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@4 | +3.85 | +5.13 | [+3.85, +6.41] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 1.1 / 4, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@1 | -2.56 | -3.85 | [-3.85, +0.00] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 1.1 / 4, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | -3.85 | -3.85 | [-3.85, +0.00] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 1.1 / 4, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@1 | -2.56 | -3.85 | [-3.85, +0.00] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 1.1 / 4, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@1 | -2.56 | -3.85 | [-3.85, +0.00] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 1.1 / 4, arrival | 100 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@1 | -14.29 | -14.29 | [-14.29, -11.90] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 1.1 / 4, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@4 | +2.38 | +4.76 | [+4.76, +7.14] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 1.1 / 4, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | -7.14 | -7.14 | [-7.14, +0.00] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 1.1 / 4, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | -4.76 | -4.76 | [-4.76, +2.38] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 1.1 / 4, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -7.14 | -7.14 | [-7.14, +0.00] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 1.1 / 4, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -7.14 | -7.14 | [-7.14, +0.00] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 1.1 / 1, arrival | 200 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | -2.56 | -2.56 | [-3.85, +0.00] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 1.1 / 1, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -17.95 | -17.95 | [-19.23, -15.38] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 1.1 / 1, arrival | 200 | I1 | 6 | EDF-drop-530@1 | EDF-drop-530@1 | -1.28 | -1.28 | [-2.56, +1.28] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 1.1 / 1, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | -1.28 | -1.28 | [-2.56, +1.28] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 1.1 / 1, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@1 | -1.28 | -1.28 | [-2.56, +1.28] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 1.1 / 1, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@1 | -1.28 | -1.28 | [-2.56, +1.28] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 1.1 / 1, arrival | 100 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | -4.76 | -4.76 | [-7.14, +0.00] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 1.1 / 1, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -26.19 | -26.19 | [-28.57, -21.43] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 1.1 / 1, arrival | 100 | I1 | 6 | EDF-drop-530@1 | EDF-drop-530@1 | -2.38 | -2.38 | [-4.76, +2.38] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 1.1 / 1, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | -2.38 | -2.38 | [-4.76, +2.38] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 1.1 / 1, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@1 | -2.38 | -2.38 | [-4.76, +2.38] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 1.1 / 1, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@1 | -2.38 | -2.38 | [-4.76, +2.38] |
| urban_micro_cg_g1 G1 max-gap, 1.0 / 1, arrival | 200 | I0 | 6 | EXP-rule-2@2 | EXP-rule-2@2 | +1.28 | +1.28 | [+1.28, +3.85] |
| urban_micro_cg_g1 G1 max-gap, 1.0 / 1, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -12.82 | -12.82 | [-12.82, -10.26] |
| urban_micro_cg_g1 G1 max-gap, 1.0 / 1, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | -2.56 | -2.56 | [-2.56, +0.00] |
| urban_micro_cg_g1 G1 max-gap, 1.0 / 1, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | -2.56 | -2.56 | [-2.56, +0.00] |
| urban_micro_cg_g1 G1 max-gap, 1.0 / 1, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/pace-2x/EDF-drop-530@0.5 | -1.28 | -2.56 | [-2.56, +0.00] |
| urban_micro_cg_g1 G1 max-gap, 1.0 / 1, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/pace-2x/EDF-drop-530@0.5 | -1.28 | -2.56 | [-2.56, +0.00] |
| urban_micro_cg_g1 G1 max-gap, 1.0 / 1, arrival | 100 | I0 | 6 | EXP-rule-2@2 | EXP-rule-2@2 | +2.38 | +2.38 | +2.38 |
| urban_micro_cg_g1 G1 max-gap, 1.0 / 1, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -11.90 | -11.90 | -11.90 |
| urban_micro_cg_g1 G1 max-gap, 1.0 / 1, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G1 max-gap, 1.0 / 1, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G1 max-gap, 1.0 / 1, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/pace-2x/EDF-drop-530@0.5 | +2.38 | +0.00 | +0.00 |
| urban_micro_cg_g1 G1 max-gap, 1.0 / 1, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/pace-2x/EDF-drop-530@0.5 | +2.38 | +0.00 | +0.00 |
| urban_micro_cg_g1 G1 nominal, 0.9 / 4, arrival | 200 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | +2.56 | +2.56 | +2.56 |
| urban_micro_cg_g1 G1 nominal, 0.9 / 4, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +5.13 | +5.13 | [+5.13, +10.26] |
| urban_micro_cg_g1 G1 nominal, 0.9 / 4, arrival | 200 | I1 | 6 | EDF-drop-530@1 | EDF-drop-530@1 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G1 nominal, 0.9 / 4, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@1 | PLAN-MPC-mean-delay2@4 | -1.28 | -5.13 | [-5.13, -1.28] |
| urban_micro_cg_g1 G1 nominal, 0.9 / 4, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@1 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G1 nominal, 0.9 / 4, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@1 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G1 nominal, 0.9 / 4, arrival | 100 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | +4.76 | +4.76 | +4.76 |
| urban_micro_cg_g1 G1 nominal, 0.9 / 4, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +4.76 | +4.76 | +4.76 |
| urban_micro_cg_g1 G1 nominal, 0.9 / 4, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | -2.38 | -2.38 | [-16.67, +14.29] |
| urban_micro_cg_g1 G1 nominal, 0.9 / 4, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@4 | -4.76 | -16.67 | [-16.67, -9.52] |
| urban_micro_cg_g1 G1 nominal, 0.9 / 4, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -2.38 | -2.38 | [-16.67, +14.29] |
| urban_micro_cg_g1 G1 nominal, 0.9 / 4, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -2.38 | -2.38 | [-16.67, +14.29] |
| urban_micro_cg_g1 G2 g2_overlap_ms=20, 1.1 / 1, arrival | 200 | I0 | 6 | EXP-rule-2@2 | EXP-rule-2@2 | +6.41 | +6.41 | +6.41 |
| urban_micro_cg_g1 G2 g2_overlap_ms=20, 1.1 / 1, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +7.69 | +7.69 | +7.69 |
| urban_micro_cg_g1 G2 g2_overlap_ms=20, 1.1 / 1, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +1.28 | +1.28 | +1.28 |
| urban_micro_cg_g1 G2 g2_overlap_ms=20, 1.1 / 1, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +1.28 | +1.28 | +1.28 |
| urban_micro_cg_g1 G2 g2_overlap_ms=20, 1.1 / 1, arrival | 200 | E | 6 | E/dedup/EDF-drop-530@0.5 | E/dedup/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G2 g2_overlap_ms=20, 1.1 / 1, arrival | 200 | all | 6 | E/dedup/EDF-drop-530@0.5 | E/dedup/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G2 g2_overlap_ms=20, 1.1 / 1, arrival | 100 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@2 | +11.90 | +11.90 | +11.90 |
| urban_micro_cg_g1 G2 g2_overlap_ms=20, 1.1 / 1, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +14.29 | +14.29 | +14.29 |
| urban_micro_cg_g1 G2 g2_overlap_ms=20, 1.1 / 1, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +2.38 | +2.38 | +2.38 |
| urban_micro_cg_g1 G2 g2_overlap_ms=20, 1.1 / 1, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +2.38 | +2.38 | +2.38 |
| urban_micro_cg_g1 G2 g2_overlap_ms=20, 1.1 / 1, arrival | 100 | E | 6 | E/dedup/EDF-drop-530@0.5 | E/dedup/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G2 g2_overlap_ms=20, 1.1 / 1, arrival | 100 | all | 6 | E/dedup/EDF-drop-530@0.5 | E/dedup/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G2 g2_overlap_ms=5, 1.0 / 4, arrival | 200 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | +1.28 | +1.28 | +1.28 |
| urban_micro_cg_g1 G2 g2_overlap_ms=5, 1.0 / 4, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G2 g2_overlap_ms=5, 1.0 / 4, arrival | 200 | I1 | 6 | EDF-drop-530@4 | EDF-drop-530@4 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G2 g2_overlap_ms=5, 1.0 / 4, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@2 | PLAN-MPC-mean-delay2@2 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G2 g2_overlap_ms=5, 1.0 / 4, arrival | 200 | E | 6 | E/dedup/EDF-drop-530@4 | E/dedup/EDF-drop-530@4 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G2 g2_overlap_ms=5, 1.0 / 4, arrival | 200 | all | 6 | E/dedup/EDF-drop-530@4 | E/dedup/EDF-drop-530@4 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G2 g2_overlap_ms=5, 1.0 / 4, arrival | 100 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | +2.38 | +2.38 | +2.38 |
| urban_micro_cg_g1 G2 g2_overlap_ms=5, 1.0 / 4, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G2 g2_overlap_ms=5, 1.0 / 4, arrival | 100 | I1 | 6 | EDF-drop-530@4 | EDF-drop-530@4 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G2 g2_overlap_ms=5, 1.0 / 4, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@2 | PLAN-MPC-mean-delay2@2 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G2 g2_overlap_ms=5, 1.0 / 4, arrival | 100 | E | 6 | E/dedup/EDF-drop-530@4 | E/dedup/EDF-drop-530@4 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G2 g2_overlap_ms=5, 1.0 / 4, arrival | 100 | all | 6 | E/dedup/EDF-drop-530@4 | E/dedup/EDF-drop-530@4 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=159, 0.7 / 1, arrival | 200 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@1 | -2.56 | -2.56 | -2.56 |
| urban_micro_cg_g1 G3 g3_break_ms=159, 0.7 / 1, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -2.56 | -2.56 | -2.56 |
| urban_micro_cg_g1 G3 g3_break_ms=159, 0.7 / 1, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=159, 0.7 / 1, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=159, 0.7 / 1, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=159, 0.7 / 1, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=159, 0.7 / 1, arrival | 100 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@1 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=159, 0.7 / 1, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@4 | LEND-RR-fixed-priority-0@4 | -7.14 | -7.14 | -7.14 |
| urban_micro_cg_g1 G3 g3_break_ms=159, 0.7 / 1, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=159, 0.7 / 1, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=159, 0.7 / 1, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=159, 0.7 / 1, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=7, 1.1 / 4, release | 200 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_micro_cg_g1 G3 g3_break_ms=7, 1.1 / 4, release | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -1.28 | -1.28 | [-2.56, +0.00] |
| urban_micro_cg_g1 G3 g3_break_ms=7, 1.1 / 4, release | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_micro_cg_g1 G3 g3_break_ms=7, 1.1 / 4, release | 200 | I2 | 6 | PLAN-MPC-mean-delay2@8 | PLAN-MPC-mean-delay2@8 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_micro_cg_g1 G3 g3_break_ms=7, 1.1 / 4, release | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_micro_cg_g1 G3 g3_break_ms=7, 1.1 / 4, release | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_micro_cg_g1 G3 g3_break_ms=7, 1.1 / 4, release | 100 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=7, 1.1 / 4, release | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -2.38 | -2.38 | -2.38 |
| urban_micro_cg_g1 G3 g3_break_ms=7, 1.1 / 4, release | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=7, 1.1 / 4, release | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=7, 1.1 / 4, release | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=7, 1.1 / 4, release | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=159, 0.7 / 1, release | 200 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@1 | -2.56 | -2.56 | [-3.85, -1.28] |
| urban_micro_cg_g1 G3 g3_break_ms=159, 0.7 / 1, release | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -2.56 | -2.56 | [-3.85, -1.28] |
| urban_micro_cg_g1 G3 g3_break_ms=159, 0.7 / 1, release | 200 | I1 | 6 | EDF-drop-530@8 | EDF-drop-530@8 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_micro_cg_g1 G3 g3_break_ms=159, 0.7 / 1, release | 200 | I2 | 6 | PLAN-MPC-mean-delay2@8 | PLAN-MPC-mean-delay2@8 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_micro_cg_g1 G3 g3_break_ms=159, 0.7 / 1, release | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@8 | E/delay-path-difference/EDF-drop-530@8 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_micro_cg_g1 G3 g3_break_ms=159, 0.7 / 1, release | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@8 | E/delay-path-difference/EDF-drop-530@8 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_micro_cg_g1 G3 g3_break_ms=159, 0.7 / 1, release | 100 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@1 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=159, 0.7 / 1, release | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@4 | LEND-RR-fixed-priority-0@4 | -7.14 | -7.14 | -7.14 |
| urban_micro_cg_g1 G3 g3_break_ms=159, 0.7 / 1, release | 100 | I1 | 6 | EDF-drop-530@8 | EDF-drop-530@8 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=159, 0.7 / 1, release | 100 | I2 | 6 | PLAN-MPC-mean-delay2@8 | PLAN-MPC-mean-delay2@8 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=159, 0.7 / 1, release | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@8 | E/delay-path-difference/EDF-drop-530@8 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=159, 0.7 / 1, release | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@8 | E/delay-path-difference/EDF-drop-530@8 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=7, 1.1 / 4, arrival | 200 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=7, 1.1 / 4, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=7, 1.1 / 4, arrival | 200 | I1 | 6 | EDF-drop-530@4 | EDF-drop-530@4 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=7, 1.1 / 4, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@4 | PLAN-MPC-mean-delay2@4 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=7, 1.1 / 4, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@4 | E/delay-path-difference/EDF-drop-530@4 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=7, 1.1 / 4, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@4 | E/delay-path-difference/EDF-drop-530@4 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=7, 1.1 / 4, arrival | 100 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=7, 1.1 / 4, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=7, 1.1 / 4, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=7, 1.1 / 4, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=7, 1.1 / 4, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=7, 1.1 / 4, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G4 nominal, 1.0 / 4, release | 200 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | +1.27 | +1.27 | [+0.00, +2.53] |
| urban_micro_cg_g1 G4 nominal, 1.0 / 4, release | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +0.00 | +0.00 | [-1.27, +1.27] |
| urban_micro_cg_g1 G4 nominal, 1.0 / 4, release | 200 | I1 | 6 | EDF-drop-530@8 | EDF-drop-530@8 | +1.27 | +1.27 | [+0.00, +2.53] |
| urban_micro_cg_g1 G4 nominal, 1.0 / 4, release | 200 | I2 | 6 | PLAN-MPC-mean-delay2@1 | PLAN-MPC-mean-delay2@1 | +0.00 | +0.00 | [-2.53, +1.27] |
| urban_micro_cg_g1 G4 nominal, 1.0 / 4, release | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@8 | E/delay-path-difference/EDF-drop-530@8 | +1.27 | +1.27 | [+0.00, +2.53] |
| urban_micro_cg_g1 G4 nominal, 1.0 / 4, release | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@8 | E/delay-path-difference/EDF-drop-530@8 | +1.27 | +1.27 | [+0.00, +2.53] |
| urban_micro_cg_g1 G4 nominal, 1.0 / 4, release | 100 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | +2.33 | +2.33 | +2.33 |
| urban_micro_cg_g1 G4 nominal, 1.0 / 4, release | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G4 nominal, 1.0 / 4, release | 100 | I1 | 6 | EDF-drop-530@8 | EDF-drop-530@8 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G4 nominal, 1.0 / 4, release | 100 | I2 | 6 | PLAN-MPC-mean-delay2@1 | PLAN-MPC-mean-delay2@1 | -2.33 | -2.33 | -2.33 |
| urban_micro_cg_g1 G4 nominal, 1.0 / 4, release | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@8 | E/delay-path-difference/EDF-drop-530@8 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G4 nominal, 1.0 / 4, release | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@8 | E/delay-path-difference/EDF-drop-530@8 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G4 long-hold, 1.0 / 1, arrival | 200 | I0 | 6 | EXP-rule-2@2 | EXP-rule-2@2 | +8.33 | +8.33 | [+7.29, +8.33] |
| urban_micro_cg_g1 G4 long-hold, 1.0 / 1, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +13.54 | +13.54 | [+11.46, +13.54] |
| urban_micro_cg_g1 G4 long-hold, 1.0 / 1, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +1.04 | +1.04 | [+0.00, +1.04] |
| urban_micro_cg_g1 G4 long-hold, 1.0 / 1, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +1.04 | +1.04 | [+0.00, +1.04] |
| urban_micro_cg_g1 G4 long-hold, 1.0 / 1, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +1.04 | +1.04 | [+0.00, +1.04] |
| urban_micro_cg_g1 G4 long-hold, 1.0 / 1, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +1.04 | +1.04 | [+0.00, +1.04] |
| urban_micro_cg_g1 G4 long-hold, 1.0 / 1, arrival | 100 | I0 | 6 | EXP-rule-2@2 | EXP-rule-2@2 | +13.33 | +13.33 | [+11.67, +13.33] |
| urban_micro_cg_g1 G4 long-hold, 1.0 / 1, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +21.67 | +21.67 | [+18.33, +21.67] |
| urban_micro_cg_g1 G4 long-hold, 1.0 / 1, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +1.67 | +1.67 | [+0.00, +1.67] |
| urban_micro_cg_g1 G4 long-hold, 1.0 / 1, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +1.67 | +1.67 | [+0.00, +1.67] |
| urban_micro_cg_g1 G4 long-hold, 1.0 / 1, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +1.67 | +1.67 | [+0.00, +1.67] |
| urban_micro_cg_g1 G4 long-hold, 1.0 / 1, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +1.67 | +1.67 | [+0.00, +1.67] |
| urban_micro_cg_g1 G4 long-hold, 1.0 / 1, release | 200 | I0 | 6 | EXP-rule-2@2 | EXP-rule-2@2 | +4.17 | +4.17 | [+3.12, +5.21] |
| urban_micro_cg_g1 G4 long-hold, 1.0 / 1, release | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +5.21 | +5.21 | [+4.17, +6.25] |
| urban_micro_cg_g1 G4 long-hold, 1.0 / 1, release | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | [-1.04, +1.04] |
| urban_micro_cg_g1 G4 long-hold, 1.0 / 1, release | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | [-1.04, +1.04] |
| urban_micro_cg_g1 G4 long-hold, 1.0 / 1, release | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | [-1.04, +1.04] |
| urban_micro_cg_g1 G4 long-hold, 1.0 / 1, release | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | [-1.04, +1.04] |
| urban_micro_cg_g1 G4 long-hold, 1.0 / 1, release | 100 | I0 | 6 | EXP-rule-2@2 | EXP-rule-2@2 | +6.67 | +6.67 | +6.67 |
| urban_micro_cg_g1 G4 long-hold, 1.0 / 1, release | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +8.33 | +8.33 | +8.33 |
| urban_micro_cg_g1 G4 long-hold, 1.0 / 1, release | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G4 long-hold, 1.0 / 1, release | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G4 long-hold, 1.0 / 1, release | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G4 long-hold, 1.0 / 1, release | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G4 nominal, 1.0 / 4, arrival | 200 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | +1.27 | +1.27 | +1.27 |
| urban_micro_cg_g1 G4 nominal, 1.0 / 4, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G4 nominal, 1.0 / 4, arrival | 200 | I1 | 6 | EDF-drop-530@4 | EDF-drop-530@4 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G4 nominal, 1.0 / 4, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@2 | PLAN-MPC-mean-delay2@2 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G4 nominal, 1.0 / 4, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@4 | E/delay-path-difference/EDF-drop-530@4 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G4 nominal, 1.0 / 4, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@4 | E/delay-path-difference/EDF-drop-530@4 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G4 nominal, 1.0 / 4, arrival | 100 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | +2.33 | +2.33 | +2.33 |
| urban_micro_cg_g1 G4 nominal, 1.0 / 4, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G4 nominal, 1.0 / 4, arrival | 100 | I1 | 6 | EDF-drop-530@4 | EDF-drop-530@4 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G4 nominal, 1.0 / 4, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@2 | PLAN-MPC-mean-delay2@2 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G4 nominal, 1.0 / 4, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@4 | E/delay-path-difference/EDF-drop-530@4 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G4 nominal, 1.0 / 4, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@4 | E/delay-path-difference/EDF-drop-530@4 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G5 g5_intra_ratio=2, 0.7 / 4, arrival | 200 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | +5.13 | +5.13 | +5.13 |
| urban_micro_cg_g1 G5 g5_intra_ratio=2, 0.7 / 4, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +5.13 | +5.13 | +5.13 |
| urban_micro_cg_g1 G5 g5_intra_ratio=2, 0.7 / 4, arrival | 200 | I1 | 6 | EDF-drop-530@4 | EDF-drop-530@4 | +1.28 | +1.28 | [+0.00, +1.28] |
| urban_micro_cg_g1 G5 g5_intra_ratio=2, 0.7 / 4, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@2 | PLAN-MPC-mean-delay2@2 | +1.28 | +1.28 | [-2.56, +5.13] |
| urban_micro_cg_g1 G5 g5_intra_ratio=2, 0.7 / 4, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@4 | E/delay-path-difference/EDF-drop-530@4 | +1.28 | +1.28 | [+0.00, +1.28] |
| urban_micro_cg_g1 G5 g5_intra_ratio=2, 0.7 / 4, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@4 | E/delay-path-difference/EDF-drop-530@4 | +1.28 | +1.28 | [+0.00, +1.28] |
| urban_micro_cg_g1 G5 g5_intra_ratio=2, 0.7 / 4, arrival | 100 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | +9.52 | +9.52 | +9.52 |
| urban_micro_cg_g1 G5 g5_intra_ratio=2, 0.7 / 4, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +9.52 | +9.52 | +9.52 |
| urban_micro_cg_g1 G5 g5_intra_ratio=2, 0.7 / 4, arrival | 100 | I1 | 6 | EDF-drop-530@4 | EDF-drop-530@4 | +2.38 | +2.38 | [+0.00, +2.38] |
| urban_micro_cg_g1 G5 g5_intra_ratio=2, 0.7 / 4, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@2 | PLAN-MPC-mean-delay2@2 | +2.38 | +2.38 | [+0.00, +2.38] |
| urban_micro_cg_g1 G5 g5_intra_ratio=2, 0.7 / 4, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@4 | E/delay-path-difference/EDF-drop-530@4 | +2.38 | +2.38 | [+0.00, +2.38] |
| urban_micro_cg_g1 G5 g5_intra_ratio=2, 0.7 / 4, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@4 | E/delay-path-difference/EDF-drop-530@4 | +2.38 | +2.38 | [+0.00, +2.38] |
| urban_micro_cg_g1 G5 g5_intra_ratio=3, 0.9 / 1, arrival | 200 | I0 | 6 | EXP-rule-2@2 | EXP-rule-2@2 | +1.28 | +1.28 | +1.28 |
| urban_micro_cg_g1 G5 g5_intra_ratio=3, 0.9 / 1, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +1.28 | +1.28 | +1.28 |
| urban_micro_cg_g1 G5 g5_intra_ratio=3, 0.9 / 1, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G5 g5_intra_ratio=3, 0.9 / 1, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G5 g5_intra_ratio=3, 0.9 / 1, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G5 g5_intra_ratio=3, 0.9 / 1, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G5 g5_intra_ratio=3, 0.9 / 1, arrival | 100 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@1 | +2.38 | +2.38 | +2.38 |
| urban_micro_cg_g1 G5 g5_intra_ratio=3, 0.9 / 1, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +2.38 | +2.38 | +2.38 |
| urban_micro_cg_g1 G5 g5_intra_ratio=3, 0.9 / 1, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G5 g5_intra_ratio=3, 0.9 / 1, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G5 g5_intra_ratio=3, 0.9 / 1, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G5 g5_intra_ratio=3, 0.9 / 1, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 1.0 / 1, arrival | 200 | I0 | 6 | EXP-rule-2@2 | EXP-rule-2@2 | +6.41 | +6.41 | +6.41 |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 1.0 / 1, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +7.69 | +7.69 | +7.69 |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 1.0 / 1, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 1.0 / 1, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 1.0 / 1, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 1.0 / 1, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 1.0 / 1, arrival | 100 | I0 | 6 | EXP-rule-2@2 | EXP-rule-2@2 | +9.52 | +9.52 | +9.52 |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 1.0 / 1, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +11.90 | +11.90 | +11.90 |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 1.0 / 1, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 1.0 / 1, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 1.0 / 1, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 1.0 / 1, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 0.9 / 4, arrival | 200 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@8 | +1.28 | +1.28 | +1.28 |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 0.9 / 4, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +2.56 | +2.56 | +2.56 |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 0.9 / 4, arrival | 200 | I1 | 6 | EDF-drop-530@2 | EDF-drop-530@4 | -1.28 | -2.56 | -2.56 |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 0.9 / 4, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@2 | PLAN-MPC-mean-delay2@4 | -2.56 | -3.85 | -3.85 |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 0.9 / 4, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@2 | E/delay-path-difference/EDF-drop-530@4 | -1.28 | -2.56 | -2.56 |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 0.9 / 4, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@2 | E/delay-path-difference/EDF-drop-530@4 | -1.28 | -2.56 | -2.56 |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 0.9 / 4, arrival | 100 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 0.9 / 4, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 0.9 / 4, arrival | 100 | I1 | 6 | EDF-drop-530@2 | EDF-drop-530@4 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 0.9 / 4, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@2 | PLAN-MPC-mean-delay2@2 | -2.38 | -2.38 | -2.38 |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 0.9 / 4, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@2 | E/delay-path-difference/EDF-drop-530@4 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 0.9 / 4, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@2 | E/delay-path-difference/EDF-drop-530@4 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 0.9 / 4, release | 200 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@8 | +3.85 | +3.85 | [+2.56, +5.13] |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 0.9 / 4, release | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -10.26 | -10.26 | [-11.54, -8.97] |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 0.9 / 4, release | 200 | I1 | 6 | EDF-drop-530@2 | EDF-drop-530@4 | -3.85 | -3.85 | [-5.13, -1.28] |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 0.9 / 4, release | 200 | I2 | 6 | PLAN-MPC-mean-delay2@4 | PLAN-MPC-mean-delay2@4 | -1.28 | -1.28 | [-2.56, +2.56] |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 0.9 / 4, release | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@2 | E/delay-path-difference/EDF-drop-530@4 | -3.85 | -3.85 | [-5.13, -1.28] |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 0.9 / 4, release | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@2 | E/delay-path-difference/EDF-drop-530@4 | -3.85 | -3.85 | [-5.13, -1.28] |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 0.9 / 4, release | 100 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 0.9 / 4, release | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -19.05 | -19.05 | -19.05 |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 0.9 / 4, release | 100 | I1 | 6 | EDF-drop-530@1 | EDF-drop-530@4 | -7.14 | -7.14 | [-7.14, +0.00] |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 0.9 / 4, release | 100 | I2 | 6 | PLAN-MPC-mean-delay2@2 | PLAN-MPC-mean-delay2@2 | -2.38 | -2.38 | [-2.38, +2.38] |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 0.9 / 4, release | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@4 | -7.14 | -7.14 | [-7.14, +0.00] |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 0.9 / 4, release | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@4 | -7.14 | -7.14 | [-7.14, +0.00] |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 1.0 / 1, release | 200 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@2 | +10.26 | +10.26 | [+8.97, +11.54] |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 1.0 / 1, release | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +7.69 | +7.69 | [+6.41, +8.97] |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 1.0 / 1, release | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 1.0 / 1, release | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 1.0 / 1, release | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 1.0 / 1, release | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 1.0 / 1, release | 100 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@2 | +11.90 | +11.90 | +11.90 |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 1.0 / 1, release | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@4 | LEND-RR-fixed-priority-0@4 | -2.38 | -2.38 | -2.38 |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 1.0 / 1, release | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 1.0 / 1, release | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 1.0 / 1, release | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 1.0 / 1, release | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G1 nominal, 0.9 / 1, arrival | 200 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G1 nominal, 0.9 / 1, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@0.5 | LEND-RR-fixed-priority-0@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G1 nominal, 0.9 / 1, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G1 nominal, 0.9 / 1, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G1 nominal, 0.9 / 1, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G1 nominal, 0.9 / 1, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G1 nominal, 0.9 / 1, arrival | 100 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G1 nominal, 0.9 / 1, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@0.5 | LEND-RR-fixed-priority-0@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G1 nominal, 0.9 / 1, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G1 nominal, 0.9 / 1, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G1 nominal, 0.9 / 1, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G1 nominal, 0.9 / 1, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G1 max-gap, 0.9 / 4, arrival | 200 | I0 | 6 | EXP-rule-2@2 | EXP-rule-2@2 | -1.28 | -1.28 | -1.28 |
| n78_smec_tdd_cg_g2_g4 G1 max-gap, 0.9 / 4, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -1.28 | -1.28 | -1.28 |
| n78_smec_tdd_cg_g2_g4 G1 max-gap, 0.9 / 4, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G1 max-gap, 0.9 / 4, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G1 max-gap, 0.9 / 4, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G1 max-gap, 0.9 / 4, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G1 max-gap, 0.9 / 4, arrival | 100 | I0 | 6 | EXP-rule-2@2 | EXP-rule-2@2 | -2.38 | -2.38 | -2.38 |
| n78_smec_tdd_cg_g2_g4 G1 max-gap, 0.9 / 4, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G1 max-gap, 0.9 / 4, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G1 max-gap, 0.9 / 4, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G1 max-gap, 0.9 / 4, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G1 max-gap, 0.9 / 4, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=20, 1.0 / 4, arrival | 200 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@1 | +2.56 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=20, 1.0 / 4, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@4 | LEND-RR-fixed-priority-0@8 | +6.41 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=20, 1.0 / 4, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=20, 1.0 / 4, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=20, 1.0 / 4, arrival | 200 | E | 6 | E/dedup/EDF-drop-530@0.5 | E/dedup/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=20, 1.0 / 4, arrival | 200 | all | 6 | E/dedup/EDF-drop-530@0.5 | E/dedup/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=20, 1.0 / 4, arrival | 100 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@1 | +4.76 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=20, 1.0 / 4, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@2 | LEND-RR-fixed-priority-0@8 | +11.90 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=20, 1.0 / 4, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=20, 1.0 / 4, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=20, 1.0 / 4, arrival | 100 | E | 6 | E/dedup/EDF-drop-530@0.5 | E/dedup/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=20, 1.0 / 4, arrival | 100 | all | 6 | E/dedup/EDF-drop-530@0.5 | E/dedup/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=5, 1.0 / 1, arrival | 200 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=5, 1.0 / 1, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@0.5 | LEND-RR-fixed-priority-0@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=5, 1.0 / 1, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=5, 1.0 / 1, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=5, 1.0 / 1, arrival | 200 | E | 6 | E/dedup/EDF-drop-530@0.5 | E/dedup/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=5, 1.0 / 1, arrival | 200 | all | 6 | E/dedup/EDF-drop-530@0.5 | E/dedup/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=5, 1.0 / 1, arrival | 100 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=5, 1.0 / 1, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@0.5 | LEND-RR-fixed-priority-0@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=5, 1.0 / 1, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=5, 1.0 / 1, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=5, 1.0 / 1, arrival | 100 | E | 6 | E/dedup/EDF-drop-530@0.5 | E/dedup/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=5, 1.0 / 1, arrival | 100 | all | 6 | E/dedup/EDF-drop-530@0.5 | E/dedup/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 1.1 / 1, arrival | 200 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 1.1 / 1, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@0.5 | LEND-RR-fixed-priority-0@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 1.1 / 1, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 1.1 / 1, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 1.1 / 1, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 1.1 / 1, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 1.1 / 1, arrival | 100 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 1.1 / 1, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@0.5 | LEND-RR-fixed-priority-0@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 1.1 / 1, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 1.1 / 1, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 1.1 / 1, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 1.1 / 1, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 1.1 / 1, release | 200 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@1 | +1.28 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 1.1 / 1, release | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@0.5 | LEND-RR-fixed-priority-0@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 1.1 / 1, release | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 1.1 / 1, release | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 1.1 / 1, release | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 1.1 / 1, release | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 1.1 / 1, release | 100 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@1 | +2.38 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 1.1 / 1, release | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@0.5 | LEND-RR-fixed-priority-0@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 1.1 / 1, release | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 1.1 / 1, release | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 1.1 / 1, release | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 1.1 / 1, release | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 1.1 / 4, arrival | 200 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@1 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 1.1 / 4, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@4 | LEND-RR-fixed-priority-0@4 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 1.1 / 4, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 1.1 / 4, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 1.1 / 4, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 1.1 / 4, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 1.1 / 4, arrival | 100 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 1.1 / 4, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@2 | LEND-RR-fixed-priority-0@2 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 1.1 / 4, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 1.1 / 4, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 1.1 / 4, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 1.1 / 4, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 1.1 / 4, release | 200 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@4 | +2.56 | +1.28 | +1.28 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 1.1 / 4, release | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@4 | LEND-RR-fixed-priority-0@4 | +1.28 | +1.28 | +1.28 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 1.1 / 4, release | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@1 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 1.1 / 4, release | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@2 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 1.1 / 4, release | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@1 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 1.1 / 4, release | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@1 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 1.1 / 4, release | 100 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 1.1 / 4, release | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@2 | LEND-RR-fixed-priority-0@2 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 1.1 / 4, release | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 1.1 / 4, release | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 1.1 / 4, release | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 1.1 / 4, release | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 1.1 / 4, release | 200 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@1 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 1.1 / 4, release | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@4 | LEND-RR-fixed-priority-0@8 | +6.25 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 1.1 / 4, release | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 1.1 / 4, release | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 1.1 / 4, release | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 1.1 / 4, release | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 1.1 / 4, release | 100 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@1 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 1.1 / 4, release | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@2 | LEND-RR-fixed-priority-0@8 | +5.00 | -1.67 | -1.67 |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 1.1 / 4, release | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 1.1 / 4, release | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 1.1 / 4, release | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 1.1 / 4, release | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 1.1 / 4, arrival | 200 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@1 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 1.1 / 4, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@4 | LEND-RR-fixed-priority-0@8 | +9.38 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 1.1 / 4, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 1.1 / 4, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 1.1 / 4, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 1.1 / 4, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 1.1 / 4, arrival | 100 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@1 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 1.1 / 4, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@2 | LEND-RR-fixed-priority-0@8 | +8.33 | -1.67 | -1.67 |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 1.1 / 4, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 1.1 / 4, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 1.1 / 4, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 1.1 / 4, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 1.0 / 1, arrival | 200 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 1.0 / 1, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@0.5 | LEND-RR-fixed-priority-0@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 1.0 / 1, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 1.0 / 1, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 1.0 / 1, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 1.0 / 1, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 1.0 / 1, arrival | 100 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 1.0 / 1, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@0.5 | LEND-RR-fixed-priority-0@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 1.0 / 1, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 1.0 / 1, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 1.0 / 1, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 1.0 / 1, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 1.0 / 1, release | 200 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@0.5 | +2.53 | +2.53 | [+1.27, +2.53] |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 1.0 / 1, release | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@0.5 | LEND-RR-fixed-priority-0@0.5 | +2.53 | +2.53 | [+1.27, +2.53] |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 1.0 / 1, release | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +1.27 | +1.27 | [+0.00, +1.27] |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 1.0 / 1, release | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +1.27 | +1.27 | [+0.00, +1.27] |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 1.0 / 1, release | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +1.27 | +1.27 | [+0.00, +1.27] |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 1.0 / 1, release | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +1.27 | +1.27 | [+0.00, +1.27] |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 1.0 / 1, release | 100 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@0.5 | +4.65 | +4.65 | [+2.33, +4.65] |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 1.0 / 1, release | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@0.5 | LEND-RR-fixed-priority-0@0.5 | +4.65 | +4.65 | [+2.33, +4.65] |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 1.0 / 1, release | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +2.33 | +2.33 | [+0.00, +2.33] |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 1.0 / 1, release | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +2.33 | +2.33 | [+0.00, +2.33] |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 1.0 / 1, release | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +2.33 | +2.33 | [+0.00, +2.33] |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 1.0 / 1, release | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +2.33 | +2.33 | [+0.00, +2.33] |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=3, 0.7 / 4, arrival | 200 | I0 | 6 | EXP-rule-2@2 | EXP-rule-2@4 | +2.56 | +1.28 | +1.28 |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=3, 0.7 / 4, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@1 | LEND-RR-fixed-priority-0@4 | +3.85 | +3.85 | +3.85 |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=3, 0.7 / 4, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +3.85 | +3.85 | [+2.56, +3.85] |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=3, 0.7 / 4, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@1 | +1.28 | +1.28 | [+0.00, +1.28] |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=3, 0.7 / 4, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +3.85 | +3.85 | [+2.56, +3.85] |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=3, 0.7 / 4, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +3.85 | +3.85 | [+2.56, +3.85] |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=3, 0.7 / 4, arrival | 100 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@4 | +11.90 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=3, 0.7 / 4, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@0.5 | LEND-RR-fixed-priority-0@4 | -2.38 | -2.38 | -2.38 |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=3, 0.7 / 4, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +7.14 | +7.14 | [+4.76, +7.14] |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=3, 0.7 / 4, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@1 | +2.38 | +2.38 | [+0.00, +2.38] |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=3, 0.7 / 4, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +7.14 | +7.14 | [+4.76, +7.14] |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=3, 0.7 / 4, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +7.14 | +7.14 | [+4.76, +7.14] |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=2, 0.7 / 1, arrival | 200 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=2, 0.7 / 1, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@0.5 | LEND-RR-fixed-priority-0@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=2, 0.7 / 1, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=2, 0.7 / 1, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=2, 0.7 / 1, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=2, 0.7 / 1, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=2, 0.7 / 1, arrival | 100 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=2, 0.7 / 1, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@0.5 | LEND-RR-fixed-priority-0@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=2, 0.7 / 1, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=2, 0.7 / 1, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=2, 0.7 / 1, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=2, 0.7 / 1, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 0.9 / 4, release | 200 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@1 | +1.28 | +1.28 | +1.28 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 0.9 / 4, release | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@4 | LEND-RR-fixed-priority-0@4 | +5.13 | +5.13 | +5.13 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 0.9 / 4, release | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 0.9 / 4, release | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 0.9 / 4, release | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 0.9 / 4, release | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 0.9 / 4, release | 100 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@1 | +2.38 | -2.38 | -2.38 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 0.9 / 4, release | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@2 | LEND-RR-fixed-priority-0@2 | -4.76 | -4.76 | -4.76 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 0.9 / 4, release | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 0.9 / 4, release | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 0.9 / 4, release | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 0.9 / 4, release | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 0.9 / 1, arrival | 200 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 0.9 / 1, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@0.5 | LEND-RR-fixed-priority-0@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 0.9 / 1, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 0.9 / 1, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 0.9 / 1, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 0.9 / 1, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 0.9 / 1, arrival | 100 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 0.9 / 1, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@0.5 | LEND-RR-fixed-priority-0@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 0.9 / 1, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 0.9 / 1, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 0.9 / 1, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 0.9 / 1, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 0.9 / 1, release | 200 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@1 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 0.9 / 1, release | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@0.5 | LEND-RR-fixed-priority-0@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 0.9 / 1, release | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 0.9 / 1, release | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 0.9 / 1, release | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 0.9 / 1, release | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 0.9 / 1, release | 100 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@1 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 0.9 / 1, release | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@0.5 | LEND-RR-fixed-priority-0@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 0.9 / 1, release | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 0.9 / 1, release | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 0.9 / 1, release | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 0.9 / 1, release | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 0.9 / 4, arrival | 200 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@1 | +0.00 | -1.28 | -1.28 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 0.9 / 4, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@2 | LEND-RR-fixed-priority-0@2 | +3.85 | +3.85 | +3.85 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 0.9 / 4, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 0.9 / 4, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 0.9 / 4, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 0.9 / 4, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 0.9 / 4, arrival | 100 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@1 | +0.00 | -2.38 | [-2.38, +0.00] |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 0.9 / 4, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@2 | LEND-RR-fixed-priority-0@2 | +7.14 | +7.14 | +7.14 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 0.9 / 4, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 0.9 / 4, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 0.9 / 4, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 0.9 / 4, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_macro_vr_g3 G1 max-gap, 0.7 / 1, arrival | 200 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@0.5 | +1.28 | +1.28 | [+0.00, +1.28] |
| urban_macro_vr_g3 G1 max-gap, 0.7 / 1, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@1 | LEND-RR-fixed-priority-0@8 | +8.97 | +3.85 | [+2.56, +3.85] |
| urban_macro_vr_g3 G1 max-gap, 0.7 / 1, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +1.28 | +1.28 | [+0.00, +1.28] |
| urban_macro_vr_g3 G1 max-gap, 0.7 / 1, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +1.28 | +1.28 | [+0.00, +1.28] |
| urban_macro_vr_g3 G1 max-gap, 0.7 / 1, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/stale/EDF-drop-530@0.5 | +2.56 | +1.28 | [+0.00, +1.28] |
| urban_macro_vr_g3 G1 max-gap, 0.7 / 1, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/stale/EDF-drop-530@0.5 | +2.56 | +1.28 | [+0.00, +1.28] |
| urban_macro_vr_g3 G1 max-gap, 0.7 / 1, arrival | 100 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@0.5 | +2.38 | +2.38 | [+0.00, +2.38] |
| urban_macro_vr_g3 G1 max-gap, 0.7 / 1, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@1 | LEND-RR-fixed-priority-0@1 | +9.52 | +9.52 | [+7.14, +9.52] |
| urban_macro_vr_g3 G1 max-gap, 0.7 / 1, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +2.38 | +2.38 | [+0.00, +2.38] |
| urban_macro_vr_g3 G1 max-gap, 0.7 / 1, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +2.38 | +2.38 | [+0.00, +2.38] |
| urban_macro_vr_g3 G1 max-gap, 0.7 / 1, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/pace-2x/EDF-drop-530@0.5 | +4.76 | +4.76 | [+2.38, +4.76] |
| urban_macro_vr_g3 G1 max-gap, 0.7 / 1, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/pace-2x/EDF-drop-530@0.5 | +4.76 | +4.76 | [+2.38, +4.76] |
| urban_macro_vr_g3 G1 nominal, 1.1 / 4, arrival | 200 | I0 | 6 | EXP-rule-2@2 | EXP-rule-2@4 | -5.13 | -5.13 | [-6.41, -1.28] |
| urban_macro_vr_g3 G1 nominal, 1.1 / 4, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@4 | +6.41 | +8.97 | [+7.69, +12.82] |
| urban_macro_vr_g3 G1 nominal, 1.1 / 4, arrival | 200 | I1 | 6 | EDF-drop-530@1 | EDF-drop-530@1 | +0.00 | +0.00 | [-3.85, +3.85] |
| urban_macro_vr_g3 G1 nominal, 1.1 / 4, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@1 | PLAN-MPC-mean-delay2@1 | -5.13 | -5.13 | [-10.26, +1.28] |
| urban_macro_vr_g3 G1 nominal, 1.1 / 4, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@1 | +1.28 | +1.28 | [-2.56, +5.13] |
| urban_macro_vr_g3 G1 nominal, 1.1 / 4, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@1 | +1.28 | +1.28 | [-2.56, +5.13] |
| urban_macro_vr_g3 G1 nominal, 1.1 / 4, arrival | 100 | I0 | 6 | EXP-rule-2@2 | EXP-rule-2@2 | -7.14 | -7.14 | [-9.52, -2.38] |
| urban_macro_vr_g3 G1 nominal, 1.1 / 4, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@4 | +7.14 | +7.14 | [+4.76, +14.29] |
| urban_macro_vr_g3 G1 nominal, 1.1 / 4, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | -7.14 | -7.14 | [-14.29, +2.38] |
| urban_macro_vr_g3 G1 nominal, 1.1 / 4, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | -4.76 | -4.76 | [-11.90, +4.76] |
| urban_macro_vr_g3 G1 nominal, 1.1 / 4, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -4.76 | -4.76 | [-11.90, +4.76] |
| urban_macro_vr_g3 G1 nominal, 1.1 / 4, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -4.76 | -4.76 | [-11.90, +4.76] |
| urban_macro_vr_g3 G2 g2_overlap_ms=5, 0.7 / 4, arrival | 200 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | +1.28 | +1.28 | [+0.00, +2.56] |
| urban_macro_vr_g3 G2 g2_overlap_ms=5, 0.7 / 4, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +1.28 | +1.28 | [+0.00, +2.56] |
| urban_macro_vr_g3 G2 g2_overlap_ms=5, 0.7 / 4, arrival | 200 | I1 | 6 | EDF-drop-530@1 | EDF-drop-530@1 | +1.28 | +1.28 | [+0.00, +2.56] |
| urban_macro_vr_g3 G2 g2_overlap_ms=5, 0.7 / 4, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +1.28 | +1.28 | [+0.00, +2.56] |
| urban_macro_vr_g3 G2 g2_overlap_ms=5, 0.7 / 4, arrival | 200 | E | 6 | E/dedup/EDF-drop-530@1 | E/dedup/EDF-drop-530@1 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_macro_vr_g3 G2 g2_overlap_ms=5, 0.7 / 4, arrival | 200 | all | 6 | E/dedup/EDF-drop-530@1 | E/dedup/EDF-drop-530@1 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_macro_vr_g3 G2 g2_overlap_ms=5, 0.7 / 4, arrival | 100 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@1 | +2.38 | +2.38 | [+0.00, +4.76] |
| urban_macro_vr_g3 G2 g2_overlap_ms=5, 0.7 / 4, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@4 | +2.38 | +0.00 | [-2.38, +2.38] |
| urban_macro_vr_g3 G2 g2_overlap_ms=5, 0.7 / 4, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +2.38 | +2.38 | [+0.00, +4.76] |
| urban_macro_vr_g3 G2 g2_overlap_ms=5, 0.7 / 4, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +2.38 | +2.38 | [+0.00, +4.76] |
| urban_macro_vr_g3 G2 g2_overlap_ms=5, 0.7 / 4, arrival | 100 | E | 6 | E/dedup/EDF-drop-530@0.5 | E/dedup/EDF-drop-530@0.5 | +0.00 | +0.00 | [-2.38, +2.38] |
| urban_macro_vr_g3 G2 g2_overlap_ms=5, 0.7 / 4, arrival | 100 | all | 6 | E/dedup/EDF-drop-530@0.5 | E/dedup/EDF-drop-530@0.5 | +0.00 | +0.00 | [-2.38, +2.38] |
| urban_macro_vr_g3 G2 g2_overlap_ms=20, 0.9 / 1, arrival | 200 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@1 | +5.13 | +5.13 | [+3.85, +6.41] |
| urban_macro_vr_g3 G2 g2_overlap_ms=20, 0.9 / 1, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +3.85 | +3.85 | [+2.56, +5.13] |
| urban_macro_vr_g3 G2 g2_overlap_ms=20, 0.9 / 1, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +5.13 | +5.13 | [+2.56, +6.41] |
| urban_macro_vr_g3 G2 g2_overlap_ms=20, 0.9 / 1, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +5.13 | +5.13 | [+2.56, +6.41] |
| urban_macro_vr_g3 G2 g2_overlap_ms=20, 0.9 / 1, arrival | 200 | E | 6 | E/dedup/EDF-drop-530@0.5 | E/dedup/EDF-drop-530@0.5 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_macro_vr_g3 G2 g2_overlap_ms=20, 0.9 / 1, arrival | 200 | all | 6 | E/dedup/EDF-drop-530@0.5 | E/dedup/EDF-drop-530@0.5 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_macro_vr_g3 G2 g2_overlap_ms=20, 0.9 / 1, arrival | 100 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@1 | +9.52 | +4.76 | [+2.38, +7.14] |
| urban_macro_vr_g3 G2 g2_overlap_ms=20, 0.9 / 1, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@2 | LEND-RR-fixed-priority-0@4 | -16.67 | -19.05 | [-21.43, -16.67] |
| urban_macro_vr_g3 G2 g2_overlap_ms=20, 0.9 / 1, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +9.52 | +9.52 | [+4.76, +11.90] |
| urban_macro_vr_g3 G2 g2_overlap_ms=20, 0.9 / 1, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +9.52 | +9.52 | [+4.76, +11.90] |
| urban_macro_vr_g3 G2 g2_overlap_ms=20, 0.9 / 1, arrival | 100 | E | 6 | E/dedup/EDF-drop-530@0.5 | E/dedup/EDF-drop-530@0.5 | +0.00 | +0.00 | [-2.38, +2.38] |
| urban_macro_vr_g3 G2 g2_overlap_ms=20, 0.9 / 1, arrival | 100 | all | 6 | E/dedup/EDF-drop-530@0.5 | E/dedup/EDF-drop-530@0.5 | +0.00 | +0.00 | [-2.38, +2.38] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 1.0 / 1, release | 200 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@1 | -3.85 | -3.85 | [-3.85, -2.56] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 1.0 / 1, release | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -10.26 | -10.26 | [-10.26, -8.97] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 1.0 / 1, release | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | -1.28 | -1.28 | [-1.28, +0.00] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 1.0 / 1, release | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | -1.28 | -1.28 | [-1.28, +0.00] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 1.0 / 1, release | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -1.28 | -1.28 | [-1.28, +0.00] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 1.0 / 1, release | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -1.28 | -1.28 | [-1.28, +0.00] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 1.0 / 1, release | 100 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@1 | -2.38 | -2.38 | [-2.38, +0.00] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 1.0 / 1, release | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -9.52 | -9.52 | [-9.52, -7.14] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 1.0 / 1, release | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | -2.38 | -2.38 | [-2.38, +0.00] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 1.0 / 1, release | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | -2.38 | -2.38 | [-2.38, +0.00] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 1.0 / 1, release | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -2.38 | -2.38 | [-2.38, +0.00] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 1.0 / 1, release | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -2.38 | -2.38 | [-2.38, +0.00] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 1.0 / 1, arrival | 200 | I0 | 6 | EXP-rule-2@2 | EXP-rule-2@2 | -2.56 | -2.56 | [-2.56, -1.28] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 1.0 / 1, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -6.41 | -6.41 | [-6.41, -3.85] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 1.0 / 1, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | -1.28 | -1.28 | [-1.28, +0.00] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 1.0 / 1, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | -1.28 | -1.28 | [-1.28, +0.00] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 1.0 / 1, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -1.28 | -1.28 | [-1.28, +0.00] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 1.0 / 1, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -1.28 | -1.28 | [-1.28, +0.00] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 1.0 / 1, arrival | 100 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@0.5 | -9.52 | -9.52 | [-9.52, -7.14] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 1.0 / 1, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@2 | LEND-RR-fixed-priority-0@2 | -50.00 | -50.00 | [-50.00, -47.62] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 1.0 / 1, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | -2.38 | -2.38 | [-2.38, +0.00] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 1.0 / 1, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | -2.38 | -2.38 | [-2.38, +0.00] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 1.0 / 1, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -2.38 | -2.38 | [-2.38, +0.00] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 1.0 / 1, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -2.38 | -2.38 | [-2.38, +0.00] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 0.9 / 4, arrival | 200 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 0.9 / 4, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -1.28 | -1.28 | [-2.56, +0.00] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 0.9 / 4, arrival | 200 | I1 | 6 | EDF-drop-530@1 | EDF-drop-530@1 | +0.00 | +0.00 | [-2.56, +2.56] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 0.9 / 4, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | [-2.56, +2.56] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 0.9 / 4, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@1 | +0.00 | +0.00 | [-2.56, +2.56] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 0.9 / 4, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@1 | +0.00 | +0.00 | [-2.56, +2.56] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 0.9 / 4, arrival | 100 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@1 | +0.00 | +0.00 | [-2.38, +2.38] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 0.9 / 4, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -2.38 | -2.38 | [-4.76, +0.00] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 0.9 / 4, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | [-2.38, +2.38] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 0.9 / 4, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | [-2.38, +2.38] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 0.9 / 4, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | [-2.38, +2.38] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 0.9 / 4, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | [-2.38, +2.38] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 0.9 / 4, release | 200 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 0.9 / 4, release | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@4 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 0.9 / 4, release | 200 | I1 | 6 | EDF-drop-530@1 | EDF-drop-530@1 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 0.9 / 4, release | 200 | I2 | 6 | PLAN-MPC-mean-delay2@1 | PLAN-MPC-mean-delay2@1 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 0.9 / 4, release | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@1 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 0.9 / 4, release | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@1 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 0.9 / 4, release | 100 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | +0.00 | +0.00 | [-2.38, +2.38] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 0.9 / 4, release | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +0.00 | +0.00 | [-2.38, +2.38] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 0.9 / 4, release | 100 | I1 | 6 | EDF-drop-530@1 | EDF-drop-530@1 | +0.00 | +0.00 | [-2.38, +2.38] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 0.9 / 4, release | 100 | I2 | 6 | PLAN-MPC-mean-delay2@1 | PLAN-MPC-mean-delay2@1 | +0.00 | +0.00 | [-2.38, +2.38] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 0.9 / 4, release | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@1 | +0.00 | +0.00 | [-2.38, +2.38] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 0.9 / 4, release | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@1 | +0.00 | +0.00 | [-2.38, +2.38] |
| urban_macro_vr_g3 G4 long-hold-240, 0.7 / 1, release | 200 | I0 | 6 | EXP-rule-2@2 | EXP-rule-2@2 | +0.00 | +0.00 | [-1.04, +1.04] |
| urban_macro_vr_g3 G4 long-hold-240, 0.7 / 1, release | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -3.12 | -3.12 | [-4.17, -2.08] |
| urban_macro_vr_g3 G4 long-hold-240, 0.7 / 1, release | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | [-1.04, +1.04] |
| urban_macro_vr_g3 G4 long-hold-240, 0.7 / 1, release | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | [-1.04, +1.04] |
| urban_macro_vr_g3 G4 long-hold-240, 0.7 / 1, release | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | [-1.04, +1.04] |
| urban_macro_vr_g3 G4 long-hold-240, 0.7 / 1, release | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | [-1.04, +1.04] |
| urban_macro_vr_g3 G4 long-hold-240, 0.7 / 1, release | 100 | I0 | 6 | EXP-rule-2@2 | EXP-rule-2@2 | +0.00 | +0.00 | [-1.67, +1.67] |
| urban_macro_vr_g3 G4 long-hold-240, 0.7 / 1, release | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -5.00 | -5.00 | [-6.67, -3.33] |
| urban_macro_vr_g3 G4 long-hold-240, 0.7 / 1, release | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | [-1.67, +1.67] |
| urban_macro_vr_g3 G4 long-hold-240, 0.7 / 1, release | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | [-1.67, +1.67] |
| urban_macro_vr_g3 G4 long-hold-240, 0.7 / 1, release | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | [-1.67, +1.67] |
| urban_macro_vr_g3 G4 long-hold-240, 0.7 / 1, release | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | [-1.67, +1.67] |
| urban_macro_vr_g3 G4 nominal, 0.7 / 4, arrival | 200 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | +0.00 | +0.00 | [-2.53, +1.27] |
| urban_macro_vr_g3 G4 nominal, 0.7 / 4, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +0.00 | +0.00 | [-2.53, +0.00] |
| urban_macro_vr_g3 G4 nominal, 0.7 / 4, arrival | 200 | I1 | 6 | EDF-drop-530@1 | EDF-drop-530@1 | +2.53 | +2.53 | [+0.00, +2.53] |
| urban_macro_vr_g3 G4 nominal, 0.7 / 4, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +2.53 | +2.53 | [+0.00, +2.53] |
| urban_macro_vr_g3 G4 nominal, 0.7 / 4, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@1 | +2.53 | +2.53 | [+0.00, +2.53] |
| urban_macro_vr_g3 G4 nominal, 0.7 / 4, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@1 | +2.53 | +2.53 | [+0.00, +2.53] |
| urban_macro_vr_g3 G4 nominal, 0.7 / 4, arrival | 100 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@1 | +0.00 | +0.00 | [-4.65, +2.33] |
| urban_macro_vr_g3 G4 nominal, 0.7 / 4, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@4 | +0.00 | -2.33 | [-6.98, -2.33] |
| urban_macro_vr_g3 G4 nominal, 0.7 / 4, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +4.65 | +4.65 | [+0.00, +4.65] |
| urban_macro_vr_g3 G4 nominal, 0.7 / 4, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +4.65 | +4.65 | [+0.00, +4.65] |
| urban_macro_vr_g3 G4 nominal, 0.7 / 4, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +4.65 | +4.65 | [+0.00, +4.65] |
| urban_macro_vr_g3 G4 nominal, 0.7 / 4, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +4.65 | +4.65 | [+0.00, +4.65] |
| urban_macro_vr_g3 G4 nominal, 0.7 / 4, release | 200 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | +0.00 | +0.00 | [-1.27, +1.27] |
| urban_macro_vr_g3 G4 nominal, 0.7 / 4, release | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@4 | +0.00 | +0.00 | [-1.27, +1.27] |
| urban_macro_vr_g3 G4 nominal, 0.7 / 4, release | 200 | I1 | 6 | EDF-drop-530@1 | EDF-drop-530@1 | +0.00 | +0.00 | [-1.27, +1.27] |
| urban_macro_vr_g3 G4 nominal, 0.7 / 4, release | 200 | I2 | 6 | PLAN-MPC-mean-delay2@1 | PLAN-MPC-mean-delay2@1 | +0.00 | +0.00 | [-1.27, +1.27] |
| urban_macro_vr_g3 G4 nominal, 0.7 / 4, release | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@1 | +0.00 | +0.00 | [-1.27, +1.27] |
| urban_macro_vr_g3 G4 nominal, 0.7 / 4, release | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@1 | +0.00 | +0.00 | [-1.27, +1.27] |
| urban_macro_vr_g3 G4 nominal, 0.7 / 4, release | 100 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | +0.00 | +0.00 | [-2.33, +2.33] |
| urban_macro_vr_g3 G4 nominal, 0.7 / 4, release | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +0.00 | +0.00 | [-2.33, +2.33] |
| urban_macro_vr_g3 G4 nominal, 0.7 / 4, release | 100 | I1 | 6 | EDF-drop-530@1 | EDF-drop-530@1 | +0.00 | +0.00 | [-2.33, +2.33] |
| urban_macro_vr_g3 G4 nominal, 0.7 / 4, release | 100 | I2 | 6 | PLAN-MPC-mean-delay2@1 | PLAN-MPC-mean-delay2@1 | +0.00 | +0.00 | [-2.33, +2.33] |
| urban_macro_vr_g3 G4 nominal, 0.7 / 4, release | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@1 | +0.00 | +0.00 | [-2.33, +2.33] |
| urban_macro_vr_g3 G4 nominal, 0.7 / 4, release | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@1 | +0.00 | +0.00 | [-2.33, +2.33] |
| urban_macro_vr_g3 G4 long-hold, 1.1 / 1, release | 200 | I0 | 6 | EXP-rule-2@2 | EXP-rule-2@2 | +1.04 | +1.04 | [+0.00, +2.08] |
| urban_macro_vr_g3 G4 long-hold, 1.1 / 1, release | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -1.04 | -1.04 | [-2.08, +0.00] |
| urban_macro_vr_g3 G4 long-hold, 1.1 / 1, release | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | [-1.04, +1.04] |
| urban_macro_vr_g3 G4 long-hold, 1.1 / 1, release | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | [-1.04, +1.04] |
| urban_macro_vr_g3 G4 long-hold, 1.1 / 1, release | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | [-1.04, +1.04] |
| urban_macro_vr_g3 G4 long-hold, 1.1 / 1, release | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | [-1.04, +1.04] |
| urban_macro_vr_g3 G4 long-hold, 1.1 / 1, release | 100 | I0 | 6 | EXP-rule-2@2 | EXP-rule-2@2 | +1.67 | +1.67 | [+0.00, +3.33] |
| urban_macro_vr_g3 G4 long-hold, 1.1 / 1, release | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -1.67 | -1.67 | [-3.33, +0.00] |
| urban_macro_vr_g3 G4 long-hold, 1.1 / 1, release | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | [-1.67, +1.67] |
| urban_macro_vr_g3 G4 long-hold, 1.1 / 1, release | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | [-1.67, +1.67] |
| urban_macro_vr_g3 G4 long-hold, 1.1 / 1, release | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | [-1.67, +1.67] |
| urban_macro_vr_g3 G4 long-hold, 1.1 / 1, release | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | [-1.67, +1.67] |
| urban_macro_vr_g3 G4 long-hold-240, 0.7 / 1, arrival | 200 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@1 | +0.00 | +0.00 | [-7.29, +1.04] |
| urban_macro_vr_g3 G4 long-hold-240, 0.7 / 1, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +0.00 | +0.00 | [-7.29, +1.04] |
| urban_macro_vr_g3 G4 long-hold-240, 0.7 / 1, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +6.25 | +6.25 | [-1.04, +7.29] |
| urban_macro_vr_g3 G4 long-hold-240, 0.7 / 1, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +6.25 | +6.25 | [-1.04, +7.29] |
| urban_macro_vr_g3 G4 long-hold-240, 0.7 / 1, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +6.25 | +6.25 | [-1.04, +7.29] |
| urban_macro_vr_g3 G4 long-hold-240, 0.7 / 1, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +6.25 | +6.25 | [-1.04, +7.29] |
| urban_macro_vr_g3 G4 long-hold-240, 0.7 / 1, arrival | 100 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@1 | -3.33 | -3.33 | [-15.00, -1.67] |
| urban_macro_vr_g3 G4 long-hold-240, 0.7 / 1, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@2 | LEND-RR-fixed-priority-0@8 | -15.00 | -16.67 | [-28.33, -15.00] |
| urban_macro_vr_g3 G4 long-hold-240, 0.7 / 1, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +10.00 | +10.00 | [-1.67, +11.67] |
| urban_macro_vr_g3 G4 long-hold-240, 0.7 / 1, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +10.00 | +10.00 | [-1.67, +11.67] |
| urban_macro_vr_g3 G4 long-hold-240, 0.7 / 1, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +10.00 | +10.00 | [-1.67, +11.67] |
| urban_macro_vr_g3 G4 long-hold-240, 0.7 / 1, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +10.00 | +10.00 | [-1.67, +11.67] |
| urban_macro_vr_g3 G4 long-hold, 1.1 / 1, arrival | 200 | I0 | 6 | EXP-rule-2@2 | EXP-rule-2@2 | -4.17 | -4.17 | [-5.21, -3.12] |
| urban_macro_vr_g3 G4 long-hold, 1.1 / 1, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -5.21 | -5.21 | [-6.25, -4.17] |
| urban_macro_vr_g3 G4 long-hold, 1.1 / 1, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | [-1.04, +1.04] |
| urban_macro_vr_g3 G4 long-hold, 1.1 / 1, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | [-1.04, +1.04] |
| urban_macro_vr_g3 G4 long-hold, 1.1 / 1, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | [-1.04, +1.04] |
| urban_macro_vr_g3 G4 long-hold, 1.1 / 1, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | [-1.04, +1.04] |
| urban_macro_vr_g3 G4 long-hold, 1.1 / 1, arrival | 100 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@2 | -6.67 | -13.33 | [-13.33, -11.67] |
| urban_macro_vr_g3 G4 long-hold, 1.1 / 1, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@4 | LEND-RR-fixed-priority-0@4 | -23.33 | -23.33 | [-23.33, -21.67] |
| urban_macro_vr_g3 G4 long-hold, 1.1 / 1, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | [+0.00, +1.67] |
| urban_macro_vr_g3 G4 long-hold, 1.1 / 1, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | [+0.00, +1.67] |
| urban_macro_vr_g3 G4 long-hold, 1.1 / 1, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | [+0.00, +1.67] |
| urban_macro_vr_g3 G4 long-hold, 1.1 / 1, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | [+0.00, +1.67] |
| urban_macro_vr_g3 G5 g5_intra_ratio=2, 1.0 / 4, arrival | 200 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | -1.28 | -1.28 | [-1.28, +0.00] |
| urban_macro_vr_g3 G5 g5_intra_ratio=2, 1.0 / 4, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -6.41 | -6.41 | [-6.41, -5.13] |
| urban_macro_vr_g3 G5 g5_intra_ratio=2, 1.0 / 4, arrival | 200 | I1 | 6 | EDF-drop-530@1 | EDF-drop-530@1 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_macro_vr_g3 G5 g5_intra_ratio=2, 1.0 / 4, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | [-2.56, +3.85] |
| urban_macro_vr_g3 G5 g5_intra_ratio=2, 1.0 / 4, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@1 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_macro_vr_g3 G5 g5_intra_ratio=2, 1.0 / 4, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@1 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_macro_vr_g3 G5 g5_intra_ratio=2, 1.0 / 4, arrival | 100 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@2 | -7.14 | -9.52 | [-9.52, -7.14] |
| urban_macro_vr_g3 G5 g5_intra_ratio=2, 1.0 / 4, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -9.52 | -9.52 | [-9.52, -7.14] |
| urban_macro_vr_g3 G5 g5_intra_ratio=2, 1.0 / 4, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | [+0.00, +2.38] |
| urban_macro_vr_g3 G5 g5_intra_ratio=2, 1.0 / 4, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | [+0.00, +2.38] |
| urban_macro_vr_g3 G5 g5_intra_ratio=2, 1.0 / 4, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | [+0.00, +2.38] |
| urban_macro_vr_g3 G5 g5_intra_ratio=2, 1.0 / 4, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | [+0.00, +2.38] |
| urban_macro_vr_g3 G5 g5_intra_ratio=3, 1.1 / 1, arrival | 200 | I0 | 6 | EXP-rule-2@2 | EXP-rule-2@2 | -1.28 | -1.28 | [-1.28, +0.00] |
| urban_macro_vr_g3 G5 g5_intra_ratio=3, 1.1 / 1, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -2.56 | -2.56 | [-2.56, -1.28] |
| urban_macro_vr_g3 G5 g5_intra_ratio=3, 1.1 / 1, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | -1.28 | -1.28 | [-1.28, +0.00] |
| urban_macro_vr_g3 G5 g5_intra_ratio=3, 1.1 / 1, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | -1.28 | -1.28 | [-1.28, +0.00] |
| urban_macro_vr_g3 G5 g5_intra_ratio=3, 1.1 / 1, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -1.28 | -1.28 | [-1.28, +0.00] |
| urban_macro_vr_g3 G5 g5_intra_ratio=3, 1.1 / 1, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -1.28 | -1.28 | [-1.28, +0.00] |
| urban_macro_vr_g3 G5 g5_intra_ratio=3, 1.1 / 1, arrival | 100 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@0.5 | -7.14 | -7.14 | [-7.14, -4.76] |
| urban_macro_vr_g3 G5 g5_intra_ratio=3, 1.1 / 1, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@4 | LEND-RR-fixed-priority-0@4 | -16.67 | -16.67 | [-16.67, -14.29] |
| urban_macro_vr_g3 G5 g5_intra_ratio=3, 1.1 / 1, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | -2.38 | -2.38 | [-2.38, +0.00] |
| urban_macro_vr_g3 G5 g5_intra_ratio=3, 1.1 / 1, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | -2.38 | -2.38 | [-2.38, +0.00] |
| urban_macro_vr_g3 G5 g5_intra_ratio=3, 1.1 / 1, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -2.38 | -2.38 | [-2.38, +0.00] |
| urban_macro_vr_g3 G5 g5_intra_ratio=3, 1.1 / 1, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -2.38 | -2.38 | [-2.38, +0.00] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 0.7 / 1, arrival | 200 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@1 | -6.41 | -6.41 | [-6.41, -5.13] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 0.7 / 1, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -14.10 | -14.10 | [-14.10, -12.82] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 0.7 / 1, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | [+0.00, +1.28] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 0.7 / 1, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | -1.28 | -1.28 | [-1.28, +0.00] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 0.7 / 1, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | [+0.00, +1.28] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 0.7 / 1, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | [+0.00, +1.28] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 0.7 / 1, arrival | 100 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@1 | -14.29 | -14.29 | [-14.29, -11.90] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 0.7 / 1, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -21.43 | -21.43 | [-21.43, -19.05] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 0.7 / 1, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | -2.38 | -2.38 | [-2.38, +0.00] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 0.7 / 1, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | -4.76 | -4.76 | [-4.76, -2.38] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 0.7 / 1, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -2.38 | -2.38 | [-2.38, +0.00] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 0.7 / 1, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -2.38 | -2.38 | [-2.38, +0.00] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 0.7 / 1, release | 200 | I0 | 6 | EXP-rule-2@2 | EXP-rule-2@4 | +2.56 | +2.56 | [+1.28, +2.56] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 0.7 / 1, release | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +12.82 | +12.82 | [+11.54, +12.82] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 0.7 / 1, release | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +1.28 | +1.28 | [+0.00, +1.28] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 0.7 / 1, release | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +2.56 | +2.56 | [+1.28, +2.56] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 0.7 / 1, release | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +1.28 | +1.28 | [+0.00, +1.28] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 0.7 / 1, release | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +1.28 | +1.28 | [+0.00, +1.28] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 0.7 / 1, release | 100 | I0 | 6 | EXP-rule-2@2 | EXP-rule-2@4 | +4.76 | +4.76 | [+2.38, +4.76] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 0.7 / 1, release | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +7.14 | +7.14 | [+4.76, +7.14] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 0.7 / 1, release | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +2.38 | +2.38 | [+0.00, +2.38] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 0.7 / 1, release | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +2.38 | +2.38 | [+0.00, +2.38] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 0.7 / 1, release | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +2.38 | +2.38 | [+0.00, +2.38] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 0.7 / 1, release | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +2.38 | +2.38 | [+0.00, +2.38] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 1.1 / 4, release | 200 | I0 | 6 | EXP-rule-2@2 | EXP-rule-2@2 | +3.85 | +3.85 | [+2.56, +3.85] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 1.1 / 4, release | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@4 | +14.10 | +16.67 | [+14.10, +16.67] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 1.1 / 4, release | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +8.97 | +8.97 | [+3.85, +8.97] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 1.1 / 4, release | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +10.26 | +10.26 | [+5.13, +10.26] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 1.1 / 4, release | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +8.97 | +8.97 | [+3.85, +8.97] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 1.1 / 4, release | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +8.97 | +8.97 | [+3.85, +8.97] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 1.1 / 4, release | 100 | I0 | 6 | EXP-rule-2@2 | EXP-rule-2@2 | +4.76 | +4.76 | [+2.38, +4.76] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 1.1 / 4, release | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@4 | +16.67 | +19.05 | [+16.67, +19.05] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 1.1 / 4, release | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +2.38 | +2.38 | [+0.00, +2.38] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 1.1 / 4, release | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +4.76 | +4.76 | [+2.38, +4.76] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 1.1 / 4, release | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +2.38 | +2.38 | [+0.00, +2.38] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 1.1 / 4, release | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +2.38 | +2.38 | [+0.00, +2.38] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 1.1 / 4, arrival | 200 | I0 | 6 | EXP-rule-2@8 | EXP-rule-2@8 | -2.56 | -2.56 | [-3.85, +0.00] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 1.1 / 4, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@4 | +6.41 | +5.13 | [+2.56, +7.69] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 1.1 / 4, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | -1.28 | -1.28 | [-2.56, +1.28] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 1.1 / 4, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | [-1.28, +2.56] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 1.1 / 4, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -1.28 | -1.28 | [-2.56, +1.28] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 1.1 / 4, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -1.28 | -1.28 | [-2.56, +1.28] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 1.1 / 4, arrival | 100 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@1 | -19.05 | -19.05 | [-21.43, -14.29] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 1.1 / 4, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@4 | +2.38 | +2.38 | [+0.00, +7.14] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 1.1 / 4, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | -2.38 | -2.38 | [-4.76, +2.38] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 1.1 / 4, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | [-2.38, +4.76] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 1.1 / 4, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -2.38 | -2.38 | [-4.76, +2.38] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 1.1 / 4, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -2.38 | -2.38 | [-4.76, +2.38] |
| urban_micro_cg_g1 G1 max-gap, 1.0 / 4, arrival | 200 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | -1.28 | -1.28 | [-1.28, +1.28] |
| urban_micro_cg_g1 G1 max-gap, 1.0 / 4, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -14.10 | -14.10 | [-14.10, -11.54] |
| urban_micro_cg_g1 G1 max-gap, 1.0 / 4, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@8 | -7.69 | -8.97 | [-8.97, -1.28] |
| urban_micro_cg_g1 G1 max-gap, 1.0 / 4, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@4 | PLAN-MPC-mean-delay2@0.5 | -3.85 | -3.85 | [-3.85, -1.28] |
| urban_micro_cg_g1 G1 max-gap, 1.0 / 4, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/pace-2x/EDF-drop-530@8 | -6.41 | -8.97 | [-8.97, -1.28] |
| urban_micro_cg_g1 G1 max-gap, 1.0 / 4, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/pace-2x/EDF-drop-530@8 | -6.41 | -8.97 | [-8.97, -1.28] |
| urban_micro_cg_g1 G1 max-gap, 1.0 / 4, arrival | 100 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | +2.38 | +2.38 | +2.38 |
| urban_micro_cg_g1 G1 max-gap, 1.0 / 4, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -4.76 | -4.76 | -4.76 |
| urban_micro_cg_g1 G1 max-gap, 1.0 / 4, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@8 | -2.38 | -4.76 | [-4.76, +0.00] |
| urban_micro_cg_g1 G1 max-gap, 1.0 / 4, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@4 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G1 max-gap, 1.0 / 4, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/pace-2x/EDF-drop-530@8 | +0.00 | -4.76 | [-4.76, +0.00] |
| urban_micro_cg_g1 G1 max-gap, 1.0 / 4, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/pace-2x/EDF-drop-530@8 | +0.00 | -4.76 | [-4.76, +0.00] |
| urban_micro_cg_g1 G1 nominal, 1.0 / 1, arrival | 200 | I0 | 6 | EXP-rule-2@2 | EXP-rule-2@2 | +2.56 | +2.56 | +2.56 |
| urban_micro_cg_g1 G1 nominal, 1.0 / 1, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +1.28 | +1.28 | +1.28 |
| urban_micro_cg_g1 G1 nominal, 1.0 / 1, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G1 nominal, 1.0 / 1, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G1 nominal, 1.0 / 1, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G1 nominal, 1.0 / 1, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G1 nominal, 1.0 / 1, arrival | 100 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@1 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G1 nominal, 1.0 / 1, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G1 nominal, 1.0 / 1, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G1 nominal, 1.0 / 1, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G1 nominal, 1.0 / 1, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G1 nominal, 1.0 / 1, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G2 g2_overlap_ms=20, 1.1 / 4, arrival | 200 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | +5.13 | +5.13 | +5.13 |
| urban_micro_cg_g1 G2 g2_overlap_ms=20, 1.1 / 4, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +2.56 | +2.56 | +2.56 |
| urban_micro_cg_g1 G2 g2_overlap_ms=20, 1.1 / 4, arrival | 200 | I1 | 6 | EDF-drop-530@4 | EDF-drop-530@4 | +2.56 | +2.56 | +2.56 |
| urban_micro_cg_g1 G2 g2_overlap_ms=20, 1.1 / 4, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@4 | PLAN-MPC-mean-delay2@4 | +2.56 | +2.56 | +2.56 |
| urban_micro_cg_g1 G2 g2_overlap_ms=20, 1.1 / 4, arrival | 200 | E | 6 | E/dedup/EDF-drop-530@4 | E/dedup/EDF-drop-530@4 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G2 g2_overlap_ms=20, 1.1 / 4, arrival | 200 | all | 6 | E/dedup/EDF-drop-530@4 | E/dedup/EDF-drop-530@4 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G2 g2_overlap_ms=20, 1.1 / 4, arrival | 100 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | +9.52 | +9.52 | +9.52 |
| urban_micro_cg_g1 G2 g2_overlap_ms=20, 1.1 / 4, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +4.76 | +4.76 | +4.76 |
| urban_micro_cg_g1 G2 g2_overlap_ms=20, 1.1 / 4, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +4.76 | +4.76 | +4.76 |
| urban_micro_cg_g1 G2 g2_overlap_ms=20, 1.1 / 4, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +4.76 | +4.76 | +4.76 |
| urban_micro_cg_g1 G2 g2_overlap_ms=20, 1.1 / 4, arrival | 100 | E | 6 | E/dedup/EDF-drop-530@0.5 | E/dedup/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G2 g2_overlap_ms=20, 1.1 / 4, arrival | 100 | all | 6 | E/dedup/EDF-drop-530@0.5 | E/dedup/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G2 g2_overlap_ms=5, 1.1 / 1, arrival | 200 | I0 | 6 | EXP-rule-2@2 | EXP-rule-2@2 | +1.28 | +1.28 | +1.28 |
| urban_micro_cg_g1 G2 g2_overlap_ms=5, 1.1 / 1, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +1.28 | +1.28 | +1.28 |
| urban_micro_cg_g1 G2 g2_overlap_ms=5, 1.1 / 1, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G2 g2_overlap_ms=5, 1.1 / 1, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G2 g2_overlap_ms=5, 1.1 / 1, arrival | 200 | E | 6 | E/dedup/EDF-drop-530@0.5 | E/dedup/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G2 g2_overlap_ms=5, 1.1 / 1, arrival | 200 | all | 6 | E/dedup/EDF-drop-530@0.5 | E/dedup/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G2 g2_overlap_ms=5, 1.1 / 1, arrival | 100 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@2 | +2.38 | +2.38 | +2.38 |
| urban_micro_cg_g1 G2 g2_overlap_ms=5, 1.1 / 1, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +2.38 | +2.38 | +2.38 |
| urban_micro_cg_g1 G2 g2_overlap_ms=5, 1.1 / 1, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G2 g2_overlap_ms=5, 1.1 / 1, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G2 g2_overlap_ms=5, 1.1 / 1, arrival | 100 | E | 6 | E/dedup/EDF-drop-530@0.5 | E/dedup/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G2 g2_overlap_ms=5, 1.1 / 1, arrival | 100 | all | 6 | E/dedup/EDF-drop-530@0.5 | E/dedup/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=159, 0.7 / 4, arrival | 200 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | -2.56 | -2.56 | -2.56 |
| urban_micro_cg_g1 G3 g3_break_ms=159, 0.7 / 4, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -8.97 | -8.97 | -8.97 |
| urban_micro_cg_g1 G3 g3_break_ms=159, 0.7 / 4, arrival | 200 | I1 | 6 | EDF-drop-530@4 | EDF-drop-530@4 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=159, 0.7 / 4, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@2 | PLAN-MPC-mean-delay2@1 | -1.28 | -1.28 | [-1.28, +1.28] |
| urban_micro_cg_g1 G3 g3_break_ms=159, 0.7 / 4, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@4 | E/delay-path-difference/EDF-drop-530@4 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=159, 0.7 / 4, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@4 | E/delay-path-difference/EDF-drop-530@4 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=159, 0.7 / 4, arrival | 100 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=159, 0.7 / 4, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -9.52 | -9.52 | -9.52 |
| urban_micro_cg_g1 G3 g3_break_ms=159, 0.7 / 4, arrival | 100 | I1 | 6 | EDF-drop-530@4 | EDF-drop-530@4 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=159, 0.7 / 4, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@2 | PLAN-MPC-mean-delay2@2 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=159, 0.7 / 4, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@4 | E/delay-path-difference/EDF-drop-530@4 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=159, 0.7 / 4, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@4 | E/delay-path-difference/EDF-drop-530@4 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=159, 0.7 / 4, release | 200 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | -2.56 | -2.56 | [-3.85, -1.28] |
| urban_micro_cg_g1 G3 g3_break_ms=159, 0.7 / 4, release | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -8.97 | -8.97 | [-10.26, -7.69] |
| urban_micro_cg_g1 G3 g3_break_ms=159, 0.7 / 4, release | 200 | I1 | 6 | EDF-drop-530@8 | EDF-drop-530@8 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_micro_cg_g1 G3 g3_break_ms=159, 0.7 / 4, release | 200 | I2 | 6 | PLAN-MPC-mean-delay2@1 | PLAN-MPC-mean-delay2@1 | -3.85 | -3.85 | [-5.13, +0.00] |
| urban_micro_cg_g1 G3 g3_break_ms=159, 0.7 / 4, release | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@8 | E/delay-path-difference/EDF-drop-530@8 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_micro_cg_g1 G3 g3_break_ms=159, 0.7 / 4, release | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@8 | E/delay-path-difference/EDF-drop-530@8 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_micro_cg_g1 G3 g3_break_ms=159, 0.7 / 4, release | 100 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=159, 0.7 / 4, release | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -9.52 | -9.52 | -9.52 |
| urban_micro_cg_g1 G3 g3_break_ms=159, 0.7 / 4, release | 100 | I1 | 6 | EDF-drop-530@8 | EDF-drop-530@8 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=159, 0.7 / 4, release | 100 | I2 | 6 | PLAN-MPC-mean-delay2@1 | PLAN-MPC-mean-delay2@1 | -2.38 | -2.38 | -2.38 |
| urban_micro_cg_g1 G3 g3_break_ms=159, 0.7 / 4, release | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@8 | E/delay-path-difference/EDF-drop-530@8 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=159, 0.7 / 4, release | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@8 | E/delay-path-difference/EDF-drop-530@8 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=7, 0.7 / 1, release | 200 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@1 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_micro_cg_g1 G3 g3_break_ms=7, 0.7 / 1, release | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_micro_cg_g1 G3 g3_break_ms=7, 0.7 / 1, release | 200 | I1 | 6 | EDF-drop-530@8 | EDF-drop-530@8 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_micro_cg_g1 G3 g3_break_ms=7, 0.7 / 1, release | 200 | I2 | 6 | PLAN-MPC-mean-delay2@8 | PLAN-MPC-mean-delay2@8 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_micro_cg_g1 G3 g3_break_ms=7, 0.7 / 1, release | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@8 | E/delay-path-difference/EDF-drop-530@8 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_micro_cg_g1 G3 g3_break_ms=7, 0.7 / 1, release | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@8 | E/delay-path-difference/EDF-drop-530@8 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_micro_cg_g1 G3 g3_break_ms=7, 0.7 / 1, release | 100 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@1 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=7, 0.7 / 1, release | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@4 | LEND-RR-fixed-priority-0@4 | -7.14 | -7.14 | -7.14 |
| urban_micro_cg_g1 G3 g3_break_ms=7, 0.7 / 1, release | 100 | I1 | 6 | EDF-drop-530@8 | EDF-drop-530@8 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=7, 0.7 / 1, release | 100 | I2 | 6 | PLAN-MPC-mean-delay2@8 | PLAN-MPC-mean-delay2@8 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=7, 0.7 / 1, release | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@8 | E/delay-path-difference/EDF-drop-530@8 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=7, 0.7 / 1, release | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@8 | E/delay-path-difference/EDF-drop-530@8 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=7, 0.7 / 1, arrival | 200 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@1 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=7, 0.7 / 1, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=7, 0.7 / 1, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=7, 0.7 / 1, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=7, 0.7 / 1, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=7, 0.7 / 1, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=7, 0.7 / 1, arrival | 100 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@1 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=7, 0.7 / 1, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@4 | LEND-RR-fixed-priority-0@4 | -7.14 | -7.14 | -7.14 |
| urban_micro_cg_g1 G3 g3_break_ms=7, 0.7 / 1, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=7, 0.7 / 1, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=7, 0.7 / 1, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=7, 0.7 / 1, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G4 long-hold, 1.0 / 4, release | 200 | I0 | 6 | EXP-rule-2@8 | EXP-rule-2@8 | +3.12 | +3.12 | [+2.08, +4.17] |
| urban_micro_cg_g1 G4 long-hold, 1.0 / 4, release | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -4.17 | -4.17 | [-5.21, -3.12] |
| urban_micro_cg_g1 G4 long-hold, 1.0 / 4, release | 200 | I1 | 6 | EDF-drop-530@8 | EDF-drop-530@8 | +0.00 | +0.00 | [-1.04, +1.04] |
| urban_micro_cg_g1 G4 long-hold, 1.0 / 4, release | 200 | I2 | 6 | PLAN-MPC-mean-delay2@4 | PLAN-MPC-mean-delay2@4 | +1.04 | +1.04 | [+0.00, +2.08] |
| urban_micro_cg_g1 G4 long-hold, 1.0 / 4, release | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@8 | E/delay-path-difference/EDF-drop-530@8 | +0.00 | +0.00 | [-1.04, +1.04] |
| urban_micro_cg_g1 G4 long-hold, 1.0 / 4, release | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@8 | E/delay-path-difference/EDF-drop-530@8 | +0.00 | +0.00 | [-1.04, +1.04] |
| urban_micro_cg_g1 G4 long-hold, 1.0 / 4, release | 100 | I0 | 6 | EXP-rule-2@8 | EXP-rule-2@8 | +5.00 | +5.00 | +5.00 |
| urban_micro_cg_g1 G4 long-hold, 1.0 / 4, release | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -6.67 | -6.67 | -6.67 |
| urban_micro_cg_g1 G4 long-hold, 1.0 / 4, release | 100 | I1 | 6 | EDF-drop-530@8 | EDF-drop-530@8 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G4 long-hold, 1.0 / 4, release | 100 | I2 | 6 | PLAN-MPC-mean-delay2@4 | PLAN-MPC-mean-delay2@4 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G4 long-hold, 1.0 / 4, release | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@8 | E/delay-path-difference/EDF-drop-530@8 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G4 long-hold, 1.0 / 4, release | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@8 | E/delay-path-difference/EDF-drop-530@8 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G4 nominal, 1.1 / 1, release | 200 | I0 | 6 | EXP-rule-2@2 | EXP-rule-2@2 | +1.27 | +1.27 | [+0.00, +2.53] |
| urban_micro_cg_g1 G4 nominal, 1.1 / 1, release | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +5.06 | +5.06 | [+3.80, +6.33] |
| urban_micro_cg_g1 G4 nominal, 1.1 / 1, release | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | [-1.27, +1.27] |
| urban_micro_cg_g1 G4 nominal, 1.1 / 1, release | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | [-1.27, +1.27] |
| urban_micro_cg_g1 G4 nominal, 1.1 / 1, release | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | [-1.27, +1.27] |
| urban_micro_cg_g1 G4 nominal, 1.1 / 1, release | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | [-1.27, +1.27] |
| urban_micro_cg_g1 G4 nominal, 1.1 / 1, release | 100 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@1 | +6.98 | +6.98 | +6.98 |
| urban_micro_cg_g1 G4 nominal, 1.1 / 1, release | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +9.30 | +9.30 | +9.30 |
| urban_micro_cg_g1 G4 nominal, 1.1 / 1, release | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G4 nominal, 1.1 / 1, release | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G4 nominal, 1.1 / 1, release | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G4 nominal, 1.1 / 1, release | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G4 long-hold, 1.0 / 4, arrival | 200 | I0 | 6 | EXP-rule-2@8 | EXP-rule-2@8 | +7.29 | +7.29 | [+5.21, +7.29] |
| urban_micro_cg_g1 G4 long-hold, 1.0 / 4, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +7.29 | +7.29 | [+5.21, +7.29] |
| urban_micro_cg_g1 G4 long-hold, 1.0 / 4, arrival | 200 | I1 | 6 | EDF-drop-530@8 | EDF-drop-530@8 | +2.08 | +2.08 | [+0.00, +2.08] |
| urban_micro_cg_g1 G4 long-hold, 1.0 / 4, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@4 | PLAN-MPC-mean-delay2@4 | +2.08 | +2.08 | [+0.00, +2.08] |
| urban_micro_cg_g1 G4 long-hold, 1.0 / 4, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@8 | E/delay-path-difference/EDF-drop-530@8 | +2.08 | +2.08 | [+0.00, +2.08] |
| urban_micro_cg_g1 G4 long-hold, 1.0 / 4, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@8 | E/delay-path-difference/EDF-drop-530@8 | +2.08 | +2.08 | [+0.00, +2.08] |
| urban_micro_cg_g1 G4 long-hold, 1.0 / 4, arrival | 100 | I0 | 6 | EXP-rule-2@8 | EXP-rule-2@8 | +11.67 | +11.67 | [+8.33, +11.67] |
| urban_micro_cg_g1 G4 long-hold, 1.0 / 4, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +11.67 | +11.67 | [+8.33, +11.67] |
| urban_micro_cg_g1 G4 long-hold, 1.0 / 4, arrival | 100 | I1 | 6 | EDF-drop-530@8 | EDF-drop-530@8 | +3.33 | +3.33 | [+0.00, +3.33] |
| urban_micro_cg_g1 G4 long-hold, 1.0 / 4, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@4 | PLAN-MPC-mean-delay2@4 | +3.33 | +3.33 | [+0.00, +3.33] |
| urban_micro_cg_g1 G4 long-hold, 1.0 / 4, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@8 | E/delay-path-difference/EDF-drop-530@8 | +3.33 | +3.33 | [+0.00, +3.33] |
| urban_micro_cg_g1 G4 long-hold, 1.0 / 4, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@8 | E/delay-path-difference/EDF-drop-530@8 | +3.33 | +3.33 | [+0.00, +3.33] |
| urban_micro_cg_g1 G4 nominal, 1.1 / 1, arrival | 200 | I0 | 6 | EXP-rule-2@2 | EXP-rule-2@2 | +1.27 | +1.27 | +1.27 |
| urban_micro_cg_g1 G4 nominal, 1.1 / 1, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +2.53 | +2.53 | +2.53 |
| urban_micro_cg_g1 G4 nominal, 1.1 / 1, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G4 nominal, 1.1 / 1, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G4 nominal, 1.1 / 1, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G4 nominal, 1.1 / 1, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G4 nominal, 1.1 / 1, arrival | 100 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@1 | +4.65 | +4.65 | +4.65 |
| urban_micro_cg_g1 G4 nominal, 1.1 / 1, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +4.65 | +4.65 | +4.65 |
| urban_micro_cg_g1 G4 nominal, 1.1 / 1, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G4 nominal, 1.1 / 1, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G4 nominal, 1.1 / 1, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G4 nominal, 1.1 / 1, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G5 g5_intra_ratio=2, 0.9 / 1, arrival | 200 | I0 | 6 | EXP-rule-2@2 | EXP-rule-2@2 | +5.13 | +5.13 | +5.13 |
| urban_micro_cg_g1 G5 g5_intra_ratio=2, 0.9 / 1, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +6.41 | +6.41 | +6.41 |
| urban_micro_cg_g1 G5 g5_intra_ratio=2, 0.9 / 1, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G5 g5_intra_ratio=2, 0.9 / 1, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G5 g5_intra_ratio=2, 0.9 / 1, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G5 g5_intra_ratio=2, 0.9 / 1, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G5 g5_intra_ratio=2, 0.9 / 1, arrival | 100 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@2 | +9.52 | +9.52 | +9.52 |
| urban_micro_cg_g1 G5 g5_intra_ratio=2, 0.9 / 1, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +11.90 | +11.90 | +11.90 |
| urban_micro_cg_g1 G5 g5_intra_ratio=2, 0.9 / 1, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G5 g5_intra_ratio=2, 0.9 / 1, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G5 g5_intra_ratio=2, 0.9 / 1, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G5 g5_intra_ratio=2, 0.9 / 1, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G5 g5_intra_ratio=3, 0.9 / 4, arrival | 200 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | +1.28 | +1.28 | +1.28 |
| urban_micro_cg_g1 G5 g5_intra_ratio=3, 0.9 / 4, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -3.85 | -3.85 | -3.85 |
| urban_micro_cg_g1 G5 g5_intra_ratio=3, 0.9 / 4, arrival | 200 | I1 | 6 | EDF-drop-530@4 | EDF-drop-530@4 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G5 g5_intra_ratio=3, 0.9 / 4, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@2 | PLAN-MPC-mean-delay2@2 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G5 g5_intra_ratio=3, 0.9 / 4, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@4 | E/delay-path-difference/EDF-drop-530@4 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G5 g5_intra_ratio=3, 0.9 / 4, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@4 | E/delay-path-difference/EDF-drop-530@4 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G5 g5_intra_ratio=3, 0.9 / 4, arrival | 100 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | +2.38 | +2.38 | +2.38 |
| urban_micro_cg_g1 G5 g5_intra_ratio=3, 0.9 / 4, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -7.14 | -7.14 | -7.14 |
| urban_micro_cg_g1 G5 g5_intra_ratio=3, 0.9 / 4, arrival | 100 | I1 | 6 | EDF-drop-530@4 | EDF-drop-530@4 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G5 g5_intra_ratio=3, 0.9 / 4, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@2 | PLAN-MPC-mean-delay2@2 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G5 g5_intra_ratio=3, 0.9 / 4, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@4 | E/delay-path-difference/EDF-drop-530@4 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G5 g5_intra_ratio=3, 0.9 / 4, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@4 | E/delay-path-difference/EDF-drop-530@4 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 1.0 / 1, arrival | 200 | I0 | 6 | EXP-rule-2@2 | EXP-rule-2@4 | +1.28 | +1.28 | +1.28 |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 1.0 / 1, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +1.28 | +1.28 | +1.28 |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 1.0 / 1, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 1.0 / 1, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 1.0 / 1, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 1.0 / 1, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 1.0 / 1, arrival | 100 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@4 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 1.0 / 1, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 1.0 / 1, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 1.0 / 1, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 1.0 / 1, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 1.0 / 1, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 1.0 / 4, arrival | 200 | I0 | 6 | EXP-rule-2@8 | EXP-rule-2@8 | +6.41 | +6.41 | +6.41 |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 1.0 / 4, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +5.13 | +5.13 | +5.13 |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 1.0 / 4, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | -1.28 | -1.28 | [-2.56, -1.28] |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 1.0 / 4, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@1 | PLAN-MPC-mean-delay2@1 | +1.28 | +1.28 | [+0.00, +1.28] |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 1.0 / 4, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -1.28 | -1.28 | [-2.56, -1.28] |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 1.0 / 4, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -1.28 | -1.28 | [-2.56, -1.28] |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 1.0 / 4, arrival | 100 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | +9.52 | +9.52 | +9.52 |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 1.0 / 4, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +4.76 | +4.76 | +4.76 |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 1.0 / 4, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | [-2.38, +0.00] |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 1.0 / 4, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | [-2.38, +0.00] |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 1.0 / 4, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | [-2.38, +0.00] |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 1.0 / 4, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | [-2.38, +0.00] |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 1.0 / 4, release | 200 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | +8.97 | +8.97 | [+7.69, +10.26] |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 1.0 / 4, release | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -5.13 | -5.13 | [-6.41, -3.85] |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 1.0 / 4, release | 200 | I1 | 6 | EDF-drop-530@1 | EDF-drop-530@1 | -2.56 | -2.56 | [-5.13, +0.00] |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 1.0 / 4, release | 200 | I2 | 6 | PLAN-MPC-mean-delay2@2 | PLAN-MPC-mean-delay2@2 | -5.13 | -5.13 | [-6.41, +2.56] |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 1.0 / 4, release | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@1 | -2.56 | -2.56 | [-5.13, +0.00] |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 1.0 / 4, release | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@1 | -2.56 | -2.56 | [-5.13, +0.00] |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 1.0 / 4, release | 100 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@2 | +2.38 | +0.00 | +0.00 |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 1.0 / 4, release | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -9.52 | -9.52 | -9.52 |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 1.0 / 4, release | 100 | I1 | 6 | EDF-drop-530@1 | EDF-drop-530@1 | -2.38 | -2.38 | [-4.76, +0.00] |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 1.0 / 4, release | 100 | I2 | 6 | PLAN-MPC-mean-delay2@1 | PLAN-MPC-mean-delay2@1 | -9.52 | -9.52 | [-9.52, +2.38] |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 1.0 / 4, release | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@1 | -2.38 | -2.38 | [-4.76, +0.00] |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 1.0 / 4, release | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@1 | -2.38 | -2.38 | [-4.76, +0.00] |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 1.0 / 1, release | 200 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@4 | +3.85 | +2.56 | [+1.28, +3.85] |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 1.0 / 1, release | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +2.56 | +2.56 | [+1.28, +3.85] |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 1.0 / 1, release | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 1.0 / 1, release | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 1.0 / 1, release | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 1.0 / 1, release | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 1.0 / 1, release | 100 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@4 | +0.00 | -2.38 | -2.38 |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 1.0 / 1, release | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@4 | LEND-RR-fixed-priority-0@4 | -11.90 | -11.90 | -11.90 |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 1.0 / 1, release | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 1.0 / 1, release | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 1.0 / 1, release | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 1.0 / 1, release | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G1 nominal, 0.9 / 4, arrival | 200 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@1 | -1.28 | -1.28 | -1.28 |
| n78_smec_tdd_cg_g2_g4 G1 nominal, 0.9 / 4, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@2 | LEND-RR-fixed-priority-0@2 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G1 nominal, 0.9 / 4, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G1 nominal, 0.9 / 4, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G1 nominal, 0.9 / 4, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G1 nominal, 0.9 / 4, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G1 nominal, 0.9 / 4, arrival | 100 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@0.5 | -2.38 | -2.38 | [-2.38, +0.00] |
| n78_smec_tdd_cg_g2_g4 G1 nominal, 0.9 / 4, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@2 | LEND-RR-fixed-priority-0@2 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G1 nominal, 0.9 / 4, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G1 nominal, 0.9 / 4, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G1 nominal, 0.9 / 4, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G1 nominal, 0.9 / 4, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G1 max-gap, 1.0 / 1, arrival | 200 | I0 | 6 | EXP-rule-2@2 | EXP-rule-2@2 | -1.28 | -1.28 | -1.28 |
| n78_smec_tdd_cg_g2_g4 G1 max-gap, 1.0 / 1, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@4 | LEND-RR-fixed-priority-0@4 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G1 max-gap, 1.0 / 1, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | -1.28 | -1.28 | -1.28 |
| n78_smec_tdd_cg_g2_g4 G1 max-gap, 1.0 / 1, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G1 max-gap, 1.0 / 1, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -1.28 | -1.28 | -1.28 |
| n78_smec_tdd_cg_g2_g4 G1 max-gap, 1.0 / 1, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -1.28 | -1.28 | -1.28 |
| n78_smec_tdd_cg_g2_g4 G1 max-gap, 1.0 / 1, arrival | 100 | I0 | 6 | EXP-rule-2@2 | EXP-rule-2@2 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G1 max-gap, 1.0 / 1, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@2 | LEND-RR-fixed-priority-0@2 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G1 max-gap, 1.0 / 1, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G1 max-gap, 1.0 / 1, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G1 max-gap, 1.0 / 1, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G1 max-gap, 1.0 / 1, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=20, 1.1 / 1, arrival | 200 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=20, 1.1 / 1, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@0.5 | LEND-RR-fixed-priority-0@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=20, 1.1 / 1, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=20, 1.1 / 1, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=20, 1.1 / 1, arrival | 200 | E | 6 | E/dedup/EDF-drop-530@0.5 | E/dedup/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=20, 1.1 / 1, arrival | 200 | all | 6 | E/dedup/EDF-drop-530@0.5 | E/dedup/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=20, 1.1 / 1, arrival | 100 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=20, 1.1 / 1, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@0.5 | LEND-RR-fixed-priority-0@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=20, 1.1 / 1, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=20, 1.1 / 1, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=20, 1.1 / 1, arrival | 100 | E | 6 | E/dedup/EDF-drop-530@0.5 | E/dedup/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=20, 1.1 / 1, arrival | 100 | all | 6 | E/dedup/EDF-drop-530@0.5 | E/dedup/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=5, 1.0 / 4, arrival | 200 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@1 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=5, 1.0 / 4, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@4 | LEND-RR-fixed-priority-0@8 | +1.28 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=5, 1.0 / 4, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=5, 1.0 / 4, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=5, 1.0 / 4, arrival | 200 | E | 6 | E/dedup/EDF-drop-530@0.5 | E/dedup/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=5, 1.0 / 4, arrival | 200 | all | 6 | E/dedup/EDF-drop-530@0.5 | E/dedup/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=5, 1.0 / 4, arrival | 100 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@1 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=5, 1.0 / 4, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@2 | LEND-RR-fixed-priority-0@8 | +2.38 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=5, 1.0 / 4, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=5, 1.0 / 4, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=5, 1.0 / 4, arrival | 100 | E | 6 | E/dedup/EDF-drop-530@0.5 | E/dedup/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=5, 1.0 / 4, arrival | 100 | all | 6 | E/dedup/EDF-drop-530@0.5 | E/dedup/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 0.7 / 1, release | 200 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@2 | +1.28 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 0.7 / 1, release | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@0.5 | LEND-RR-fixed-priority-0@1 | +1.28 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 0.7 / 1, release | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@1 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 0.7 / 1, release | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 0.7 / 1, release | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@1 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 0.7 / 1, release | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@1 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 0.7 / 1, release | 100 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 0.7 / 1, release | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@0.5 | LEND-RR-fixed-priority-0@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 0.7 / 1, release | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 0.7 / 1, release | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 0.7 / 1, release | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 0.7 / 1, release | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 1.1 / 4, release | 200 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@1 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 1.1 / 4, release | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@4 | LEND-RR-fixed-priority-0@8 | +1.28 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 1.1 / 4, release | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 1.1 / 4, release | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 1.1 / 4, release | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 1.1 / 4, release | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 1.1 / 4, release | 100 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@1 | +2.38 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 1.1 / 4, release | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@2 | LEND-RR-fixed-priority-0@2 | +2.38 | +2.38 | +2.38 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 1.1 / 4, release | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 1.1 / 4, release | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 1.1 / 4, release | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 1.1 / 4, release | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 0.7 / 1, arrival | 200 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 0.7 / 1, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@0.5 | LEND-RR-fixed-priority-0@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 0.7 / 1, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 0.7 / 1, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 0.7 / 1, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 0.7 / 1, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 0.7 / 1, arrival | 100 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 0.7 / 1, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@0.5 | LEND-RR-fixed-priority-0@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 0.7 / 1, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 0.7 / 1, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 0.7 / 1, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 0.7 / 1, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 1.1 / 4, arrival | 200 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@1 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 1.1 / 4, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@4 | LEND-RR-fixed-priority-0@4 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 1.1 / 4, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 1.1 / 4, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 1.1 / 4, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 1.1 / 4, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 1.1 / 4, arrival | 100 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@1 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 1.1 / 4, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@2 | LEND-RR-fixed-priority-0@2 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 1.1 / 4, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 1.1 / 4, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 1.1 / 4, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 1.1 / 4, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 1.0 / 4, arrival | 200 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 1.0 / 4, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@4 | LEND-RR-fixed-priority-0@8 | +1.27 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 1.0 / 4, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 1.0 / 4, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 1.0 / 4, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 1.0 / 4, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 1.0 / 4, arrival | 100 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 1.0 / 4, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@2 | LEND-RR-fixed-priority-0@8 | +2.33 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 1.0 / 4, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 1.0 / 4, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 1.0 / 4, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 1.0 / 4, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 1.0 / 4, release | 200 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@0.5 | +2.53 | +2.53 | [+1.27, +2.53] |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 1.0 / 4, release | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@4 | LEND-RR-fixed-priority-0@8 | +5.06 | +2.53 | [+1.27, +2.53] |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 1.0 / 4, release | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +1.27 | +1.27 | [+0.00, +1.27] |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 1.0 / 4, release | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +2.53 | +2.53 | [+1.27, +2.53] |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 1.0 / 4, release | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +1.27 | +1.27 | [+0.00, +1.27] |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 1.0 / 4, release | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +1.27 | +1.27 | [+0.00, +1.27] |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 1.0 / 4, release | 100 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@0.5 | +4.65 | +4.65 | [+2.33, +4.65] |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 1.0 / 4, release | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@2 | LEND-RR-fixed-priority-0@8 | +9.30 | +4.65 | [+2.33, +4.65] |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 1.0 / 4, release | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +2.33 | +2.33 | [+0.00, +2.33] |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 1.0 / 4, release | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +4.65 | +4.65 | [+2.33, +4.65] |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 1.0 / 4, release | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +2.33 | +2.33 | [+0.00, +2.33] |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 1.0 / 4, release | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +2.33 | +2.33 | [+0.00, +2.33] |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 0.7 / 1, release | 200 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 0.7 / 1, release | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@0.5 | LEND-RR-fixed-priority-0@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 0.7 / 1, release | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 0.7 / 1, release | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 0.7 / 1, release | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 0.7 / 1, release | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 0.7 / 1, release | 100 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 0.7 / 1, release | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@0.5 | LEND-RR-fixed-priority-0@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 0.7 / 1, release | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 0.7 / 1, release | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 0.7 / 1, release | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 0.7 / 1, release | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 0.7 / 1, arrival | 200 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 0.7 / 1, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@0.5 | LEND-RR-fixed-priority-0@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 0.7 / 1, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 0.7 / 1, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 0.7 / 1, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 0.7 / 1, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 0.7 / 1, arrival | 100 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 0.7 / 1, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@0.5 | LEND-RR-fixed-priority-0@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 0.7 / 1, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 0.7 / 1, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 0.7 / 1, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 0.7 / 1, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=2, 0.7 / 4, arrival | 200 | I0 | 6 | EXP-rule-2@2 | EXP-rule-2@2 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=2, 0.7 / 4, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@1 | LEND-RR-fixed-priority-0@1 | -3.85 | -3.85 | -3.85 |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=2, 0.7 / 4, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=2, 0.7 / 4, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=2, 0.7 / 4, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=2, 0.7 / 4, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=2, 0.7 / 4, arrival | 100 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@1 | +9.52 | +9.52 | +9.52 |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=2, 0.7 / 4, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@0.5 | LEND-RR-fixed-priority-0@0.5 | -4.76 | -4.76 | -4.76 |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=2, 0.7 / 4, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=2, 0.7 / 4, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=2, 0.7 / 4, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=2, 0.7 / 4, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=3, 0.9 / 1, arrival | 200 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@1 | +5.13 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=3, 0.9 / 1, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@0.5 | LEND-RR-fixed-priority-0@4 | +7.69 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=3, 0.9 / 1, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=3, 0.9 / 1, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=3, 0.9 / 1, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=3, 0.9 / 1, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=3, 0.9 / 1, arrival | 100 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@1 | +9.52 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=3, 0.9 / 1, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@0.5 | LEND-RR-fixed-priority-0@4 | +14.29 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=3, 0.9 / 1, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=3, 0.9 / 1, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=3, 0.9 / 1, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=3, 0.9 / 1, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 1.0 / 1, release | 200 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@1 | +2.56 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 1.0 / 1, release | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@0.5 | LEND-RR-fixed-priority-0@1 | +1.28 | +1.28 | +1.28 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 1.0 / 1, release | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 1.0 / 1, release | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 1.0 / 1, release | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 1.0 / 1, release | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 1.0 / 1, release | 100 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@1 | +4.76 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 1.0 / 1, release | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@0.5 | LEND-RR-fixed-priority-0@1 | +2.38 | +2.38 | +2.38 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 1.0 / 1, release | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 1.0 / 1, release | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 1.0 / 1, release | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 1.0 / 1, release | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 0.9 / 4, release | 200 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@1 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 0.9 / 4, release | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@4 | LEND-RR-fixed-priority-0@4 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 0.9 / 4, release | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 0.9 / 4, release | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 0.9 / 4, release | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 0.9 / 4, release | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 0.9 / 4, release | 100 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@0.5 | -2.38 | -2.38 | -2.38 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 0.9 / 4, release | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@2 | LEND-RR-fixed-priority-0@2 | -11.90 | -11.90 | -11.90 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 0.9 / 4, release | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 0.9 / 4, release | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 0.9 / 4, release | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 0.9 / 4, release | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 0.9 / 4, arrival | 200 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@1 | -1.28 | -1.28 | -1.28 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 0.9 / 4, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@2 | LEND-RR-fixed-priority-0@2 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 0.9 / 4, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 0.9 / 4, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 0.9 / 4, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 0.9 / 4, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 0.9 / 4, arrival | 100 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@0.5 | -2.38 | -2.38 | [-2.38, +0.00] |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 0.9 / 4, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@2 | LEND-RR-fixed-priority-0@2 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 0.9 / 4, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 0.9 / 4, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 0.9 / 4, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 0.9 / 4, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 1.0 / 1, arrival | 200 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@0.5 | +1.28 | +1.28 | +1.28 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 1.0 / 1, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@0.5 | LEND-RR-fixed-priority-0@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 1.0 / 1, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 1.0 / 1, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 1.0 / 1, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 1.0 / 1, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 1.0 / 1, arrival | 100 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@0.5 | +2.38 | +2.38 | +2.38 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 1.0 / 1, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@0.5 | LEND-RR-fixed-priority-0@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 1.0 / 1, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 1.0 / 1, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 1.0 / 1, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 1.0 / 1, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_macro_vr_g3 G1 nominal, 0.7 / 1, arrival | 200 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@2 | -5.13 | -5.13 | [-6.41, -2.56] |
| urban_macro_vr_g3 G1 nominal, 0.7 / 1, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -14.10 | -14.10 | [-15.38, -11.54] |
| urban_macro_vr_g3 G1 nominal, 0.7 / 1, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | -2.56 | -2.56 | [-3.85, +0.00] |
| urban_macro_vr_g3 G1 nominal, 0.7 / 1, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | -3.85 | -3.85 | [-5.13, -1.28] |
| urban_macro_vr_g3 G1 nominal, 0.7 / 1, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -1.28 | -1.28 | [-2.56, +1.28] |
| urban_macro_vr_g3 G1 nominal, 0.7 / 1, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -1.28 | -1.28 | [-2.56, +1.28] |
| urban_macro_vr_g3 G1 nominal, 0.7 / 1, arrival | 100 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@1 | -9.52 | -9.52 | [-11.90, -4.76] |
| urban_macro_vr_g3 G1 nominal, 0.7 / 1, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -23.81 | -23.81 | [-26.19, -19.05] |
| urban_macro_vr_g3 G1 nominal, 0.7 / 1, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | -4.76 | -4.76 | [-7.14, +0.00] |
| urban_macro_vr_g3 G1 nominal, 0.7 / 1, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | -7.14 | -7.14 | [-9.52, -2.38] |
| urban_macro_vr_g3 G1 nominal, 0.7 / 1, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -2.38 | -2.38 | [-4.76, +2.38] |
| urban_macro_vr_g3 G1 nominal, 0.7 / 1, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -2.38 | -2.38 | [-4.76, +2.38] |
| urban_macro_vr_g3 G1 max-gap, 0.7 / 4, arrival | 200 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@1 | +17.95 | +3.85 | [+2.56, +3.85] |
| urban_macro_vr_g3 G1 max-gap, 0.7 / 4, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@4 | LEND-RR-fixed-priority-0@4 | +15.38 | +15.38 | [+14.10, +15.38] |
| urban_macro_vr_g3 G1 max-gap, 0.7 / 4, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +16.67 | +16.67 | [+10.26, +16.67] |
| urban_macro_vr_g3 G1 max-gap, 0.7 / 4, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +19.23 | +19.23 | [+12.82, +19.23] |
| urban_macro_vr_g3 G1 max-gap, 0.7 / 4, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/stale/EDF-drop-530@0.5 | +16.67 | +16.67 | [+10.26, +16.67] |
| urban_macro_vr_g3 G1 max-gap, 0.7 / 4, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/stale/EDF-drop-530@0.5 | +16.67 | +16.67 | [+10.26, +16.67] |
| urban_macro_vr_g3 G1 max-gap, 0.7 / 4, arrival | 100 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@1 | +21.43 | +4.76 | [+2.38, +4.76] |
| urban_macro_vr_g3 G1 max-gap, 0.7 / 4, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@4 | LEND-RR-fixed-priority-0@4 | +11.90 | +11.90 | [+9.52, +11.90] |
| urban_macro_vr_g3 G1 max-gap, 0.7 / 4, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +19.05 | +19.05 | [+14.29, +19.05] |
| urban_macro_vr_g3 G1 max-gap, 0.7 / 4, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +21.43 | +21.43 | [+16.67, +21.43] |
| urban_macro_vr_g3 G1 max-gap, 0.7 / 4, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/pace-2x/EDF-drop-530@0.5 | +19.05 | +21.43 | [+16.67, +21.43] |
| urban_macro_vr_g3 G1 max-gap, 0.7 / 4, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/pace-2x/EDF-drop-530@0.5 | +19.05 | +21.43 | [+16.67, +21.43] |
| urban_macro_vr_g3 G2 g2_overlap_ms=20, 0.9 / 4, arrival | 200 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | +5.13 | +5.13 | [+3.85, +6.41] |
| urban_macro_vr_g3 G2 g2_overlap_ms=20, 0.9 / 4, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +1.28 | +1.28 | [+0.00, +2.56] |
| urban_macro_vr_g3 G2 g2_overlap_ms=20, 0.9 / 4, arrival | 200 | I1 | 6 | EDF-drop-530@1 | EDF-drop-530@1 | +5.13 | +5.13 | [+2.56, +7.69] |
| urban_macro_vr_g3 G2 g2_overlap_ms=20, 0.9 / 4, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +2.56 | +2.56 | [+0.00, +5.13] |
| urban_macro_vr_g3 G2 g2_overlap_ms=20, 0.9 / 4, arrival | 200 | E | 6 | E/dedup/EDF-drop-530@1 | E/dedup/EDF-drop-530@1 | +0.00 | +0.00 | [-2.56, +2.56] |
| urban_macro_vr_g3 G2 g2_overlap_ms=20, 0.9 / 4, arrival | 200 | all | 6 | E/dedup/EDF-drop-530@1 | E/dedup/EDF-drop-530@1 | +0.00 | +0.00 | [-2.56, +2.56] |
| urban_macro_vr_g3 G2 g2_overlap_ms=20, 0.9 / 4, arrival | 100 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@1 | +7.14 | +7.14 | [+4.76, +9.52] |
| urban_macro_vr_g3 G2 g2_overlap_ms=20, 0.9 / 4, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +2.38 | +2.38 | [+0.00, +4.76] |
| urban_macro_vr_g3 G2 g2_overlap_ms=20, 0.9 / 4, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +4.76 | +4.76 | [+2.38, +7.14] |
| urban_macro_vr_g3 G2 g2_overlap_ms=20, 0.9 / 4, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +4.76 | +4.76 | [+2.38, +7.14] |
| urban_macro_vr_g3 G2 g2_overlap_ms=20, 0.9 / 4, arrival | 100 | E | 6 | E/dedup/EDF-drop-530@0.5 | E/dedup/EDF-drop-530@0.5 | +0.00 | +0.00 | [-2.38, +2.38] |
| urban_macro_vr_g3 G2 g2_overlap_ms=20, 0.9 / 4, arrival | 100 | all | 6 | E/dedup/EDF-drop-530@0.5 | E/dedup/EDF-drop-530@0.5 | +0.00 | +0.00 | [-2.38, +2.38] |
| urban_macro_vr_g3 G2 g2_overlap_ms=5, 0.9 / 1, arrival | 200 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@1 | +1.28 | +1.28 | [+0.00, +2.56] |
| urban_macro_vr_g3 G2 g2_overlap_ms=5, 0.9 / 1, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +1.28 | +1.28 | [+0.00, +2.56] |
| urban_macro_vr_g3 G2 g2_overlap_ms=5, 0.9 / 1, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +1.28 | +1.28 | [+0.00, +2.56] |
| urban_macro_vr_g3 G2 g2_overlap_ms=5, 0.9 / 1, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +1.28 | +1.28 | [+0.00, +2.56] |
| urban_macro_vr_g3 G2 g2_overlap_ms=5, 0.9 / 1, arrival | 200 | E | 6 | E/dedup/EDF-drop-530@0.5 | E/dedup/EDF-drop-530@0.5 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_macro_vr_g3 G2 g2_overlap_ms=5, 0.9 / 1, arrival | 200 | all | 6 | E/dedup/EDF-drop-530@0.5 | E/dedup/EDF-drop-530@0.5 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_macro_vr_g3 G2 g2_overlap_ms=5, 0.9 / 1, arrival | 100 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@1 | +2.38 | -2.38 | [-4.76, +0.00] |
| urban_macro_vr_g3 G2 g2_overlap_ms=5, 0.9 / 1, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@2 | LEND-RR-fixed-priority-0@2 | -19.05 | -19.05 | [-21.43, -16.67] |
| urban_macro_vr_g3 G2 g2_overlap_ms=5, 0.9 / 1, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +2.38 | +2.38 | [+0.00, +4.76] |
| urban_macro_vr_g3 G2 g2_overlap_ms=5, 0.9 / 1, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +2.38 | +2.38 | [+0.00, +4.76] |
| urban_macro_vr_g3 G2 g2_overlap_ms=5, 0.9 / 1, arrival | 100 | E | 6 | E/dedup/EDF-drop-530@0.5 | E/dedup/EDF-drop-530@0.5 | +0.00 | +0.00 | [-2.38, +2.38] |
| urban_macro_vr_g3 G2 g2_overlap_ms=5, 0.9 / 1, arrival | 100 | all | 6 | E/dedup/EDF-drop-530@0.5 | E/dedup/EDF-drop-530@0.5 | +0.00 | +0.00 | [-2.38, +2.38] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 1.0 / 4, arrival | 200 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | -2.56 | -2.56 | [-2.56, -1.28] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 1.0 / 4, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -41.03 | -41.03 | [-41.03, -38.46] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 1.0 / 4, arrival | 200 | I1 | 6 | EDF-drop-530@1 | EDF-drop-530@1 | -1.28 | -1.28 | [-1.28, +0.00] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 1.0 / 4, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | -3.85 | -3.85 | [-3.85, +0.00] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 1.0 / 4, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@1 | -1.28 | -1.28 | [-1.28, +0.00] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 1.0 / 4, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@1 | -1.28 | -1.28 | [-1.28, +0.00] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 1.0 / 4, arrival | 100 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@1 | -9.52 | -9.52 | [-9.52, -7.14] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 1.0 / 4, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -54.76 | -54.76 | [-54.76, -52.38] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 1.0 / 4, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | -2.38 | -2.38 | [-2.38, +0.00] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 1.0 / 4, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | -2.38 | -2.38 | [-2.38, +0.00] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 1.0 / 4, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -2.38 | -2.38 | [-2.38, +0.00] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 1.0 / 4, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -2.38 | -2.38 | [-2.38, +0.00] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 1.0 / 1, arrival | 200 | I0 | 6 | EXP-rule-2@2 | EXP-rule-2@2 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 1.0 / 1, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 1.0 / 1, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 1.0 / 1, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 1.0 / 1, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 1.0 / 1, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 1.0 / 1, arrival | 100 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@0.5 | +0.00 | +0.00 | [-2.38, +2.38] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 1.0 / 1, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@2 | LEND-RR-fixed-priority-0@2 | -30.95 | -30.95 | [-33.33, -28.57] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 1.0 / 1, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | [-2.38, +2.38] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 1.0 / 1, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | [-2.38, +2.38] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 1.0 / 1, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | [-2.38, +2.38] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 1.0 / 1, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | [-2.38, +2.38] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 1.0 / 1, release | 200 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@2 | +0.00 | -3.85 | [-5.13, -2.56] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 1.0 / 1, release | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 1.0 / 1, release | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 1.0 / 1, release | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 1.0 / 1, release | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 1.0 / 1, release | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 1.0 / 1, release | 100 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@2 | +0.00 | +0.00 | [-2.38, +2.38] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 1.0 / 1, release | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +0.00 | +0.00 | [-2.38, +2.38] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 1.0 / 1, release | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | [-2.38, +2.38] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 1.0 / 1, release | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | [-2.38, +2.38] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 1.0 / 1, release | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | [-2.38, +2.38] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 1.0 / 1, release | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | [-2.38, +2.38] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 1.0 / 4, release | 200 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | -1.28 | -1.28 | [-1.28, +0.00] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 1.0 / 4, release | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@4 | -19.23 | -19.23 | [-19.23, -17.95] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 1.0 / 4, release | 200 | I1 | 6 | EDF-drop-530@1 | EDF-drop-530@1 | -1.28 | -1.28 | [-1.28, +0.00] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 1.0 / 4, release | 200 | I2 | 6 | PLAN-MPC-mean-delay2@1 | PLAN-MPC-mean-delay2@1 | -3.85 | -3.85 | [-3.85, +0.00] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 1.0 / 4, release | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@1 | -1.28 | -1.28 | [-1.28, +0.00] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 1.0 / 4, release | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@1 | -1.28 | -1.28 | [-1.28, +0.00] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 1.0 / 4, release | 100 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | -2.38 | -2.38 | [-2.38, +0.00] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 1.0 / 4, release | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@4 | -21.43 | -21.43 | [-21.43, -19.05] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 1.0 / 4, release | 100 | I1 | 6 | EDF-drop-530@1 | EDF-drop-530@1 | -2.38 | -2.38 | [-2.38, +0.00] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 1.0 / 4, release | 100 | I2 | 6 | PLAN-MPC-mean-delay2@1 | PLAN-MPC-mean-delay2@1 | -4.76 | -4.76 | [-4.76, +0.00] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 1.0 / 4, release | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@1 | -2.38 | -2.38 | [-2.38, +0.00] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 1.0 / 4, release | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@1 | -2.38 | -2.38 | [-2.38, +0.00] |
| urban_macro_vr_g3 G4 long-hold, 1.1 / 4, release | 200 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | +1.04 | +1.04 | [+0.00, +2.08] |
| urban_macro_vr_g3 G4 long-hold, 1.1 / 4, release | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@4 | -6.25 | -6.25 | [-7.29, -5.21] |
| urban_macro_vr_g3 G4 long-hold, 1.1 / 4, release | 200 | I1 | 6 | EDF-drop-530@1 | EDF-drop-530@8 | -1.04 | -1.04 | [-2.08, +1.04] |
| urban_macro_vr_g3 G4 long-hold, 1.1 / 4, release | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@2 | -2.08 | -2.08 | [-5.21, +3.12] |
| urban_macro_vr_g3 G4 long-hold, 1.1 / 4, release | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@8 | -1.04 | -1.04 | [-2.08, +1.04] |
| urban_macro_vr_g3 G4 long-hold, 1.1 / 4, release | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@8 | -1.04 | -1.04 | [-2.08, +1.04] |
| urban_macro_vr_g3 G4 long-hold, 1.1 / 4, release | 100 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | +1.67 | +1.67 | [+0.00, +3.33] |
| urban_macro_vr_g3 G4 long-hold, 1.1 / 4, release | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@4 | -10.00 | -10.00 | [-11.67, -8.33] |
| urban_macro_vr_g3 G4 long-hold, 1.1 / 4, release | 100 | I1 | 6 | EDF-drop-530@1 | EDF-drop-530@8 | -1.67 | -1.67 | [-3.33, +1.67] |
| urban_macro_vr_g3 G4 long-hold, 1.1 / 4, release | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@2 | -3.33 | -3.33 | [-6.67, +1.67] |
| urban_macro_vr_g3 G4 long-hold, 1.1 / 4, release | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@8 | -1.67 | -1.67 | [-3.33, +1.67] |
| urban_macro_vr_g3 G4 long-hold, 1.1 / 4, release | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@8 | -1.67 | -1.67 | [-3.33, +1.67] |
| urban_macro_vr_g3 G4 long-hold, 1.1 / 4, arrival | 200 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | -5.21 | -5.21 | [-6.25, -4.17] |
| urban_macro_vr_g3 G4 long-hold, 1.1 / 4, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -12.50 | -12.50 | [-18.75, +0.00] |
| urban_macro_vr_g3 G4 long-hold, 1.1 / 4, arrival | 200 | I1 | 6 | EDF-drop-530@1 | EDF-drop-530@1 | +0.00 | +0.00 | [-1.04, +1.04] |
| urban_macro_vr_g3 G4 long-hold, 1.1 / 4, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +1.04 | +1.04 | [+0.00, +2.08] |
| urban_macro_vr_g3 G4 long-hold, 1.1 / 4, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@1 | +0.00 | +0.00 | [-1.04, +1.04] |
| urban_macro_vr_g3 G4 long-hold, 1.1 / 4, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@1 | +0.00 | +0.00 | [-1.04, +1.04] |
| urban_macro_vr_g3 G4 long-hold, 1.1 / 4, arrival | 100 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@4 | -10.00 | -13.33 | [-13.33, -11.67] |
| urban_macro_vr_g3 G4 long-hold, 1.1 / 4, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@4 | -20.00 | -23.33 | [-30.00, -21.67] |
| urban_macro_vr_g3 G4 long-hold, 1.1 / 4, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +1.67 | +1.67 | [+0.00, +3.33] |
| urban_macro_vr_g3 G4 long-hold, 1.1 / 4, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +1.67 | +1.67 | [+0.00, +3.33] |
| urban_macro_vr_g3 G4 long-hold, 1.1 / 4, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +1.67 | +1.67 | [+0.00, +3.33] |
| urban_macro_vr_g3 G4 long-hold, 1.1 / 4, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +1.67 | +1.67 | [+0.00, +3.33] |
| urban_macro_vr_g3 G4 long-hold-240, 0.7 / 4, arrival | 200 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | +0.00 | +0.00 | [-6.25, +1.04] |
| urban_macro_vr_g3 G4 long-hold-240, 0.7 / 4, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@4 | -3.12 | -4.17 | [-10.42, -3.12] |
| urban_macro_vr_g3 G4 long-hold-240, 0.7 / 4, arrival | 200 | I1 | 6 | EDF-drop-530@8 | EDF-drop-530@8 | +6.25 | +6.25 | [+0.00, +7.29] |
| urban_macro_vr_g3 G4 long-hold-240, 0.7 / 4, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@1 | +3.12 | -1.04 | [-7.29, +0.00] |
| urban_macro_vr_g3 G4 long-hold-240, 0.7 / 4, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@8 | E/delay-path-difference/EDF-drop-530@8 | +6.25 | +6.25 | [+0.00, +7.29] |
| urban_macro_vr_g3 G4 long-hold-240, 0.7 / 4, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@8 | E/delay-path-difference/EDF-drop-530@8 | +6.25 | +6.25 | [+0.00, +7.29] |
| urban_macro_vr_g3 G4 long-hold-240, 0.7 / 4, arrival | 100 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | +0.00 | +0.00 | [-10.00, +1.67] |
| urban_macro_vr_g3 G4 long-hold-240, 0.7 / 4, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@4 | -5.00 | -6.67 | [-16.67, -5.00] |
| urban_macro_vr_g3 G4 long-hold-240, 0.7 / 4, arrival | 100 | I1 | 6 | EDF-drop-530@8 | EDF-drop-530@8 | +10.00 | +10.00 | [+0.00, +11.67] |
| urban_macro_vr_g3 G4 long-hold-240, 0.7 / 4, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@1 | +5.00 | +1.67 | [-8.33, +3.33] |
| urban_macro_vr_g3 G4 long-hold-240, 0.7 / 4, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@8 | E/delay-path-difference/EDF-drop-530@8 | +10.00 | +10.00 | [+0.00, +11.67] |
| urban_macro_vr_g3 G4 long-hold-240, 0.7 / 4, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@8 | E/delay-path-difference/EDF-drop-530@8 | +10.00 | +10.00 | [+0.00, +11.67] |
| urban_macro_vr_g3 G4 nominal, 0.9 / 1, arrival | 200 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@1 | +0.00 | +0.00 | [-2.53, +1.27] |
| urban_macro_vr_g3 G4 nominal, 0.9 / 1, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -1.27 | -1.27 | [-3.80, +0.00] |
| urban_macro_vr_g3 G4 nominal, 0.9 / 1, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +1.27 | +1.27 | [-1.27, +2.53] |
| urban_macro_vr_g3 G4 nominal, 0.9 / 1, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +1.27 | +1.27 | [-1.27, +2.53] |
| urban_macro_vr_g3 G4 nominal, 0.9 / 1, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +1.27 | +1.27 | [-1.27, +2.53] |
| urban_macro_vr_g3 G4 nominal, 0.9 / 1, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +1.27 | +1.27 | [-1.27, +2.53] |
| urban_macro_vr_g3 G4 nominal, 0.9 / 1, arrival | 100 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@0.5 | -2.33 | -2.33 | [-6.98, +0.00] |
| urban_macro_vr_g3 G4 nominal, 0.9 / 1, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@2 | LEND-RR-fixed-priority-0@2 | -25.58 | -25.58 | [-30.23, -23.26] |
| urban_macro_vr_g3 G4 nominal, 0.9 / 1, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +2.33 | +2.33 | [-2.33, +4.65] |
| urban_macro_vr_g3 G4 nominal, 0.9 / 1, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +2.33 | +2.33 | [-2.33, +4.65] |
| urban_macro_vr_g3 G4 nominal, 0.9 / 1, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +2.33 | +2.33 | [-2.33, +4.65] |
| urban_macro_vr_g3 G4 nominal, 0.9 / 1, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +2.33 | +2.33 | [-2.33, +4.65] |
| urban_macro_vr_g3 G4 nominal, 0.9 / 1, release | 200 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@1 | +0.00 | +0.00 | [-1.27, +1.27] |
| urban_macro_vr_g3 G4 nominal, 0.9 / 1, release | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -1.27 | -1.27 | [-2.53, +0.00] |
| urban_macro_vr_g3 G4 nominal, 0.9 / 1, release | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | [-1.27, +1.27] |
| urban_macro_vr_g3 G4 nominal, 0.9 / 1, release | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | [-1.27, +1.27] |
| urban_macro_vr_g3 G4 nominal, 0.9 / 1, release | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | [-1.27, +1.27] |
| urban_macro_vr_g3 G4 nominal, 0.9 / 1, release | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | [-1.27, +1.27] |
| urban_macro_vr_g3 G4 nominal, 0.9 / 1, release | 100 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@1 | +0.00 | +0.00 | [-2.33, +2.33] |
| urban_macro_vr_g3 G4 nominal, 0.9 / 1, release | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -2.33 | -2.33 | [-4.65, +0.00] |
| urban_macro_vr_g3 G4 nominal, 0.9 / 1, release | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | [-2.33, +2.33] |
| urban_macro_vr_g3 G4 nominal, 0.9 / 1, release | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | [-2.33, +2.33] |
| urban_macro_vr_g3 G4 nominal, 0.9 / 1, release | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | [-2.33, +2.33] |
| urban_macro_vr_g3 G4 nominal, 0.9 / 1, release | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | [-2.33, +2.33] |
| urban_macro_vr_g3 G4 long-hold-240, 0.7 / 4, release | 200 | I0 | 6 | EXP-rule-2@8 | EXP-rule-2@8 | +0.00 | +0.00 | [-1.04, +1.04] |
| urban_macro_vr_g3 G4 long-hold-240, 0.7 / 4, release | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@4 | -4.17 | -5.21 | [-6.25, -4.17] |
| urban_macro_vr_g3 G4 long-hold-240, 0.7 / 4, release | 200 | I1 | 6 | EDF-drop-530@8 | EDF-drop-530@8 | +0.00 | +0.00 | [-1.04, +1.04] |
| urban_macro_vr_g3 G4 long-hold-240, 0.7 / 4, release | 200 | I2 | 6 | PLAN-MPC-mean-delay2@1 | PLAN-MPC-mean-delay2@1 | -1.04 | -1.04 | [-2.08, +0.00] |
| urban_macro_vr_g3 G4 long-hold-240, 0.7 / 4, release | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@8 | E/delay-path-difference/EDF-drop-530@8 | +0.00 | +0.00 | [-1.04, +1.04] |
| urban_macro_vr_g3 G4 long-hold-240, 0.7 / 4, release | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@8 | E/delay-path-difference/EDF-drop-530@8 | +0.00 | +0.00 | [-1.04, +1.04] |
| urban_macro_vr_g3 G4 long-hold-240, 0.7 / 4, release | 100 | I0 | 6 | EXP-rule-2@8 | EXP-rule-2@8 | +0.00 | +0.00 | [-1.67, +1.67] |
| urban_macro_vr_g3 G4 long-hold-240, 0.7 / 4, release | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -6.67 | -6.67 | [-8.33, -5.00] |
| urban_macro_vr_g3 G4 long-hold-240, 0.7 / 4, release | 100 | I1 | 6 | EDF-drop-530@8 | EDF-drop-530@8 | +0.00 | +0.00 | [-1.67, +1.67] |
| urban_macro_vr_g3 G4 long-hold-240, 0.7 / 4, release | 100 | I2 | 6 | PLAN-MPC-mean-delay2@1 | PLAN-MPC-mean-delay2@1 | -1.67 | -1.67 | [-3.33, +0.00] |
| urban_macro_vr_g3 G4 long-hold-240, 0.7 / 4, release | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@8 | E/delay-path-difference/EDF-drop-530@8 | +0.00 | +0.00 | [-1.67, +1.67] |
| urban_macro_vr_g3 G4 long-hold-240, 0.7 / 4, release | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@8 | E/delay-path-difference/EDF-drop-530@8 | +0.00 | +0.00 | [-1.67, +1.67] |
| urban_macro_vr_g3 G5 g5_intra_ratio=2, 1.1 / 1, arrival | 200 | I0 | 6 | EXP-rule-2@2 | EXP-rule-2@2 | -1.28 | -1.28 | [-1.28, +0.00] |
| urban_macro_vr_g3 G5 g5_intra_ratio=2, 1.1 / 1, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -2.56 | -2.56 | [-2.56, -1.28] |
| urban_macro_vr_g3 G5 g5_intra_ratio=2, 1.1 / 1, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | -1.28 | -1.28 | [-1.28, +0.00] |
| urban_macro_vr_g3 G5 g5_intra_ratio=2, 1.1 / 1, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | -1.28 | -1.28 | [-1.28, +0.00] |
| urban_macro_vr_g3 G5 g5_intra_ratio=2, 1.1 / 1, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -1.28 | -1.28 | [-1.28, +0.00] |
| urban_macro_vr_g3 G5 g5_intra_ratio=2, 1.1 / 1, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -1.28 | -1.28 | [-1.28, +0.00] |
| urban_macro_vr_g3 G5 g5_intra_ratio=2, 1.1 / 1, arrival | 100 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@1 | -4.76 | -9.52 | [-9.52, -7.14] |
| urban_macro_vr_g3 G5 g5_intra_ratio=2, 1.1 / 1, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@4 | LEND-RR-fixed-priority-0@4 | -16.67 | -16.67 | [-16.67, -14.29] |
| urban_macro_vr_g3 G5 g5_intra_ratio=2, 1.1 / 1, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | -2.38 | -2.38 | [-2.38, +0.00] |
| urban_macro_vr_g3 G5 g5_intra_ratio=2, 1.1 / 1, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | -2.38 | -2.38 | [-2.38, +0.00] |
| urban_macro_vr_g3 G5 g5_intra_ratio=2, 1.1 / 1, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -2.38 | -2.38 | [-2.38, +0.00] |
| urban_macro_vr_g3 G5 g5_intra_ratio=2, 1.1 / 1, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -2.38 | -2.38 | [-2.38, +0.00] |
| urban_macro_vr_g3 G5 g5_intra_ratio=3, 1.1 / 4, arrival | 200 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | -1.28 | -1.28 | [-1.28, +0.00] |
| urban_macro_vr_g3 G5 g5_intra_ratio=3, 1.1 / 4, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -6.41 | -6.41 | [-7.69, +10.26] |
| urban_macro_vr_g3 G5 g5_intra_ratio=3, 1.1 / 4, arrival | 200 | I1 | 6 | EDF-drop-530@1 | EDF-drop-530@1 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_macro_vr_g3 G5 g5_intra_ratio=3, 1.1 / 4, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | -1.28 | -1.28 | [-1.28, +0.00] |
| urban_macro_vr_g3 G5 g5_intra_ratio=3, 1.1 / 4, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@1 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_macro_vr_g3 G5 g5_intra_ratio=3, 1.1 / 4, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@1 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_macro_vr_g3 G5 g5_intra_ratio=3, 1.1 / 4, arrival | 100 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@1 | -4.76 | -4.76 | [-4.76, -2.38] |
| urban_macro_vr_g3 G5 g5_intra_ratio=3, 1.1 / 4, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -11.90 | -11.90 | [-11.90, +2.38] |
| urban_macro_vr_g3 G5 g5_intra_ratio=3, 1.1 / 4, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | -2.38 | -2.38 | [-2.38, +0.00] |
| urban_macro_vr_g3 G5 g5_intra_ratio=3, 1.1 / 4, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | -2.38 | -2.38 | [-2.38, +0.00] |
| urban_macro_vr_g3 G5 g5_intra_ratio=3, 1.1 / 4, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -2.38 | -2.38 | [-2.38, +0.00] |
| urban_macro_vr_g3 G5 g5_intra_ratio=3, 1.1 / 4, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -2.38 | -2.38 | [-2.38, +0.00] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 0.7 / 1, arrival | 200 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@1 | -6.41 | -6.41 | [-7.69, -3.85] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 0.7 / 1, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -16.67 | -16.67 | [-17.95, -14.10] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 0.7 / 1, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | -2.56 | -2.56 | [-3.85, +0.00] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 0.7 / 1, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | -3.85 | -3.85 | [-5.13, -1.28] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 0.7 / 1, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -2.56 | -2.56 | [-3.85, +0.00] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 0.7 / 1, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -2.56 | -2.56 | [-3.85, +0.00] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 0.7 / 1, arrival | 100 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@1 | -11.90 | -11.90 | [-14.29, -7.14] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 0.7 / 1, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -26.19 | -26.19 | [-28.57, -21.43] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 0.7 / 1, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | -4.76 | -4.76 | [-7.14, +0.00] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 0.7 / 1, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | -7.14 | -7.14 | [-9.52, -2.38] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 0.7 / 1, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -4.76 | -4.76 | [-7.14, +0.00] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 0.7 / 1, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -4.76 | -4.76 | [-7.14, +0.00] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 0.7 / 4, arrival | 200 | I0 | 6 | EXP-rule-2@2 | EXP-rule-2@4 | -2.56 | -5.13 | [-5.13, -3.85] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 0.7 / 4, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@4 | -11.54 | -10.26 | [-11.54, -8.97] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 0.7 / 4, arrival | 200 | I1 | 6 | EDF-drop-530@1 | EDF-drop-530@1 | +1.28 | +1.28 | [-1.28, +2.56] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 0.7 / 4, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@2 | PLAN-MPC-mean-delay2@2 | +2.56 | +2.56 | [-2.56, +3.85] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 0.7 / 4, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@1 | +1.28 | +1.28 | [-1.28, +2.56] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 0.7 / 4, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@1 | +1.28 | +1.28 | [-1.28, +2.56] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 0.7 / 4, arrival | 100 | I0 | 6 | EXP-rule-2@2 | EXP-rule-2@2 | -7.14 | -7.14 | [-7.14, -4.76] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 0.7 / 4, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@4 | -23.81 | -21.43 | [-21.43, -19.05] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 0.7 / 4, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | -2.38 | -2.38 | [-4.76, +0.00] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 0.7 / 4, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | -2.38 | -2.38 | [-4.76, +2.38] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 0.7 / 4, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -2.38 | -2.38 | [-4.76, +0.00] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 0.7 / 4, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -2.38 | -2.38 | [-4.76, +0.00] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 0.7 / 4, release | 200 | I0 | 6 | EXP-rule-2@8 | EXP-rule-2@8 | +2.56 | +2.56 | [+1.28, +2.56] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 0.7 / 4, release | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@4 | +12.82 | +12.82 | [+11.54, +12.82] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 0.7 / 4, release | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@1 | +6.41 | +2.56 | [+1.28, +2.56] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 0.7 / 4, release | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@1 | +8.97 | +6.41 | [+5.13, +6.41] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 0.7 / 4, release | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@1 | +6.41 | +2.56 | [+1.28, +2.56] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 0.7 / 4, release | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@1 | +6.41 | +2.56 | [+1.28, +2.56] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 0.7 / 4, release | 100 | I0 | 6 | EXP-rule-2@8 | EXP-rule-2@8 | +4.76 | +4.76 | [+2.38, +4.76] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 0.7 / 4, release | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@4 | +16.67 | +14.29 | [+11.90, +14.29] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 0.7 / 4, release | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@1 | +2.38 | +2.38 | [+0.00, +2.38] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 0.7 / 4, release | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@1 | +4.76 | +2.38 | [+0.00, +2.38] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 0.7 / 4, release | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@1 | +2.38 | +2.38 | [+0.00, +2.38] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 0.7 / 4, release | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@1 | +2.38 | +2.38 | [+0.00, +2.38] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 0.7 / 1, release | 200 | I0 | 6 | EXP-rule-2@2 | EXP-rule-2@2 | +1.28 | +1.28 | [+0.00, +1.28] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 0.7 / 1, release | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +11.54 | +11.54 | [+10.26, +11.54] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 0.7 / 1, release | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +2.56 | +2.56 | [+1.28, +2.56] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 0.7 / 1, release | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +3.85 | +3.85 | [+2.56, +3.85] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 0.7 / 1, release | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +2.56 | +2.56 | [+1.28, +2.56] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 0.7 / 1, release | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +2.56 | +2.56 | [+1.28, +2.56] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 0.7 / 1, release | 100 | I0 | 6 | EXP-rule-2@2 | EXP-rule-2@2 | +2.38 | +2.38 | [+0.00, +2.38] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 0.7 / 1, release | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +4.76 | +4.76 | [+2.38, +4.76] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 0.7 / 1, release | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +2.38 | +2.38 | [+0.00, +2.38] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 0.7 / 1, release | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +2.38 | +2.38 | [+0.00, +2.38] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 0.7 / 1, release | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +2.38 | +2.38 | [+0.00, +2.38] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 0.7 / 1, release | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +2.38 | +2.38 | [+0.00, +2.38] |
| urban_micro_cg_g1 G1 max-gap, 1.1 / 1, arrival | 200 | I0 | 6 | EXP-rule-2@2 | EXP-rule-2@2 | +1.28 | +1.28 | [+1.28, +3.85] |
| urban_micro_cg_g1 G1 max-gap, 1.1 / 1, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -12.82 | -12.82 | [-12.82, -10.26] |
| urban_micro_cg_g1 G1 max-gap, 1.1 / 1, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | -2.56 | -2.56 | [-2.56, +0.00] |
| urban_micro_cg_g1 G1 max-gap, 1.1 / 1, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | -2.56 | -2.56 | [-2.56, +0.00] |
| urban_micro_cg_g1 G1 max-gap, 1.1 / 1, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/pace-2x/EDF-drop-530@0.5 | -1.28 | -2.56 | [-2.56, +0.00] |
| urban_micro_cg_g1 G1 max-gap, 1.1 / 1, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/pace-2x/EDF-drop-530@0.5 | -1.28 | -2.56 | [-2.56, +0.00] |
| urban_micro_cg_g1 G1 max-gap, 1.1 / 1, arrival | 100 | I0 | 6 | EXP-rule-2@2 | EXP-rule-2@2 | +2.38 | +2.38 | +2.38 |
| urban_micro_cg_g1 G1 max-gap, 1.1 / 1, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -11.90 | -11.90 | -11.90 |
| urban_micro_cg_g1 G1 max-gap, 1.1 / 1, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G1 max-gap, 1.1 / 1, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G1 max-gap, 1.1 / 1, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/pace-2x/EDF-drop-530@0.5 | +2.38 | +0.00 | +0.00 |
| urban_micro_cg_g1 G1 max-gap, 1.1 / 1, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/pace-2x/EDF-drop-530@0.5 | +2.38 | +0.00 | +0.00 |
| urban_micro_cg_g1 G1 nominal, 1.0 / 4, arrival | 200 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | +3.85 | +3.85 | +3.85 |
| urban_micro_cg_g1 G1 nominal, 1.0 / 4, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +2.56 | +2.56 | +2.56 |
| urban_micro_cg_g1 G1 nominal, 1.0 / 4, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | -2.56 | -2.56 | [-14.10, +10.26] |
| urban_micro_cg_g1 G1 nominal, 1.0 / 4, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@1 | PLAN-MPC-mean-delay2@1 | -2.56 | -2.56 | [-6.41, +2.56] |
| urban_micro_cg_g1 G1 nominal, 1.0 / 4, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -2.56 | -2.56 | [-14.10, +10.26] |
| urban_micro_cg_g1 G1 nominal, 1.0 / 4, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -2.56 | -2.56 | [-14.10, +10.26] |
| urban_micro_cg_g1 G1 nominal, 1.0 / 4, arrival | 100 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | +4.76 | +4.76 | +4.76 |
| urban_micro_cg_g1 G1 nominal, 1.0 / 4, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G1 nominal, 1.0 / 4, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | [-14.29, +14.29] |
| urban_micro_cg_g1 G1 nominal, 1.0 / 4, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | -2.38 | -2.38 | [-9.52, +4.76] |
| urban_micro_cg_g1 G1 nominal, 1.0 / 4, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | [-14.29, +14.29] |
| urban_micro_cg_g1 G1 nominal, 1.0 / 4, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | [-14.29, +14.29] |
| urban_micro_cg_g1 G2 g2_overlap_ms=20, 0.7 / 1, arrival | 200 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@2 | +6.41 | +6.41 | +6.41 |
| urban_micro_cg_g1 G2 g2_overlap_ms=20, 0.7 / 1, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +7.69 | +7.69 | +7.69 |
| urban_micro_cg_g1 G2 g2_overlap_ms=20, 0.7 / 1, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +1.28 | +1.28 | +1.28 |
| urban_micro_cg_g1 G2 g2_overlap_ms=20, 0.7 / 1, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +1.28 | +1.28 | +1.28 |
| urban_micro_cg_g1 G2 g2_overlap_ms=20, 0.7 / 1, arrival | 200 | E | 6 | E/dedup/EDF-drop-530@0.5 | E/dedup/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G2 g2_overlap_ms=20, 0.7 / 1, arrival | 200 | all | 6 | E/dedup/EDF-drop-530@0.5 | E/dedup/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G2 g2_overlap_ms=20, 0.7 / 1, arrival | 100 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@2 | +11.90 | +11.90 | +11.90 |
| urban_micro_cg_g1 G2 g2_overlap_ms=20, 0.7 / 1, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@4 | LEND-RR-fixed-priority-0@4 | +7.14 | +7.14 | +7.14 |
| urban_micro_cg_g1 G2 g2_overlap_ms=20, 0.7 / 1, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +2.38 | +2.38 | +2.38 |
| urban_micro_cg_g1 G2 g2_overlap_ms=20, 0.7 / 1, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +2.38 | +2.38 | +2.38 |
| urban_micro_cg_g1 G2 g2_overlap_ms=20, 0.7 / 1, arrival | 100 | E | 6 | E/dedup/EDF-drop-530@0.5 | E/dedup/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G2 g2_overlap_ms=20, 0.7 / 1, arrival | 100 | all | 6 | E/dedup/EDF-drop-530@0.5 | E/dedup/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G2 g2_overlap_ms=5, 1.1 / 4, arrival | 200 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | +1.28 | +1.28 | +1.28 |
| urban_micro_cg_g1 G2 g2_overlap_ms=5, 1.1 / 4, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G2 g2_overlap_ms=5, 1.1 / 4, arrival | 200 | I1 | 6 | EDF-drop-530@4 | EDF-drop-530@4 | +1.28 | +1.28 | +1.28 |
| urban_micro_cg_g1 G2 g2_overlap_ms=5, 1.1 / 4, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@4 | PLAN-MPC-mean-delay2@4 | +1.28 | +1.28 | +1.28 |
| urban_micro_cg_g1 G2 g2_overlap_ms=5, 1.1 / 4, arrival | 200 | E | 6 | E/dedup/EDF-drop-530@4 | E/dedup/EDF-drop-530@4 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G2 g2_overlap_ms=5, 1.1 / 4, arrival | 200 | all | 6 | E/dedup/EDF-drop-530@4 | E/dedup/EDF-drop-530@4 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G2 g2_overlap_ms=5, 1.1 / 4, arrival | 100 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | +2.38 | +2.38 | +2.38 |
| urban_micro_cg_g1 G2 g2_overlap_ms=5, 1.1 / 4, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G2 g2_overlap_ms=5, 1.1 / 4, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +2.38 | +2.38 | +2.38 |
| urban_micro_cg_g1 G2 g2_overlap_ms=5, 1.1 / 4, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +2.38 | +2.38 | +2.38 |
| urban_micro_cg_g1 G2 g2_overlap_ms=5, 1.1 / 4, arrival | 100 | E | 6 | E/dedup/EDF-drop-530@0.5 | E/dedup/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G2 g2_overlap_ms=5, 1.1 / 4, arrival | 100 | all | 6 | E/dedup/EDF-drop-530@0.5 | E/dedup/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=159, 0.9 / 1, release | 200 | I0 | 6 | EXP-rule-2@2 | EXP-rule-2@2 | -1.28 | -1.28 | [-2.56, +0.00] |
| urban_micro_cg_g1 G3 g3_break_ms=159, 0.9 / 1, release | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -2.56 | -2.56 | [-3.85, -1.28] |
| urban_micro_cg_g1 G3 g3_break_ms=159, 0.9 / 1, release | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_micro_cg_g1 G3 g3_break_ms=159, 0.9 / 1, release | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_micro_cg_g1 G3 g3_break_ms=159, 0.9 / 1, release | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_micro_cg_g1 G3 g3_break_ms=159, 0.9 / 1, release | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_micro_cg_g1 G3 g3_break_ms=159, 0.9 / 1, release | 100 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@1 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=159, 0.9 / 1, release | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=159, 0.9 / 1, release | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=159, 0.9 / 1, release | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=159, 0.9 / 1, release | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=159, 0.9 / 1, release | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=159, 0.9 / 1, arrival | 200 | I0 | 6 | EXP-rule-2@2 | EXP-rule-2@2 | -1.28 | -1.28 | -1.28 |
| urban_micro_cg_g1 G3 g3_break_ms=159, 0.9 / 1, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -2.56 | -2.56 | -2.56 |
| urban_micro_cg_g1 G3 g3_break_ms=159, 0.9 / 1, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=159, 0.9 / 1, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=159, 0.9 / 1, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=159, 0.9 / 1, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=159, 0.9 / 1, arrival | 100 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@1 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=159, 0.9 / 1, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=159, 0.9 / 1, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=159, 0.9 / 1, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=159, 0.9 / 1, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=159, 0.9 / 1, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=7, 0.7 / 4, release | 200 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_micro_cg_g1 G3 g3_break_ms=7, 0.7 / 4, release | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_micro_cg_g1 G3 g3_break_ms=7, 0.7 / 4, release | 200 | I1 | 6 | EDF-drop-530@8 | EDF-drop-530@8 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_micro_cg_g1 G3 g3_break_ms=7, 0.7 / 4, release | 200 | I2 | 6 | PLAN-MPC-mean-delay2@1 | PLAN-MPC-mean-delay2@1 | +0.00 | +0.00 | [-3.85, +3.85] |
| urban_micro_cg_g1 G3 g3_break_ms=7, 0.7 / 4, release | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@8 | E/delay-path-difference/EDF-drop-530@8 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_micro_cg_g1 G3 g3_break_ms=7, 0.7 / 4, release | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@8 | E/delay-path-difference/EDF-drop-530@8 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_micro_cg_g1 G3 g3_break_ms=7, 0.7 / 4, release | 100 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=7, 0.7 / 4, release | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=7, 0.7 / 4, release | 100 | I1 | 6 | EDF-drop-530@8 | EDF-drop-530@8 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=7, 0.7 / 4, release | 100 | I2 | 6 | PLAN-MPC-mean-delay2@1 | PLAN-MPC-mean-delay2@1 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=7, 0.7 / 4, release | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@8 | E/delay-path-difference/EDF-drop-530@8 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=7, 0.7 / 4, release | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@8 | E/delay-path-difference/EDF-drop-530@8 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=7, 0.7 / 4, arrival | 200 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=7, 0.7 / 4, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=7, 0.7 / 4, arrival | 200 | I1 | 6 | EDF-drop-530@4 | EDF-drop-530@4 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=7, 0.7 / 4, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@2 | PLAN-MPC-mean-delay2@2 | -1.28 | -1.28 | [-3.85, +2.56] |
| urban_micro_cg_g1 G3 g3_break_ms=7, 0.7 / 4, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@4 | E/delay-path-difference/EDF-drop-530@4 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=7, 0.7 / 4, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@4 | E/delay-path-difference/EDF-drop-530@4 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=7, 0.7 / 4, arrival | 100 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=7, 0.7 / 4, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=7, 0.7 / 4, arrival | 100 | I1 | 6 | EDF-drop-530@4 | EDF-drop-530@4 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=7, 0.7 / 4, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@2 | PLAN-MPC-mean-delay2@2 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=7, 0.7 / 4, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@4 | E/delay-path-difference/EDF-drop-530@4 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=7, 0.7 / 4, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@4 | E/delay-path-difference/EDF-drop-530@4 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G4 long-hold, 1.1 / 1, arrival | 200 | I0 | 6 | EXP-rule-2@2 | EXP-rule-2@2 | +8.33 | +8.33 | [+6.25, +8.33] |
| urban_micro_cg_g1 G4 long-hold, 1.1 / 1, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +13.54 | +13.54 | [+10.42, +13.54] |
| urban_micro_cg_g1 G4 long-hold, 1.1 / 1, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +2.08 | +2.08 | [+0.00, +2.08] |
| urban_micro_cg_g1 G4 long-hold, 1.1 / 1, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +2.08 | +2.08 | [+0.00, +2.08] |
| urban_micro_cg_g1 G4 long-hold, 1.1 / 1, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +2.08 | +2.08 | [+0.00, +2.08] |
| urban_micro_cg_g1 G4 long-hold, 1.1 / 1, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +2.08 | +2.08 | [+0.00, +2.08] |
| urban_micro_cg_g1 G4 long-hold, 1.1 / 1, arrival | 100 | I0 | 6 | EXP-rule-2@2 | EXP-rule-2@2 | +13.33 | +13.33 | [+10.00, +13.33] |
| urban_micro_cg_g1 G4 long-hold, 1.1 / 1, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +21.67 | +21.67 | [+16.67, +21.67] |
| urban_micro_cg_g1 G4 long-hold, 1.1 / 1, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +3.33 | +3.33 | [+0.00, +3.33] |
| urban_micro_cg_g1 G4 long-hold, 1.1 / 1, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +3.33 | +3.33 | [+0.00, +3.33] |
| urban_micro_cg_g1 G4 long-hold, 1.1 / 1, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +3.33 | +3.33 | [+0.00, +3.33] |
| urban_micro_cg_g1 G4 long-hold, 1.1 / 1, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +3.33 | +3.33 | [+0.00, +3.33] |
| urban_micro_cg_g1 G4 long-hold, 1.1 / 1, release | 200 | I0 | 6 | EXP-rule-2@2 | EXP-rule-2@2 | +4.17 | +4.17 | [+3.12, +5.21] |
| urban_micro_cg_g1 G4 long-hold, 1.1 / 1, release | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +5.21 | +5.21 | [+4.17, +6.25] |
| urban_micro_cg_g1 G4 long-hold, 1.1 / 1, release | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | [-1.04, +1.04] |
| urban_micro_cg_g1 G4 long-hold, 1.1 / 1, release | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | [-1.04, +1.04] |
| urban_micro_cg_g1 G4 long-hold, 1.1 / 1, release | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | [-1.04, +1.04] |
| urban_micro_cg_g1 G4 long-hold, 1.1 / 1, release | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | [-1.04, +1.04] |
| urban_micro_cg_g1 G4 long-hold, 1.1 / 1, release | 100 | I0 | 6 | EXP-rule-2@2 | EXP-rule-2@2 | +6.67 | +6.67 | +6.67 |
| urban_micro_cg_g1 G4 long-hold, 1.1 / 1, release | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +8.33 | +8.33 | +8.33 |
| urban_micro_cg_g1 G4 long-hold, 1.1 / 1, release | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G4 long-hold, 1.1 / 1, release | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G4 long-hold, 1.1 / 1, release | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G4 long-hold, 1.1 / 1, release | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G4 nominal, 1.1 / 4, release | 200 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | +0.00 | +0.00 | [-1.27, +1.27] |
| urban_micro_cg_g1 G4 nominal, 1.1 / 4, release | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +1.27 | +1.27 | [+0.00, +2.53] |
| urban_micro_cg_g1 G4 nominal, 1.1 / 4, release | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | [-1.27, +1.27] |
| urban_micro_cg_g1 G4 nominal, 1.1 / 4, release | 200 | I2 | 6 | PLAN-MPC-mean-delay2@8 | PLAN-MPC-mean-delay2@8 | +0.00 | +0.00 | [-1.27, +1.27] |
| urban_micro_cg_g1 G4 nominal, 1.1 / 4, release | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | [-1.27, +1.27] |
| urban_micro_cg_g1 G4 nominal, 1.1 / 4, release | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | [-1.27, +1.27] |
| urban_micro_cg_g1 G4 nominal, 1.1 / 4, release | 100 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G4 nominal, 1.1 / 4, release | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +2.33 | +2.33 | +2.33 |
| urban_micro_cg_g1 G4 nominal, 1.1 / 4, release | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G4 nominal, 1.1 / 4, release | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G4 nominal, 1.1 / 4, release | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G4 nominal, 1.1 / 4, release | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G4 nominal, 1.1 / 4, arrival | 200 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G4 nominal, 1.1 / 4, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +1.27 | +1.27 | +1.27 |
| urban_micro_cg_g1 G4 nominal, 1.1 / 4, arrival | 200 | I1 | 6 | EDF-drop-530@4 | EDF-drop-530@4 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G4 nominal, 1.1 / 4, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@4 | PLAN-MPC-mean-delay2@4 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G4 nominal, 1.1 / 4, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@4 | E/delay-path-difference/EDF-drop-530@4 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G4 nominal, 1.1 / 4, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@4 | E/delay-path-difference/EDF-drop-530@4 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G4 nominal, 1.1 / 4, arrival | 100 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G4 nominal, 1.1 / 4, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +2.33 | +2.33 | +2.33 |
| urban_micro_cg_g1 G4 nominal, 1.1 / 4, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G4 nominal, 1.1 / 4, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G4 nominal, 1.1 / 4, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G4 nominal, 1.1 / 4, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G5 g5_intra_ratio=3, 1.0 / 1, arrival | 200 | I0 | 6 | EXP-rule-2@2 | EXP-rule-2@2 | +1.28 | +1.28 | +1.28 |
| urban_micro_cg_g1 G5 g5_intra_ratio=3, 1.0 / 1, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +1.28 | +1.28 | +1.28 |
| urban_micro_cg_g1 G5 g5_intra_ratio=3, 1.0 / 1, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G5 g5_intra_ratio=3, 1.0 / 1, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G5 g5_intra_ratio=3, 1.0 / 1, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G5 g5_intra_ratio=3, 1.0 / 1, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G5 g5_intra_ratio=3, 1.0 / 1, arrival | 100 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@1 | +2.38 | +2.38 | +2.38 |
| urban_micro_cg_g1 G5 g5_intra_ratio=3, 1.0 / 1, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +2.38 | +2.38 | +2.38 |
| urban_micro_cg_g1 G5 g5_intra_ratio=3, 1.0 / 1, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G5 g5_intra_ratio=3, 1.0 / 1, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G5 g5_intra_ratio=3, 1.0 / 1, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G5 g5_intra_ratio=3, 1.0 / 1, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G5 g5_intra_ratio=2, 0.9 / 4, arrival | 200 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | +5.13 | +5.13 | +5.13 |
| urban_micro_cg_g1 G5 g5_intra_ratio=2, 0.9 / 4, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +1.28 | +1.28 | +1.28 |
| urban_micro_cg_g1 G5 g5_intra_ratio=2, 0.9 / 4, arrival | 200 | I1 | 6 | EDF-drop-530@4 | EDF-drop-530@4 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G5 g5_intra_ratio=2, 0.9 / 4, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@2 | PLAN-MPC-mean-delay2@2 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G5 g5_intra_ratio=2, 0.9 / 4, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@4 | E/delay-path-difference/EDF-drop-530@4 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G5 g5_intra_ratio=2, 0.9 / 4, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@4 | E/delay-path-difference/EDF-drop-530@4 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G5 g5_intra_ratio=2, 0.9 / 4, arrival | 100 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | +9.52 | +9.52 | +9.52 |
| urban_micro_cg_g1 G5 g5_intra_ratio=2, 0.9 / 4, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +2.38 | +2.38 | +2.38 |
| urban_micro_cg_g1 G5 g5_intra_ratio=2, 0.9 / 4, arrival | 100 | I1 | 6 | EDF-drop-530@4 | EDF-drop-530@4 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G5 g5_intra_ratio=2, 0.9 / 4, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@2 | PLAN-MPC-mean-delay2@2 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G5 g5_intra_ratio=2, 0.9 / 4, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@4 | E/delay-path-difference/EDF-drop-530@4 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G5 g5_intra_ratio=2, 0.9 / 4, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@4 | E/delay-path-difference/EDF-drop-530@4 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 1.0 / 4, arrival | 200 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 1.0 / 4, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +3.85 | +3.85 | +3.85 |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 1.0 / 4, arrival | 200 | I1 | 6 | EDF-drop-530@2 | EDF-drop-530@4 | -1.28 | -1.28 | [-1.28, +0.00] |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 1.0 / 4, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@2 | PLAN-MPC-mean-delay2@2 | -5.13 | -5.13 | -5.13 |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 1.0 / 4, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@2 | E/delay-path-difference/EDF-drop-530@4 | -1.28 | -1.28 | [-1.28, +0.00] |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 1.0 / 4, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@2 | E/delay-path-difference/EDF-drop-530@4 | -1.28 | -1.28 | [-1.28, +0.00] |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 1.0 / 4, arrival | 100 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 1.0 / 4, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +2.38 | +2.38 | +2.38 |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 1.0 / 4, arrival | 100 | I1 | 6 | EDF-drop-530@2 | EDF-drop-530@4 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 1.0 / 4, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@2 | PLAN-MPC-mean-delay2@2 | -4.76 | -4.76 | -4.76 |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 1.0 / 4, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@2 | E/delay-path-difference/EDF-drop-530@4 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 1.0 / 4, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@2 | E/delay-path-difference/EDF-drop-530@4 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 1.0 / 4, release | 200 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | +1.28 | +1.28 | [+0.00, +2.56] |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 1.0 / 4, release | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -5.13 | -5.13 | [-6.41, -3.85] |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 1.0 / 4, release | 200 | I1 | 6 | EDF-drop-530@1 | EDF-drop-530@4 | -2.56 | -2.56 | [-3.85, -1.28] |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 1.0 / 4, release | 200 | I2 | 6 | PLAN-MPC-mean-delay2@2 | PLAN-MPC-mean-delay2@2 | -3.85 | -3.85 | [-5.13, +1.28] |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 1.0 / 4, release | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@4 | -2.56 | -2.56 | [-3.85, -1.28] |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 1.0 / 4, release | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@4 | -2.56 | -2.56 | [-3.85, -1.28] |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 1.0 / 4, release | 100 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | -4.76 | -4.76 | -4.76 |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 1.0 / 4, release | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -9.52 | -9.52 | -9.52 |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 1.0 / 4, release | 100 | I1 | 6 | EDF-drop-530@1 | EDF-drop-530@4 | -7.14 | -7.14 | -7.14 |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 1.0 / 4, release | 100 | I2 | 6 | PLAN-MPC-mean-delay2@2 | PLAN-MPC-mean-delay2@2 | -7.14 | -7.14 | [-7.14, -2.38] |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 1.0 / 4, release | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@4 | -7.14 | -7.14 | -7.14 |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 1.0 / 4, release | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@4 | -7.14 | -7.14 | -7.14 |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 1.1 / 1, release | 200 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@2 | +10.26 | +10.26 | [+8.97, +11.54] |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 1.1 / 1, release | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +7.69 | +7.69 | [+6.41, +8.97] |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 1.1 / 1, release | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 1.1 / 1, release | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 1.1 / 1, release | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 1.1 / 1, release | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 1.1 / 1, release | 100 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@2 | +11.90 | +11.90 | +11.90 |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 1.1 / 1, release | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@4 | LEND-RR-fixed-priority-0@4 | -2.38 | -2.38 | -2.38 |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 1.1 / 1, release | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 1.1 / 1, release | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 1.1 / 1, release | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 1.1 / 1, release | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 1.1 / 1, arrival | 200 | I0 | 6 | EXP-rule-2@2 | EXP-rule-2@2 | +6.41 | +6.41 | +6.41 |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 1.1 / 1, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +7.69 | +7.69 | +7.69 |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 1.1 / 1, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 1.1 / 1, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 1.1 / 1, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 1.1 / 1, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 1.1 / 1, arrival | 100 | I0 | 6 | EXP-rule-2@2 | EXP-rule-2@2 | +9.52 | +9.52 | +9.52 |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 1.1 / 1, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +11.90 | +11.90 | +11.90 |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 1.1 / 1, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 1.1 / 1, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 1.1 / 1, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 1.1 / 1, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G1 nominal, 1.0 / 1, arrival | 200 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G1 nominal, 1.0 / 1, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@0.5 | LEND-RR-fixed-priority-0@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G1 nominal, 1.0 / 1, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G1 nominal, 1.0 / 1, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G1 nominal, 1.0 / 1, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G1 nominal, 1.0 / 1, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G1 nominal, 1.0 / 1, arrival | 100 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G1 nominal, 1.0 / 1, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@0.5 | LEND-RR-fixed-priority-0@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G1 nominal, 1.0 / 1, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G1 nominal, 1.0 / 1, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G1 nominal, 1.0 / 1, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G1 nominal, 1.0 / 1, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G1 max-gap, 1.0 / 4, arrival | 200 | I0 | 6 | EXP-rule-2@2 | EXP-rule-2@2 | -2.56 | -2.56 | -2.56 |
| n78_smec_tdd_cg_g2_g4 G1 max-gap, 1.0 / 4, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -1.28 | -1.28 | -1.28 |
| n78_smec_tdd_cg_g2_g4 G1 max-gap, 1.0 / 4, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | -1.28 | -1.28 | -1.28 |
| n78_smec_tdd_cg_g2_g4 G1 max-gap, 1.0 / 4, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | -1.28 | -1.28 | -1.28 |
| n78_smec_tdd_cg_g2_g4 G1 max-gap, 1.0 / 4, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -1.28 | -1.28 | -1.28 |
| n78_smec_tdd_cg_g2_g4 G1 max-gap, 1.0 / 4, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -1.28 | -1.28 | -1.28 |
| n78_smec_tdd_cg_g2_g4 G1 max-gap, 1.0 / 4, arrival | 100 | I0 | 6 | EXP-rule-2@2 | EXP-rule-2@2 | -4.76 | -4.76 | -4.76 |
| n78_smec_tdd_cg_g2_g4 G1 max-gap, 1.0 / 4, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G1 max-gap, 1.0 / 4, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | -2.38 | -2.38 | -2.38 |
| n78_smec_tdd_cg_g2_g4 G1 max-gap, 1.0 / 4, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | -2.38 | -2.38 | -2.38 |
| n78_smec_tdd_cg_g2_g4 G1 max-gap, 1.0 / 4, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -2.38 | -2.38 | -2.38 |
| n78_smec_tdd_cg_g2_g4 G1 max-gap, 1.0 / 4, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -2.38 | -2.38 | -2.38 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=20, 1.1 / 4, arrival | 200 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@1 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=20, 1.1 / 4, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@4 | LEND-RR-fixed-priority-0@8 | +7.69 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=20, 1.1 / 4, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=20, 1.1 / 4, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=20, 1.1 / 4, arrival | 200 | E | 6 | E/dedup/EDF-drop-530@0.5 | E/dedup/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=20, 1.1 / 4, arrival | 200 | all | 6 | E/dedup/EDF-drop-530@0.5 | E/dedup/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=20, 1.1 / 4, arrival | 100 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@1 | +7.14 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=20, 1.1 / 4, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@2 | LEND-RR-fixed-priority-0@8 | +14.29 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=20, 1.1 / 4, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=20, 1.1 / 4, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=20, 1.1 / 4, arrival | 100 | E | 6 | E/dedup/EDF-drop-530@0.5 | E/dedup/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=20, 1.1 / 4, arrival | 100 | all | 6 | E/dedup/EDF-drop-530@0.5 | E/dedup/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=5, 1.1 / 1, arrival | 200 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=5, 1.1 / 1, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@0.5 | LEND-RR-fixed-priority-0@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=5, 1.1 / 1, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=5, 1.1 / 1, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=5, 1.1 / 1, arrival | 200 | E | 6 | E/dedup/EDF-drop-530@0.5 | E/dedup/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=5, 1.1 / 1, arrival | 200 | all | 6 | E/dedup/EDF-drop-530@0.5 | E/dedup/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=5, 1.1 / 1, arrival | 100 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=5, 1.1 / 1, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@0.5 | LEND-RR-fixed-priority-0@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=5, 1.1 / 1, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=5, 1.1 / 1, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=5, 1.1 / 1, arrival | 100 | E | 6 | E/dedup/EDF-drop-530@0.5 | E/dedup/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=5, 1.1 / 1, arrival | 100 | all | 6 | E/dedup/EDF-drop-530@0.5 | E/dedup/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 0.7 / 4, release | 200 | I0 | 6 | EXP-rule-2@2 | EXP-rule-2@4 | +1.28 | +1.28 | +1.28 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 0.7 / 4, release | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@1 | LEND-RR-fixed-priority-0@4 | -2.56 | -3.85 | -3.85 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 0.7 / 4, release | 200 | I1 | 6 | EDF-drop-530@1 | EDF-drop-530@1 | -2.56 | -2.56 | [-3.85, +1.28] |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 0.7 / 4, release | 200 | I2 | 6 | PLAN-MPC-mean-delay2@1 | PLAN-MPC-mean-delay2@1 | -2.56 | -2.56 | [-2.56, +0.00] |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 0.7 / 4, release | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@1 | -2.56 | -2.56 | [-3.85, +1.28] |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 0.7 / 4, release | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@1 | -2.56 | -2.56 | [-3.85, +1.28] |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 0.7 / 4, release | 100 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@1 | -2.38 | -2.38 | -2.38 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 0.7 / 4, release | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@0.5 | LEND-RR-fixed-priority-0@0.5 | -16.67 | -16.67 | -16.67 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 0.7 / 4, release | 100 | I1 | 6 | EDF-drop-530@1 | EDF-drop-530@1 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 0.7 / 4, release | 100 | I2 | 6 | PLAN-MPC-mean-delay2@1 | PLAN-MPC-mean-delay2@1 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 0.7 / 4, release | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@1 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 0.7 / 4, release | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@1 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 0.7 / 1, arrival | 200 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 0.7 / 1, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@0.5 | LEND-RR-fixed-priority-0@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 0.7 / 1, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 0.7 / 1, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 0.7 / 1, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 0.7 / 1, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 0.7 / 1, arrival | 100 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 0.7 / 1, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@0.5 | LEND-RR-fixed-priority-0@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 0.7 / 1, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 0.7 / 1, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 0.7 / 1, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 0.7 / 1, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 0.7 / 1, release | 200 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 0.7 / 1, release | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@0.5 | LEND-RR-fixed-priority-0@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 0.7 / 1, release | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 0.7 / 1, release | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 0.7 / 1, release | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 0.7 / 1, release | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 0.7 / 1, release | 100 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 0.7 / 1, release | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@0.5 | LEND-RR-fixed-priority-0@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 0.7 / 1, release | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 0.7 / 1, release | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 0.7 / 1, release | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 0.7 / 1, release | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 0.7 / 4, arrival | 200 | I0 | 6 | EXP-rule-2@2 | EXP-rule-2@2 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 0.7 / 4, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@1 | LEND-RR-fixed-priority-0@1 | -3.85 | -3.85 | -3.85 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 0.7 / 4, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 0.7 / 4, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 0.7 / 4, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 0.7 / 4, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 0.7 / 4, arrival | 100 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@1 | -2.38 | -2.38 | -2.38 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 0.7 / 4, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@0.5 | LEND-RR-fixed-priority-0@0.5 | -16.67 | -16.67 | -16.67 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 0.7 / 4, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 0.7 / 4, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 0.7 / 4, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 0.7 / 4, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 0.7 / 4, release | 200 | I0 | 6 | EXP-rule-2@2 | EXP-rule-2@2 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 0.7 / 4, release | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@1 | LEND-RR-fixed-priority-0@1 | -3.12 | -3.12 | -3.12 |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 0.7 / 4, release | 200 | I1 | 6 | EDF-drop-530@1 | EDF-drop-530@1 | -1.04 | -1.04 | [-4.17, +3.12] |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 0.7 / 4, release | 200 | I2 | 6 | PLAN-MPC-mean-delay2@1 | PLAN-MPC-mean-delay2@1 | -1.04 | -1.04 | [-2.08, +2.08] |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 0.7 / 4, release | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@1 | -1.04 | -1.04 | [-4.17, +3.12] |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 0.7 / 4, release | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@1 | -1.04 | -1.04 | [-4.17, +3.12] |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 0.7 / 4, release | 100 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@1 | +1.67 | +1.67 | +1.67 |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 0.7 / 4, release | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@1 | LEND-RR-fixed-priority-0@1 | -3.33 | -3.33 | -3.33 |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 0.7 / 4, release | 100 | I1 | 6 | EDF-drop-530@1 | EDF-drop-530@1 | -1.67 | -1.67 | [-1.67, +0.00] |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 0.7 / 4, release | 100 | I2 | 6 | PLAN-MPC-mean-delay2@1 | PLAN-MPC-mean-delay2@1 | -1.67 | -1.67 | [-1.67, +0.00] |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 0.7 / 4, release | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@1 | -1.67 | -1.67 | [-1.67, +0.00] |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 0.7 / 4, release | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@1 | -1.67 | -1.67 | [-1.67, +0.00] |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 0.7 / 4, arrival | 200 | I0 | 6 | EXP-rule-2@2 | EXP-rule-2@2 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 0.7 / 4, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@1 | LEND-RR-fixed-priority-0@1 | -2.08 | -2.08 | -2.08 |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 0.7 / 4, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +1.04 | +1.04 | [+0.00, +1.04] |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 0.7 / 4, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +1.04 | +1.04 | [+0.00, +1.04] |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 0.7 / 4, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +1.04 | +1.04 | [+0.00, +1.04] |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 0.7 / 4, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +1.04 | +1.04 | [+0.00, +1.04] |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 0.7 / 4, arrival | 100 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@1 | +6.67 | +6.67 | +6.67 |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 0.7 / 4, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@1 | LEND-RR-fixed-priority-0@1 | -1.67 | -1.67 | -1.67 |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 0.7 / 4, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +1.67 | +1.67 | [+0.00, +1.67] |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 0.7 / 4, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +1.67 | +1.67 | [+0.00, +1.67] |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 0.7 / 4, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +1.67 | +1.67 | [+0.00, +1.67] |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 0.7 / 4, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +1.67 | +1.67 | [+0.00, +1.67] |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 1.1 / 1, arrival | 200 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 1.1 / 1, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@0.5 | LEND-RR-fixed-priority-0@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 1.1 / 1, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 1.1 / 1, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 1.1 / 1, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 1.1 / 1, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 1.1 / 1, arrival | 100 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 1.1 / 1, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@0.5 | LEND-RR-fixed-priority-0@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 1.1 / 1, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 1.1 / 1, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 1.1 / 1, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 1.1 / 1, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 1.1 / 1, release | 200 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@0.5 | +2.53 | +2.53 | [+1.27, +2.53] |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 1.1 / 1, release | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@0.5 | LEND-RR-fixed-priority-0@0.5 | +2.53 | +2.53 | [+1.27, +2.53] |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 1.1 / 1, release | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +1.27 | +1.27 | [+0.00, +1.27] |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 1.1 / 1, release | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +1.27 | +1.27 | [+0.00, +1.27] |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 1.1 / 1, release | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +1.27 | +1.27 | [+0.00, +1.27] |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 1.1 / 1, release | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +1.27 | +1.27 | [+0.00, +1.27] |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 1.1 / 1, release | 100 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@0.5 | +4.65 | +4.65 | [+2.33, +4.65] |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 1.1 / 1, release | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@0.5 | LEND-RR-fixed-priority-0@0.5 | +4.65 | +4.65 | [+2.33, +4.65] |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 1.1 / 1, release | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +2.33 | +2.33 | [+0.00, +2.33] |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 1.1 / 1, release | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +2.33 | +2.33 | [+0.00, +2.33] |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 1.1 / 1, release | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +2.33 | +2.33 | [+0.00, +2.33] |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 1.1 / 1, release | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +2.33 | +2.33 | [+0.00, +2.33] |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=2, 0.9 / 1, arrival | 200 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=2, 0.9 / 1, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@0.5 | LEND-RR-fixed-priority-0@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=2, 0.9 / 1, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=2, 0.9 / 1, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=2, 0.9 / 1, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=2, 0.9 / 1, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=2, 0.9 / 1, arrival | 100 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=2, 0.9 / 1, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@0.5 | LEND-RR-fixed-priority-0@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=2, 0.9 / 1, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=2, 0.9 / 1, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=2, 0.9 / 1, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=2, 0.9 / 1, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=3, 0.9 / 4, arrival | 200 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@8 | +1.28 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=3, 0.9 / 4, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@4 | LEND-RR-fixed-priority-0@4 | +7.69 | +7.69 | +7.69 |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=3, 0.9 / 4, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=3, 0.9 / 4, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=3, 0.9 / 4, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=3, 0.9 / 4, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=3, 0.9 / 4, arrival | 100 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@8 | +11.90 | -2.38 | -2.38 |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=3, 0.9 / 4, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@2 | LEND-RR-fixed-priority-0@2 | +14.29 | +14.29 | +14.29 |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=3, 0.9 / 4, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=3, 0.9 / 4, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=3, 0.9 / 4, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=3, 0.9 / 4, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 1.0 / 4, release | 200 | I0 | 6 | EXP-rule-2@1 | PF-default@1 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 1.0 / 4, release | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@4 | LEND-RR-fixed-priority-0@4 | +7.69 | +7.69 | +7.69 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 1.0 / 4, release | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 1.0 / 4, release | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 1.0 / 4, release | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 1.0 / 4, release | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 1.0 / 4, release | 100 | I0 | 6 | EXP-rule-2@0.5 | PF-default@1 | +2.38 | -4.76 | -4.76 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 1.0 / 4, release | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@4 | LEND-RR-fixed-priority-0@4 | +14.29 | +14.29 | +14.29 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 1.0 / 4, release | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 1.0 / 4, release | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 1.0 / 4, release | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 1.0 / 4, release | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 1.0 / 1, release | 200 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@1 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 1.0 / 1, release | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@0.5 | LEND-RR-fixed-priority-0@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 1.0 / 1, release | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 1.0 / 1, release | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 1.0 / 1, release | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 1.0 / 1, release | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 1.0 / 1, release | 100 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@1 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 1.0 / 1, release | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@0.5 | LEND-RR-fixed-priority-0@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 1.0 / 1, release | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 1.0 / 1, release | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 1.0 / 1, release | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 1.0 / 1, release | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 1.0 / 4, arrival | 200 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@1 | -1.28 | -2.56 | -2.56 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 1.0 / 4, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@4 | LEND-RR-fixed-priority-0@4 | +6.41 | +6.41 | +6.41 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 1.0 / 4, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 1.0 / 4, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 1.0 / 4, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 1.0 / 4, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 1.0 / 4, arrival | 100 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@1 | -2.38 | -4.76 | -4.76 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 1.0 / 4, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@2 | LEND-RR-fixed-priority-0@2 | +9.52 | +9.52 | +9.52 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 1.0 / 4, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 1.0 / 4, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 1.0 / 4, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 1.0 / 4, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 1.0 / 1, arrival | 200 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 1.0 / 1, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@0.5 | LEND-RR-fixed-priority-0@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 1.0 / 1, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 1.0 / 1, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 1.0 / 1, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 1.0 / 1, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 1.0 / 1, arrival | 100 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 1.0 / 1, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@0.5 | LEND-RR-fixed-priority-0@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 1.0 / 1, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 1.0 / 1, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 1.0 / 1, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 1.0 / 1, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_macro_vr_g3 G1 max-gap, 0.9 / 1, arrival | 200 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@0.5 | +2.56 | +2.56 | [+1.28, +2.56] |
| urban_macro_vr_g3 G1 max-gap, 0.9 / 1, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@1 | LEND-RR-fixed-priority-0@2 | +19.23 | +8.97 | [+7.69, +8.97] |
| urban_macro_vr_g3 G1 max-gap, 0.9 / 1, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +1.28 | +1.28 | [+0.00, +1.28] |
| urban_macro_vr_g3 G1 max-gap, 0.9 / 1, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +1.28 | +1.28 | [+0.00, +1.28] |
| urban_macro_vr_g3 G1 max-gap, 0.9 / 1, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/stale/EDF-drop-530@0.5 | +2.56 | +1.28 | [+0.00, +1.28] |
| urban_macro_vr_g3 G1 max-gap, 0.9 / 1, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/stale/EDF-drop-530@0.5 | +2.56 | +1.28 | [+0.00, +1.28] |
| urban_macro_vr_g3 G1 max-gap, 0.9 / 1, arrival | 100 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@0.5 | +2.38 | +2.38 | [+0.00, +2.38] |
| urban_macro_vr_g3 G1 max-gap, 0.9 / 1, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@1 | LEND-RR-fixed-priority-0@1 | +21.43 | +21.43 | [+19.05, +21.43] |
| urban_macro_vr_g3 G1 max-gap, 0.9 / 1, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +2.38 | +2.38 | [+0.00, +2.38] |
| urban_macro_vr_g3 G1 max-gap, 0.9 / 1, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +2.38 | +2.38 | [+0.00, +2.38] |
| urban_macro_vr_g3 G1 max-gap, 0.9 / 1, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/pace-2x/EDF-drop-530@0.5 | +4.76 | +4.76 | [+2.38, +4.76] |
| urban_macro_vr_g3 G1 max-gap, 0.9 / 1, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/pace-2x/EDF-drop-530@0.5 | +4.76 | +4.76 | [+2.38, +4.76] |
| urban_macro_vr_g3 G1 nominal, 0.7 / 4, arrival | 200 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | -1.28 | -1.28 | [-2.56, +1.28] |
| urban_macro_vr_g3 G1 nominal, 0.7 / 4, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@4 | -5.13 | -1.28 | [-2.56, +2.56] |
| urban_macro_vr_g3 G1 nominal, 0.7 / 4, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@1 | [-1.28, +10.26] | -3.85 | [-11.54, +5.13] |
| urban_macro_vr_g3 G1 nominal, 0.7 / 4, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@2 | PLAN-MPC-mean-delay2@8 | -2.56 | -1.28 | [-11.54, +7.69] |
| urban_macro_vr_g3 G1 nominal, 0.7 / 4, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@1 | [+0.00, +11.54] | -2.56 | [-10.26, +6.41] |
| urban_macro_vr_g3 G1 nominal, 0.7 / 4, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@1 | [+0.00, +11.54] | -2.56 | [-10.26, +6.41] |
| urban_macro_vr_g3 G1 nominal, 0.7 / 4, arrival | 100 | I0 | 6 | EXP-rule-2@2 | EXP-rule-2@2 | -7.14 | -7.14 | [-9.52, -2.38] |
| urban_macro_vr_g3 G1 nominal, 0.7 / 4, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@4 | -11.90 | -11.90 | [-14.29, -4.76] |
| urban_macro_vr_g3 G1 nominal, 0.7 / 4, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +2.38 | +2.38 | [-14.29, +16.67] |
| urban_macro_vr_g3 G1 nominal, 0.7 / 4, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | [-14.29, +11.90] |
| urban_macro_vr_g3 G1 nominal, 0.7 / 4, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +4.76 | +4.76 | [-11.90, +19.05] |
| urban_macro_vr_g3 G1 nominal, 0.7 / 4, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +4.76 | +4.76 | [-11.90, +19.05] |
| urban_macro_vr_g3 G2 g2_overlap_ms=20, 1.0 / 1, arrival | 200 | I0 | 6 | EXP-rule-2@2 | EXP-rule-2@2 | +5.13 | +5.13 | [+3.85, +6.41] |
| urban_macro_vr_g3 G2 g2_overlap_ms=20, 1.0 / 1, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +3.85 | +3.85 | [+2.56, +5.13] |
| urban_macro_vr_g3 G2 g2_overlap_ms=20, 1.0 / 1, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +5.13 | +5.13 | [+3.85, +6.41] |
| urban_macro_vr_g3 G2 g2_overlap_ms=20, 1.0 / 1, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +5.13 | +5.13 | [+3.85, +6.41] |
| urban_macro_vr_g3 G2 g2_overlap_ms=20, 1.0 / 1, arrival | 200 | E | 6 | E/dedup/EDF-drop-530@0.5 | E/dedup/EDF-drop-530@0.5 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_macro_vr_g3 G2 g2_overlap_ms=20, 1.0 / 1, arrival | 200 | all | 6 | E/dedup/EDF-drop-530@0.5 | E/dedup/EDF-drop-530@0.5 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_macro_vr_g3 G2 g2_overlap_ms=20, 1.0 / 1, arrival | 100 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@1 | +7.14 | +2.38 | [+0.00, +4.76] |
| urban_macro_vr_g3 G2 g2_overlap_ms=20, 1.0 / 1, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@2 | LEND-RR-fixed-priority-0@4 | -28.57 | -30.95 | [-33.33, -28.57] |
| urban_macro_vr_g3 G2 g2_overlap_ms=20, 1.0 / 1, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +9.52 | +9.52 | [+7.14, +11.90] |
| urban_macro_vr_g3 G2 g2_overlap_ms=20, 1.0 / 1, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +9.52 | +9.52 | [+7.14, +11.90] |
| urban_macro_vr_g3 G2 g2_overlap_ms=20, 1.0 / 1, arrival | 100 | E | 6 | E/dedup/EDF-drop-530@0.5 | E/dedup/EDF-drop-530@0.5 | +0.00 | +0.00 | [-2.38, +2.38] |
| urban_macro_vr_g3 G2 g2_overlap_ms=20, 1.0 / 1, arrival | 100 | all | 6 | E/dedup/EDF-drop-530@0.5 | E/dedup/EDF-drop-530@0.5 | +0.00 | +0.00 | [-2.38, +2.38] |
| urban_macro_vr_g3 G2 g2_overlap_ms=5, 0.9 / 4, arrival | 200 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | +1.28 | +1.28 | [+0.00, +2.56] |
| urban_macro_vr_g3 G2 g2_overlap_ms=5, 0.9 / 4, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -1.28 | -1.28 | [-2.56, +0.00] |
| urban_macro_vr_g3 G2 g2_overlap_ms=5, 0.9 / 4, arrival | 200 | I1 | 6 | EDF-drop-530@1 | EDF-drop-530@1 | +1.28 | +1.28 | [-1.28, +3.85] |
| urban_macro_vr_g3 G2 g2_overlap_ms=5, 0.9 / 4, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | [-2.56, +2.56] |
| urban_macro_vr_g3 G2 g2_overlap_ms=5, 0.9 / 4, arrival | 200 | E | 6 | E/dedup/EDF-drop-530@1 | E/dedup/EDF-drop-530@1 | +0.00 | +0.00 | [-2.56, +2.56] |
| urban_macro_vr_g3 G2 g2_overlap_ms=5, 0.9 / 4, arrival | 200 | all | 6 | E/dedup/EDF-drop-530@1 | E/dedup/EDF-drop-530@1 | +0.00 | +0.00 | [-2.56, +2.56] |
| urban_macro_vr_g3 G2 g2_overlap_ms=5, 0.9 / 4, arrival | 100 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@1 | +2.38 | +2.38 | [+0.00, +4.76] |
| urban_macro_vr_g3 G2 g2_overlap_ms=5, 0.9 / 4, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -2.38 | -2.38 | [-4.76, +0.00] |
| urban_macro_vr_g3 G2 g2_overlap_ms=5, 0.9 / 4, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | [-2.38, +2.38] |
| urban_macro_vr_g3 G2 g2_overlap_ms=5, 0.9 / 4, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | [-2.38, +2.38] |
| urban_macro_vr_g3 G2 g2_overlap_ms=5, 0.9 / 4, arrival | 100 | E | 6 | E/dedup/EDF-drop-530@0.5 | E/dedup/EDF-drop-530@0.5 | +0.00 | +0.00 | [-2.38, +2.38] |
| urban_macro_vr_g3 G2 g2_overlap_ms=5, 0.9 / 4, arrival | 100 | all | 6 | E/dedup/EDF-drop-530@0.5 | E/dedup/EDF-drop-530@0.5 | +0.00 | +0.00 | [-2.38, +2.38] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 1.1 / 1, arrival | 200 | I0 | 6 | EXP-rule-2@2 | EXP-rule-2@2 | -2.56 | -2.56 | [-2.56, -1.28] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 1.1 / 1, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -6.41 | -6.41 | [-6.41, -5.13] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 1.1 / 1, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | -1.28 | -1.28 | [-1.28, +0.00] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 1.1 / 1, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | -1.28 | -1.28 | [-1.28, +0.00] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 1.1 / 1, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -1.28 | -1.28 | [-1.28, +0.00] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 1.1 / 1, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -1.28 | -1.28 | [-1.28, +0.00] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 1.1 / 1, arrival | 100 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@0.5 | -9.52 | -9.52 | [-9.52, -7.14] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 1.1 / 1, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@4 | LEND-RR-fixed-priority-0@4 | -26.19 | -26.19 | [-26.19, -23.81] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 1.1 / 1, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | -2.38 | -2.38 | [-2.38, +0.00] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 1.1 / 1, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | -2.38 | -2.38 | [-2.38, +0.00] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 1.1 / 1, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -2.38 | -2.38 | [-2.38, +0.00] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 1.1 / 1, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -2.38 | -2.38 | [-2.38, +0.00] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 1.0 / 4, arrival | 200 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 1.0 / 4, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -2.56 | -2.56 | [-3.85, -1.28] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 1.0 / 4, arrival | 200 | I1 | 6 | EDF-drop-530@1 | EDF-drop-530@1 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 1.0 / 4, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | [-3.85, +3.85] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 1.0 / 4, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@1 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 1.0 / 4, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@1 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 1.0 / 4, arrival | 100 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@1 | -2.38 | -2.38 | [-4.76, +0.00] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 1.0 / 4, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -2.38 | -2.38 | [-4.76, +0.00] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 1.0 / 4, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | [-2.38, +2.38] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 1.0 / 4, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | [-2.38, +2.38] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 1.0 / 4, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | [-2.38, +2.38] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 1.0 / 4, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | [-2.38, +2.38] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 1.0 / 4, release | 200 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 1.0 / 4, release | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@4 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 1.0 / 4, release | 200 | I1 | 6 | EDF-drop-530@1 | EDF-drop-530@1 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 1.0 / 4, release | 200 | I2 | 6 | PLAN-MPC-mean-delay2@1 | PLAN-MPC-mean-delay2@2 | +0.00 | +0.00 | [-3.85, +3.85] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 1.0 / 4, release | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@1 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 1.0 / 4, release | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@1 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 1.0 / 4, release | 100 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | +0.00 | +0.00 | [-2.38, +2.38] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 1.0 / 4, release | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@4 | +0.00 | +0.00 | [-2.38, +2.38] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 1.0 / 4, release | 100 | I1 | 6 | EDF-drop-530@1 | EDF-drop-530@1 | +0.00 | +0.00 | [-2.38, +2.38] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 1.0 / 4, release | 100 | I2 | 6 | PLAN-MPC-mean-delay2@1 | PLAN-MPC-mean-delay2@2 | +0.00 | +0.00 | [-4.76, +4.76] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 1.0 / 4, release | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@1 | +0.00 | +0.00 | [-2.38, +2.38] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 1.0 / 4, release | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@1 | +0.00 | +0.00 | [-2.38, +2.38] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 1.1 / 1, release | 200 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@1 | -2.56 | -2.56 | [-2.56, -1.28] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 1.1 / 1, release | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -10.26 | -10.26 | [-10.26, -8.97] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 1.1 / 1, release | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | -1.28 | -1.28 | [-1.28, +0.00] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 1.1 / 1, release | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | -1.28 | -1.28 | [-1.28, +0.00] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 1.1 / 1, release | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -1.28 | -1.28 | [-1.28, +0.00] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 1.1 / 1, release | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -1.28 | -1.28 | [-1.28, +0.00] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 1.1 / 1, release | 100 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@1 | -2.38 | -2.38 | [-2.38, +0.00] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 1.1 / 1, release | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -9.52 | -9.52 | [-9.52, -7.14] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 1.1 / 1, release | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | -2.38 | -2.38 | [-2.38, +0.00] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 1.1 / 1, release | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | -2.38 | -2.38 | [-2.38, +0.00] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 1.1 / 1, release | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -2.38 | -2.38 | [-2.38, +0.00] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 1.1 / 1, release | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -2.38 | -2.38 | [-2.38, +0.00] |
| urban_macro_vr_g3 G4 long-hold, 0.7 / 1, release | 200 | I0 | 6 | EXP-rule-2@2 | EXP-rule-2@4 | +2.08 | +2.08 | [+1.04, +3.12] |
| urban_macro_vr_g3 G4 long-hold, 0.7 / 1, release | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -1.04 | -1.04 | [-2.08, +0.00] |
| urban_macro_vr_g3 G4 long-hold, 0.7 / 1, release | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | [-1.04, +1.04] |
| urban_macro_vr_g3 G4 long-hold, 0.7 / 1, release | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | [-1.04, +1.04] |
| urban_macro_vr_g3 G4 long-hold, 0.7 / 1, release | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | [-1.04, +1.04] |
| urban_macro_vr_g3 G4 long-hold, 0.7 / 1, release | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | [-1.04, +1.04] |
| urban_macro_vr_g3 G4 long-hold, 0.7 / 1, release | 100 | I0 | 6 | EXP-rule-2@2 | EXP-rule-2@4 | +3.33 | +3.33 | [+1.67, +5.00] |
| urban_macro_vr_g3 G4 long-hold, 0.7 / 1, release | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -1.67 | -1.67 | [-3.33, +0.00] |
| urban_macro_vr_g3 G4 long-hold, 0.7 / 1, release | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | [-1.67, +1.67] |
| urban_macro_vr_g3 G4 long-hold, 0.7 / 1, release | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | [-1.67, +1.67] |
| urban_macro_vr_g3 G4 long-hold, 0.7 / 1, release | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | [-1.67, +1.67] |
| urban_macro_vr_g3 G4 long-hold, 0.7 / 1, release | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | [-1.67, +1.67] |
| urban_macro_vr_g3 G4 nominal, 0.9 / 4, arrival | 200 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | +0.00 | +0.00 | [-2.53, +1.27] |
| urban_macro_vr_g3 G4 nominal, 0.9 / 4, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -1.27 | -1.27 | [-3.80, -1.27] |
| urban_macro_vr_g3 G4 nominal, 0.9 / 4, arrival | 200 | I1 | 6 | EDF-drop-530@1 | EDF-drop-530@1 | +2.53 | +2.53 | [-1.27, +3.80] |
| urban_macro_vr_g3 G4 nominal, 0.9 / 4, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +1.27 | +1.27 | [-3.80, +2.53] |
| urban_macro_vr_g3 G4 nominal, 0.9 / 4, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@1 | +2.53 | +2.53 | [-1.27, +3.80] |
| urban_macro_vr_g3 G4 nominal, 0.9 / 4, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@1 | +2.53 | +2.53 | [-1.27, +3.80] |
| urban_macro_vr_g3 G4 nominal, 0.9 / 4, arrival | 100 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@1 | -2.33 | -2.33 | [-6.98, +0.00] |
| urban_macro_vr_g3 G4 nominal, 0.9 / 4, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -2.33 | -2.33 | [-6.98, -2.33] |
| urban_macro_vr_g3 G4 nominal, 0.9 / 4, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +2.33 | +2.33 | [-2.33, +2.33] |
| urban_macro_vr_g3 G4 nominal, 0.9 / 4, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +2.33 | +2.33 | [-2.33, +2.33] |
| urban_macro_vr_g3 G4 nominal, 0.9 / 4, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +2.33 | +2.33 | [-2.33, +2.33] |
| urban_macro_vr_g3 G4 nominal, 0.9 / 4, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +2.33 | +2.33 | [-2.33, +2.33] |
| urban_macro_vr_g3 G4 long-hold, 0.7 / 1, arrival | 200 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@2 | -4.17 | -4.17 | [-5.21, -3.12] |
| urban_macro_vr_g3 G4 long-hold, 0.7 / 1, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -4.17 | -4.17 | [-9.38, -3.12] |
| urban_macro_vr_g3 G4 long-hold, 0.7 / 1, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | [-1.04, +1.04] |
| urban_macro_vr_g3 G4 long-hold, 0.7 / 1, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | [-1.04, +1.04] |
| urban_macro_vr_g3 G4 long-hold, 0.7 / 1, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | [-1.04, +1.04] |
| urban_macro_vr_g3 G4 long-hold, 0.7 / 1, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | [-1.04, +1.04] |
| urban_macro_vr_g3 G4 long-hold, 0.7 / 1, arrival | 100 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@2 | -8.33 | -10.00 | [-10.00, -8.33] |
| urban_macro_vr_g3 G4 long-hold, 0.7 / 1, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@2 | LEND-RR-fixed-priority-0@4 | -21.67 | -23.33 | [-28.33, -21.67] |
| urban_macro_vr_g3 G4 long-hold, 0.7 / 1, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | [+0.00, +1.67] |
| urban_macro_vr_g3 G4 long-hold, 0.7 / 1, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | [+0.00, +1.67] |
| urban_macro_vr_g3 G4 long-hold, 0.7 / 1, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | [+0.00, +1.67] |
| urban_macro_vr_g3 G4 long-hold, 0.7 / 1, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | [+0.00, +1.67] |
| urban_macro_vr_g3 G4 long-hold-240, 0.9 / 1, release | 200 | I0 | 6 | EXP-rule-2@2 | EXP-rule-2@2 | +0.00 | +0.00 | [-1.04, +1.04] |
| urban_macro_vr_g3 G4 long-hold-240, 0.9 / 1, release | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -3.12 | -3.12 | [-4.17, -2.08] |
| urban_macro_vr_g3 G4 long-hold-240, 0.9 / 1, release | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | [-1.04, +1.04] |
| urban_macro_vr_g3 G4 long-hold-240, 0.9 / 1, release | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | [-1.04, +1.04] |
| urban_macro_vr_g3 G4 long-hold-240, 0.9 / 1, release | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | [-1.04, +1.04] |
| urban_macro_vr_g3 G4 long-hold-240, 0.9 / 1, release | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | [-1.04, +1.04] |
| urban_macro_vr_g3 G4 long-hold-240, 0.9 / 1, release | 100 | I0 | 6 | EXP-rule-2@2 | EXP-rule-2@2 | +0.00 | +0.00 | [-1.67, +1.67] |
| urban_macro_vr_g3 G4 long-hold-240, 0.9 / 1, release | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -5.00 | -5.00 | [-6.67, -3.33] |
| urban_macro_vr_g3 G4 long-hold-240, 0.9 / 1, release | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | [-1.67, +1.67] |
| urban_macro_vr_g3 G4 long-hold-240, 0.9 / 1, release | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | [-1.67, +1.67] |
| urban_macro_vr_g3 G4 long-hold-240, 0.9 / 1, release | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | [-1.67, +1.67] |
| urban_macro_vr_g3 G4 long-hold-240, 0.9 / 1, release | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | [-1.67, +1.67] |
| urban_macro_vr_g3 G4 long-hold-240, 0.9 / 1, arrival | 200 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@1 | +0.00 | +0.00 | [-7.29, +1.04] |
| urban_macro_vr_g3 G4 long-hold-240, 0.9 / 1, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -1.04 | -1.04 | [-8.33, +0.00] |
| urban_macro_vr_g3 G4 long-hold-240, 0.9 / 1, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +6.25 | +6.25 | [-1.04, +7.29] |
| urban_macro_vr_g3 G4 long-hold-240, 0.9 / 1, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +6.25 | +6.25 | [-1.04, +7.29] |
| urban_macro_vr_g3 G4 long-hold-240, 0.9 / 1, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +6.25 | +6.25 | [-1.04, +7.29] |
| urban_macro_vr_g3 G4 long-hold-240, 0.9 / 1, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +6.25 | +6.25 | [-1.04, +7.29] |
| urban_macro_vr_g3 G4 long-hold-240, 0.9 / 1, arrival | 100 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@1 | -3.33 | -6.67 | [-18.33, -5.00] |
| urban_macro_vr_g3 G4 long-hold-240, 0.9 / 1, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@2 | LEND-RR-fixed-priority-0@8 | -25.00 | -31.67 | [-43.33, -30.00] |
| urban_macro_vr_g3 G4 long-hold-240, 0.9 / 1, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +10.00 | +10.00 | [-1.67, +11.67] |
| urban_macro_vr_g3 G4 long-hold-240, 0.9 / 1, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +10.00 | +10.00 | [-1.67, +11.67] |
| urban_macro_vr_g3 G4 long-hold-240, 0.9 / 1, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +10.00 | +10.00 | [-1.67, +11.67] |
| urban_macro_vr_g3 G4 long-hold-240, 0.9 / 1, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +10.00 | +10.00 | [-1.67, +11.67] |
| urban_macro_vr_g3 G4 nominal, 0.9 / 4, release | 200 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | +0.00 | +0.00 | [-1.27, +1.27] |
| urban_macro_vr_g3 G4 nominal, 0.9 / 4, release | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -1.27 | -1.27 | [-2.53, +0.00] |
| urban_macro_vr_g3 G4 nominal, 0.9 / 4, release | 200 | I1 | 6 | EDF-drop-530@1 | EDF-drop-530@1 | +0.00 | +0.00 | [-1.27, +1.27] |
| urban_macro_vr_g3 G4 nominal, 0.9 / 4, release | 200 | I2 | 6 | PLAN-MPC-mean-delay2@1 | PLAN-MPC-mean-delay2@1 | +0.00 | +0.00 | [-1.27, +1.27] |
| urban_macro_vr_g3 G4 nominal, 0.9 / 4, release | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@1 | +0.00 | +0.00 | [-1.27, +1.27] |
| urban_macro_vr_g3 G4 nominal, 0.9 / 4, release | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@1 | +0.00 | +0.00 | [-1.27, +1.27] |
| urban_macro_vr_g3 G4 nominal, 0.9 / 4, release | 100 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | +0.00 | +0.00 | [-2.33, +2.33] |
| urban_macro_vr_g3 G4 nominal, 0.9 / 4, release | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -2.33 | -2.33 | [-4.65, +0.00] |
| urban_macro_vr_g3 G4 nominal, 0.9 / 4, release | 100 | I1 | 6 | EDF-drop-530@1 | EDF-drop-530@1 | +0.00 | +0.00 | [-2.33, +2.33] |
| urban_macro_vr_g3 G4 nominal, 0.9 / 4, release | 100 | I2 | 6 | PLAN-MPC-mean-delay2@1 | PLAN-MPC-mean-delay2@1 | +0.00 | +0.00 | [-2.33, +2.33] |
| urban_macro_vr_g3 G4 nominal, 0.9 / 4, release | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@1 | +0.00 | +0.00 | [-2.33, +2.33] |
| urban_macro_vr_g3 G4 nominal, 0.9 / 4, release | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@1 | +0.00 | +0.00 | [-2.33, +2.33] |
| urban_macro_vr_g3 G5 g5_intra_ratio=2, 1.1 / 4, arrival | 200 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | -1.28 | -1.28 | [-1.28, +0.00] |
| urban_macro_vr_g3 G5 g5_intra_ratio=2, 1.1 / 4, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -5.13 | -5.13 | [-17.95, +11.54] |
| urban_macro_vr_g3 G5 g5_intra_ratio=2, 1.1 / 4, arrival | 200 | I1 | 6 | EDF-drop-530@1 | EDF-drop-530@1 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_macro_vr_g3 G5 g5_intra_ratio=2, 1.1 / 4, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | [+0.00, +1.28] |
| urban_macro_vr_g3 G5 g5_intra_ratio=2, 1.1 / 4, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@1 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_macro_vr_g3 G5 g5_intra_ratio=2, 1.1 / 4, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@1 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_macro_vr_g3 G5 g5_intra_ratio=2, 1.1 / 4, arrival | 100 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@1 | -4.76 | -4.76 | [-4.76, -2.38] |
| urban_macro_vr_g3 G5 g5_intra_ratio=2, 1.1 / 4, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -9.52 | -9.52 | [-9.52, +4.76] |
| urban_macro_vr_g3 G5 g5_intra_ratio=2, 1.1 / 4, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | [+0.00, +2.38] |
| urban_macro_vr_g3 G5 g5_intra_ratio=2, 1.1 / 4, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | [+0.00, +2.38] |
| urban_macro_vr_g3 G5 g5_intra_ratio=2, 1.1 / 4, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | [+0.00, +2.38] |
| urban_macro_vr_g3 G5 g5_intra_ratio=2, 1.1 / 4, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | [+0.00, +2.38] |
| urban_macro_vr_g3 G5 g5_intra_ratio=3, 0.7 / 1, arrival | 200 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@1 | -1.28 | -1.28 | [-1.28, +0.00] |
| urban_macro_vr_g3 G5 g5_intra_ratio=3, 0.7 / 1, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -2.56 | -2.56 | [-2.56, -1.28] |
| urban_macro_vr_g3 G5 g5_intra_ratio=3, 0.7 / 1, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | -1.28 | -1.28 | [-1.28, +0.00] |
| urban_macro_vr_g3 G5 g5_intra_ratio=3, 0.7 / 1, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | -1.28 | -1.28 | [-1.28, +0.00] |
| urban_macro_vr_g3 G5 g5_intra_ratio=3, 0.7 / 1, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -1.28 | -1.28 | [-1.28, +0.00] |
| urban_macro_vr_g3 G5 g5_intra_ratio=3, 0.7 / 1, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -1.28 | -1.28 | [-1.28, +0.00] |
| urban_macro_vr_g3 G5 g5_intra_ratio=3, 0.7 / 1, arrival | 100 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@0.5 | -4.76 | -4.76 | [-4.76, -2.38] |
| urban_macro_vr_g3 G5 g5_intra_ratio=3, 0.7 / 1, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@2 | LEND-RR-fixed-priority-0@2 | -21.43 | -21.43 | [-21.43, -19.05] |
| urban_macro_vr_g3 G5 g5_intra_ratio=3, 0.7 / 1, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | -2.38 | -2.38 | [-2.38, +0.00] |
| urban_macro_vr_g3 G5 g5_intra_ratio=3, 0.7 / 1, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | -2.38 | -2.38 | [-2.38, +0.00] |
| urban_macro_vr_g3 G5 g5_intra_ratio=3, 0.7 / 1, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -2.38 | -2.38 | [-2.38, +0.00] |
| urban_macro_vr_g3 G5 g5_intra_ratio=3, 0.7 / 1, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -2.38 | -2.38 | [-2.38, +0.00] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 0.9 / 1, release | 200 | I0 | 6 | EXP-rule-2@2 | EXP-rule-2@4 | +2.56 | +2.56 | [+1.28, +2.56] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 0.9 / 1, release | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +12.82 | +12.82 | [+11.54, +12.82] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 0.9 / 1, release | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +1.28 | +1.28 | [+0.00, +1.28] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 0.9 / 1, release | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +1.28 | +1.28 | [+0.00, +1.28] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 0.9 / 1, release | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +1.28 | +1.28 | [+0.00, +1.28] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 0.9 / 1, release | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +1.28 | +1.28 | [+0.00, +1.28] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 0.9 / 1, release | 100 | I0 | 6 | EXP-rule-2@2 | EXP-rule-2@4 | +4.76 | +4.76 | [+2.38, +4.76] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 0.9 / 1, release | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +7.14 | +7.14 | [+4.76, +7.14] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 0.9 / 1, release | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +2.38 | +2.38 | [+0.00, +2.38] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 0.9 / 1, release | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +2.38 | +2.38 | [+0.00, +2.38] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 0.9 / 1, release | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +2.38 | +2.38 | [+0.00, +2.38] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 0.9 / 1, release | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +2.38 | +2.38 | [+0.00, +2.38] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 0.7 / 4, arrival | 200 | I0 | 6 | EXP-rule-2@8 | EXP-rule-2@8 | -2.56 | -2.56 | [-3.85, +0.00] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 0.7 / 4, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -11.54 | -11.54 | [-12.82, -8.97] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 0.7 / 4, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | [-1.28, +2.56] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 0.7 / 4, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | -6.41 | -6.41 | [-7.69, -3.85] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 0.7 / 4, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | [-1.28, +2.56] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 0.7 / 4, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | [-1.28, +2.56] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 0.7 / 4, arrival | 100 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@1 | -16.67 | -16.67 | [-19.05, -11.90] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 0.7 / 4, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -23.81 | -23.81 | [-26.19, -19.05] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 0.7 / 4, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | -4.76 | -4.76 | [-7.14, +0.00] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 0.7 / 4, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | -9.52 | -9.52 | [-11.90, -4.76] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 0.7 / 4, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -4.76 | -4.76 | [-7.14, +0.00] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 0.7 / 4, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -4.76 | -4.76 | [-7.14, +0.00] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 0.9 / 1, arrival | 200 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@1 | -6.41 | -6.41 | [-6.41, -5.13] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 0.9 / 1, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -16.67 | -16.67 | [-16.67, -15.38] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 0.9 / 1, arrival | 200 | I1 | 6 | EDF-drop-530@1 | EDF-drop-530@1 | -1.28 | -1.28 | [-1.28, +0.00] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 0.9 / 1, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@1 | PLAN-MPC-mean-delay2@1 | -2.56 | -2.56 | [-2.56, -1.28] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 0.9 / 1, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@1 | -1.28 | -1.28 | [-1.28, +0.00] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 0.9 / 1, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@1 | -1.28 | -1.28 | [-1.28, +0.00] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 0.9 / 1, arrival | 100 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@1 | -14.29 | -14.29 | [-14.29, -11.90] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 0.9 / 1, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -26.19 | -26.19 | [-26.19, -23.81] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 0.9 / 1, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | -4.76 | -4.76 | [-4.76, -2.38] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 0.9 / 1, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | -4.76 | -4.76 | [-4.76, -2.38] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 0.9 / 1, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -4.76 | -4.76 | [-4.76, -2.38] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 0.9 / 1, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -4.76 | -4.76 | [-4.76, -2.38] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 0.7 / 4, release | 200 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | +2.56 | +2.56 | [+1.28, +2.56] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 0.7 / 4, release | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@0.5 | LEND-RR-fixed-priority-0@4 | +23.08 | +16.67 | [+15.38, +16.67] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 0.7 / 4, release | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +10.26 | +10.26 | [+8.97, +10.26] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 0.7 / 4, release | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +12.82 | +12.82 | [+11.54, +12.82] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 0.7 / 4, release | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +10.26 | +10.26 | [+8.97, +10.26] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 0.7 / 4, release | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +10.26 | +10.26 | [+8.97, +10.26] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 0.7 / 4, release | 100 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | +4.76 | +4.76 | [+2.38, +4.76] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 0.7 / 4, release | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@0.5 | LEND-RR-fixed-priority-0@4 | +21.43 | +19.05 | [+16.67, +23.81] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 0.7 / 4, release | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +4.76 | +4.76 | [+2.38, +4.76] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 0.7 / 4, release | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +9.52 | +9.52 | [+7.14, +9.52] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 0.7 / 4, release | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +4.76 | +4.76 | [+2.38, +4.76] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 0.7 / 4, release | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +4.76 | +4.76 | [+2.38, +4.76] |
| urban_micro_cg_g1 G1 max-gap, 1.1 / 4, arrival | 200 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@8 | +1.28 | +1.28 | [+1.28, +3.85] |
| urban_micro_cg_g1 G1 max-gap, 1.1 / 4, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -16.67 | -16.67 | [-16.67, -14.10] |
| urban_micro_cg_g1 G1 max-gap, 1.1 / 4, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | -5.13 | -5.13 | [-5.13, -1.28] |
| urban_micro_cg_g1 G1 max-gap, 1.1 / 4, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@4 | PLAN-MPC-mean-delay2@4 | -7.69 | -7.69 | [-7.69, -5.13] |
| urban_micro_cg_g1 G1 max-gap, 1.1 / 4, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/pace-2x/EDF-drop-530@0.5 | -3.85 | -5.13 | [-5.13, -1.28] |
| urban_micro_cg_g1 G1 max-gap, 1.1 / 4, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/pace-2x/EDF-drop-530@0.5 | -3.85 | -5.13 | [-5.13, -1.28] |
| urban_micro_cg_g1 G1 max-gap, 1.1 / 4, arrival | 100 | I0 | 6 | EXP-rule-2@2 | EXP-rule-2@2 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G1 max-gap, 1.1 / 4, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G1 max-gap, 1.1 / 4, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | -4.76 | -4.76 | -4.76 |
| urban_micro_cg_g1 G1 max-gap, 1.1 / 4, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@4 | PLAN-MPC-mean-delay2@4 | -4.76 | -4.76 | -4.76 |
| urban_micro_cg_g1 G1 max-gap, 1.1 / 4, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/pace-2x/EDF-drop-530@0.5 | -2.38 | -4.76 | -4.76 |
| urban_micro_cg_g1 G1 max-gap, 1.1 / 4, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/pace-2x/EDF-drop-530@0.5 | -2.38 | -4.76 | -4.76 |
| urban_micro_cg_g1 G1 nominal, 1.1 / 1, arrival | 200 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@2 | +1.28 | +1.28 | +1.28 |
| urban_micro_cg_g1 G1 nominal, 1.1 / 1, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +1.28 | +1.28 | +1.28 |
| urban_micro_cg_g1 G1 nominal, 1.1 / 1, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G1 nominal, 1.1 / 1, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G1 nominal, 1.1 / 1, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G1 nominal, 1.1 / 1, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G1 nominal, 1.1 / 1, arrival | 100 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@1 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G1 nominal, 1.1 / 1, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G1 nominal, 1.1 / 1, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G1 nominal, 1.1 / 1, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G1 nominal, 1.1 / 1, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G1 nominal, 1.1 / 1, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G2 g2_overlap_ms=20, 0.7 / 4, arrival | 200 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | +6.41 | +6.41 | +6.41 |
| urban_micro_cg_g1 G2 g2_overlap_ms=20, 0.7 / 4, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +6.41 | +6.41 | +6.41 |
| urban_micro_cg_g1 G2 g2_overlap_ms=20, 0.7 / 4, arrival | 200 | I1 | 6 | EDF-drop-530@4 | EDF-drop-530@4 | +2.56 | +2.56 | +2.56 |
| urban_micro_cg_g1 G2 g2_overlap_ms=20, 0.7 / 4, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@2 | PLAN-MPC-mean-delay2@2 | +2.56 | +2.56 | [+0.00, +6.41] |
| urban_micro_cg_g1 G2 g2_overlap_ms=20, 0.7 / 4, arrival | 200 | E | 6 | E/dedup/EDF-drop-530@4 | E/dedup/EDF-drop-530@4 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G2 g2_overlap_ms=20, 0.7 / 4, arrival | 200 | all | 6 | E/dedup/EDF-drop-530@4 | E/dedup/EDF-drop-530@4 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G2 g2_overlap_ms=20, 0.7 / 4, arrival | 100 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | +11.90 | +11.90 | +11.90 |
| urban_micro_cg_g1 G2 g2_overlap_ms=20, 0.7 / 4, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +11.90 | +11.90 | +11.90 |
| urban_micro_cg_g1 G2 g2_overlap_ms=20, 0.7 / 4, arrival | 100 | I1 | 6 | EDF-drop-530@4 | EDF-drop-530@4 | +4.76 | +4.76 | +4.76 |
| urban_micro_cg_g1 G2 g2_overlap_ms=20, 0.7 / 4, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@2 | PLAN-MPC-mean-delay2@2 | +7.14 | +7.14 | [+4.76, +7.14] |
| urban_micro_cg_g1 G2 g2_overlap_ms=20, 0.7 / 4, arrival | 100 | E | 6 | E/dedup/EDF-drop-530@4 | E/dedup/EDF-drop-530@4 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G2 g2_overlap_ms=20, 0.7 / 4, arrival | 100 | all | 6 | E/dedup/EDF-drop-530@4 | E/dedup/EDF-drop-530@4 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G2 g2_overlap_ms=5, 0.7 / 1, arrival | 200 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@2 | +1.28 | +1.28 | +1.28 |
| urban_micro_cg_g1 G2 g2_overlap_ms=5, 0.7 / 1, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +1.28 | +1.28 | +1.28 |
| urban_micro_cg_g1 G2 g2_overlap_ms=5, 0.7 / 1, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G2 g2_overlap_ms=5, 0.7 / 1, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G2 g2_overlap_ms=5, 0.7 / 1, arrival | 200 | E | 6 | E/dedup/EDF-drop-530@0.5 | E/dedup/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G2 g2_overlap_ms=5, 0.7 / 1, arrival | 200 | all | 6 | E/dedup/EDF-drop-530@0.5 | E/dedup/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G2 g2_overlap_ms=5, 0.7 / 1, arrival | 100 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@2 | +2.38 | +2.38 | +2.38 |
| urban_micro_cg_g1 G2 g2_overlap_ms=5, 0.7 / 1, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@4 | LEND-RR-fixed-priority-0@4 | -4.76 | -4.76 | -4.76 |
| urban_micro_cg_g1 G2 g2_overlap_ms=5, 0.7 / 1, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G2 g2_overlap_ms=5, 0.7 / 1, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G2 g2_overlap_ms=5, 0.7 / 1, arrival | 100 | E | 6 | E/dedup/EDF-drop-530@0.5 | E/dedup/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G2 g2_overlap_ms=5, 0.7 / 1, arrival | 100 | all | 6 | E/dedup/EDF-drop-530@0.5 | E/dedup/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=159, 0.9 / 4, release | 200 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | -1.28 | -1.28 | [-2.56, +0.00] |
| urban_micro_cg_g1 G3 g3_break_ms=159, 0.9 / 4, release | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -20.51 | -20.51 | [-21.79, -19.23] |
| urban_micro_cg_g1 G3 g3_break_ms=159, 0.9 / 4, release | 200 | I1 | 6 | EDF-drop-530@8 | EDF-drop-530@8 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_micro_cg_g1 G3 g3_break_ms=159, 0.9 / 4, release | 200 | I2 | 6 | PLAN-MPC-mean-delay2@1 | PLAN-MPC-mean-delay2@1 | -1.28 | -1.28 | [-2.56, +1.28] |
| urban_micro_cg_g1 G3 g3_break_ms=159, 0.9 / 4, release | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@8 | E/delay-path-difference/EDF-drop-530@8 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_micro_cg_g1 G3 g3_break_ms=159, 0.9 / 4, release | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@8 | E/delay-path-difference/EDF-drop-530@8 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_micro_cg_g1 G3 g3_break_ms=159, 0.9 / 4, release | 100 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=159, 0.9 / 4, release | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -28.57 | -28.57 | -28.57 |
| urban_micro_cg_g1 G3 g3_break_ms=159, 0.9 / 4, release | 100 | I1 | 6 | EDF-drop-530@8 | EDF-drop-530@8 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=159, 0.9 / 4, release | 100 | I2 | 6 | PLAN-MPC-mean-delay2@1 | PLAN-MPC-mean-delay2@1 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=159, 0.9 / 4, release | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@8 | E/delay-path-difference/EDF-drop-530@8 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=159, 0.9 / 4, release | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@8 | E/delay-path-difference/EDF-drop-530@8 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=7, 0.9 / 1, arrival | 200 | I0 | 6 | EXP-rule-2@2 | EXP-rule-2@2 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=7, 0.9 / 1, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=7, 0.9 / 1, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=7, 0.9 / 1, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=7, 0.9 / 1, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=7, 0.9 / 1, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=7, 0.9 / 1, arrival | 100 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@1 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=7, 0.9 / 1, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=7, 0.9 / 1, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=7, 0.9 / 1, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=7, 0.9 / 1, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=7, 0.9 / 1, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=159, 0.9 / 4, arrival | 200 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | -1.28 | -1.28 | -1.28 |
| urban_micro_cg_g1 G3 g3_break_ms=159, 0.9 / 4, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -20.51 | -20.51 | -20.51 |
| urban_micro_cg_g1 G3 g3_break_ms=159, 0.9 / 4, arrival | 200 | I1 | 6 | EDF-drop-530@4 | EDF-drop-530@4 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=159, 0.9 / 4, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@2 | PLAN-MPC-mean-delay2@2 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=159, 0.9 / 4, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@4 | E/delay-path-difference/EDF-drop-530@4 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=159, 0.9 / 4, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@4 | E/delay-path-difference/EDF-drop-530@4 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=159, 0.9 / 4, arrival | 100 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=159, 0.9 / 4, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -28.57 | -28.57 | -28.57 |
| urban_micro_cg_g1 G3 g3_break_ms=159, 0.9 / 4, arrival | 100 | I1 | 6 | EDF-drop-530@4 | EDF-drop-530@4 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=159, 0.9 / 4, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@2 | PLAN-MPC-mean-delay2@2 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=159, 0.9 / 4, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@4 | E/delay-path-difference/EDF-drop-530@4 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=159, 0.9 / 4, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@4 | E/delay-path-difference/EDF-drop-530@4 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=7, 0.9 / 1, release | 200 | I0 | 6 | EXP-rule-2@2 | EXP-rule-2@2 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_micro_cg_g1 G3 g3_break_ms=7, 0.9 / 1, release | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_micro_cg_g1 G3 g3_break_ms=7, 0.9 / 1, release | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_micro_cg_g1 G3 g3_break_ms=7, 0.9 / 1, release | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_micro_cg_g1 G3 g3_break_ms=7, 0.9 / 1, release | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_micro_cg_g1 G3 g3_break_ms=7, 0.9 / 1, release | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_micro_cg_g1 G3 g3_break_ms=7, 0.9 / 1, release | 100 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@1 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=7, 0.9 / 1, release | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=7, 0.9 / 1, release | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=7, 0.9 / 1, release | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=7, 0.9 / 1, release | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=7, 0.9 / 1, release | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G4 long-hold, 1.1 / 4, arrival | 200 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | +8.33 | +8.33 | [+7.29, +8.33] |
| urban_micro_cg_g1 G4 long-hold, 1.1 / 4, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +6.25 | +6.25 | [+5.21, +6.25] |
| urban_micro_cg_g1 G4 long-hold, 1.1 / 4, arrival | 200 | I1 | 6 | EDF-drop-530@4 | EDF-drop-530@4 | +1.04 | +1.04 | [+0.00, +1.04] |
| urban_micro_cg_g1 G4 long-hold, 1.1 / 4, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@4 | PLAN-MPC-mean-delay2@4 | +1.04 | +1.04 | [+0.00, +1.04] |
| urban_micro_cg_g1 G4 long-hold, 1.1 / 4, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@4 | E/delay-path-difference/EDF-drop-530@4 | +1.04 | +1.04 | [+0.00, +1.04] |
| urban_micro_cg_g1 G4 long-hold, 1.1 / 4, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@4 | E/delay-path-difference/EDF-drop-530@4 | +1.04 | +1.04 | [+0.00, +1.04] |
| urban_micro_cg_g1 G4 long-hold, 1.1 / 4, arrival | 100 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | +13.33 | +13.33 | [+11.67, +13.33] |
| urban_micro_cg_g1 G4 long-hold, 1.1 / 4, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +10.00 | +10.00 | [+6.67, +10.00] |
| urban_micro_cg_g1 G4 long-hold, 1.1 / 4, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +1.67 | +1.67 | [+0.00, +1.67] |
| urban_micro_cg_g1 G4 long-hold, 1.1 / 4, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +1.67 | +1.67 | [+0.00, +1.67] |
| urban_micro_cg_g1 G4 long-hold, 1.1 / 4, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +1.67 | +1.67 | [+0.00, +1.67] |
| urban_micro_cg_g1 G4 long-hold, 1.1 / 4, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +1.67 | +1.67 | [+0.00, +1.67] |
| urban_micro_cg_g1 G4 nominal, 0.7 / 1, arrival | 200 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@1 | +3.80 | +3.80 | +3.80 |
| urban_micro_cg_g1 G4 nominal, 0.7 / 1, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +2.53 | +2.53 | +2.53 |
| urban_micro_cg_g1 G4 nominal, 0.7 / 1, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G4 nominal, 0.7 / 1, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G4 nominal, 0.7 / 1, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G4 nominal, 0.7 / 1, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G4 nominal, 0.7 / 1, arrival | 100 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@1 | +6.98 | +6.98 | +6.98 |
| urban_micro_cg_g1 G4 nominal, 0.7 / 1, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@4 | LEND-RR-fixed-priority-0@4 | -2.33 | -2.33 | -2.33 |
| urban_micro_cg_g1 G4 nominal, 0.7 / 1, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G4 nominal, 0.7 / 1, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G4 nominal, 0.7 / 1, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G4 nominal, 0.7 / 1, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G4 nominal, 0.7 / 1, release | 200 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@1 | +3.80 | +3.80 | [+2.53, +5.06] |
| urban_micro_cg_g1 G4 nominal, 0.7 / 1, release | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +5.06 | +5.06 | [+3.80, +6.33] |
| urban_micro_cg_g1 G4 nominal, 0.7 / 1, release | 200 | I1 | 6 | EDF-drop-530@8 | EDF-drop-530@8 | +0.00 | +0.00 | [-1.27, +1.27] |
| urban_micro_cg_g1 G4 nominal, 0.7 / 1, release | 200 | I2 | 6 | PLAN-MPC-mean-delay2@8 | PLAN-MPC-mean-delay2@8 | +0.00 | +0.00 | [-1.27, +1.27] |
| urban_micro_cg_g1 G4 nominal, 0.7 / 1, release | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@8 | E/delay-path-difference/EDF-drop-530@8 | +0.00 | +0.00 | [-1.27, +1.27] |
| urban_micro_cg_g1 G4 nominal, 0.7 / 1, release | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@8 | E/delay-path-difference/EDF-drop-530@8 | +0.00 | +0.00 | [-1.27, +1.27] |
| urban_micro_cg_g1 G4 nominal, 0.7 / 1, release | 100 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@1 | +6.98 | +6.98 | +6.98 |
| urban_micro_cg_g1 G4 nominal, 0.7 / 1, release | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@4 | LEND-RR-fixed-priority-0@4 | +2.33 | +2.33 | +2.33 |
| urban_micro_cg_g1 G4 nominal, 0.7 / 1, release | 100 | I1 | 6 | EDF-drop-530@8 | EDF-drop-530@8 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G4 nominal, 0.7 / 1, release | 100 | I2 | 6 | PLAN-MPC-mean-delay2@8 | PLAN-MPC-mean-delay2@8 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G4 nominal, 0.7 / 1, release | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@8 | E/delay-path-difference/EDF-drop-530@8 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G4 nominal, 0.7 / 1, release | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@8 | E/delay-path-difference/EDF-drop-530@8 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G4 long-hold, 1.1 / 4, release | 200 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | +3.12 | +3.12 | [+2.08, +4.17] |
| urban_micro_cg_g1 G4 long-hold, 1.1 / 4, release | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -6.25 | -6.25 | [-7.29, -5.21] |
| urban_micro_cg_g1 G4 long-hold, 1.1 / 4, release | 200 | I1 | 6 | EDF-drop-530@4 | EDF-drop-530@0.5 | +0.00 | +3.12 | [+2.08, +4.17] |
| urban_micro_cg_g1 G4 long-hold, 1.1 / 4, release | 200 | I2 | 6 | PLAN-MPC-mean-delay2@8 | PLAN-MPC-mean-delay2@8 | +0.00 | +0.00 | [-1.04, +1.04] |
| urban_micro_cg_g1 G4 long-hold, 1.1 / 4, release | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@4 | E/pace-always/EDF-drop-530@4 | +0.00 | +0.00 | [-1.04, +1.04] |
| urban_micro_cg_g1 G4 long-hold, 1.1 / 4, release | 200 | all | 6 | PLAN-MPC-mean-delay2@8 | PLAN-MPC-mean-delay2@8 | +0.00 | +0.00 | [-1.04, +1.04] |
| urban_micro_cg_g1 G4 long-hold, 1.1 / 4, release | 100 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | +5.00 | +5.00 | +5.00 |
| urban_micro_cg_g1 G4 long-hold, 1.1 / 4, release | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -10.00 | -10.00 | -10.00 |
| urban_micro_cg_g1 G4 long-hold, 1.1 / 4, release | 100 | I1 | 6 | EDF-drop-530@4 | EDF-drop-530@4 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G4 long-hold, 1.1 / 4, release | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | -1.67 | -1.67 | [-1.67, +1.67] |
| urban_micro_cg_g1 G4 long-hold, 1.1 / 4, release | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@4 | E/delay-path-difference/EDF-drop-530@4 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G4 long-hold, 1.1 / 4, release | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@4 | E/delay-path-difference/EDF-drop-530@4 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G5 g5_intra_ratio=3, 1.0 / 4, arrival | 200 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@8 | +1.28 | +1.28 | +1.28 |
| urban_micro_cg_g1 G5 g5_intra_ratio=3, 1.0 / 4, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -3.85 | -3.85 | -3.85 |
| urban_micro_cg_g1 G5 g5_intra_ratio=3, 1.0 / 4, arrival | 200 | I1 | 6 | EDF-drop-530@4 | EDF-drop-530@4 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G5 g5_intra_ratio=3, 1.0 / 4, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@2 | PLAN-MPC-mean-delay2@2 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G5 g5_intra_ratio=3, 1.0 / 4, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@4 | E/delay-path-difference/EDF-drop-530@4 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G5 g5_intra_ratio=3, 1.0 / 4, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@4 | E/delay-path-difference/EDF-drop-530@4 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G5 g5_intra_ratio=3, 1.0 / 4, arrival | 100 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | +2.38 | +2.38 | +2.38 |
| urban_micro_cg_g1 G5 g5_intra_ratio=3, 1.0 / 4, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -7.14 | -7.14 | -7.14 |
| urban_micro_cg_g1 G5 g5_intra_ratio=3, 1.0 / 4, arrival | 100 | I1 | 6 | EDF-drop-530@4 | EDF-drop-530@4 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G5 g5_intra_ratio=3, 1.0 / 4, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@2 | PLAN-MPC-mean-delay2@2 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G5 g5_intra_ratio=3, 1.0 / 4, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@4 | E/delay-path-difference/EDF-drop-530@4 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G5 g5_intra_ratio=3, 1.0 / 4, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@4 | E/delay-path-difference/EDF-drop-530@4 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G5 g5_intra_ratio=2, 1.0 / 1, arrival | 200 | I0 | 6 | EXP-rule-2@2 | EXP-rule-2@2 | +5.13 | +5.13 | [+3.85, +5.13] |
| urban_micro_cg_g1 G5 g5_intra_ratio=2, 1.0 / 1, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +6.41 | +6.41 | [+5.13, +6.41] |
| urban_micro_cg_g1 G5 g5_intra_ratio=2, 1.0 / 1, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G5 g5_intra_ratio=2, 1.0 / 1, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G5 g5_intra_ratio=2, 1.0 / 1, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G5 g5_intra_ratio=2, 1.0 / 1, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G5 g5_intra_ratio=2, 1.0 / 1, arrival | 100 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@2 | +9.52 | +9.52 | [+7.14, +9.52] |
| urban_micro_cg_g1 G5 g5_intra_ratio=2, 1.0 / 1, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +11.90 | +11.90 | [+9.52, +11.90] |
| urban_micro_cg_g1 G5 g5_intra_ratio=2, 1.0 / 1, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G5 g5_intra_ratio=2, 1.0 / 1, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G5 g5_intra_ratio=2, 1.0 / 1, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G5 g5_intra_ratio=2, 1.0 / 1, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 1.1 / 1, arrival | 200 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@4 | +1.28 | +1.28 | +1.28 |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 1.1 / 1, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +1.28 | +1.28 | +1.28 |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 1.1 / 1, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 1.1 / 1, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 1.1 / 1, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 1.1 / 1, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 1.1 / 1, arrival | 100 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@4 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 1.1 / 1, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 1.1 / 1, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 1.1 / 1, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 1.1 / 1, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 1.1 / 1, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 1.1 / 4, arrival | 200 | I0 | 6 | EXP-rule-2@8 | EXP-rule-2@8 | +6.41 | +6.41 | +6.41 |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 1.1 / 4, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +3.85 | +3.85 | +3.85 |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 1.1 / 4, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 1.1 / 4, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 1.1 / 4, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 1.1 / 4, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 1.1 / 4, arrival | 100 | I0 | 6 | EXP-rule-2@8 | EXP-rule-2@8 | +9.52 | +9.52 | +9.52 |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 1.1 / 4, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +2.38 | +2.38 | +2.38 |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 1.1 / 4, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 1.1 / 4, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 1.1 / 4, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 1.1 / 4, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 1.1 / 1, release | 200 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@4 | +3.85 | +2.56 | [+1.28, +3.85] |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 1.1 / 1, release | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +2.56 | +2.56 | [+1.28, +3.85] |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 1.1 / 1, release | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 1.1 / 1, release | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 1.1 / 1, release | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 1.1 / 1, release | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 1.1 / 1, release | 100 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@4 | +0.00 | -2.38 | -2.38 |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 1.1 / 1, release | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@4 | LEND-RR-fixed-priority-0@4 | -11.90 | -11.90 | -11.90 |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 1.1 / 1, release | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 1.1 / 1, release | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 1.1 / 1, release | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 1.1 / 1, release | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 1.1 / 4, release | 200 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@8 | +10.26 | +10.26 | [+8.97, +11.54] |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 1.1 / 4, release | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -5.13 | -5.13 | [-6.41, -3.85] |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 1.1 / 4, release | 200 | I1 | 6 | EDF-drop-530@2 | EDF-drop-530@2 | -2.56 | -2.56 | [-3.85, +1.28] |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 1.1 / 4, release | 200 | I2 | 6 | PLAN-MPC-mean-delay2@2 | PLAN-MPC-mean-delay2@2 | -3.85 | -3.85 | [-5.13, +2.56] |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 1.1 / 4, release | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@2 | E/delay-path-difference/EDF-drop-530@2 | -2.56 | -2.56 | [-3.85, +1.28] |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 1.1 / 4, release | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@2 | E/delay-path-difference/EDF-drop-530@2 | -2.56 | -2.56 | [-3.85, +1.28] |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 1.1 / 4, release | 100 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | +11.90 | +11.90 | +11.90 |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 1.1 / 4, release | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -9.52 | -9.52 | [-9.52, -2.38] |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 1.1 / 4, release | 100 | I1 | 6 | EDF-drop-530@1 | EDF-drop-530@1 | -2.38 | -2.38 | [-2.38, +0.00] |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 1.1 / 4, release | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | -7.14 | -7.14 | [-7.14, +2.38] |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 1.1 / 4, release | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@1 | -2.38 | -2.38 | [-2.38, +0.00] |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 1.1 / 4, release | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@1 | -2.38 | -2.38 | [-2.38, +0.00] |
| n78_smec_tdd_cg_g2_g4 G1 nominal, 1.0 / 4, arrival | 200 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@1 | -3.85 | -3.85 | [-3.85, -2.56] |
| n78_smec_tdd_cg_g2_g4 G1 nominal, 1.0 / 4, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@4 | LEND-RR-fixed-priority-0@4 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G1 nominal, 1.0 / 4, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G1 nominal, 1.0 / 4, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G1 nominal, 1.0 / 4, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G1 nominal, 1.0 / 4, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G1 nominal, 1.0 / 4, arrival | 100 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@0.5 | -7.14 | -7.14 | [-7.14, -4.76] |
| n78_smec_tdd_cg_g2_g4 G1 nominal, 1.0 / 4, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@2 | LEND-RR-fixed-priority-0@2 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G1 nominal, 1.0 / 4, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G1 nominal, 1.0 / 4, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G1 nominal, 1.0 / 4, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G1 nominal, 1.0 / 4, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G1 max-gap, 1.1 / 1, arrival | 200 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@1 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G1 max-gap, 1.1 / 1, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@4 | LEND-RR-fixed-priority-0@4 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G1 max-gap, 1.1 / 1, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G1 max-gap, 1.1 / 1, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G1 max-gap, 1.1 / 1, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G1 max-gap, 1.1 / 1, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G1 max-gap, 1.1 / 1, arrival | 100 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@1 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G1 max-gap, 1.1 / 1, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@2 | LEND-RR-fixed-priority-0@2 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G1 max-gap, 1.1 / 1, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G1 max-gap, 1.1 / 1, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G1 max-gap, 1.1 / 1, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G1 max-gap, 1.1 / 1, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=20, 0.7 / 1, arrival | 200 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=20, 0.7 / 1, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@0.5 | LEND-RR-fixed-priority-0@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=20, 0.7 / 1, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=20, 0.7 / 1, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=20, 0.7 / 1, arrival | 200 | E | 6 | E/dedup/EDF-drop-530@0.5 | E/dedup/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=20, 0.7 / 1, arrival | 200 | all | 6 | E/dedup/EDF-drop-530@0.5 | E/dedup/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=20, 0.7 / 1, arrival | 100 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=20, 0.7 / 1, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@0.5 | LEND-RR-fixed-priority-0@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=20, 0.7 / 1, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=20, 0.7 / 1, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=20, 0.7 / 1, arrival | 100 | E | 6 | E/dedup/EDF-drop-530@0.5 | E/dedup/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=20, 0.7 / 1, arrival | 100 | all | 6 | E/dedup/EDF-drop-530@0.5 | E/dedup/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=5, 1.1 / 4, arrival | 200 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@1 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=5, 1.1 / 4, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@4 | LEND-RR-fixed-priority-0@8 | +1.28 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=5, 1.1 / 4, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=5, 1.1 / 4, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=5, 1.1 / 4, arrival | 200 | E | 6 | E/dedup/EDF-drop-530@0.5 | E/dedup/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=5, 1.1 / 4, arrival | 200 | all | 6 | E/dedup/EDF-drop-530@0.5 | E/dedup/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=5, 1.1 / 4, arrival | 100 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@1 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=5, 1.1 / 4, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@2 | LEND-RR-fixed-priority-0@8 | +2.38 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=5, 1.1 / 4, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=5, 1.1 / 4, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=5, 1.1 / 4, arrival | 100 | E | 6 | E/dedup/EDF-drop-530@0.5 | E/dedup/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=5, 1.1 / 4, arrival | 100 | all | 6 | E/dedup/EDF-drop-530@0.5 | E/dedup/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 0.7 / 4, release | 200 | I0 | 6 | EXP-rule-2@2 | EXP-rule-2@2 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 0.7 / 4, release | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@1 | LEND-RR-fixed-priority-0@1 | -3.85 | -3.85 | -3.85 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 0.7 / 4, release | 200 | I1 | 6 | EDF-drop-530@1 | EDF-drop-530@1 | +0.00 | +0.00 | [-3.85, +3.85] |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 0.7 / 4, release | 200 | I2 | 6 | PLAN-MPC-mean-delay2@1 | PLAN-MPC-mean-delay2@1 | +0.00 | +0.00 | [-2.56, +2.56] |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 0.7 / 4, release | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@1 | +0.00 | +0.00 | [-3.85, +3.85] |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 0.7 / 4, release | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@1 | +0.00 | +0.00 | [-3.85, +3.85] |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 0.7 / 4, release | 100 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@1 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 0.7 / 4, release | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@0.5 | LEND-RR-fixed-priority-0@0.5 | -16.67 | -16.67 | -16.67 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 0.7 / 4, release | 100 | I1 | 6 | EDF-drop-530@1 | EDF-drop-530@1 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 0.7 / 4, release | 100 | I2 | 6 | PLAN-MPC-mean-delay2@1 | PLAN-MPC-mean-delay2@1 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 0.7 / 4, release | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@1 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 0.7 / 4, release | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@1 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 0.7 / 4, arrival | 200 | I0 | 6 | EXP-rule-2@2 | EXP-rule-2@2 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 0.7 / 4, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@1 | LEND-RR-fixed-priority-0@1 | -3.85 | -3.85 | -3.85 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 0.7 / 4, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 0.7 / 4, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 0.7 / 4, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 0.7 / 4, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 0.7 / 4, arrival | 100 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@1 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 0.7 / 4, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@0.5 | LEND-RR-fixed-priority-0@0.5 | -16.67 | -16.67 | -16.67 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 0.7 / 4, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 0.7 / 4, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 0.7 / 4, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=7, 0.7 / 4, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 0.9 / 1, arrival | 200 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 0.9 / 1, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@0.5 | LEND-RR-fixed-priority-0@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 0.9 / 1, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 0.9 / 1, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 0.9 / 1, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 0.9 / 1, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 0.9 / 1, arrival | 100 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 0.9 / 1, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@0.5 | LEND-RR-fixed-priority-0@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 0.9 / 1, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 0.9 / 1, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 0.9 / 1, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 0.9 / 1, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 0.9 / 1, release | 200 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@2 | +1.28 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 0.9 / 1, release | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@0.5 | LEND-RR-fixed-priority-0@1 | +1.28 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 0.9 / 1, release | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@1 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 0.9 / 1, release | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 0.9 / 1, release | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@1 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 0.9 / 1, release | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@1 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 0.9 / 1, release | 100 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 0.9 / 1, release | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@0.5 | LEND-RR-fixed-priority-0@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 0.9 / 1, release | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 0.9 / 1, release | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 0.9 / 1, release | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G3 g3_break_ms=159, 0.9 / 1, release | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 1.1 / 4, arrival | 200 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@1 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 1.1 / 4, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@4 | LEND-RR-fixed-priority-0@8 | +1.27 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 1.1 / 4, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 1.1 / 4, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 1.1 / 4, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 1.1 / 4, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 1.1 / 4, arrival | 100 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@1 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 1.1 / 4, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@2 | LEND-RR-fixed-priority-0@8 | +2.33 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 1.1 / 4, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 1.1 / 4, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 1.1 / 4, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 1.1 / 4, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 0.9 / 1, arrival | 200 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 0.9 / 1, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@0.5 | LEND-RR-fixed-priority-0@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 0.9 / 1, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 0.9 / 1, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 0.9 / 1, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 0.9 / 1, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 0.9 / 1, arrival | 100 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 0.9 / 1, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@0.5 | LEND-RR-fixed-priority-0@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 0.9 / 1, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 0.9 / 1, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 0.9 / 1, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 0.9 / 1, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 0.9 / 1, release | 200 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 0.9 / 1, release | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@0.5 | LEND-RR-fixed-priority-0@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 0.9 / 1, release | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 0.9 / 1, release | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 0.9 / 1, release | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 0.9 / 1, release | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 0.9 / 1, release | 100 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 0.9 / 1, release | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@0.5 | LEND-RR-fixed-priority-0@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 0.9 / 1, release | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 0.9 / 1, release | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 0.9 / 1, release | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 long-hold, 0.9 / 1, release | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 1.1 / 4, release | 200 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@1 | +2.53 | +2.53 | [+1.27, +2.53] |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 1.1 / 4, release | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@4 | LEND-RR-fixed-priority-0@8 | +5.06 | +2.53 | [+1.27, +2.53] |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 1.1 / 4, release | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +1.27 | +1.27 | [+0.00, +1.27] |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 1.1 / 4, release | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +2.53 | +2.53 | [+0.00, +2.53] |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 1.1 / 4, release | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +1.27 | +1.27 | [+0.00, +1.27] |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 1.1 / 4, release | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +1.27 | +1.27 | [+0.00, +1.27] |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 1.1 / 4, release | 100 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@1 | +4.65 | +4.65 | [+2.33, +4.65] |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 1.1 / 4, release | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@2 | LEND-RR-fixed-priority-0@8 | +9.30 | +4.65 | [+2.33, +4.65] |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 1.1 / 4, release | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +2.33 | +2.33 | [+0.00, +2.33] |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 1.1 / 4, release | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +4.65 | +4.65 | [+0.00, +4.65] |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 1.1 / 4, release | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +2.33 | +2.33 | [+0.00, +2.33] |
| n78_smec_tdd_cg_g2_g4 G4 nominal, 1.1 / 4, release | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +2.33 | +2.33 | [+0.00, +2.33] |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=3, 1.0 / 1, arrival | 200 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@1 | +6.41 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=3, 1.0 / 1, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@0.5 | LEND-RR-fixed-priority-0@4 | +7.69 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=3, 1.0 / 1, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=3, 1.0 / 1, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=3, 1.0 / 1, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=3, 1.0 / 1, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=3, 1.0 / 1, arrival | 100 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@1 | +11.90 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=3, 1.0 / 1, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@0.5 | LEND-RR-fixed-priority-0@4 | +14.29 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=3, 1.0 / 1, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=3, 1.0 / 1, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=3, 1.0 / 1, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=3, 1.0 / 1, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=2, 0.9 / 4, arrival | 200 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@1 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=2, 0.9 / 4, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@4 | LEND-RR-fixed-priority-0@8 | +5.13 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=2, 0.9 / 4, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=2, 0.9 / 4, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=2, 0.9 / 4, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=2, 0.9 / 4, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=2, 0.9 / 4, arrival | 100 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@0.5 | +7.14 | +7.14 | [+4.76, +7.14] |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=2, 0.9 / 4, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@2 | LEND-RR-fixed-priority-0@8 | +7.14 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=2, 0.9 / 4, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=2, 0.9 / 4, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=2, 0.9 / 4, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G5 g5_intra_ratio=2, 0.9 / 4, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 1.1 / 1, arrival | 200 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@0.5 | +1.28 | +1.28 | +1.28 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 1.1 / 1, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@0.5 | LEND-RR-fixed-priority-0@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 1.1 / 1, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 1.1 / 1, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 1.1 / 1, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 1.1 / 1, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 1.1 / 1, arrival | 100 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@0.5 | +2.38 | +2.38 | +2.38 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 1.1 / 1, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@0.5 | LEND-RR-fixed-priority-0@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 1.1 / 1, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 1.1 / 1, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 1.1 / 1, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 1.1 / 1, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 1.0 / 4, arrival | 200 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@1 | -1.28 | -2.56 | -2.56 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 1.0 / 4, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@4 | LEND-RR-fixed-priority-0@4 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 1.0 / 4, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 1.0 / 4, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 1.0 / 4, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 1.0 / 4, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 1.0 / 4, arrival | 100 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@0.5 | -2.38 | -2.38 | -2.38 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 1.0 / 4, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@2 | LEND-RR-fixed-priority-0@2 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 1.0 / 4, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 1.0 / 4, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 1.0 / 4, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 1.0 / 4, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 1.0 / 4, release | 200 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@1 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 1.0 / 4, release | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@4 | LEND-RR-fixed-priority-0@4 | +1.28 | +1.28 | +1.28 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 1.0 / 4, release | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 1.0 / 4, release | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 1.0 / 4, release | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 1.0 / 4, release | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 1.0 / 4, release | 100 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@1 | +2.38 | -4.76 | -4.76 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 1.0 / 4, release | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@4 | LEND-RR-fixed-priority-0@4 | +2.38 | +2.38 | +2.38 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 1.0 / 4, release | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 1.0 / 4, release | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 1.0 / 4, release | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=5, 1.0 / 4, release | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 1.1 / 1, release | 200 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@1 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 1.1 / 1, release | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@0.5 | LEND-RR-fixed-priority-0@1 | +1.28 | +1.28 | +1.28 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 1.1 / 1, release | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 1.1 / 1, release | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 1.1 / 1, release | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 1.1 / 1, release | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 1.1 / 1, release | 100 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@1 | +4.76 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 1.1 / 1, release | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@0.5 | LEND-RR-fixed-priority-0@1 | +2.38 | +2.38 | +2.38 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 1.1 / 1, release | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 1.1 / 1, release | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 1.1 / 1, release | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| n78_smec_tdd_cg_g2_g4 G6 g6_hold_ms=20, 1.1 / 1, release | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_macro_vr_g3 G1 max-gap, 0.9 / 4, arrival | 200 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@1 | +16.67 | +2.56 | [+1.28, +2.56] |
| urban_macro_vr_g3 G1 max-gap, 0.9 / 4, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@4 | LEND-RR-fixed-priority-0@4 | +29.49 | +29.49 | [+28.21, +29.49] |
| urban_macro_vr_g3 G1 max-gap, 0.9 / 4, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +8.97 | +8.97 | [+7.69, +8.97] |
| urban_macro_vr_g3 G1 max-gap, 0.9 / 4, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +8.97 | +8.97 | [+7.69, +8.97] |
| urban_macro_vr_g3 G1 max-gap, 0.9 / 4, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/stale/EDF-drop-530@0.5 | +11.54 | +8.97 | [+7.69, +8.97] |
| urban_macro_vr_g3 G1 max-gap, 0.9 / 4, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/stale/EDF-drop-530@0.5 | +11.54 | +8.97 | [+7.69, +8.97] |
| urban_macro_vr_g3 G1 max-gap, 0.9 / 4, arrival | 100 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@1 | +19.05 | +2.38 | [+0.00, +2.38] |
| urban_macro_vr_g3 G1 max-gap, 0.9 / 4, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@4 | LEND-RR-fixed-priority-0@4 | +33.33 | +33.33 | [+30.95, +33.33] |
| urban_macro_vr_g3 G1 max-gap, 0.9 / 4, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +11.90 | +11.90 | [+9.52, +11.90] |
| urban_macro_vr_g3 G1 max-gap, 0.9 / 4, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +11.90 | +11.90 | [+9.52, +11.90] |
| urban_macro_vr_g3 G1 max-gap, 0.9 / 4, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/pace-2x/EDF-drop-530@0.5 | +16.67 | +14.29 | [+11.90, +14.29] |
| urban_macro_vr_g3 G1 max-gap, 0.9 / 4, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/pace-2x/EDF-drop-530@0.5 | +16.67 | +14.29 | [+11.90, +14.29] |
| urban_macro_vr_g3 G1 nominal, 0.9 / 1, arrival | 200 | I0 | 6 | EXP-rule-2@2 | EXP-rule-2@2 | -2.56 | -2.56 | [-3.85, +0.00] |
| urban_macro_vr_g3 G1 nominal, 0.9 / 1, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -15.38 | -15.38 | [-16.67, -12.82] |
| urban_macro_vr_g3 G1 nominal, 0.9 / 1, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | -2.56 | -2.56 | [-3.85, +0.00] |
| urban_macro_vr_g3 G1 nominal, 0.9 / 1, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | -2.56 | -2.56 | [-3.85, +0.00] |
| urban_macro_vr_g3 G1 nominal, 0.9 / 1, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -1.28 | -1.28 | [-2.56, +1.28] |
| urban_macro_vr_g3 G1 nominal, 0.9 / 1, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -1.28 | -1.28 | [-2.56, +1.28] |
| urban_macro_vr_g3 G1 nominal, 0.9 / 1, arrival | 100 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@1 | -11.90 | -11.90 | [-14.29, -7.14] |
| urban_macro_vr_g3 G1 nominal, 0.9 / 1, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -23.81 | -23.81 | [-26.19, -19.05] |
| urban_macro_vr_g3 G1 nominal, 0.9 / 1, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | -4.76 | -4.76 | [-7.14, +0.00] |
| urban_macro_vr_g3 G1 nominal, 0.9 / 1, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | -4.76 | -4.76 | [-7.14, +0.00] |
| urban_macro_vr_g3 G1 nominal, 0.9 / 1, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -2.38 | -2.38 | [-4.76, +2.38] |
| urban_macro_vr_g3 G1 nominal, 0.9 / 1, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -2.38 | -2.38 | [-4.76, +2.38] |
| urban_macro_vr_g3 G2 g2_overlap_ms=5, 1.0 / 1, arrival | 200 | I0 | 6 | EXP-rule-2@2 | EXP-rule-2@2 | +1.28 | +1.28 | [+0.00, +2.56] |
| urban_macro_vr_g3 G2 g2_overlap_ms=5, 1.0 / 1, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +1.28 | +1.28 | [+0.00, +2.56] |
| urban_macro_vr_g3 G2 g2_overlap_ms=5, 1.0 / 1, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +1.28 | +1.28 | [+0.00, +2.56] |
| urban_macro_vr_g3 G2 g2_overlap_ms=5, 1.0 / 1, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +1.28 | +1.28 | [+0.00, +2.56] |
| urban_macro_vr_g3 G2 g2_overlap_ms=5, 1.0 / 1, arrival | 200 | E | 6 | E/dedup/EDF-drop-530@0.5 | E/dedup/EDF-drop-530@0.5 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_macro_vr_g3 G2 g2_overlap_ms=5, 1.0 / 1, arrival | 200 | all | 6 | E/dedup/EDF-drop-530@0.5 | E/dedup/EDF-drop-530@0.5 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_macro_vr_g3 G2 g2_overlap_ms=5, 1.0 / 1, arrival | 100 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@1 | +2.38 | -4.76 | [-7.14, -2.38] |
| urban_macro_vr_g3 G2 g2_overlap_ms=5, 1.0 / 1, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@2 | LEND-RR-fixed-priority-0@2 | -30.95 | -30.95 | [-33.33, -28.57] |
| urban_macro_vr_g3 G2 g2_overlap_ms=5, 1.0 / 1, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +2.38 | +2.38 | [+0.00, +4.76] |
| urban_macro_vr_g3 G2 g2_overlap_ms=5, 1.0 / 1, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +2.38 | +2.38 | [+0.00, +4.76] |
| urban_macro_vr_g3 G2 g2_overlap_ms=5, 1.0 / 1, arrival | 100 | E | 6 | E/dedup/EDF-drop-530@0.5 | E/dedup/EDF-drop-530@0.5 | +0.00 | +0.00 | [-2.38, +2.38] |
| urban_macro_vr_g3 G2 g2_overlap_ms=5, 1.0 / 1, arrival | 100 | all | 6 | E/dedup/EDF-drop-530@0.5 | E/dedup/EDF-drop-530@0.5 | +0.00 | +0.00 | [-2.38, +2.38] |
| urban_macro_vr_g3 G2 g2_overlap_ms=20, 1.0 / 4, arrival | 200 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | +5.13 | +5.13 | [+3.85, +6.41] |
| urban_macro_vr_g3 G2 g2_overlap_ms=20, 1.0 / 4, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +0.00 | +0.00 | [-2.56, +1.28] |
| urban_macro_vr_g3 G2 g2_overlap_ms=20, 1.0 / 4, arrival | 200 | I1 | 6 | EDF-drop-530@1 | EDF-drop-530@1 | +6.41 | +6.41 | [+1.28, +7.69] |
| urban_macro_vr_g3 G2 g2_overlap_ms=20, 1.0 / 4, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +6.41 | +6.41 | [+1.28, +10.26] |
| urban_macro_vr_g3 G2 g2_overlap_ms=20, 1.0 / 4, arrival | 200 | E | 6 | E/dedup/EDF-drop-530@1 | E/dedup/EDF-drop-530@1 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_macro_vr_g3 G2 g2_overlap_ms=20, 1.0 / 4, arrival | 200 | all | 6 | E/dedup/EDF-drop-530@1 | E/dedup/EDF-drop-530@1 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_macro_vr_g3 G2 g2_overlap_ms=20, 1.0 / 4, arrival | 100 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@2 | +4.76 | +2.38 | [+0.00, +4.76] |
| urban_macro_vr_g3 G2 g2_overlap_ms=20, 1.0 / 4, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +2.38 | +2.38 | [+0.00, +4.76] |
| urban_macro_vr_g3 G2 g2_overlap_ms=20, 1.0 / 4, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +11.90 | +11.90 | [+7.14, +14.29] |
| urban_macro_vr_g3 G2 g2_overlap_ms=20, 1.0 / 4, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +11.90 | +11.90 | [+7.14, +14.29] |
| urban_macro_vr_g3 G2 g2_overlap_ms=20, 1.0 / 4, arrival | 100 | E | 6 | E/dedup/EDF-drop-530@0.5 | E/dedup/EDF-drop-530@0.5 | +0.00 | +0.00 | [-2.38, +2.38] |
| urban_macro_vr_g3 G2 g2_overlap_ms=20, 1.0 / 4, arrival | 100 | all | 6 | E/dedup/EDF-drop-530@0.5 | E/dedup/EDF-drop-530@0.5 | +0.00 | +0.00 | [-2.38, +2.38] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 1.1 / 4, arrival | 200 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | -5.13 | -5.13 | [-5.13, -3.85] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 1.1 / 4, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -42.31 | -42.31 | [-42.31, -25.64] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 1.1 / 4, arrival | 200 | I1 | 6 | EDF-drop-530@1 | EDF-drop-530@1 | -1.28 | -1.28 | [-1.28, +0.00] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 1.1 / 4, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | -1.28 | -1.28 | [-1.28, +0.00] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 1.1 / 4, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@1 | -1.28 | -1.28 | [-1.28, +0.00] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 1.1 / 4, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@1 | -1.28 | -1.28 | [-1.28, +0.00] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 1.1 / 4, arrival | 100 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@1 | -7.14 | -7.14 | [-7.14, -4.76] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 1.1 / 4, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -54.76 | -54.76 | [-54.76, -40.48] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 1.1 / 4, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | -2.38 | -2.38 | [-2.38, +0.00] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 1.1 / 4, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | -2.38 | -2.38 | [-2.38, +0.00] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 1.1 / 4, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -2.38 | -2.38 | [-2.38, +0.00] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 1.1 / 4, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -2.38 | -2.38 | [-2.38, +0.00] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 1.1 / 1, release | 200 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@2 | +0.00 | -3.85 | [-5.13, -2.56] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 1.1 / 1, release | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 1.1 / 1, release | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 1.1 / 1, release | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 1.1 / 1, release | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 1.1 / 1, release | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 1.1 / 1, release | 100 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@2 | +0.00 | +0.00 | [-2.38, +2.38] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 1.1 / 1, release | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +0.00 | +0.00 | [-2.38, +2.38] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 1.1 / 1, release | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | [-2.38, +2.38] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 1.1 / 1, release | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | [-2.38, +2.38] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 1.1 / 1, release | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | [-2.38, +2.38] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 1.1 / 1, release | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | [-2.38, +2.38] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 1.1 / 1, arrival | 200 | I0 | 6 | EXP-rule-2@2 | EXP-rule-2@2 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 1.1 / 1, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 1.1 / 1, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 1.1 / 1, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 1.1 / 1, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 1.1 / 1, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 1.1 / 1, arrival | 100 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@0.5 | +0.00 | +0.00 | [-2.38, +2.38] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 1.1 / 1, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@4 | LEND-RR-fixed-priority-0@4 | -11.90 | -11.90 | [-14.29, -9.52] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 1.1 / 1, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | [-2.38, +2.38] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 1.1 / 1, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | [-2.38, +2.38] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 1.1 / 1, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | [-2.38, +2.38] |
| urban_macro_vr_g3 G3 g3_break_ms=7, 1.1 / 1, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | [-2.38, +2.38] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 1.1 / 4, release | 200 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | -1.28 | -1.28 | [-1.28, +0.00] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 1.1 / 4, release | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@4 | -19.23 | -19.23 | [-19.23, -17.95] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 1.1 / 4, release | 200 | I1 | 6 | EDF-drop-530@1 | EDF-drop-530@1 | -1.28 | -1.28 | [-1.28, +0.00] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 1.1 / 4, release | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | -3.85 | -3.85 | [-3.85, +0.00] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 1.1 / 4, release | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@1 | -1.28 | -1.28 | [-1.28, +0.00] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 1.1 / 4, release | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@1 | -1.28 | -1.28 | [-1.28, +0.00] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 1.1 / 4, release | 100 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | -2.38 | -2.38 | [-2.38, +0.00] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 1.1 / 4, release | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@4 | -21.43 | -21.43 | [-21.43, -19.05] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 1.1 / 4, release | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | -4.76 | -4.76 | [-4.76, +0.00] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 1.1 / 4, release | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | -4.76 | -4.76 | [-4.76, +0.00] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 1.1 / 4, release | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -4.76 | -4.76 | [-4.76, +0.00] |
| urban_macro_vr_g3 G3 g3_break_ms=159, 1.1 / 4, release | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -4.76 | -4.76 | [-4.76, +0.00] |
| urban_macro_vr_g3 G4 long-hold, 0.7 / 4, release | 200 | I0 | 6 | EXP-rule-2@8 | EXP-rule-2@8 | +1.04 | +1.04 | [+0.00, +2.08] |
| urban_macro_vr_g3 G4 long-hold, 0.7 / 4, release | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@4 | -5.21 | -5.21 | [-6.25, -4.17] |
| urban_macro_vr_g3 G4 long-hold, 0.7 / 4, release | 200 | I1 | 6 | EDF-drop-530@8 | EDF-drop-530@8 | +0.00 | +0.00 | [-1.04, +1.04] |
| urban_macro_vr_g3 G4 long-hold, 0.7 / 4, release | 200 | I2 | 6 | PLAN-MPC-mean-delay2@1 | PLAN-MPC-mean-delay2@1 | -1.04 | -1.04 | [-2.08, +0.00] |
| urban_macro_vr_g3 G4 long-hold, 0.7 / 4, release | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@8 | E/delay-path-difference/EDF-drop-530@8 | +0.00 | +0.00 | [-1.04, +1.04] |
| urban_macro_vr_g3 G4 long-hold, 0.7 / 4, release | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@8 | E/delay-path-difference/EDF-drop-530@8 | +0.00 | +0.00 | [-1.04, +1.04] |
| urban_macro_vr_g3 G4 long-hold, 0.7 / 4, release | 100 | I0 | 6 | EXP-rule-2@8 | EXP-rule-2@8 | +1.67 | +1.67 | [+0.00, +3.33] |
| urban_macro_vr_g3 G4 long-hold, 0.7 / 4, release | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@4 | -8.33 | -8.33 | [-10.00, -6.67] |
| urban_macro_vr_g3 G4 long-hold, 0.7 / 4, release | 100 | I1 | 6 | EDF-drop-530@8 | EDF-drop-530@8 | +0.00 | +0.00 | [-1.67, +1.67] |
| urban_macro_vr_g3 G4 long-hold, 0.7 / 4, release | 100 | I2 | 6 | PLAN-MPC-mean-delay2@1 | PLAN-MPC-mean-delay2@1 | -1.67 | -1.67 | [-3.33, +0.00] |
| urban_macro_vr_g3 G4 long-hold, 0.7 / 4, release | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@8 | E/delay-path-difference/EDF-drop-530@8 | +0.00 | +0.00 | [-1.67, +1.67] |
| urban_macro_vr_g3 G4 long-hold, 0.7 / 4, release | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@8 | E/delay-path-difference/EDF-drop-530@8 | +0.00 | +0.00 | [-1.67, +1.67] |
| urban_macro_vr_g3 G4 long-hold-240, 0.9 / 4, release | 200 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | +0.00 | +0.00 | [-1.04, +1.04] |
| urban_macro_vr_g3 G4 long-hold-240, 0.9 / 4, release | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -5.21 | -5.21 | [-6.25, -4.17] |
| urban_macro_vr_g3 G4 long-hold-240, 0.9 / 4, release | 200 | I1 | 6 | EDF-drop-530@8 | EDF-drop-530@8 | +0.00 | +0.00 | [-1.04, +1.04] |
| urban_macro_vr_g3 G4 long-hold-240, 0.9 / 4, release | 200 | I2 | 6 | PLAN-MPC-mean-delay2@1 | PLAN-MPC-mean-delay2@1 | +0.00 | +0.00 | [-1.04, +1.04] |
| urban_macro_vr_g3 G4 long-hold-240, 0.9 / 4, release | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@8 | E/delay-path-difference/EDF-drop-530@8 | +0.00 | +0.00 | [-1.04, +1.04] |
| urban_macro_vr_g3 G4 long-hold-240, 0.9 / 4, release | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@8 | E/delay-path-difference/EDF-drop-530@8 | +0.00 | +0.00 | [-1.04, +1.04] |
| urban_macro_vr_g3 G4 long-hold-240, 0.9 / 4, release | 100 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | +0.00 | +0.00 | [-1.67, +1.67] |
| urban_macro_vr_g3 G4 long-hold-240, 0.9 / 4, release | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -8.33 | -8.33 | [-10.00, -6.67] |
| urban_macro_vr_g3 G4 long-hold-240, 0.9 / 4, release | 100 | I1 | 6 | EDF-drop-530@8 | EDF-drop-530@8 | +0.00 | +0.00 | [-1.67, +1.67] |
| urban_macro_vr_g3 G4 long-hold-240, 0.9 / 4, release | 100 | I2 | 6 | PLAN-MPC-mean-delay2@1 | PLAN-MPC-mean-delay2@1 | +0.00 | +0.00 | [-1.67, +1.67] |
| urban_macro_vr_g3 G4 long-hold-240, 0.9 / 4, release | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@8 | E/delay-path-difference/EDF-drop-530@8 | +0.00 | +0.00 | [-1.67, +1.67] |
| urban_macro_vr_g3 G4 long-hold-240, 0.9 / 4, release | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@8 | E/delay-path-difference/EDF-drop-530@8 | +0.00 | +0.00 | [-1.67, +1.67] |
| urban_macro_vr_g3 G4 nominal, 1.0 / 1, release | 200 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@1 | +0.00 | +0.00 | [-1.27, +1.27] |
| urban_macro_vr_g3 G4 nominal, 1.0 / 1, release | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -1.27 | -1.27 | [-2.53, +0.00] |
| urban_macro_vr_g3 G4 nominal, 1.0 / 1, release | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | [-1.27, +1.27] |
| urban_macro_vr_g3 G4 nominal, 1.0 / 1, release | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | [-1.27, +1.27] |
| urban_macro_vr_g3 G4 nominal, 1.0 / 1, release | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | [-1.27, +1.27] |
| urban_macro_vr_g3 G4 nominal, 1.0 / 1, release | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | [-1.27, +1.27] |
| urban_macro_vr_g3 G4 nominal, 1.0 / 1, release | 100 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@1 | +0.00 | +0.00 | [-2.33, +2.33] |
| urban_macro_vr_g3 G4 nominal, 1.0 / 1, release | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -2.33 | -2.33 | [-4.65, +0.00] |
| urban_macro_vr_g3 G4 nominal, 1.0 / 1, release | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | [-2.33, +2.33] |
| urban_macro_vr_g3 G4 nominal, 1.0 / 1, release | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | [-2.33, +2.33] |
| urban_macro_vr_g3 G4 nominal, 1.0 / 1, release | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | [-2.33, +2.33] |
| urban_macro_vr_g3 G4 nominal, 1.0 / 1, release | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | [-2.33, +2.33] |
| urban_macro_vr_g3 G4 long-hold-240, 0.9 / 4, arrival | 200 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | +0.00 | +0.00 | [-6.25, +1.04] |
| urban_macro_vr_g3 G4 long-hold-240, 0.9 / 4, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -6.25 | -6.25 | [-14.58, -5.21] |
| urban_macro_vr_g3 G4 long-hold-240, 0.9 / 4, arrival | 200 | I1 | 6 | EDF-drop-530@8 | EDF-drop-530@8 | +6.25 | +6.25 | [+0.00, +7.29] |
| urban_macro_vr_g3 G4 long-hold-240, 0.9 / 4, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +3.12 | +3.12 | [-5.21, +5.21] |
| urban_macro_vr_g3 G4 long-hold-240, 0.9 / 4, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@8 | E/delay-path-difference/EDF-drop-530@8 | +6.25 | +6.25 | [+0.00, +7.29] |
| urban_macro_vr_g3 G4 long-hold-240, 0.9 / 4, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@8 | E/delay-path-difference/EDF-drop-530@8 | +6.25 | +6.25 | [+0.00, +7.29] |
| urban_macro_vr_g3 G4 long-hold-240, 0.9 / 4, arrival | 100 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@1 | -3.33 | -3.33 | [-13.33, -1.67] |
| urban_macro_vr_g3 G4 long-hold-240, 0.9 / 4, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@4 | -10.00 | -11.67 | [-21.67, -10.00] |
| urban_macro_vr_g3 G4 long-hold-240, 0.9 / 4, arrival | 100 | I1 | 6 | EDF-drop-530@8 | EDF-drop-530@8 | +10.00 | +10.00 | [+0.00, +11.67] |
| urban_macro_vr_g3 G4 long-hold-240, 0.9 / 4, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +5.00 | +5.00 | [-5.00, +6.67] |
| urban_macro_vr_g3 G4 long-hold-240, 0.9 / 4, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@8 | E/delay-path-difference/EDF-drop-530@8 | +10.00 | +10.00 | [+0.00, +11.67] |
| urban_macro_vr_g3 G4 long-hold-240, 0.9 / 4, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@8 | E/delay-path-difference/EDF-drop-530@8 | +10.00 | +10.00 | [+0.00, +11.67] |
| urban_macro_vr_g3 G4 nominal, 1.0 / 1, arrival | 200 | I0 | 6 | EXP-rule-2@2 | EXP-rule-2@2 | +0.00 | +0.00 | [-2.53, +1.27] |
| urban_macro_vr_g3 G4 nominal, 1.0 / 1, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -1.27 | -1.27 | [-3.80, +0.00] |
| urban_macro_vr_g3 G4 nominal, 1.0 / 1, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +1.27 | +1.27 | [-1.27, +2.53] |
| urban_macro_vr_g3 G4 nominal, 1.0 / 1, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +1.27 | +1.27 | [-1.27, +2.53] |
| urban_macro_vr_g3 G4 nominal, 1.0 / 1, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +1.27 | +1.27 | [-1.27, +2.53] |
| urban_macro_vr_g3 G4 nominal, 1.0 / 1, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +1.27 | +1.27 | [-1.27, +2.53] |
| urban_macro_vr_g3 G4 nominal, 1.0 / 1, arrival | 100 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@0.5 | -4.65 | -4.65 | [-9.30, -2.33] |
| urban_macro_vr_g3 G4 nominal, 1.0 / 1, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@2 | LEND-RR-fixed-priority-0@2 | -32.56 | -32.56 | [-37.21, -30.23] |
| urban_macro_vr_g3 G4 nominal, 1.0 / 1, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +2.33 | +2.33 | [-2.33, +4.65] |
| urban_macro_vr_g3 G4 nominal, 1.0 / 1, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +2.33 | +2.33 | [-2.33, +4.65] |
| urban_macro_vr_g3 G4 nominal, 1.0 / 1, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +2.33 | +2.33 | [-2.33, +4.65] |
| urban_macro_vr_g3 G4 nominal, 1.0 / 1, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +2.33 | +2.33 | [-2.33, +4.65] |
| urban_macro_vr_g3 G4 long-hold, 0.7 / 4, arrival | 200 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | -4.17 | -4.17 | [-5.21, -3.12] |
| urban_macro_vr_g3 G4 long-hold, 0.7 / 4, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -6.25 | -6.25 | [-7.29, -5.21] |
| urban_macro_vr_g3 G4 long-hold, 0.7 / 4, arrival | 200 | I1 | 6 | EDF-drop-530@1 | EDF-drop-530@4 | +1.04 | +0.00 | [-1.04, +1.04] |
| urban_macro_vr_g3 G4 long-hold, 0.7 / 4, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@1 | -2.08 | -5.21 | [-7.29, -4.17] |
| urban_macro_vr_g3 G4 long-hold, 0.7 / 4, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@4 | +1.04 | +0.00 | [-1.04, +1.04] |
| urban_macro_vr_g3 G4 long-hold, 0.7 / 4, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@4 | +1.04 | +0.00 | [-1.04, +1.04] |
| urban_macro_vr_g3 G4 long-hold, 0.7 / 4, arrival | 100 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | -6.67 | -6.67 | [-6.67, -5.00] |
| urban_macro_vr_g3 G4 long-hold, 0.7 / 4, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@4 | -10.00 | -13.33 | [-15.00, -11.67] |
| urban_macro_vr_g3 G4 long-hold, 0.7 / 4, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@4 | +0.00 | -5.00 | [-6.67, -3.33] |
| urban_macro_vr_g3 G4 long-hold, 0.7 / 4, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@1 | -3.33 | -5.00 | [-8.33, -3.33] |
| urban_macro_vr_g3 G4 long-hold, 0.7 / 4, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@4 | +0.00 | -5.00 | [-6.67, -3.33] |
| urban_macro_vr_g3 G4 long-hold, 0.7 / 4, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@4 | +0.00 | -5.00 | [-6.67, -3.33] |
| urban_macro_vr_g3 G5 g5_intra_ratio=3, 0.7 / 4, arrival | 200 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | -1.28 | -1.28 | [-1.28, +0.00] |
| urban_macro_vr_g3 G5 g5_intra_ratio=3, 0.7 / 4, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -3.85 | -3.85 | [-3.85, -2.56] |
| urban_macro_vr_g3 G5 g5_intra_ratio=3, 0.7 / 4, arrival | 200 | I1 | 6 | EDF-drop-530@1 | EDF-drop-530@1 | -1.28 | -1.28 | [-1.28, +0.00] |
| urban_macro_vr_g3 G5 g5_intra_ratio=3, 0.7 / 4, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | -3.85 | -3.85 | [-3.85, -2.56] |
| urban_macro_vr_g3 G5 g5_intra_ratio=3, 0.7 / 4, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@1 | -1.28 | -1.28 | [-1.28, +0.00] |
| urban_macro_vr_g3 G5 g5_intra_ratio=3, 0.7 / 4, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@1 | -1.28 | -1.28 | [-1.28, +0.00] |
| urban_macro_vr_g3 G5 g5_intra_ratio=3, 0.7 / 4, arrival | 100 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@1 | -2.38 | -2.38 | [-2.38, +0.00] |
| urban_macro_vr_g3 G5 g5_intra_ratio=3, 0.7 / 4, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@4 | -7.14 | -9.52 | [-9.52, -7.14] |
| urban_macro_vr_g3 G5 g5_intra_ratio=3, 0.7 / 4, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | -7.14 | -7.14 | [-7.14, -4.76] |
| urban_macro_vr_g3 G5 g5_intra_ratio=3, 0.7 / 4, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | -7.14 | -7.14 | [-7.14, -4.76] |
| urban_macro_vr_g3 G5 g5_intra_ratio=3, 0.7 / 4, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -7.14 | -7.14 | [-7.14, -4.76] |
| urban_macro_vr_g3 G5 g5_intra_ratio=3, 0.7 / 4, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -7.14 | -7.14 | [-7.14, -4.76] |
| urban_macro_vr_g3 G5 g5_intra_ratio=2, 0.7 / 1, arrival | 200 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@1 | -1.28 | -1.28 | [-1.28, +0.00] |
| urban_macro_vr_g3 G5 g5_intra_ratio=2, 0.7 / 1, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -2.56 | -2.56 | [-2.56, -1.28] |
| urban_macro_vr_g3 G5 g5_intra_ratio=2, 0.7 / 1, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | -1.28 | -1.28 | [-1.28, +0.00] |
| urban_macro_vr_g3 G5 g5_intra_ratio=2, 0.7 / 1, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | -1.28 | -1.28 | [-1.28, +0.00] |
| urban_macro_vr_g3 G5 g5_intra_ratio=2, 0.7 / 1, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -1.28 | -1.28 | [-1.28, +0.00] |
| urban_macro_vr_g3 G5 g5_intra_ratio=2, 0.7 / 1, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -1.28 | -1.28 | [-1.28, +0.00] |
| urban_macro_vr_g3 G5 g5_intra_ratio=2, 0.7 / 1, arrival | 100 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@1 | -2.38 | -4.76 | [-4.76, -2.38] |
| urban_macro_vr_g3 G5 g5_intra_ratio=2, 0.7 / 1, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@2 | LEND-RR-fixed-priority-0@4 | -19.05 | -21.43 | [-21.43, -19.05] |
| urban_macro_vr_g3 G5 g5_intra_ratio=2, 0.7 / 1, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | -2.38 | -2.38 | [-2.38, +0.00] |
| urban_macro_vr_g3 G5 g5_intra_ratio=2, 0.7 / 1, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | -2.38 | -2.38 | [-2.38, +0.00] |
| urban_macro_vr_g3 G5 g5_intra_ratio=2, 0.7 / 1, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -2.38 | -2.38 | [-2.38, +0.00] |
| urban_macro_vr_g3 G5 g5_intra_ratio=2, 0.7 / 1, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -2.38 | -2.38 | [-2.38, +0.00] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 0.9 / 4, arrival | 200 | I0 | 6 | EXP-rule-2@2 | EXP-rule-2@4 | -5.13 | -5.13 | [-5.13, -3.85] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 0.9 / 4, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@4 | -5.13 | -3.85 | [-3.85, -1.28] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 0.9 / 4, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@1 | -3.85 | -6.41 | [-6.41, -2.56] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 0.9 / 4, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | -5.13 | -5.13 | [-5.13, +0.00] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 0.9 / 4, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@1 | -3.85 | -6.41 | [-6.41, -2.56] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 0.9 / 4, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@1 | -3.85 | -6.41 | [-6.41, -2.56] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 0.9 / 4, arrival | 100 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@1 | -16.67 | -16.67 | [-16.67, -14.29] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 0.9 / 4, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -9.52 | -9.52 | [-9.52, -4.76] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 0.9 / 4, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | -9.52 | -9.52 | [-9.52, -4.76] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 0.9 / 4, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | -7.14 | -7.14 | [-7.14, -2.38] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 0.9 / 4, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -9.52 | -9.52 | [-9.52, -4.76] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 0.9 / 4, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -9.52 | -9.52 | [-9.52, -4.76] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 0.9 / 1, release | 200 | I0 | 6 | EXP-rule-2@2 | EXP-rule-2@2 | +3.85 | +3.85 | [+2.56, +3.85] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 0.9 / 1, release | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +11.54 | +11.54 | [+10.26, +11.54] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 0.9 / 1, release | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +2.56 | +2.56 | [+1.28, +2.56] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 0.9 / 1, release | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +2.56 | +2.56 | [+1.28, +2.56] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 0.9 / 1, release | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +2.56 | +2.56 | [+1.28, +2.56] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 0.9 / 1, release | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +2.56 | +2.56 | [+1.28, +2.56] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 0.9 / 1, release | 100 | I0 | 6 | EXP-rule-2@2 | EXP-rule-2@2 | +2.38 | +2.38 | [+0.00, +2.38] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 0.9 / 1, release | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +4.76 | +4.76 | [+2.38, +4.76] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 0.9 / 1, release | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +2.38 | +2.38 | [+0.00, +2.38] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 0.9 / 1, release | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +2.38 | +2.38 | [+0.00, +2.38] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 0.9 / 1, release | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +2.38 | +2.38 | [+0.00, +2.38] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 0.9 / 1, release | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +2.38 | +2.38 | [+0.00, +2.38] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 0.9 / 4, release | 200 | I0 | 6 | EXP-rule-2@2 | EXP-rule-2@8 | +3.85 | +2.56 | [+1.28, +2.56] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 0.9 / 4, release | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@4 | +15.38 | +15.38 | [+14.10, +15.38] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 0.9 / 4, release | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@1 | +5.13 | +1.28 | [+0.00, +1.28] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 0.9 / 4, release | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@1 | +5.13 | +3.85 | [+2.56, +3.85] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 0.9 / 4, release | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@1 | +5.13 | +1.28 | [+0.00, +1.28] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 0.9 / 4, release | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@1 | +5.13 | +1.28 | [+0.00, +1.28] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 0.9 / 4, release | 100 | I0 | 6 | EXP-rule-2@2 | EXP-rule-2@8 | +4.76 | +4.76 | [+2.38, +4.76] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 0.9 / 4, release | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@4 | +16.67 | +16.67 | [+14.29, +16.67] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 0.9 / 4, release | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@1 | +2.38 | +2.38 | [+0.00, +2.38] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 0.9 / 4, release | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@1 | +2.38 | +2.38 | [+0.00, +2.38] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 0.9 / 4, release | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@1 | +2.38 | +2.38 | [+0.00, +2.38] |
| urban_macro_vr_g3 G6 g6_hold_ms=20, 0.9 / 4, release | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@1 | +2.38 | +2.38 | [+0.00, +2.38] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 0.9 / 1, arrival | 200 | I0 | 6 | EXP-rule-2@2 | EXP-rule-2@2 | -3.85 | -3.85 | [-5.13, -1.28] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 0.9 / 1, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -16.67 | -16.67 | [-17.95, -14.10] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 0.9 / 1, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | [-2.56, +2.56] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 0.9 / 1, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | -1.28 | -1.28 | [-3.85, +1.28] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 0.9 / 1, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | [-2.56, +2.56] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 0.9 / 1, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | [-2.56, +2.56] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 0.9 / 1, arrival | 100 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@1 | -16.67 | -16.67 | [-21.43, -11.90] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 0.9 / 1, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -26.19 | -26.19 | [-28.57, -21.43] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 0.9 / 1, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | -2.38 | -2.38 | [-4.76, +2.38] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 0.9 / 1, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | -4.76 | -4.76 | [-7.14, +0.00] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 0.9 / 1, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -2.38 | -2.38 | [-4.76, +2.38] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 0.9 / 1, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -2.38 | -2.38 | [-4.76, +2.38] |
| urban_micro_cg_g1 G1 max-gap, 0.7 / 1, arrival | 200 | I0 | 6 | EXP-rule-2@2 | EXP-rule-2@2 | +0.00 | +0.00 | [+0.00, +2.56] |
| urban_micro_cg_g1 G1 max-gap, 0.7 / 1, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -14.10 | -14.10 | [-14.10, -11.54] |
| urban_micro_cg_g1 G1 max-gap, 0.7 / 1, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | -3.85 | -3.85 | [-3.85, -1.28] |
| urban_micro_cg_g1 G1 max-gap, 0.7 / 1, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | -3.85 | -3.85 | [-3.85, -1.28] |
| urban_micro_cg_g1 G1 max-gap, 0.7 / 1, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/pace-2x/EDF-drop-530@0.5 | -2.56 | -3.85 | [-3.85, -1.28] |
| urban_micro_cg_g1 G1 max-gap, 0.7 / 1, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/pace-2x/EDF-drop-530@0.5 | -2.56 | -3.85 | [-3.85, -1.28] |
| urban_micro_cg_g1 G1 max-gap, 0.7 / 1, arrival | 100 | I0 | 6 | EXP-rule-2@2 | EXP-rule-2@2 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G1 max-gap, 0.7 / 1, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -14.29 | -14.29 | -14.29 |
| urban_micro_cg_g1 G1 max-gap, 0.7 / 1, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | -2.38 | -2.38 | -2.38 |
| urban_micro_cg_g1 G1 max-gap, 0.7 / 1, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | -2.38 | -2.38 | -2.38 |
| urban_micro_cg_g1 G1 max-gap, 0.7 / 1, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/pace-2x/EDF-drop-530@0.5 | +0.00 | -2.38 | -2.38 |
| urban_micro_cg_g1 G1 max-gap, 0.7 / 1, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/pace-2x/EDF-drop-530@0.5 | +0.00 | -2.38 | -2.38 |
| urban_micro_cg_g1 G1 nominal, 1.1 / 4, arrival | 200 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | +1.28 | +1.28 | +1.28 |
| urban_micro_cg_g1 G1 nominal, 1.1 / 4, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +2.56 | +2.56 | +2.56 |
| urban_micro_cg_g1 G1 nominal, 1.1 / 4, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | -2.56 | -2.56 | [-2.56, -1.28] |
| urban_micro_cg_g1 G1 nominal, 1.1 / 4, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | -1.28 | -1.28 | [-1.28, +0.00] |
| urban_micro_cg_g1 G1 nominal, 1.1 / 4, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -2.56 | -2.56 | [-2.56, -1.28] |
| urban_micro_cg_g1 G1 nominal, 1.1 / 4, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -2.56 | -2.56 | [-2.56, -1.28] |
| urban_micro_cg_g1 G1 nominal, 1.1 / 4, arrival | 100 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G1 nominal, 1.1 / 4, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G1 nominal, 1.1 / 4, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | -2.38 | -2.38 | -2.38 |
| urban_micro_cg_g1 G1 nominal, 1.1 / 4, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G1 nominal, 1.1 / 4, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -2.38 | -2.38 | -2.38 |
| urban_micro_cg_g1 G1 nominal, 1.1 / 4, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -2.38 | -2.38 | -2.38 |
| urban_micro_cg_g1 G2 g2_overlap_ms=20, 0.9 / 1, arrival | 200 | I0 | 6 | EXP-rule-2@2 | EXP-rule-2@2 | +6.41 | +6.41 | +6.41 |
| urban_micro_cg_g1 G2 g2_overlap_ms=20, 0.9 / 1, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +7.69 | +7.69 | +7.69 |
| urban_micro_cg_g1 G2 g2_overlap_ms=20, 0.9 / 1, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +1.28 | +1.28 | +1.28 |
| urban_micro_cg_g1 G2 g2_overlap_ms=20, 0.9 / 1, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +1.28 | +1.28 | +1.28 |
| urban_micro_cg_g1 G2 g2_overlap_ms=20, 0.9 / 1, arrival | 200 | E | 6 | E/dedup/EDF-drop-530@0.5 | E/dedup/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G2 g2_overlap_ms=20, 0.9 / 1, arrival | 200 | all | 6 | E/dedup/EDF-drop-530@0.5 | E/dedup/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G2 g2_overlap_ms=20, 0.9 / 1, arrival | 100 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@2 | +11.90 | +11.90 | +11.90 |
| urban_micro_cg_g1 G2 g2_overlap_ms=20, 0.9 / 1, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +14.29 | +14.29 | +14.29 |
| urban_micro_cg_g1 G2 g2_overlap_ms=20, 0.9 / 1, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +2.38 | +2.38 | +2.38 |
| urban_micro_cg_g1 G2 g2_overlap_ms=20, 0.9 / 1, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +2.38 | +2.38 | +2.38 |
| urban_micro_cg_g1 G2 g2_overlap_ms=20, 0.9 / 1, arrival | 100 | E | 6 | E/dedup/EDF-drop-530@0.5 | E/dedup/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G2 g2_overlap_ms=20, 0.9 / 1, arrival | 100 | all | 6 | E/dedup/EDF-drop-530@0.5 | E/dedup/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G2 g2_overlap_ms=5, 0.7 / 4, arrival | 200 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | +1.28 | +1.28 | +1.28 |
| urban_micro_cg_g1 G2 g2_overlap_ms=5, 0.7 / 4, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +1.28 | +1.28 | +1.28 |
| urban_micro_cg_g1 G2 g2_overlap_ms=5, 0.7 / 4, arrival | 200 | I1 | 6 | EDF-drop-530@4 | EDF-drop-530@4 | +1.28 | +1.28 | +1.28 |
| urban_micro_cg_g1 G2 g2_overlap_ms=5, 0.7 / 4, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@2 | PLAN-MPC-mean-delay2@2 | +0.00 | +0.00 | [-2.56, +3.85] |
| urban_micro_cg_g1 G2 g2_overlap_ms=5, 0.7 / 4, arrival | 200 | E | 6 | E/dedup/EDF-drop-530@4 | E/dedup/EDF-drop-530@4 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G2 g2_overlap_ms=5, 0.7 / 4, arrival | 200 | all | 6 | E/dedup/EDF-drop-530@4 | E/dedup/EDF-drop-530@4 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G2 g2_overlap_ms=5, 0.7 / 4, arrival | 100 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | +2.38 | +2.38 | +2.38 |
| urban_micro_cg_g1 G2 g2_overlap_ms=5, 0.7 / 4, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +2.38 | +2.38 | +2.38 |
| urban_micro_cg_g1 G2 g2_overlap_ms=5, 0.7 / 4, arrival | 100 | I1 | 6 | EDF-drop-530@4 | EDF-drop-530@4 | +2.38 | +2.38 | +2.38 |
| urban_micro_cg_g1 G2 g2_overlap_ms=5, 0.7 / 4, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@2 | PLAN-MPC-mean-delay2@2 | +2.38 | +2.38 | +2.38 |
| urban_micro_cg_g1 G2 g2_overlap_ms=5, 0.7 / 4, arrival | 100 | E | 6 | E/dedup/EDF-drop-530@4 | E/dedup/EDF-drop-530@4 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G2 g2_overlap_ms=5, 0.7 / 4, arrival | 100 | all | 6 | E/dedup/EDF-drop-530@4 | E/dedup/EDF-drop-530@4 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=7, 0.9 / 4, release | 200 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_micro_cg_g1 G3 g3_break_ms=7, 0.9 / 4, release | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -2.56 | -2.56 | [-3.85, -1.28] |
| urban_micro_cg_g1 G3 g3_break_ms=7, 0.9 / 4, release | 200 | I1 | 6 | EDF-drop-530@8 | EDF-drop-530@8 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_micro_cg_g1 G3 g3_break_ms=7, 0.9 / 4, release | 200 | I2 | 6 | PLAN-MPC-mean-delay2@1 | PLAN-MPC-mean-delay2@1 | +0.00 | +0.00 | [-2.56, +2.56] |
| urban_micro_cg_g1 G3 g3_break_ms=7, 0.9 / 4, release | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@8 | E/delay-path-difference/EDF-drop-530@8 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_micro_cg_g1 G3 g3_break_ms=7, 0.9 / 4, release | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@8 | E/delay-path-difference/EDF-drop-530@8 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_micro_cg_g1 G3 g3_break_ms=7, 0.9 / 4, release | 100 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=7, 0.9 / 4, release | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -4.76 | -4.76 | -4.76 |
| urban_micro_cg_g1 G3 g3_break_ms=7, 0.9 / 4, release | 100 | I1 | 6 | EDF-drop-530@8 | EDF-drop-530@8 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=7, 0.9 / 4, release | 100 | I2 | 6 | PLAN-MPC-mean-delay2@1 | PLAN-MPC-mean-delay2@1 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=7, 0.9 / 4, release | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@8 | E/delay-path-difference/EDF-drop-530@8 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=7, 0.9 / 4, release | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@8 | E/delay-path-difference/EDF-drop-530@8 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=159, 1.0 / 1, arrival | 200 | I0 | 6 | EXP-rule-2@2 | EXP-rule-2@2 | -1.28 | -1.28 | -1.28 |
| urban_micro_cg_g1 G3 g3_break_ms=159, 1.0 / 1, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -2.56 | -2.56 | -2.56 |
| urban_micro_cg_g1 G3 g3_break_ms=159, 1.0 / 1, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=159, 1.0 / 1, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=159, 1.0 / 1, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=159, 1.0 / 1, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=159, 1.0 / 1, arrival | 100 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@1 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=159, 1.0 / 1, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=159, 1.0 / 1, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=159, 1.0 / 1, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=159, 1.0 / 1, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=159, 1.0 / 1, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=159, 1.0 / 1, release | 200 | I0 | 6 | EXP-rule-2@2 | EXP-rule-2@2 | -1.28 | -1.28 | [-2.56, +0.00] |
| urban_micro_cg_g1 G3 g3_break_ms=159, 1.0 / 1, release | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -2.56 | -2.56 | [-3.85, -1.28] |
| urban_micro_cg_g1 G3 g3_break_ms=159, 1.0 / 1, release | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +1.28 | +1.28 | [-1.28, +2.56] |
| urban_micro_cg_g1 G3 g3_break_ms=159, 1.0 / 1, release | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +1.28 | +1.28 | [-1.28, +2.56] |
| urban_micro_cg_g1 G3 g3_break_ms=159, 1.0 / 1, release | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +1.28 | +1.28 | [-1.28, +2.56] |
| urban_micro_cg_g1 G3 g3_break_ms=159, 1.0 / 1, release | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +1.28 | +1.28 | [-1.28, +2.56] |
| urban_micro_cg_g1 G3 g3_break_ms=159, 1.0 / 1, release | 100 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@1 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=159, 1.0 / 1, release | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=159, 1.0 / 1, release | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=159, 1.0 / 1, release | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=159, 1.0 / 1, release | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=159, 1.0 / 1, release | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=7, 0.9 / 4, arrival | 200 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=7, 0.9 / 4, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -2.56 | -2.56 | -2.56 |
| urban_micro_cg_g1 G3 g3_break_ms=7, 0.9 / 4, arrival | 200 | I1 | 6 | EDF-drop-530@4 | EDF-drop-530@4 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=7, 0.9 / 4, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@2 | PLAN-MPC-mean-delay2@2 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=7, 0.9 / 4, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@4 | E/delay-path-difference/EDF-drop-530@4 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=7, 0.9 / 4, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@4 | E/delay-path-difference/EDF-drop-530@4 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=7, 0.9 / 4, arrival | 100 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=7, 0.9 / 4, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -4.76 | -4.76 | -4.76 |
| urban_micro_cg_g1 G3 g3_break_ms=7, 0.9 / 4, arrival | 100 | I1 | 6 | EDF-drop-530@4 | EDF-drop-530@4 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=7, 0.9 / 4, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@2 | PLAN-MPC-mean-delay2@2 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=7, 0.9 / 4, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@4 | E/delay-path-difference/EDF-drop-530@4 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G3 g3_break_ms=7, 0.9 / 4, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@4 | E/delay-path-difference/EDF-drop-530@4 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G4 nominal, 0.7 / 4, arrival | 200 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | +1.27 | +1.27 | +1.27 |
| urban_micro_cg_g1 G4 nominal, 0.7 / 4, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +1.27 | +1.27 | +1.27 |
| urban_micro_cg_g1 G4 nominal, 0.7 / 4, arrival | 200 | I1 | 6 | EDF-drop-530@4 | EDF-drop-530@4 | +1.27 | +1.27 | [+0.00, +1.27] |
| urban_micro_cg_g1 G4 nominal, 0.7 / 4, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@2 | PLAN-MPC-mean-delay2@2 | +0.00 | +0.00 | [-3.80, +3.80] |
| urban_micro_cg_g1 G4 nominal, 0.7 / 4, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@4 | E/delay-path-difference/EDF-drop-530@4 | +1.27 | +1.27 | [+0.00, +1.27] |
| urban_micro_cg_g1 G4 nominal, 0.7 / 4, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@4 | E/delay-path-difference/EDF-drop-530@4 | +1.27 | +1.27 | [+0.00, +1.27] |
| urban_micro_cg_g1 G4 nominal, 0.7 / 4, arrival | 100 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | +2.33 | +2.33 | +2.33 |
| urban_micro_cg_g1 G4 nominal, 0.7 / 4, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +2.33 | +2.33 | +2.33 |
| urban_micro_cg_g1 G4 nominal, 0.7 / 4, arrival | 100 | I1 | 6 | EDF-drop-530@4 | EDF-drop-530@4 | +2.33 | +2.33 | [+0.00, +2.33] |
| urban_micro_cg_g1 G4 nominal, 0.7 / 4, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@2 | PLAN-MPC-mean-delay2@2 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G4 nominal, 0.7 / 4, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@4 | E/delay-path-difference/EDF-drop-530@4 | +2.33 | +2.33 | [+0.00, +2.33] |
| urban_micro_cg_g1 G4 nominal, 0.7 / 4, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@4 | E/delay-path-difference/EDF-drop-530@4 | +2.33 | +2.33 | [+0.00, +2.33] |
| urban_micro_cg_g1 G4 long-hold, 0.7 / 1, arrival | 200 | I0 | 6 | EXP-rule-2@8 | EXP-rule-2@8 | +7.29 | +7.29 | [+6.25, +7.29] |
| urban_micro_cg_g1 G4 long-hold, 0.7 / 1, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +13.54 | +13.54 | [+11.46, +13.54] |
| urban_micro_cg_g1 G4 long-hold, 0.7 / 1, arrival | 200 | I1 | 6 | EDF-drop-530@4 | EDF-drop-530@4 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G4 long-hold, 0.7 / 1, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@4 | PLAN-MPC-mean-delay2@4 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G4 long-hold, 0.7 / 1, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@4 | E/delay-path-difference/EDF-drop-530@4 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G4 long-hold, 0.7 / 1, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@4 | E/delay-path-difference/EDF-drop-530@4 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G4 long-hold, 0.7 / 1, arrival | 100 | I0 | 6 | EXP-rule-2@8 | EXP-rule-2@8 | +11.67 | +11.67 | [+10.00, +11.67] |
| urban_micro_cg_g1 G4 long-hold, 0.7 / 1, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +21.67 | +21.67 | [+18.33, +21.67] |
| urban_micro_cg_g1 G4 long-hold, 0.7 / 1, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G4 long-hold, 0.7 / 1, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G4 long-hold, 0.7 / 1, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G4 long-hold, 0.7 / 1, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G4 long-hold, 0.7 / 1, release | 200 | I0 | 6 | EXP-rule-2@8 | EXP-rule-2@8 | +3.12 | +3.12 | [+2.08, +4.17] |
| urban_micro_cg_g1 G4 long-hold, 0.7 / 1, release | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +5.21 | +5.21 | [+4.17, +6.25] |
| urban_micro_cg_g1 G4 long-hold, 0.7 / 1, release | 200 | I1 | 6 | EDF-drop-530@8 | EDF-drop-530@8 | +0.00 | +0.00 | [-1.04, +1.04] |
| urban_micro_cg_g1 G4 long-hold, 0.7 / 1, release | 200 | I2 | 6 | PLAN-MPC-mean-delay2@8 | PLAN-MPC-mean-delay2@8 | +0.00 | +0.00 | [-1.04, +1.04] |
| urban_micro_cg_g1 G4 long-hold, 0.7 / 1, release | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@8 | E/delay-path-difference/EDF-drop-530@8 | +0.00 | +0.00 | [-1.04, +1.04] |
| urban_micro_cg_g1 G4 long-hold, 0.7 / 1, release | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@8 | E/delay-path-difference/EDF-drop-530@8 | +0.00 | +0.00 | [-1.04, +1.04] |
| urban_micro_cg_g1 G4 long-hold, 0.7 / 1, release | 100 | I0 | 6 | EXP-rule-2@8 | EXP-rule-2@8 | +5.00 | +5.00 | +5.00 |
| urban_micro_cg_g1 G4 long-hold, 0.7 / 1, release | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +8.33 | +8.33 | +8.33 |
| urban_micro_cg_g1 G4 long-hold, 0.7 / 1, release | 100 | I1 | 6 | EDF-drop-530@8 | EDF-drop-530@8 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G4 long-hold, 0.7 / 1, release | 100 | I2 | 6 | PLAN-MPC-mean-delay2@8 | PLAN-MPC-mean-delay2@8 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G4 long-hold, 0.7 / 1, release | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@8 | E/delay-path-difference/EDF-drop-530@8 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G4 long-hold, 0.7 / 1, release | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@8 | E/delay-path-difference/EDF-drop-530@8 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G4 nominal, 0.7 / 4, release | 200 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | +1.27 | +1.27 | [+0.00, +2.53] |
| urban_micro_cg_g1 G4 nominal, 0.7 / 4, release | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +1.27 | +1.27 | [+0.00, +2.53] |
| urban_micro_cg_g1 G4 nominal, 0.7 / 4, release | 200 | I1 | 6 | EDF-drop-530@8 | EDF-drop-530@8 | +0.00 | +0.00 | [-1.27, +1.27] |
| urban_micro_cg_g1 G4 nominal, 0.7 / 4, release | 200 | I2 | 6 | PLAN-MPC-mean-delay2@1 | PLAN-MPC-mean-delay2@1 | +0.00 | +0.00 | [-3.80, +3.80] |
| urban_micro_cg_g1 G4 nominal, 0.7 / 4, release | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@8 | E/delay-path-difference/EDF-drop-530@8 | +0.00 | +0.00 | [-1.27, +1.27] |
| urban_micro_cg_g1 G4 nominal, 0.7 / 4, release | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@8 | E/delay-path-difference/EDF-drop-530@8 | +0.00 | +0.00 | [-1.27, +1.27] |
| urban_micro_cg_g1 G4 nominal, 0.7 / 4, release | 100 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | +2.33 | +2.33 | +2.33 |
| urban_micro_cg_g1 G4 nominal, 0.7 / 4, release | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +2.33 | +2.33 | +2.33 |
| urban_micro_cg_g1 G4 nominal, 0.7 / 4, release | 100 | I1 | 6 | EDF-drop-530@8 | EDF-drop-530@8 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G4 nominal, 0.7 / 4, release | 100 | I2 | 6 | PLAN-MPC-mean-delay2@1 | PLAN-MPC-mean-delay2@1 | -2.33 | -2.33 | [-4.65, +0.00] |
| urban_micro_cg_g1 G4 nominal, 0.7 / 4, release | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@8 | E/delay-path-difference/EDF-drop-530@8 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G4 nominal, 0.7 / 4, release | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@8 | E/delay-path-difference/EDF-drop-530@8 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G5 g5_intra_ratio=3, 1.1 / 1, arrival | 200 | I0 | 6 | EXP-rule-2@2 | EXP-rule-2@2 | +1.28 | +1.28 | +1.28 |
| urban_micro_cg_g1 G5 g5_intra_ratio=3, 1.1 / 1, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +1.28 | +1.28 | +1.28 |
| urban_micro_cg_g1 G5 g5_intra_ratio=3, 1.1 / 1, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G5 g5_intra_ratio=3, 1.1 / 1, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G5 g5_intra_ratio=3, 1.1 / 1, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G5 g5_intra_ratio=3, 1.1 / 1, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G5 g5_intra_ratio=3, 1.1 / 1, arrival | 100 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@1 | +2.38 | +2.38 | +2.38 |
| urban_micro_cg_g1 G5 g5_intra_ratio=3, 1.1 / 1, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +2.38 | +2.38 | +2.38 |
| urban_micro_cg_g1 G5 g5_intra_ratio=3, 1.1 / 1, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G5 g5_intra_ratio=3, 1.1 / 1, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G5 g5_intra_ratio=3, 1.1 / 1, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G5 g5_intra_ratio=3, 1.1 / 1, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G5 g5_intra_ratio=2, 1.0 / 4, arrival | 200 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@8 | +5.13 | +5.13 | +5.13 |
| urban_micro_cg_g1 G5 g5_intra_ratio=2, 1.0 / 4, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +1.28 | +1.28 | [+0.00, +1.28] |
| urban_micro_cg_g1 G5 g5_intra_ratio=2, 1.0 / 4, arrival | 200 | I1 | 6 | EDF-drop-530@4 | EDF-drop-530@4 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G5 g5_intra_ratio=2, 1.0 / 4, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@2 | PLAN-MPC-mean-delay2@2 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G5 g5_intra_ratio=2, 1.0 / 4, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@4 | E/delay-path-difference/EDF-drop-530@4 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G5 g5_intra_ratio=2, 1.0 / 4, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@4 | E/delay-path-difference/EDF-drop-530@4 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G5 g5_intra_ratio=2, 1.0 / 4, arrival | 100 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | +9.52 | +9.52 | +9.52 |
| urban_micro_cg_g1 G5 g5_intra_ratio=2, 1.0 / 4, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +2.38 | +2.38 | [+0.00, +2.38] |
| urban_micro_cg_g1 G5 g5_intra_ratio=2, 1.0 / 4, arrival | 100 | I1 | 6 | EDF-drop-530@4 | EDF-drop-530@4 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G5 g5_intra_ratio=2, 1.0 / 4, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@2 | PLAN-MPC-mean-delay2@2 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G5 g5_intra_ratio=2, 1.0 / 4, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@4 | E/delay-path-difference/EDF-drop-530@4 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G5 g5_intra_ratio=2, 1.0 / 4, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@4 | E/delay-path-difference/EDF-drop-530@4 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 0.7 / 1, arrival | 200 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@1 | +6.41 | -7.69 | [-8.97, -7.69] |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 0.7 / 1, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@2 | LEND-RR-fixed-priority-0@8 | -6.41 | -7.69 | -7.69 |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 0.7 / 1, arrival | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +1.28 | +1.28 | [+0.00, +1.28] |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 0.7 / 1, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +1.28 | +1.28 | [+0.00, +1.28] |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 0.7 / 1, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +1.28 | +1.28 | [+0.00, +1.28] |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 0.7 / 1, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +1.28 | +1.28 | [+0.00, +1.28] |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 0.7 / 1, arrival | 100 | I0 | 6 | EXP-rule-2@0.5 | EXP-rule-2@1 | +9.52 | -4.76 | [-7.14, -4.76] |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 0.7 / 1, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@1 | LEND-RR-fixed-priority-0@4 | -11.90 | -19.05 | [-19.05, -16.67] |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 0.7 / 1, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | +2.38 | +2.38 | [+0.00, +2.38] |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 0.7 / 1, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | +2.38 | +2.38 | [+0.00, +2.38] |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 0.7 / 1, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +2.38 | +2.38 | [+0.00, +2.38] |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 0.7 / 1, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | +2.38 | +2.38 | [+0.00, +2.38] |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 1.1 / 4, arrival | 200 | I0 | 6 | EXP-rule-2@8 | EXP-rule-2@8 | +1.28 | +1.28 | +1.28 |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 1.1 / 4, arrival | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +1.28 | +1.28 | +1.28 |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 1.1 / 4, arrival | 200 | I1 | 6 | EDF-drop-530@1 | EDF-drop-530@1 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 1.1 / 4, arrival | 200 | I2 | 6 | PLAN-MPC-mean-delay2@8 | PLAN-MPC-mean-delay2@8 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 1.1 / 4, arrival | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@1 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 1.1 / 4, arrival | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@1 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 1.1 / 4, arrival | 100 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 1.1 / 4, arrival | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 1.1 / 4, arrival | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | -2.38 | -2.38 | [-2.38, +0.00] |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 1.1 / 4, arrival | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | -2.38 | -2.38 | [-2.38, +0.00] |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 1.1 / 4, arrival | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -2.38 | -2.38 | [-2.38, +0.00] |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 1.1 / 4, arrival | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -2.38 | -2.38 | [-2.38, +0.00] |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 0.7 / 1, release | 200 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@1 | +8.97 | +8.97 | [+7.69, +10.26] |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 0.7 / 1, release | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@4 | LEND-RR-fixed-priority-0@8 | +3.85 | +3.85 | [+2.56, +5.13] |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 0.7 / 1, release | 200 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | -7.69 | -7.69 | [-8.97, -1.28] |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 0.7 / 1, release | 200 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | -7.69 | -7.69 | [-8.97, -1.28] |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 0.7 / 1, release | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -7.69 | -7.69 | [-8.97, -1.28] |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 0.7 / 1, release | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -7.69 | -7.69 | [-8.97, -1.28] |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 0.7 / 1, release | 100 | I0 | 6 | EXP-rule-2@1 | EXP-rule-2@1 | +9.52 | +9.52 | +9.52 |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 0.7 / 1, release | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@4 | LEND-RR-fixed-priority-0@4 | +2.38 | +2.38 | +2.38 |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 0.7 / 1, release | 100 | I1 | 6 | EDF-drop-530@0.5 | EDF-drop-530@0.5 | -14.29 | -14.29 | [-14.29, -4.76] |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 0.7 / 1, release | 100 | I2 | 6 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@0.5 | -14.29 | -14.29 | [-14.29, -4.76] |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 0.7 / 1, release | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -14.29 | -14.29 | [-14.29, -4.76] |
| urban_micro_cg_g1 G6 g6_hold_ms=20, 0.7 / 1, release | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@0.5 | E/delay-path-difference/EDF-drop-530@0.5 | -14.29 | -14.29 | [-14.29, -4.76] |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 1.1 / 4, release | 200 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | +3.85 | +3.85 | [+2.56, +5.13] |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 1.1 / 4, release | 200 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -6.41 | -6.41 | [-7.69, -5.13] |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 1.1 / 4, release | 200 | I1 | 6 | EDF-drop-530@2 | EDF-drop-530@2 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 1.1 / 4, release | 200 | I2 | 6 | PLAN-MPC-mean-delay2@2 | PLAN-MPC-mean-delay2@2 | -2.56 | -2.56 | [-3.85, +2.56] |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 1.1 / 4, release | 200 | E | 6 | E/delay-path-difference/EDF-drop-530@2 | E/delay-path-difference/EDF-drop-530@2 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 1.1 / 4, release | 200 | all | 6 | E/delay-path-difference/EDF-drop-530@2 | E/delay-path-difference/EDF-drop-530@2 | +0.00 | +0.00 | [-1.28, +1.28] |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 1.1 / 4, release | 100 | I0 | 6 | EXP-rule-2@4 | EXP-rule-2@4 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 1.1 / 4, release | 100 | I0+C | 6 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -9.52 | -9.52 | -9.52 |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 1.1 / 4, release | 100 | I1 | 6 | EDF-drop-530@2 | EDF-drop-530@2 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 1.1 / 4, release | 100 | I2 | 6 | PLAN-MPC-mean-delay2@2 | PLAN-MPC-mean-delay2@2 | -2.38 | -2.38 | [-2.38, +2.38] |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 1.1 / 4, release | 100 | E | 6 | E/delay-path-difference/EDF-drop-530@2 | E/delay-path-difference/EDF-drop-530@2 | +0.00 | +0.00 | +0.00 |
| urban_micro_cg_g1 G6 g6_hold_ms=5, 1.1 / 4, release | 100 | all | 6 | E/delay-path-difference/EDF-drop-530@2 | E/delay-path-difference/EDF-drop-530@2 | +0.00 | +0.00 | +0.00 |
