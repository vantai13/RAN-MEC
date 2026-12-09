**Người thực hiện** Codex (job RS-M10, theo brief do Claude soạn). Tác giả chưa đọc.

# RS-M10 · Đối soát độc lập screening production

**`H_fixed` gắn cờ 2/592 cell. `H_switch` gắn cờ 0/592 cell.** Hai cell được gắn cờ cùng thuộc G1 max-gap, release clock, UMa VR, 4 UE đối thủ, với tải 0,7 và 0,9. Mọi trường của `own_summary.csv` và `deadline_sanity.csv` đều khớp. Cờ production dùng `H_switch`, giải thích chênh lệch hai cell khi áp dụng tiêu chí RS-M10. [Kết quả so sánh](comparison_metrics.json) · [Danh sách cell qua ngưỡng](screening_hits.csv)

## A. Phép tính và lựa chọn train

- Đọc **592/592** JSON theo manifest, gồm **296 cell mỗi clock**, **6 seed train 18000–18005** và **6 seed test 28000–28005** mỗi cell, HARQ off. Chấm theo cửa sổ release lưu trong raw, bao gồm hai đầu mút. W là phần cửa sổ sau `t_c` và runner cộng phần nhìn lùi riêng theo kịch bản. Dùng đủ hai W (200 và 100 ms) và sáu mức I0, I0+C, I1, I2, E, `all`. [Manifest](../M10_v23/screen/production_m10/s6/manifest.jsonl) · [Định nghĩa cửa sổ](../M10_v23/screen/screen.py#L125) · [Mã rescore](rescore.py)
- Tính lại bracket `O_b`C`` trên train bằng tính không tăng của oracle theo `C`, kết hợp các điểm oracle đã lưu và witness của toàn bộ panel. Brief M9 định nghĩa argmin theo mean gap. Khi chỉ có bracket, mã M9 xếp theo **đầu trên của mean gap nhỏ nhất**, rồi **protected met trung bình trong control cao nhất** cho cả hai nhánh, rồi **tên cấu hình tăng dần**. Cách xếp theo đầu trên có thể chọn cấu hình có mean gap thật lớn hơn nếu các khoảng chồng nhau. **13.993/14.208** lựa chọn được bracket chứng nhận, gồm **6.992/7.104** `c_ctrl` và **7.001/7.104** `c_cut`. Có **215** lựa chọn chưa được chứng nhận, trong đó **84** lượt chọn có bracket mean gap chưa khép kín. **71.040/71.040** trường lựa chọn tính lại khớp bản lưu trong JSON. [Brief M9](../briefs/M9_ownpoint.md) · [Mã chọn M9](../M9_v22/screen/ownpoint.py#L41) · [Số liệu tính lại](rescore_metrics.json)
- Từ outcome từng frame trên test, đếm `P_b` và `C_b` và tra oracle tại đúng `C_b` của cấu hình. Gap theo oracle thư giãn là `O_b`C_b` − P_b`. Cận gap RBG là `[witness − P_b, bound − P_b]`. Với LP, gap oracle cũng dùng khoảng này. Tính `H_fixed` bằng gap cutover trừ gap control tại `c_ctrl`. `H_switch` lấy gap cutover tại `c_cut` trừ gap control tại `c_ctrl`. Lấy hiệu hai khoảng bằng cách trừ hai đầu đối diện. Chia tổng hiệu cho 6 để ra frame/ca cutover, hoặc nhân 100 rồi chia tổng protected frame offered để ra pp. Cận RBG mô tả tính khả thi trong mô hình. Các số liệu screening dùng sáu cặp test mỗi cell và không kèm khoảng tin cậy thống kê. [CSV kết quả](own_summary.csv) · [Mã tính test](rescore.py)
- Đã dùng **31.263** điểm test phân biệt theo cell, seed, nhánh, W và `C`, gồm **11.373 MILP**, **19.888 witness đạt trần offered** và **2 LP**. Hai LP ở cell `6ffb4bdc06903d80` (G1 nominal, arrival, UMa VR, tải 0,7, 4 đối thủ), seed **28005**, nhánh cutover, **W=200**, `C=44` và `C=45`. Mỗi điểm có witness **4** và bound **13** protected frame. Min `H_fixed` của cell này nằm trong **[−7,69 đến −1,28] pp**, còn min `H_switch` trong **[−7,69 đến −6,41] pp**. Đây là cell–W duy nhất có min chưa khép kín cho hai metric. Raw lưu mode LP và hai đầu mút. [JSON của cell](../M10_v23/screen/production_m10/s6/raw/shard-6/urban_macro_vr_g3_G1_6ffb4bdc06903d80.json) · [Cận theo cell](screening.csv) · [Số điểm oracle](rescore_metrics.json)

## B. Đối chiếu từng trường

| Bảng production | Dòng khớp | Trường mỗi dòng | Trường khớp / so sánh | Sai khác |
|---|---:|---:|---:|---:|
| `own_summary.csv` | 7.104/7.104 | 113 | 802.752/802.752 | 0 |
| `deadline_sanity.csv` | 1.184/1.184 | 17 | 20.128/20.128 | 0 |
| `own_flags.csv` theo quy tắc production | 592/592 | 17 | 10.064/10.064 | 0 |

So theo khóa cell–W–mức, cell–W và cell tương ứng. Bảng đầu tính cả khóa, metadata, giá trị rỗng có chủ ý và kết quả số học. Hai CSV đầu cũng khớp từng byte. CSV cờ production lấy min `H_switch` trên cả `all` và năm mức riêng. Bỏ `all` khi tính cờ `H_switch` theo RS-M10 vẫn cho 0/592. Đổi đại lượng áp ngưỡng sang `H_fixed` làm hai cờ từ False thành True, tại các cell ghi bên dưới. [Sổ sai khác từng trường](mismatches.csv) · [Sổ sai khác lựa chọn train](raw_selection_mismatches.csv) · [Chi tiết số trường](comparison_metrics.json)

## C. Cờ sàng lọc và danh sách cell

Lấy min trên **I0, I0+C, I1, I2, E** cho mỗi metric ở từng W. Cờ 10 pp yêu cầu đầu dưới của min đạt **≥10 pp** và cận dưới RBG thấp nhất trên năm mức **>0 pp** ở cả hai W. Kiểm thêm cách xét cận RBG chỉ tại các mức đồng hạng min headroom cho cùng danh sách cờ. Danh sách ≥5 pp dùng đầu dưới của min ở ít nhất một W, không áp thêm điều kiện RBG. Tất cả giá trị dùng để quyết định cờ lấy từ CSV trước khi làm tròn.

| Metric | Cờ 10 pp | ≥5 pp tại W=200 | ≥5 pp tại W=100 | ≥5 pp ở ít nhất một W |
|---|---:|---:|---:|---:|
| `H_fixed` | 2/592 | 4/592 | 4/592 | 4/592 |
| `H_switch` | 0/592 | 4/592 | 4/592 | 4/592 |

Bốn cell ≥5 pp của hai metric trùng nhau và đạt ở cả hai W. Tất cả là G1 max-gap, release clock, UMa VR, 4 đối thủ. Các cặp trong bảng theo thứ tự **W=200 / W=100 ms**. Mẫu số protected offered tương ứng là **78 / 42 frame** qua 6 seed. Các cột headroom và cận RBG dùng pp.

| Cell ID | Tải | Min `H_fixed` | Min cận dưới RBG fixed | Min `H_switch` | Min cận dưới RBG switch | Cờ fixed |
|---|---:|---:|---:|---:|---:|---|
| `5ab691eac918abf4` | 0,7 | 15,38 / 14,29 | 1,28 / 2,38 | 8,97 / 14,29 | 1,28 / 2,38 | Có |
| `3d902646c68353b0` | 0,9 | 10,26 / 14,29 | 5,13 / 7,14 | 7,69 / 11,90 | 5,13 / 7,14 | Có |
| `fcc0992130df50c1` | 1,0 | 7,69 / 9,52 | 2,56 / 2,38 | 7,69 / 9,52 | 2,56 / 2,38 | Không |
| `9fce85cc1b8ee342` | 1,1 | 5,13 / 7,14 | 1,28 / 0,00 | 5,13 / 7,14 | 1,28 / 0,00 | Không |

Ở hai cell có cờ, min `H_fixed` đạt tại **I1** (tải 0,7) và hòa giữa **I1, I2** (tải 0,9) ở cả hai W. Tương ứng **2,00 / 1,00** và **1,33 / 1,00 frame mỗi ca cutover**. Cả hai cell đều hụt ngưỡng `H_switch` tại W=200. [Chi tiết mọi cell và mức đạt min](screening.csv) · [CSV danh sách qua ngưỡng](screening_hits.csv)

## D. Sanity tại cấu hình I1 chọn trên train

Dùng cùng I1 `c_ctrl` cho hai nhánh của từng cell–W. Cutover met cao hơn control trong **71/592 cell** tại W=200 và **59/592 cell** tại W=100, tương ứng **78 cell phân biệt**. Các cặp cell–W tăng ở G1/G6 release có toàn bộ frame chỉ met ở cutover đến gNB sớm hơn trong trace gốc. Đây là dấu hiệu phù hợp với cơ chế ingress sớm. Các mức tăng dưới arrival clock được ghi để rà soát. Mỗi số dưới đây khớp nhóm tương ứng trong production.

| Generator | Clock | Cell tăng W=200 / đã chạy | Cell tăng W=100 / đã chạy | Cần rà soát W=200 / W=100 |
|---|---|---:|---:|---:|
| G1 | arrival | 7/48 | 2/48 | 7 / 2 |
| G1 | release | 37/48 | 34/48 | 0 / 0 |
| G2 | arrival | 0/48 | 0/48 | 0 / 0 |
| G2 | release | 0/48 | 0/48 | 0 / 0 |
| G3 | arrival | 0/48 | 1/48 | 0 / 1 |
| G3 | release | 0/48 | 0/48 | 0 / 0 |
| G4 | arrival | 0/56 | 0/56 | 0 / 0 |
| G4 | release | 0/56 | 0/56 | 0 / 0 |
| G5 | arrival | 0/48 | 0/48 | 0 / 0 |
| G5 | release | 0/48 | 0/48 | 0 / 0 |
| G6 | arrival | 2/48 | 2/48 | 2 / 2 |
| G6 | release | 25/48 | 20/48 | 0 / 0 |

Danh sách đầy đủ **130 cell–W tăng** có ID cell, cấu hình I1, số met của hai nhánh, mẫu số, số frame chỉ met ở cutover và số đến sớm hơn. **14 cell–W** được ghi `Claude rà soát`, với mức tăng **1–3 frame trên 6 seed** mỗi dòng. [Các cell tăng theo W](sanity_gains.csv) · [Đối chiếu theo generator và clock](sanity_groups.csv) · [Sanity toàn lưới](deadline_sanity.csv)

## E. Phân phối min `H_fixed`

Mỗi dòng gom các cell theo generator × clock × cấu hình NR. Số tính bằng pp, với mức đạt min ghi trong ngoặc. Khi các cell hòa, ghi hợp các mức đạt min. Với trung vị của số cell chẵn, lấy trung bình hai vị trí giữa và ghi các mức ở những cell có một trong hai giá trị giữa. “Mọi mức” là I0, I0+C, I1, I2, E. Khi có khoảng LP, tính max và trung vị riêng trên các đầu dưới và đầu trên. [Bảng CSV 72 dòng theo cấu hình NR](distribution.csv) · [Bảng CSV 148 dòng theo cả biến thể và tham số generator](distribution_variants.csv)

| Generator | Clock | Cấu hình NR | Cell | W=200 max | W=200 trung vị | W=100 max | W=100 trung vị |
|---|---|---|---:|---|---|---|---|
| G1 | arrival | SMEC n78 | 16 | 0,00 (mọi mức) | 0,00 (mọi mức) | 0,00 (mọi mức) | 0,00 (mọi mức) |
| G1 | arrival | UMa VR | 16 | 2,56 (I0, I0+C) | [-1,92 đến -1,28] (I0, I0+C, I1, I2) | 2,38 (I0, I0+C) | -9,52 (I0, I0+C) |
| G1 | arrival | UMi CG | 16 | 0,00 (mọi mức) | 0,00 (mọi mức) | 0,00 (mọi mức) | 0,00 (mọi mức) |
| G1 | release | SMEC n78 | 16 | 0,00 (mọi mức) | -1,28 (mọi mức) | 0,00 (mọi mức) | -2,38 (I0, I1, I2, E) |
| G1 | release | UMa VR | 16 | 15,38 (I1) | 2,56 (I0, I1, I2, E) | 14,29 (I1, I2) | 3,57 (I0, I1, I2, E) |
| G1 | release | UMi CG | 16 | 0,00 (I0+C, I1, I2, E) | -5,13 (I0+C, I1, I2, E) | -4,76 (I1, I2) | -16,67 (I0+C) |
| G2 | arrival | SMEC n78 | 16 | 0,00 (mọi mức) | 0,00 (mọi mức) | 0,00 (mọi mức) | 0,00 (mọi mức) |
| G2 | arrival | UMa VR | 16 | 0,00 (I0+C, E) | 0,00 (I0+C, E) | 0,00 (E) | -3,57 (I0+C) |
| G2 | arrival | UMi CG | 16 | 0,00 (I0+C, I1, I2, E) | 0,00 (I0+C, I1, I2, E) | 0,00 (I0+C, I1, I2, E) | 0,00 (I0+C, I1, I2, E) |
| G2 | release | SMEC n78 | 16 | 0,00 (mọi mức) | 0,00 (mọi mức) | 0,00 (mọi mức) | 0,00 (mọi mức) |
| G2 | release | UMa VR | 16 | 0,00 (mọi mức) | 0,00 (mọi mức) | 0,00 (mọi mức) | 0,00 (mọi mức) |
| G2 | release | UMi CG | 16 | 0,00 (I0+C, E) | 0,00 (I0+C, E) | 0,00 (I0+C, E) | 0,00 (I0+C, E) |
| G3 | arrival | SMEC n78 | 16 | 0,00 (mọi mức) | 0,00 (mọi mức) | 0,00 (mọi mức) | 0,00 (mọi mức) |
| G3 | arrival | UMa VR | 16 | 0,00 (mọi mức) | -3,85 (I0+C) | 0,00 (I0, I1, I2, E) | -22,62 (I0+C) |
| G3 | arrival | UMi CG | 16 | 0,00 (mọi mức) | -2,56 (I0, I0+C) | 0,00 (mọi mức) | 0,00 (mọi mức) |
| G3 | release | SMEC n78 | 16 | 0,00 (mọi mức) | 0,00 (mọi mức) | 0,00 (mọi mức) | 0,00 (mọi mức) |
| G3 | release | UMa VR | 16 | 0,00 (mọi mức) | -5,77 (I0+C) | 0,00 (mọi mức) | -5,95 (I0+C) |
| G3 | release | UMi CG | 16 | 0,00 (mọi mức) | -2,56 (I0, I0+C) | 0,00 (mọi mức) | -2,38 (I0+C) |
| G4 | arrival | SMEC n78 | 16 | 0,00 (mọi mức) | 0,00 (mọi mức) | 0,00 (mọi mức) | 0,00 (mọi mức) |
| G4 | arrival | UMa VR | 24 | 4,17 (I0+C, I1, I2, E) | -1,67 (I0+C, I1, I2, E) | 0,00 (I0+C, I1, I2, E) | -10,81 (I0+C, I2) |
| G4 | arrival | UMi CG | 16 | 2,08 (I1, I2, E) | 0,00 (mọi mức) | 3,33 (I1, I2, E) | 0,00 (mọi mức) |
| G4 | release | SMEC n78 | 16 | 1,27 (I1, I2, E) | 0,00 (mọi mức) | 2,33 (I1, I2, E) | 0,00 (mọi mức) |
| G4 | release | UMa VR | 24 | 0,00 (mọi mức) | -2,20 (I0+C, I1, E) | 0,00 (mọi mức) | -3,66 (I0+C) |
| G4 | release | UMi CG | 16 | 0,00 (mọi mức) | 0,00 (mọi mức) | 0,00 (mọi mức) | 0,00 (mọi mức) |
| G5 | arrival | SMEC n78 | 16 | 1,28 (I2) | 0,00 (mọi mức) | 0,00 (mọi mức) | 0,00 (mọi mức) |
| G5 | arrival | UMa VR | 16 | -2,56 (I0+C) | -3,21 (I0+C, I2) | -7,14 (I0+C, I1, I2, E) | -14,29 (I0+C) |
| G5 | arrival | UMi CG | 16 | 1,28 (I0+C, I1, I2, E) | 0,00 (I1, I2, E) | 2,38 (I0+C, I1, I2, E) | 0,00 (I0+C, I1, I2, E) |
| G5 | release | SMEC n78 | 16 | 1,28 (I1, E) | 0,00 (mọi mức) | 0,00 (mọi mức) | 0,00 (mọi mức) |
| G5 | release | UMa VR | 16 | 0,00 (mọi mức) | 0,00 (mọi mức) | 0,00 (mọi mức) | 0,00 (mọi mức) |
| G5 | release | UMi CG | 16 | 1,28 (I1, I2, E) | 0,00 (mọi mức) | 2,38 (I1, I2, E) | -2,38 (I0+C) |
| G6 | arrival | SMEC n78 | 16 | 0,00 (mọi mức) | 0,00 (mọi mức) | 0,00 (mọi mức) | 0,00 (mọi mức) |
| G6 | arrival | UMa VR | 16 | 0,00 (mọi mức) | -3,21 (I0, I0+C, I1, E) | -4,76 (I0) | -14,29 (I0) |
| G6 | arrival | UMi CG | 16 | 1,28 (I1, I2, E) | 0,00 (mọi mức) | 2,38 (I1, I2, E) | 0,00 (mọi mức) |
| G6 | release | SMEC n78 | 16 | 0,00 (mọi mức) | 0,00 (mọi mức) | 0,00 (mọi mức) | 0,00 (mọi mức) |
| G6 | release | UMa VR | 16 | 3,85 (I0) | 2,56 (I0, I1, I2, E) | 4,76 (I0, I1, I2, E) | 2,38 (I0, I1, I2, E) |
| G6 | release | UMi CG | 16 | 0,00 (I1, I2, E) | -3,21 (I0+C, I1, I2, E) | -2,38 (I0+C) | -9,52 (I0+C, I2) |

## F. Lệnh đã chạy và phạm vi kết luận

| Kiểm tra | Lệnh | Kết quả |
|---|---|---|
| Toàn vẹn manifest | `cmp M10_v23/screen/production_manifest_6.jsonl M10_v23/screen/production_m10/s6/manifest.jsonl` | PASS, khớp từng byte |
| Toàn vẹn raw production | Trong `M10_v23/screen/production_m10/s6`, chạy `find raw -type f \| LC_ALL=C sort \| xargs sha256sum \| sha256sum`, rồi `cmp` với `../raw_checksum_m10.txt` | PASS, SHA-256 khớp |
| Rescore độc lập | `/usr/bin/time -p python3 -B RS_M10/rescore.py` | PASS, 592 cell, 7.104 dòng, 34,47 s wall |
| Đối chiếu production | `python3 -B RS_M10/compare.py` | PASS, 0 sai khác trường |
| Kiểm thuật toán và output | `python3 -B -` với script kiểm qua stdin và `cmp` từng CSV | PASS, bracket khớp phép tính trực tiếp trên 200 panel tổng hợp, tie-break, LP/MILP, ngưỡng cờ và hai CSV |

Kiểm tra độc lập trên cả bốn cell qua ngưỡng 5 pp khớp **960 trường**, gồm lựa chọn và chứng nhận trên train, cùng các đầu mút frame/ca, pp và RBG trên test. Phép rà soát cũng khớp **2.200/2.200** trường trong hai bảng phân phối, gồm max, median và các mức hoặc cell đồng hạng. [Log rescore](rescore.log) · [Log so sánh](compare.log) · [Log kiểm thuật toán](checks.log) · [Checksum](raw_checksum.log)

Hai cờ tập trung ở biến thể G1 có đường cũ **10 ms**, đường mới **0,5 ms** và budget protected **10 ms**. Theo release clock, đường cũ trong control đưa frame tới sau slot deadline. Tại I1 `c_ctrl`, tải **0,7** có protected met **0→48/78** tại W=200 và **0→25/42** tại W=100. Tải **0,9** có **0→53/78** và **0→25/42**. Competitor met tại I1 giảm **302→294/305** và **290→265/305** ở W=200, tương ứng tải 0,7 và 0,9. Ở W=100, competitor met giảm **159→154/161** và **151→142/161**. Cờ dùng gap oracle tại số competitor met riêng của từng nhánh. [Mô hình deadline](../M10_v23/p3m/traffic.py#L213) · [Sanity của bốn cell](sanity_gains.csv)

RS-M10 xác nhận phép tổng hợp production và vị trí hai cell qua cờ sàng lọc. `H_switch` lấy kết quả chạy `c_cut` từ `t_0`. Đo chuyển thật tại `t_c` cần replay từ trạng thái của `c_ctrl`. Trong **7.104** cặp seed–cell–W của I1 `c_ctrl`, **5.099** cặp có cùng số competitor frame met. Stop rule của `PROBLEM_v2` cần đánh giá tại cùng mức competitor trên toàn lượt. Phạm vi đối soát là dữ liệu production đã lưu, bao gồm các điểm oracle tại đúng `C` của cấu hình được chọn. [RV-M9 về chuyển có trạng thái](../RV_M9/codex_last.md) · [Quy tắc PROBLEM_v2](../PROBLEM_v2.md) · [Mẫu số I1](rescore_metrics.json)
