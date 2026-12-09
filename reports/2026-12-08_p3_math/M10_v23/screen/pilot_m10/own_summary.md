**Người thực hiện** Codex (job M10, theo brief do Claude soạn). Tác giả chưa đọc.

# M10 · Headroom tại điểm riêng

Cờ sàng lọc cần `H_switch` thấp nhất qua các mức đạt ít nhất 10 pp và cận dưới RBG dương ở cả W=200 và W=100 ms. Khi oracle chỉ có cận, dùng đầu dưới để xác nhận ngưỡng. Stop rule của PROBLEM_v2 dùng đánh giá toàn lượt ở cùng mức competitor.

**Cờ sàng lọc** 0/4 cell.

## Kiểm tra protected frame đúng hạn theo generator và clock

Giữ `c_ctrl` mức I1 cho cả hai nhánh. Mỗi ô ghi số cell có cutover met cao hơn control trên tổng số cell đã chạy. Với G1/G6 release, quy kết quả phù hợp với ingress sớm hơn khi mọi frame chỉ met ở cutover đều có ingress sớm hơn trong trace gốc cùng seed. Ở G6, điều kiện này đã tính cả hold-and-flush.

| Generator | Clock | W (ms) | Cutover > control | Phù hợp ingress sớm hơn | Claude rà soát |
|---|---|---:|---:|---:|---:|
| G1 | arrival | 200 | 0/2 | 0 | 0 |
| G1 | arrival | 100 | 0/2 | 0 | 0 |
| G1 | release | 200 | — | 0 | 0 |
| G1 | release | 100 | — | 0 | 0 |
| G2 | arrival | 200 | — | 0 | 0 |
| G2 | arrival | 100 | — | 0 | 0 |
| G2 | release | 200 | — | 0 | 0 |
| G2 | release | 100 | — | 0 | 0 |
| G3 | arrival | 200 | — | 0 | 0 |
| G3 | arrival | 100 | — | 0 | 0 |
| G3 | release | 200 | — | 0 | 0 |
| G3 | release | 100 | — | 0 | 0 |
| G4 | arrival | 200 | 0/1 | 0 | 0 |
| G4 | arrival | 100 | 0/1 | 0 | 0 |
| G4 | release | 200 | — | 0 | 0 |
| G4 | release | 100 | — | 0 | 0 |
| G5 | arrival | 200 | — | 0 | 0 |
| G5 | arrival | 100 | — | 0 | 0 |
| G5 | release | 200 | — | 0 | 0 |
| G5 | release | 100 | — | 0 | 0 |
| G6 | arrival | 200 | 0/1 | 0 | 0 |
| G6 | arrival | 100 | 0/1 | 0 | 0 |
| G6 | release | 200 | — | 0 | 0 |
| G6 | release | 100 | — | 0 | 0 |

### Cell cần Claude rà soát

Không có cell cần rà soát trong tập đã chạy.

| Cell | W (ms) | Mức | Cặp test | c_ctrl | c_cut | H_fixed (pp) | H_switch (pp) | H_switch RBG (pp) |
|---|---:|---|---:|---|---|---:|---:|---:|
| urban_macro_vr_g3 G1 max-gap, 0.7 / 4, arrival | 200 | I0 | 10 | EXP-rule-2@4 | EXP-rule-2@4 | +0.00 | +0.00 | [-2.34, +2.34] |
| urban_macro_vr_g3 G1 max-gap, 0.7 / 4, arrival | 200 | I0+C | 10 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +3.91 | +3.91 | [+0.78, +6.25] |
| urban_macro_vr_g3 G1 max-gap, 0.7 / 4, arrival | 200 | I1 | 10 | EDF-drop-530@4 | EDF-drop-530@8 | +0.00 | -0.78 | [-3.91, +2.34] |
| urban_macro_vr_g3 G1 max-gap, 0.7 / 4, arrival | 200 | I2 | 10 | PLAN-MPC-mean-delay2@2 | PLAN-MPC-mean-delay2@2 | +2.34 | +2.34 | [-3.12, +7.81] |
| urban_macro_vr_g3 G1 max-gap, 0.7 / 4, arrival | 200 | E | 10 | E/delay-path-difference/EDF-drop-530@4 | E/stale/EDF-drop-530@8 | +1.56 | -0.78 | [-3.91, +2.34] |
| urban_macro_vr_g3 G1 max-gap, 0.7 / 4, arrival | 200 | all | 10 | E/delay-path-difference/EDF-drop-530@4 | E/stale/EDF-drop-530@8 | +1.56 | -0.78 | [-3.91, +2.34] |
| urban_macro_vr_g3 G1 max-gap, 0.7 / 4, arrival | 100 | I0 | 10 | EXP-rule-2@4 | EXP-rule-2@4 | +0.00 | +0.00 | [-4.41, +4.41] |
| urban_macro_vr_g3 G1 max-gap, 0.7 / 4, arrival | 100 | I0+C | 10 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +5.88 | +5.88 | [+0.00, +10.29] |
| urban_macro_vr_g3 G1 max-gap, 0.7 / 4, arrival | 100 | I1 | 10 | EDF-drop-530@4 | EDF-drop-530@4 | +0.00 | +0.00 | [-5.88, +4.41] |
| urban_macro_vr_g3 G1 max-gap, 0.7 / 4, arrival | 100 | I2 | 10 | PLAN-MPC-mean-delay2@2 | PLAN-MPC-mean-delay2@2 | +1.47 | +1.47 | [-5.88, +7.35] |
| urban_macro_vr_g3 G1 max-gap, 0.7 / 4, arrival | 100 | E | 10 | E/delay-path-difference/EDF-drop-530@4 | E/stale/EDF-drop-530@4 | +2.94 | +0.00 | [-5.88, +4.41] |
| urban_macro_vr_g3 G1 max-gap, 0.7 / 4, arrival | 100 | all | 10 | E/delay-path-difference/EDF-drop-530@4 | E/stale/EDF-drop-530@4 | +2.94 | +0.00 | [-5.88, +4.41] |
| urban_macro_vr_g3 G1 nominal, 0.7 / 1, arrival | 200 | I0 | 10 | EXP-rule-2@2 | EXP-rule-2@2 | -0.78 | -0.78 | [-1.56, +0.78] |
| urban_macro_vr_g3 G1 nominal, 0.7 / 1, arrival | 200 | I0+C | 10 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | -2.34 | -2.34 | [-3.12, -0.78] |
| urban_macro_vr_g3 G1 nominal, 0.7 / 1, arrival | 200 | I1 | 10 | EDF-drop-530@1 | EDF-drop-530@1 | -0.78 | -0.78 | [-1.56, +0.78] |
| urban_macro_vr_g3 G1 nominal, 0.7 / 1, arrival | 200 | I2 | 10 | PLAN-MPC-mean-delay2@2 | PLAN-MPC-mean-delay2@2 | -0.78 | -0.78 | [-1.56, +0.78] |
| urban_macro_vr_g3 G1 nominal, 0.7 / 1, arrival | 200 | E | 10 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@1 | -0.78 | -0.78 | [-1.56, +0.78] |
| urban_macro_vr_g3 G1 nominal, 0.7 / 1, arrival | 200 | all | 10 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@1 | -0.78 | -0.78 | [-1.56, +0.78] |
| urban_macro_vr_g3 G1 nominal, 0.7 / 1, arrival | 100 | I0 | 10 | EXP-rule-2@1 | EXP-rule-2@1 | -1.47 | -1.47 | [-2.94, +0.00] |
| urban_macro_vr_g3 G1 nominal, 0.7 / 1, arrival | 100 | I0+C | 10 | LEND-RR-fixed-priority-0@4 | LEND-RR-fixed-priority-0@8 | -2.94 | -4.41 | [-5.88, -2.94] |
| urban_macro_vr_g3 G1 nominal, 0.7 / 1, arrival | 100 | I1 | 10 | EDF-drop-530@1 | EDF-drop-530@1 | +0.00 | +0.00 | [-1.47, +1.47] |
| urban_macro_vr_g3 G1 nominal, 0.7 / 1, arrival | 100 | I2 | 10 | PLAN-MPC-mean-delay2@0.5 | PLAN-MPC-mean-delay2@2 | -1.47 | -1.47 | [-2.94, +0.00] |
| urban_macro_vr_g3 G1 nominal, 0.7 / 1, arrival | 100 | E | 10 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@1 | +0.00 | +0.00 | [-1.47, +1.47] |
| urban_macro_vr_g3 G1 nominal, 0.7 / 1, arrival | 100 | all | 10 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@1 | +0.00 | +0.00 | [-1.47, +1.47] |
| urban_macro_vr_g3 G4 long-hold, 1.1 / 4, arrival | 200 | I0 | 10 | EXP-rule-2@4 | EXP-rule-2@8 | +5.00 | +3.75 | [+0.00, +3.75] |
| urban_macro_vr_g3 G4 long-hold, 1.1 / 4, arrival | 200 | I0+C | 10 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@4 | +4.38 | +1.88 | [-3.75, +7.50] |
| urban_macro_vr_g3 G4 long-hold, 1.1 / 4, arrival | 200 | I1 | 10 | EDF-drop-530@1 | EDF-drop-530@1 | +2.50 | +2.50 | [-0.62, +3.12] |
| urban_macro_vr_g3 G4 long-hold, 1.1 / 4, arrival | 200 | I2 | 10 | PLAN-MPC-mean-delay2@4 | PLAN-MPC-mean-delay2@4 | +3.75 | +3.75 | [+0.00, +4.38] |
| urban_macro_vr_g3 G4 long-hold, 1.1 / 4, arrival | 200 | E | 10 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@1 | +2.50 | +2.50 | [-0.62, +3.12] |
| urban_macro_vr_g3 G4 long-hold, 1.1 / 4, arrival | 200 | all | 10 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@1 | +2.50 | +2.50 | [-0.62, +3.12] |
| urban_macro_vr_g3 G4 long-hold, 1.1 / 4, arrival | 100 | I0 | 10 | EXP-rule-2@4 | EXP-rule-2@8 | +8.00 | +6.00 | [+0.00, +6.00] |
| urban_macro_vr_g3 G4 long-hold, 1.1 / 4, arrival | 100 | I0+C | 10 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@4 | +8.00 | +5.00 | [-5.00, +10.00] |
| urban_macro_vr_g3 G4 long-hold, 1.1 / 4, arrival | 100 | I1 | 10 | EDF-drop-530@1 | EDF-drop-530@1 | +4.00 | +4.00 | [-1.00, +5.00] |
| urban_macro_vr_g3 G4 long-hold, 1.1 / 4, arrival | 100 | I2 | 10 | PLAN-MPC-mean-delay2@4 | PLAN-MPC-mean-delay2@4 | +6.00 | +6.00 | [+0.00, +7.00] |
| urban_macro_vr_g3 G4 long-hold, 1.1 / 4, arrival | 100 | E | 10 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@1 | +4.00 | +4.00 | [-1.00, +5.00] |
| urban_macro_vr_g3 G4 long-hold, 1.1 / 4, arrival | 100 | all | 10 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@1 | +4.00 | +4.00 | [-1.00, +5.00] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 1.1 / 4, arrival | 200 | I0 | 10 | EXP-rule-2@2 | EXP-rule-2@2 | -0.78 | -0.78 | [-1.56, +0.78] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 1.1 / 4, arrival | 200 | I0+C | 10 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@4 | +0.00 | -2.34 | [-3.12, -0.78] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 1.1 / 4, arrival | 200 | I1 | 10 | EDF-drop-530@1 | EDF-drop-530@1 | -0.78 | -0.78 | [-1.56, +0.78] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 1.1 / 4, arrival | 200 | I2 | 10 | PLAN-MPC-mean-delay2@2 | PLAN-MPC-mean-delay2@2 | -2.34 | -2.34 | [-3.12, -0.78] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 1.1 / 4, arrival | 200 | E | 10 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@1 | -0.78 | -0.78 | [-1.56, +0.78] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 1.1 / 4, arrival | 200 | all | 10 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@1 | -0.78 | -0.78 | [-1.56, +0.78] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 1.1 / 4, arrival | 100 | I0 | 10 | EXP-rule-2@2 | EXP-rule-2@2 | +0.00 | +0.00 | [-1.47, +1.47] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 1.1 / 4, arrival | 100 | I0+C | 10 | LEND-RR-fixed-priority-0@8 | LEND-RR-fixed-priority-0@8 | +0.00 | +0.00 | [-1.47, +1.47] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 1.1 / 4, arrival | 100 | I1 | 10 | EDF-drop-530@1 | EDF-drop-530@1 | +0.00 | +0.00 | [-1.47, +1.47] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 1.1 / 4, arrival | 100 | I2 | 10 | PLAN-MPC-mean-delay2@2 | PLAN-MPC-mean-delay2@2 | -2.94 | -2.94 | [-4.41, -1.47] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 1.1 / 4, arrival | 100 | E | 10 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@1 | +0.00 | +0.00 | [-1.47, +1.47] |
| urban_macro_vr_g3 G6 g6_hold_ms=5, 1.1 / 4, arrival | 100 | all | 10 | E/delay-path-difference/EDF-drop-530@1 | E/delay-path-difference/EDF-drop-530@1 | +0.00 | +0.00 | [-1.47, +1.47] |
