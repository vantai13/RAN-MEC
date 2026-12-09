**Người thực hiện** Codex (job M6, theo brief do Claude soạn). Tác giả chưa đọc.

# E3 screening · Cửa sổ quanh cutover

Tính từ raw từng seed. Mỗi ô policy ghi **mất protected/ca** và **competitor met control → cutover** (tổng theo seed). Số âm biểu thị cutover có thêm frame đúng hạn.

| Cấu hình | Generator | Tải / rivals | W (ms) | Seed | Protected / competitor offered mỗi nhánh | I0 | I0+C | I1 | I2 | E | Oracle mất tại sàn I1 | Headroom I1 (frame; điểm %) |
|---|---|---:|---:|---:|---:|---|---|---|---|---|---|---|
| n78_smec_tdd_cg_g2_g4 | G2 g2_overlap_ms=20 | 1.1 / 4 | 200 | 10 | 129 / 520 (mean 12.90 / 52.00) | 0.300; 448 → 443 | 0.900; 62 → 67 | 0.000; 414 → 399 | 0.000; 415 → 402 | 0.000; 401 → 401 | 0.000 | 0.000; 0.000 |
| n78_smec_tdd_cg_g2_g4 | G2 g2_overlap_ms=20 | 1.1 / 4 | 100 | 10 | 69 / 279 (mean 6.90 / 27.90) | 0.300; 243 → 238 | 0.900; 29 → 27 | 0.000; 222 → 210 | 0.000; 223 → 211 | 0.000; 217 → 217 | 0.000 | 0.000; 0.000 |
| urban_macro_vr_g3 | G3 g3_break_ms=159 | 1.1 / 4 | 200 | 10 | 128 / 505 (mean 12.80 / 50.50) | 1.400; 266 → 284 | 1.200; 277 → 314 | 4.300; 381 → 391 | 7.000; 364 → 388 | 3.200; 381 → 389 | 7.100 | -2.800; -21.875 |
| urban_macro_vr_g3 | G3 g3_break_ms=159 | 1.1 / 4 | 100 | 10 | 68 / 264 (mean 6.80 / 26.40) | 1.300; 137 → 146 | 1.200; 146 → 166 | 2.900; 199 → 200 | 4.500; 190 → 199 | 2.900; 199 → 200 | 4.600 | -1.700; -25.000 |
| urban_macro_vr_g3 | G5 g5_intra_ratio=3 | 1.1 / 4 | 200 | 10 | 128 / 505 (mean 12.80 / 50.50) | 0.200; 266 → 266 | -3.100; 277 → 272 | 0.500; 381 → 381 | 0.700; 364 → 367 | -2.200; 381 → 368 | 0.500 | 0.000; 0.000 |
| urban_macro_vr_g3 | G5 g5_intra_ratio=3 | 1.1 / 4 | 100 | 10 | 68 / 264 (mean 6.80 / 26.40) | 0.200; 137 → 137 | -1.200; 146 → 143 | 0.500; 199 → 199 | 0.700; 190 → 192 | -0.100; 199 → 192 | 0.500 | 0.000; 0.000 |
| urban_micro_cg_g1 | G1 nominal | 0.7 / 1 | 200 | 10 | 129 / 130 (mean 12.90 / 13.00) | 0.000; 129 → 130 | -0.800; 130 → 130 | 0.000; 130 → 130 | 0.000; 130 → 130 | 0.000; 130 → 130 | 0.000 | 0.000; 0.000 |
| urban_micro_cg_g1 | G1 nominal | 0.7 / 1 | 100 | 10 | 69 / 69 (mean 6.90 / 6.90) | -0.100; 69 → 69 | -0.500; 69 → 69 | 0.000; 69 → 69 | 0.000; 69 → 69 | 0.000; 69 → 69 | 0.000 | 0.000; 0.000 |

Oracle dùng sàn competitor mà policy đạt ở từng nhánh. CSV ghi kết quả riêng cho tập cặp có cùng số competitor met, số frame từng seed, danh tính policy, oracle từng mức và nguyên nhân miss. Chẩn đoán channel là thiếu dung lượng khi một UE được toàn cell trong mô hình nới lỏng, gồm cả slot TDD không DL.

## Protected met ở control và missed ở cutover theo nguyên nhân

| Cấu hình | Generator | Tải / rivals | W (ms) | I0 | I0+C | I1 | I2 | E |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| n78_smec_tdd_cg_g2_g4 | G2 g2_overlap_ms=20 | 1.1 / 4 | 200 | 0/4/0/0 | 0/10/0/0 | 0/0/0/0 | 0/0/0/0 | 0/0/0/0 |
| n78_smec_tdd_cg_g2_g4 | G2 g2_overlap_ms=20 | 1.1 / 4 | 100 | 0/4/0/0 | 0/10/0/0 | 0/0/0/0 | 0/0/0/0 | 0/0/0/0 |
| urban_macro_vr_g3 | G3 g3_break_ms=159 | 1.1 / 4 | 200 | 22/1/0/0 | 24/0/0/0 | 43/0/0/0 | 69/1/0/0 | 43/0/0/0 |
| urban_macro_vr_g3 | G3 g3_break_ms=159 | 1.1 / 4 | 100 | 13/0/0/0 | 14/0/0/0 | 29/0/0/0 | 45/0/0/0 | 29/0/0/0 |
| urban_macro_vr_g3 | G5 g5_intra_ratio=3 | 1.1 / 4 | 200 | 0/4/1/0 | 0/2/1/0 | 0/3/2/0 | 0/2/5/0 | 0/0/0/9 |
| urban_macro_vr_g3 | G5 g5_intra_ratio=3 | 1.1 / 4 | 100 | 0/4/1/0 | 0/2/1/0 | 0/3/2/0 | 0/2/5/0 | 0/0/0/9 |
| urban_micro_cg_g1 | G1 nominal | 0.7 / 1 | 200 | 0/3/0/0 | 0/0/0/0 | 0/0/0/0 | 0/0/0/0 | 0/0/0/0 |
| urban_micro_cg_g1 | G1 nominal | 0.7 / 1 | 100 | 0/2/0/0 | 0/0/0/0 | 0/0/0/0 | 0/0/0/0 | 0/0/0/0 |

Thứ tự trong mỗi ô là source expiry / RAN queue hoặc scheduling / channel / path-delay.
