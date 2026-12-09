**Người thực hiện** Codex (job M8, theo brief do Claude soạn). Tác giả chưa đọc.


# M8 · Frontier theo mức thông tin và cùng sàn competitor

Pilot hoàn tất **6/6 cell × (10 train + 10 test)**. Ở W=200 ms, G4 arrival tải 1,1 với bốn đối thủ có headroom I1 **+12,50 pp** ở cả hai sàn, mỗi sàn có **5/10 cặp** đạt. Tại sàn D, I1 `shed-16@4` đạt **97 → 71/160** protected và **474 → 479/644** competitor. E pace-2x chọn trên train với `shed-16@8` đạt **98 → 105/160** và **470 → 466/644**, với **4/10 cặp** đạt sàn. Cận RBG của I1 là **[+5,00; +22,50] pp** tại sàn D. Khi dùng release clock cùng tải, headroom I1 tại sàn D là **0,00 pp** trên **4/10 cặp**, với cận **[−3,125; +3,125] pp**. [Chi tiết theo cấp thông tin](screen/pilot_m8/screen_summary.csv)

## A. Thay đổi

- Giữ sáu cấu hình scheduler của pilot M7 và chạy từng cấu hình ở w ∈ {0,5; 1; 2; 4; 8}. E áp dụng pace-2x, gate theo chênh lệch độ trễ đường đi, stale-edge và dedup riêng cho G2 trên cả shed lẫn EDF-drop ở từng trọng số. Gate có chênh lệch đường đi bằng 0 và stale-edge standalone trong các trace arrival-clock cho kết quả giống scheduler gốc. Control tắt cutover và edge action. [M8 trong FIXES](FIXES.md) · [Điểm frontier của từng cấu hình](screen/pilot_m8/screen_frontier.csv)
- Với mỗi cell và cửa sổ, sàn **S** là share competitor nhỏ hơn giữa hai nhánh train của shed w=2. Sàn **D** là share competitor ở control train của EDF-drop w=1. Trong từng mức, chọn cấu hình đạt sàn ở cả hai nhánh train rồi tối đa hóa protected met cutover. Hai tie-break lần lượt là protected met control và competitor met cutover. Nếu cả ba tiêu chí vẫn bằng nhau, dùng thứ tự tên như M7. Mức tốt nhất toàn panel dùng cùng luật chọn trên train. [Bộ chọn](screen/screen.py#L337)
- Giữ lựa chọn khi chấm test. Với từng seed, quy đổi share sàn thành số frame phải met bằng cách nhân với số frame competitor offered rồi làm tròn lên. Headroom dùng cặp có cả hai nhánh đạt sàn, với cùng ràng buộc competitor cho oracle ở hai nhánh. Độ nhạy equal-met dùng các cặp có đúng cùng số met thực tế ở hai nhánh, kể cả khi cặp đó hụt sàn train. Frontier scheduler đầy đủ được lưu từ cả hai split. Oracle giải các mục tiêu cần cho hai phép so và lấy witness tốt nhất trong toàn lưới policy. [Runner](screen/screen.py#L378) · [Chấm điểm](screen/aggregate.py#L47)
- Mở G4 hold **66,5 ms**, cap **4 frame**, drain **120 frame/s** trên cả ba cấu hình, tải danh định **0,7/0,9/1,0/1,1**, đối thủ **1/4**. VR có thêm **8** tổ hợp tải–đối thủ với drain **240 frame/s**. Nhân đôi các cell G3/G4/G6 theo clock. Toàn lưới có **448** cell, gồm **296 arrival** và **152 release**. Hold/cap/drain là giả định sensitivity trong M2. [Manifest](screen/pilot_m8/production_manifest.jsonl) · [Tham số G4](../M2_params/params.yaml#L225)

### Release clock

Dùng slot 0,5 ms và slot deadline cuối tính theo `release_slot + budget_slots − 1`. M2 lấy budget số của CG và VR từ TR 38.838, Table 5.4.1-1 và Table 5.3.1-1. Việc dùng cùng giá trị số từ clock release là giả định sensitivity của M2, vì radio PDB trong TR 38.838 bắt đầu từ gNB ingress. [M2 budget và định nghĩa clock](../M2_params/params.yaml#L154)

| Cấu hình M2 | Protected | Competitor |
|---|---:|---:|
| UMi CG 40 MHz | CG, 15 ms | CG, 15 ms |
| UMa VR 100 MHz | VR, 10 ms | CG, 15 ms |
| n78 SMEC 80 MHz | CG, 15 ms | VR, 10 ms |

## B. Đã chạy và kiểm tra

Các lệnh chạy từ thư mục vòng P3-math bằng venv M7, với `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1`.

| Việc | Lệnh thực tế | Kết quả |
|---|---|---|
| Full pytest | `M7_v21/.venv/bin/python3 -B -m pytest -q -p no:cacheprovider M7_v21/tests M7_v21/screen/test_screen.py` | **58/58 PASS**. Lượt đầu có ba kỳ vọng test cần sửa về đếm cell, cận mẫu và điểm oracle dùng để kiểm tag. [Log lượt đầu](screen/pilot_m8/pytest_initial.log) · [Log cuối](screen/pilot_m8/pytest.log) |
| Manifest | `M7_v21/.venv/bin/python3 -B M7_v21/screen/screen.py pilot-manifest --seeds 10` và `M7_v21/.venv/bin/python3 -B M7_v21/screen/screen.py manifest --seeds 10` rồi cùng lệnh với `--seeds 6` | **6 pilot, 448 production** với mỗi split. [Manifest pilot](screen/pilot_m8/manifest.jsonl) · [Manifest 10+10](screen/pilot_m8/production_manifest.jsonl) · [Manifest 6+6](screen/pilot_m8/production_manifest_6.jsonl) |
| Pilot | `timeout 1190 /usr/bin/time -v M7_v21/.venv/bin/python3 -B M7_v21/screen/screen.py pilot --workers 6 --seeds 10` | **6/6** complete, **1.791,38 worker CPU-s**, **353,09 s wall**. Chạy lại `screen.py pilot --workers 6 --seeds 10` nhận **6/6** checkpoint. [Log pilot](screen/pilot_m8/pilot.log) · [Log resume](screen/pilot_m8/resume.log) |
| Tổng hợp | `M7_v21/.venv/bin/python3 -B M7_v21/screen/aggregate.py --raw M7_v21/screen/pilot_m8/raw --manifest M7_v21/screen/pilot_m8/manifest.jsonl --out M7_v21/screen/pilot_m8` | **360** dòng gồm band tải thực, trong đó **120** dòng toàn bộ cặp test. [Log tổng hợp](screen/pilot_m8/aggregate.log) |
| Oracle tags và sizing | `M7_v21/.venv/bin/python3 -B M7_v21/screen/m8_diagnostics.py --raw M7_v21/screen/pilot_m8/raw --manifest M7_v21/screen/pilot_m8/manifest.jsonl --out M7_v21/screen/pilot_m8 --project-manifest M7_v21/screen/pilot_m8/production_manifest_6.jsonl` | **792** dòng tag điểm oracle. Dự toán **63,01 phút** với **6+6 seed**, gồm mô phỏng, pytest và tổng hợp. [Log](screen/pilot_m8/diagnostics.log) |
| Đối soát | `M7_v21/.venv/bin/python3 -B M7_v21/screen/pilot_m8/verify.py` và `bash -n` trên khối lệnh VM trích từ RUNPLAN | Khớp **11.840** giá trị frontier, **1.501** giá trị summary, **792** dòng tag oracle và **580** lượt policy–seed–nhánh so với JSON M7. Cú pháp lệnh VM đạt. [Log đối soát](screen/pilot_m8/verification.log) |

## C. Pilot

Pilot dùng cùng bộ seed train `48000–48009` và test `49000–49009` ở mỗi cell. Mỗi nhánh dùng cùng nguồn, seed và kênh trong cặp. G4 mở biên trái đến `t_c − 66,5 ms` để chấm toàn bộ frame bị giữ. Các số met dưới đây là tổng trên **10 cặp test/cell**. Headroom là `(O − P)_cutover − (O − P)_control`. Calculation pp chia tổng hiệu frame cho protected offered của đúng các cặp được chấm. Cận RBG dùng witness khả thi và oracle PRB liên tục cho hai đầu của hiệu. Các khoảng này là cận mô hình. [CSV kết quả](screen/pilot_m8/screen_summary.csv)

### So từng mức ở hai sàn

Các cell G2/G3/G5 đều có tải 1,1, bốn đối thủ và arrival clock. Với G4, nhãn lần lượt ghi tải danh định, số đối thủ và clock. Mỗi ô cho policy@weight, số met protected (P) và competitor (C) từ control sang cutover, số cặp test hụt sàn, headroom H theo pp với cận RBG trong ngoặc vuông, và số cặp cùng số competitor met kèm headroom độ nhạy. Các số met dùng mẫu số P/C offered ở đầu dòng. Chữ đậm đánh dấu mức thắng theo train. Dấu — ở ô policy biểu thị lưới của mức đó thiếu cấu hình đạt sàn trên train. Số frame/ca, pp theo band tải thực và mẫu số riêng của mỗi phép so nằm trong CSV.

#### W = 200 ms

| Cell | Sàn train | P / C offered mỗi nhánh | I0 | I0+C | I1 | I2 | E |
|---|---:|---:|---|---|---|---|---|
| G2 n78 SMEC | S 395/519 | 129 / 520 | — | — | EDF-drop-530@8<br>P 129→129, C 413→400<br>Hụt 2/10; H +0,00 [+0,00; +0,00]<br>Equal 1/10 (+0,00) | PLAN-MPC-mean-delay2@1<br>P 129→129, C 415→402<br>Hụt 2/10; H +0,00 [+0,00; +0,00]<br>Equal 1/10 (+0,00) | **dedup/EDF-drop-530@1**<br>P 129→129, C 414→414<br>Hụt 1/10; H +0,00 [+0,00; +0,00]<br>Equal 10/10 (+0,00) |
| G2 n78 SMEC | D 418/519 | 129 / 520 | — | — | — | — | **dedup/EDF-drop-530@1**<br>P 129→129, C 414→414<br>Hụt 5/10; H +0,00 [+0,00; +0,00]<br>Equal 10/10 (+0,00) |
| G3 UMa VR | S 429/504 | 128 / 505 | — | — | shed-16@2<br>P 62→18, C 380→391<br>Hụt 5/10; H -38,46 [-38,46; -26,15]<br>Equal 6/10 (-22,37) | — | **pace-2x/shed-16@2**<br>P 62→29, C 380→389<br>Hụt 5/10; H -53,85 [-53,85; -41,54]<br>Equal 4/10 (-43,14) |
| G3 UMa VR | D 395/504 | 128 / 505 | — | — | **EDF-drop-530@1**<br>P 103→32, C 361→389<br>Hụt 6/10; H -1,92 [-1,92; -1,92]<br>Equal 4/10 (-1,96) | PLAN-MPC-mean-delay2@8<br>P 102→32, C 363→388<br>Hụt 6/10; H -3,85 [-3,85; -3,85]<br>Equal 4/10 (-3,92) | stale/EDF-drop-530@1<br>P 103→32, C 361→389<br>Hụt 6/10; H -1,92 [-1,92; -1,92]<br>Equal 4/10 (-1,96) |
| G4 1,1/4 arrival | S 532/638 | 160 / 644 | — | — | **shed-16@2**<br>P 97→70, C 475→480<br>Hụt 5/10; H +12,50 [-3,75; +22,50]<br>Equal 7/10 (+10,71) | — | stale/shed-16@2<br>P 97→70, C 475→480<br>Hụt 5/10; H +12,50 [-3,75; +22,50]<br>Equal 7/10 (+10,71) |
| G4 1,1/4 arrival | D 503/638 | 160 / 644 | — | — | shed-16@4<br>P 97→71, C 474→479<br>Hụt 5/10; H +12,50 [+5,00; +22,50]<br>Equal 5/10 (+8,75) | — | **pace-2x/shed-16@8**<br>P 98→105, C 470→466<br>Hụt 6/10; H -23,44 [-28,12; -23,44]<br>Equal 3/10 (+8,33) |
| G4 0,9/1 arrival | S 138/157 | 160 / 162 | — | — | shed-16@8<br>P 98→72, C 120→118<br>Hụt 3/10; H +11,61 [+4,46; +11,61]<br>Equal 8/10 (+10,16) | — | **pace-2x/shed-16@8**<br>P 98→105, C 120→120<br>Hụt 3/10; H -16,07 [-23,21; -16,07]<br>Equal 8/10 (-10,94) |
| G4 0,9/1 arrival | D 139/157 | 160 / 162 | — | — | — | — | — |
| G4 1,1/4 release | S 530/638 | 160 / 644 | — | — | **shed-16@2**<br>P 59→44, C 474→477<br>Hụt 5/10; H -5,00 [-21,25; +13,75]<br>Equal 9/10 (-6,25) | — | stale/shed-16@2<br>P 59→44, C 474→477<br>Hụt 5/10; H -5,00 [-21,25; +13,75]<br>Equal 9/10 (-6,25) |
| G4 1,1/4 release | D 517/638 | 160 / 644 | — | — | **EDF-drop-530@1**<br>P 105→79, C 464→470<br>Hụt 6/10; H +0,00 [-3,12; +3,12]<br>Equal 7/10 (+0,00) | — | stale/EDF-drop-530@1<br>P 105→79, C 464→470<br>Hụt 6/10; H +0,00 [-3,12; +3,12]<br>Equal 7/10 (+0,00) |
| G5 UMa VR | S 429/504 | 128 / 505 | — | — | **shed-16@2**<br>P 61→56, C 381→381<br>Hụt 5/10; H -3,08 [-13,85; +9,23]<br>Equal 10/10 (+0,00) | — | stale/shed-16@2<br>P 61→56, C 381→381<br>Hụt 5/10; H -3,08 [-13,85; +9,23]<br>Equal 10/10 (+0,00) |
| G5 UMa VR | D 396/504 | 128 / 505 | — | — | **EDF-drop-530@1**<br>P 102→96, C 362→366<br>Hụt 6/10; H -1,92 [-1,92; -1,92]<br>Equal 8/10 (+1,96) | PLAN-MPC-mean-delay2@8<br>P 101→94, C 364→367<br>Hụt 6/10; H +0,00 [+0,00; +0,00]<br>Equal 8/10 (+1,96) | stale/EDF-drop-530@1<br>P 102→96, C 362→366<br>Hụt 6/10; H -1,92 [-1,92; -1,92]<br>Equal 8/10 (+1,96) |

#### W = 100 ms

| Cell | Sàn train | P / C offered mỗi nhánh | I0 | I0+C | I1 | I2 | E |
|---|---:|---:|---|---|---|---|---|
| G2 n78 SMEC | S 211/281 | 69 / 279 | — | — | EDF-drop-530@8<br>P 69→69, C 220→208<br>Hụt 7/10; H +0,00 [+0,00; +0,00]<br>Equal 1/10 (+0,00) | PLAN-MPC-mean-delay2@1<br>P 69→69, C 223→211<br>Hụt 5/10; H +0,00 [+0,00; +0,00]<br>Equal 1/10 (+0,00) | **dedup/EDF-drop-530@1**<br>P 69→69, C 222→222<br>Hụt 2/10; H +0,00 [+0,00; +0,00]<br>Equal 10/10 (+0,00) |
| G2 n78 SMEC | D 230/281 | 69 / 279 | — | — | — | — | **dedup/EDF-drop-530@1**<br>P 69→69, C 222→222<br>Hụt 6/10; H +0,00 [+0,00; +0,00]<br>Equal 10/10 (+0,00) |
| G3 UMa VR | S 225/266 | 68 / 264 | — | — | **shed-16@8**<br>P 33→4, C 199→200<br>Hụt 5/10; H -42,86 [-42,86; -25,71]<br>Equal 9/10 (-27,87) | — | stale/shed-16@8<br>P 33→4, C 199→200<br>Hụt 5/10; H -42,86 [-42,86; -25,71]<br>Equal 9/10 (-27,87) |
| G3 UMa VR | D 210/266 | 68 / 264 | — | — | EDF-drop-530@8<br>P 53→7, C 187→199<br>Hụt 6/10; H +0,00 [+0,00; +0,00]<br>Equal 5/10 (+0,00) | **PLAN-MPC-mean-delay2@8**<br>P 51→6, C 190→199<br>Hụt 6/10; H -3,57 [-3,57; -3,57]<br>Equal 6/10 (-2,50) | stale/EDF-drop-530@8<br>P 53→7, C 187→199<br>Hụt 6/10; H +0,00 [+0,00; +0,00]<br>Equal 5/10 (+0,00) |
| G4 1,1/4 arrival | S 328/400 | 100 / 403 | — | — | **shed-16@4**<br>P 69→43, C 292→297<br>Hụt 5/10; H +20,00 [+2,00; +32,00]<br>Equal 5/10 (+14,00) | — | stale/shed-16@4<br>P 69→43, C 292→297<br>Hụt 5/10; H +20,00 [+2,00; +32,00]<br>Equal 5/10 (+14,00) |
| G4 1,1/4 arrival | D 317/400 | 100 / 403 | — | — | shed-16@8<br>P 69→43, C 290→297<br>Hụt 5/10; H +20,00 [+8,00; +32,00]<br>Equal 5/10 (+14,00) | — | **pace-2x/shed-16@8**<br>P 69→56, C 290→290<br>Hụt 5/10; H -4,00 [-16,00; +8,00]<br>Equal 4/10 (+12,50) |
| G4 0,9/1 arrival | S 88/99 | 100 / 101 | — | **LEND-RR-fixed-priority-0@2**<br>P 75→66, C 78→74<br>Hụt 3/10; H +1,43 [-10,00; +1,43]<br>Equal 8/10 (+1,25) | shed-16@8<br>P 69→43, C 78→76<br>Hụt 3/10; H +18,57 [+7,14; +18,57]<br>Equal 8/10 (+16,25) | — | pace-2x/shed-16@8<br>P 69→56, C 78→78<br>Hụt 3/10; H +1,43 [-10,00; +1,43]<br>Equal 8/10 (+0,00) |
| G4 0,9/1 arrival | D 88/99 | 100 / 101 | — | **LEND-RR-fixed-priority-0@2**<br>P 75→66, C 78→74<br>Hụt 3/10; H +1,43 [-10,00; +1,43]<br>Equal 8/10 (+1,25) | shed-16@8<br>P 69→43, C 78→76<br>Hụt 3/10; H +18,57 [+7,14; +18,57]<br>Equal 8/10 (+16,25) | — | pace-2x/shed-16@8<br>P 69→56, C 78→78<br>Hụt 3/10; H +1,43 [-10,00; +1,43]<br>Equal 8/10 (+0,00) |
| G4 1,1/4 release | S 329/400 | 100 / 403 | — | — | **shed-16@2**<br>P 37→22, C 292→295<br>Hụt 5/10; H -8,00 [-12,00; +8,00]<br>Equal 9/10 (-10,00) | — | stale/shed-16@2<br>P 37→22, C 292→295<br>Hụt 5/10; H -8,00 [-12,00; +8,00]<br>Equal 9/10 (-10,00) |
| G4 1,1/4 release | D 324/400 | 100 / 403 | — | — | EDF-drop-530@2<br>P 64→38, C 290→295<br>Hụt 6/10; H +0,00 [+0,00; +0,00]<br>Equal 7/10 (+0,00) | **PLAN-MPC-mean-delay2@2**<br>P 63→37, C 290→295<br>Hụt 6/10; H +0,00 [+0,00; +0,00]<br>Equal 7/10 (+0,00) | stale/EDF-drop-530@2<br>P 64→38, C 290→295<br>Hụt 6/10; H +0,00 [+0,00; +0,00]<br>Equal 7/10 (+0,00) |
| G5 UMa VR | S 225/266 | 68 / 264 | — | — | **shed-16@8**<br>P 33→28, C 199→199<br>Hụt 5/10; H -5,71 [-20,00; +11,43]<br>Equal 10/10 (+0,00) | — | stale/shed-16@8<br>P 33→28, C 199→199<br>Hụt 5/10; H -5,71 [-20,00; +11,43]<br>Equal 10/10 (+0,00) |
| G5 UMa VR | D 210/266 | 68 / 264 | — | — | EDF-drop-530@8<br>P 53→46, C 187→190<br>Hụt 6/10; H +0,00 [+0,00; +0,00]<br>Equal 9/10 (+3,28) | **PLAN-MPC-mean-delay2@8**<br>P 51→44, C 190→192<br>Hụt 6/10; H +0,00 [+0,00; +0,00]<br>Equal 9/10 (+3,28) | stale/EDF-drop-530@8<br>P 53→46, C 187→190<br>Hụt 6/10; H +0,00 [+0,00; +0,00]<br>Equal 9/10 (+3,28) |

### Coverage của lựa chọn train

Mỗi sàn có 12 tổ hợp cell–window cho từng mức. Bảng tính số cặp hụt sàn trên các tổ hợp có cấu hình được chọn.

| Mức | S có policy / 12 | S hụt sàn | D có policy / 12 | D hụt sàn |
|---|---:|---:|---:|---:|
| I0 | 0 | — | 0 | — |
| I0+C | 1 | 3/10 | 1 | 3/10 |
| I1 | 12 | 55/120 | 9 | 49/90 |
| I2 | 2 | 7/20 | 5 | 30/50 |
| E | 12 | 49/120 | 11 | 61/110 |

Oracle trả **278/428** điểm MILP tối ưu và **150/428** điểm đạt trần bằng witness. Tất cả 428 điểm có cận trên nguyên cho mô hình PRB liên tục. [Số đo oracle](screen/pilot_m8/projection.json)

## D. G4 theo tag

Tôi dùng bốn tag rời nhau. **Held** là frame old-replica bị giữ và phát ra ở nhịp drain đầu tiên tại cutover. **Drained** là các frame old-replica bị giữ và phát trong các nhịp drain tiếp theo. Gộp hai tag cho toàn bộ backlog do hold tạo ra. **New-3** là ba frame new-replica đầu theo release, còn **Other** gồm các frame khác. Cả hai nhánh dùng tag từ cùng trace cutover chưa áp dụng edge action. Với oracle, tag được đếm từ một nghiệm tối ưu có ID frame, hoặc từ chứng minh đạt toàn bộ protected offered bằng witness. [CSV tag theo mức và sàn](screen/pilot_m8/screen_g4_tags.csv) · [CSV mọi điểm oracle đã giải](screen/pilot_m8/screen_g4_oracle_points.csv)

Bảng W=200 ms ghi control → cutover trên mỗi tag. Các dòng policy dùng cả 10 cặp test. Oracle dùng các điểm có nghiệm frame ở sàn chung được runner lưu, nên mẫu số của oracle có thể nhỏ hơn. ID frame và mode của oracle lưu trong JSON. Điểm oracle đã giải cho equal-met có thể trùng sàn của một dòng thiếu ứng viên train, như sàn D ở G4 tải 0,9. Các bảng W=100 ms và RBG witness có trong CSV tag.

| Cell | Sàn | Mức | Held | Drained | New-3 | Other |
|---|---|---|---|---|---|---|
| G4 1,1/4 arrival | S | I1 | 10→2/10 | 29→12/29 | 14→12/30 | 44→44/91 |
| G4 1,1/4 arrival | S | E | 10→2/10 | 29→12/29 | 14→12/30 | 44→44/91 |
| G4 1,1/4 arrival | S | oracle | 5→4/5 | 14→9/14 | 8→7/15 | 40→40/46 |
| G4 1,1/4 arrival | D | I1 | 10→2/10 | 29→12/29 | 14→13/30 | 44→44/91 |
| G4 1,1/4 arrival | D | E | 10→2/10 | 29→12/29 | 14→17/30 | 45→74/91 |
| G4 1,1/4 arrival | D | oracle | 5→4/5 | 14→11/14 | 8→5/15 | 40→40/46 |
| G4 0,9/1 arrival | S | I1 | 10→2/10 | 29→12/29 | 14→13/30 | 45→45/91 |
| G4 0,9/1 arrival | S | E | 10→2/10 | 29→12/29 | 14→17/30 | 45→74/91 |
| G4 0,9/1 arrival | S | oracle | 7→6/7 | 20→14/20 | 13→12/21 | 49→49/64 |
| G4 0,9/1 arrival | D | oracle | 6→6/6 | 17→13/17 | 13→12/18 | 40→40/55 |
| G4 1,1/4 release | S | I1 | 3→0/10 | 12→0/29 | 11→11/30 | 33→33/91 |
| G4 1,1/4 release | S | E | 3→0/10 | 12→0/29 | 11→11/30 | 33→33/91 |
| G4 1,1/4 release | S | oracle | 2→0/5 | 5→0/14 | 6→6/15 | 29→29/46 |
| G4 1,1/4 release | D | I1 | 6→0/10 | 20→0/29 | 18→18/30 | 61→61/91 |
| G4 1,1/4 release | D | E | 6→0/10 | 20→0/29 | 18→18/30 | 61→61/91 |
| G4 1,1/4 release | D | oracle | 1→0/4 | 3→0/12 | 3→3/12 | 20→20/36 |

Ở G4 arrival tải 1,1 với sàn D, I1 và E cùng đạt **14/39** trên held + drained ở cutover. E pace-2x đạt **17/30** New-3 và **74/91** Other, so với **13/30** và **44/91** của I1. Với G4 release cùng tải, I1 đạt **0/39** held + drained ở cutover ở cả hai sàn. [Tag counts](screen/pilot_m8/screen_g4_tags.csv)

## E. Tệp và kết luận

- [Bản kê file, dòng và kiểm thử](FIXES.md) · [Runner](screen/screen.py) · [Aggregator](screen/aggregate.py) · [Xuất oracle và sizing](screen/m8_diagnostics.py)
- [JSON từng cell pilot](screen/pilot_m8/raw/) · [Log pilot](screen/pilot_m8/pilot.log) · [CSV kết quả](screen/pilot_m8/screen_summary.csv) · [CSV frontier](screen/pilot_m8/screen_frontier.csv) · [Bảng đầy đủ](screen/pilot_m8/screen_summary.md). Cấu hình và seed được ghi kèm mỗi JSON. Pilot không tạo biểu đồ.
- [Dự toán và lệnh VM 32 vCPU](screen/RUNPLAN.md) · [Số đo dùng để dự toán](screen/pilot_m8/projection.json)

Với G4 arrival tải 0,9 và một đối thủ, sàn S cho headroom I1 **+11,61 pp** trên **7/10 cặp** (13 frame trên 112 offered cùng sàn), cận RBG **[+4,46; +11,61] pp**. Equal-met cho **+10,16 pp trên 8/10 cặp**. Cũng ở sàn S, pace-2x trên shed w=8 đạt **105/160** protected cutover và **120/162** competitor cutover, so với **72/160** và **118/162** của I1. Cell này ở W=200 ms thiếu ứng viên đạt sàn D trên train ở cả năm mức. [CSV pilot](screen/pilot_m8/screen_summary.csv)

Theo M8, G4 arrival còn đáng khảo sát vì headroom I1 dương trong một số lát cắt, còn headroom I1 của ca release clock là −5,00 pp ở sàn S và 0,00 pp ở sàn D tại W=200 ms. Đây là pilot ở cửa sổ quanh cutover và các mức hold/drain giả định. Cần kết quả toàn lượt và đủ lưới để áp dụng stop rule của PROBLEM_v2. Lượt rà soát bằng agent độc lập gặp lỗi xác thực. Đối soát riêng từ raw do cùng agent thực hiện. Full screening và wall time trên VM chưa được kiểm chứng. [Quy tắc v2](../PROBLEM_v2.md#L41) · [Đối soát](screen/pilot_m8/verification.log)
