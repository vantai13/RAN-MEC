**Người thực hiện** Codex (job L_FIX3, theo brief do Claude soạn). Tác giả chưa đọc.

# L_FIX3 · Sửa benchmark ladder hướng B

Doan Van Tai phụ trách nghiên cứu. Ngày 09/12/2026. Snapshot [ladder_fix2_done](../ladder_fix2_done/) đã có khi bắt đầu. Các kết quả dưới đây là pilot với seed 88100 và 88101. Tập decision seed 88000 đến 88019 chưa chạy.

## A. Xử lý phát hiện

| Phát hiện | Thực hiện |
|---|---|
| C01 Oracle | Hợp của 168 cấu hình arm với lịch copy generic bắt đầu tại mốc sớm hơn giữa hint của HO thực và anchor A3. Radio hold 0 đến 320 ms và commit tới maximum_commit đều xét trên lưới 0,5 ms. Tỉa theo cận solo. Chấm lưới thưa rồi bổ sung ứng viên từ lưới đầy đủ tới ngân sách 24 và 48 lượt slot replay mới mỗi nhánh. Báo giá trị khả thi và upper bound riêng cho từng cell, seed, nhánh và cửa sổ. Regression SimApp 100%, seed 88100, gồm commit sớm 60 ms và khóa sàn 72/80 W200. [ladder_oracle.py:18](code/p3m/ladder_oracle.py#L18) · [ladder_oracle.py:47](code/p3m/ladder_oracle.py#L47) · [ladder_oracle.py:82](code/p3m/ladder_oracle.py#L82) · [test_ladder.py:160](tests/test_ladder.py#L160) |
| M01 Tuning | 24 cấu hình cho mỗi arm. L0, L1, L4 và L1-ew dùng A3 offset 3/4/5 dB × TTT 0/40/64/80/128/160/256/320 ms, chứa cả 8/8 cặp cũ. L2 và L3 giữ 8 × 3. REF giữ 8 × 3 với ready 0 ms và first 80 ms, từng thắng 4/7 và 3/7 cell FIX2, cùng anchor timer. Hai cấu hình REF timer có TTT 40 ms trùng hành vi do timer không dùng A3 offset. Tổng 168 thay cho 112 cấu hình mỗi nhánh. [ladder.py:28](code/p3m/ladder.py#L28) · [runner:98](code/runs/ladder.py#L98) · [TS 38.331 V18.1.0 §6.3.2 TimeToTrigger](https://www.etsi.org/deliver/etsi_ts/138300_138399/138331/18.01.00_60/ts_138331v180100p.pdf) |
| M02 Path và lịch | Giữ fit key-level L4. BlockingSync CarMap có 1,892 ms cố định và 32,896 ms/MB xử lý cộng serialization, Cold có 24,985 ms và 17,050 ms/MB. Thêm L1-ew reactive với BlockingSync. Báo cả arm tự tune và cặp L1, L1-ew dùng cấu hình radio đã tune của L4. Trên nhánh đúng, so sánh L4 với L1-ew cùng radio cô lập lịch background trong mô hình. [ladder.py:132](code/p3m/ladder.py#L132) · [ladder.py:203](code/p3m/ladder.py#L203) · [runner:218](code/runs/ladder.py#L218) · [Hiệu chuẩn](CALIBRATION.md) · [EdgeWarp §6.4.1 Table 4](https://doi.org/10.1145/3769102.3770610) |
| M03 Shared link | Đo lại FIX2 theo cả legacy, link tách có serialization và link dùng chung. Với cùng radio, plan, seed và 441 frame miền chính, link dùng chung đổi L2 từ 283 thành 280, L3 từ 272 thành 269 và REF từ 281 thành 277 so với link tách. Vượt ngưỡng 1 frame. Bật hàng đợi chung cho mọi arm và oracle với thứ tự state, FIFO handover, payload remote. State giữ goodput calibration. Phân loại site theo thời điểm đến danh định của base path để tính cả payload phát trước HO nhưng đến sau HO. [ladder_link_audit.py:42](code/runs/ladder_link_audit.py#L42) · [ladder_link.py:24](code/p3m/ladder_link.py#L24) · [ladder_link.py:34](code/p3m/ladder_link.py#L34) · [coupling.py:250](code/p3m/coupling.py#L250) · [test_ladder.py:200](tests/test_ladder.py#L200) |
| M04 Độ đúng hint | Hai nhánh có cùng seed, input và cấu hình. Arm chỉ biết nhánh tại HO. Oracle biết nhánh. Tuning và số chính dùng kỳ vọng 924/1.000, 929/1.000 hoặc 977/1.000 theo lớp. Gán hết phần bù cho sai đích, một giả định của thiết kế hai nhánh vì nguồn còn có ca đúng nhưng đến trễ. [ladder.py:25](code/p3m/ladder.py#L25) · [mobility.py:278](code/p3m/mobility.py#L278) · [runner:116](code/runs/ladder.py#L116) · [EdgeWarp §6.3 Fig. 9](https://doi.org/10.1145/3769102.3770610) |
| M05 Lead | Lấy hint bằng HO thực trừ lead của plan, kể cả khi RLF đến sớm. Raw ghi hint slot và actual lead. Main dùng 100 ms. Sensitivity 5/10/50/75/100/200/500 ms từ Fig. 12. Giữ trọng số Fig. 9 ngoài 100 ms như giả định. Với lead 500 ms bắt đầu trước crop, giả định không có cạnh tranh link trước slot 0. [ladder.py:121](code/p3m/ladder.py#L121) · [runner:66](code/runs/ladder.py#L66) · [EdgeWarp §6.5.1 Fig. 12](https://doi.org/10.1145/3769102.3770610) |
| M06 Timer REF | Thêm yêu cầu HO theo anchor + wait như S_WAIT_P và báo REF-A3, REF-timer riêng. Timer dùng anchor khi hint chưa tới, còn hai nhánh dùng bản sao speculative giống nhau nếu hint đến sớm. Bản cũ có thể dùng nhãn sai ở anchor. M04 yêu cầu chỉ biết sai tại HO nên tại đây bản sao đúng đích bắt đầu ở HO khi hint sớm sai. [ladder.py:188](code/p3m/ladder.py#L188) · [ladder.py:208](code/p3m/ladder.py#L208) · [readiness.py:94](code/p3m/readiness.py#L94) · [coupling.py:46](code/p3m/coupling.py#L46) |
| M07 MOSE | So lại Fig. 5 nhánh MD. Nếu predump và lượt stop vượt target thì Cold fallback. Nếu vừa target thì dùng số vòng tối đa theo cận dirty-set. Fig. 6 có checkpoint, truyền và nhận image. Tables I và II có S1 checkpoint và S6 restore của giai đoạn Stop&Copy trên SockPerf và iPerf3. Không có số riêng cho tạo và cài image của các predump. Dùng cold fixed overhead mỗi vòng theo brief, chia giữa tạo và cài theo slot. Ghi rounds, residual, freeze, duration và cờ thời lượng thực đạt target, kể cả ở Cold fallback. [ladder.py:152](code/p3m/ladder.py#L152) · [ladder.py:169](code/p3m/ladder.py#L169) · [migration.py:54](code/p3m/migration.py#L54) · [mobility.py:311](code/p3m/mobility.py#L311) · [MOSE §IV.C.3 Fig. 5, §IV.D Fig. 6 và §V.B Tables I, II](https://doi.org/10.1109/TNSM.2025.3579051) |
| N01 L2 | Ghi phạm vi pre-copy reactive và mô tả khác biệt về trigger, dirty rate và tiêu chí dừng của Clark và ReSync. [ARMS.md:14](ARMS.md#L14) |
| N02 Locator | Sửa Cold sang MOSE §III trang 4829, MOSE-MD sang §IV.C.3 Fig. 5 trang 4831 đến 4832. Timing Cold của L1 lấy từ EdgeWarp §6.4.1 Table 4 và §6.4.2 Table 5 theo họ ứng dụng. [ARMS.md:12](ARMS.md#L12) · [ARMS.md:18](ARMS.md#L18) |
| N03 Blocking | Lưu từng cell, seed, nhánh và cửa sổ, kể cả ô không di trú để trống. Trung bình blocking chia cho số HO di trú hoặc tổng trọng số di trú. [runner:158](code/runs/ladder.py#L158) · [runner:254](code/runs/ladder.py#L254) · [Blocking từng episode](pilot_v3/replay/episode_blocking.csv) |
| N04 Manifest | Đối chiếu toàn trục của mỗi panel, gồm rival, interruption, speed và trace class. Từ chối panel sai và dùng region đã xác nhận trong runner lẫn rescorer. [ladder.py:73](code/p3m/ladder.py#L73) · [runner:286](code/runs/ladder.py#L286) · [ladder_rescore.py:38](code/runs/ladder_rescore.py#L38) |
| Giao diện L5 | Chỉ thêm trường mặc định cuối Plan. Hàm edge_departures và chữ ký giữ nguyên. Ghi các điểm merge về scorer, link, raw và hai khoảng đóng băng. [mobility.py:62](code/p3m/mobility.py#L62) · [mobility.py:341](code/p3m/mobility.py#L341) · [MERGE_NOTES.md:5](MERGE_NOTES.md#L5) |

### Định lượng M03 trên FIX2

Trên 7 cell × 2 seed pilot × 6 arm có 84/84 điểm legacy tái lập điểm W200 trong raw. So link tách với dùng chung trên toàn 7 cell, L2 giảm 712 xuống 709, L3 giảm 732 xuống 729 và REF giảm 729 xuống 725 trên 1.043 frame offered. L0, L1 và L4 bằng nhau giữa hai chế độ. Có 18.944 slot state đang truyền trên 84 lượt arm và handover. Byte in-flight ở đây là tổng byte của frame hay batch đã enqueue và chưa hoàn tất serialization. Tỷ lệ peak dùng dung lượng một slot của link tương ứng. Tỷ lệ mean gộp dùng tổng byte-slot chia tổng dung lượng trên các slot state.

| Luồng | Peak byte | Peak/dung lượng slot | Mean byte/slot state | Mean/tổng dung lượng |
|---|---:|---:|---:|---:|
| Payload remote | 111.652 | 178,64% | 1.009,02 | 0,6564% |
| FIFO | 99.185 | 158,70% | 78,81 | 0,0513% |
| Tổng đồng thời | 111.652 | 178,64% | 1.087,83 | 0,7077% |

Peak trên 100% nghĩa là frame hoặc batch phải xếp hàng qua nhiều slot. Mỗi slot 1 Gb/s phục vụ tối đa 62.500 byte và 10 Gb/s tối đa 625.000 byte. X là độ trễ tĩnh của đường remote cộng sau serialization. Ưu tiên state giữ tốc độ copy cũ và chuyển phần tác động contention sang FIFO và payload. Hai chiều đi chung một link logic trong harness. [Link audit CSV](pilot_v3/link_audit.csv) · [Đặc tả link](GRID.md)

### Cận trên oracle

Với một lịch radio và commit cố định, cận độc lập cấp toàn bộ PRB cho từng frame qua ba đoạn còn khả dụng. Ba đoạn gồm radio nguồn trước HO, radio đích trước outage và radio đích sau recovery. Đảo tổng byte dịch vụ để tính ingress muộn nhất còn đủ dung lượng trước deadline. Ingress dùng trong cận bỏ serialization và hàng FIFO. Hai thành phần đó chỉ có thể trì hoãn thêm trong đường replay. Cộng các frame có ingress lạc quan không vượt mốc muộn nhất cho ta cận solo của lịch. Cận trên cuối là cực đại của điểm đã chấm và các cận solo còn mở. Phép đếm độc lập kiểm chứng chứng chỉ lưu, dominance và các tổng theo raw.
[Chứng nhận](code/p3m/ladder_oracle.py#L18) · [Ingress lạc quan](code/p3m/coupling.py#L250)

## B. Chạy và kiểm chứng

```bash
bash -n gcp/pipeline_ladder.sh
sha256sum -c --quiet gcp/code.sha256
ssh dt4n-gcp 'cd ~/p3restart/ladder && LADDER_WORKERS=7 LADDER_MODE=pilot LADDER_RUN_ID=lfix3_pilot_v3_final bash gcp/pipeline_ladder.sh'
```

Pipeline chạy pytest, kiểm calibration, chạy replay và kiểm checksum. Kết quả PASS 106/106 pytest, 7/7 cell, mã thoát 0, 348,62 giây wall cho runner với 7 workers và 1.474,32 CPU-s cộng trên 7 process worker. Kiểm cú pháp cục bộ bằng Python 3.10.12 và 3.14.5 đều biên dịch 67/67 tệp. Probe các mức lead Fig. 12 trên VM kiểm 1.344/1.344 plan L4 hoặc REF, gồm 144 plan có state bắt đầu trước crop radio, và kiểm lưới bound ở lead 500 ms. Probe C01 cho trực tiếp commit slot 380, HO slot 500 và hết freeze slot 581. Cùng lịch đạt 63/71 ở W100 và 72/80 ở W200 trên cả legacy và shared. Oracle v3 ở seed 88100 đạt 75/80 với cận 75/80 ở W200 và 66/71 với cận 66/71 ở W100 trong nhánh đúng. Bảng raw lưu cả hai nhánh.
[Log pipeline](pilot_v3/pipeline.log) · [Probe lead](pilot_v3/grid_probe.log) · [Probe C01](pilot_v3/c01_witness.log) · [Kiểm checksum sau rsync](pilot_v3/retrieve_verify.log)

Rà soát sau lượt đầu phát hiện ca qua HO cần bổ sung phí link và cờ target MOSE cần phản ánh thời lượng. Sửa hai điểm, chạy lại đủ 7/7 cell với cùng seed và giữ raw lượt đầu để truy vết. Bảng aggregate frame khớp byte giữa hai lượt. [Pilot trước rà soát](pilot_v3/pre_boundary_review/)

Trên VM chạy lại script đếm đã chép và sửa từ V_ladder, dùng thư viện chuẩn. Bộ đếm chọn lại cấu hình bằng số hữu tỉ để kiểm trọng số. Tổng quan có 56.448/56.448 dòng ứng viên, 63/63 lựa chọn train gồm 49 lựa chọn arm và 14 lựa chọn biến thể REF, 630/630 dòng summary và 9.408/9.408 kiểm tra dominance. Tổng 44/56 cặp nhánh và cửa sổ có chứng nhận exact, gồm 22/28 ở W200. Chạy thêm rescorer của runner trên cùng raw. Các lựa chọn train giữ nguyên ở 7/7 cell. Rescore đối chiếu 1.680/1.680 dòng. Có 28 sai khác biểu diễn số thực với sai khác tuyệt đối lớn nhất 8,88 × 10⁻¹⁶. Các trường rời rạc khớp hoàn toàn. Rà soát độc lập trên raw cuối xác nhận các tổng W200 và 44/56 chứng chỉ exact.
[Recount độc lập](pilot_v3/recount.py) · [Log recount](pilot_v3/recount.log) · [Log rescore](pilot_v3/rescore_verify.log)

```bash
python3 -B gcp/runs/lfix3_pilot_v3_final/recount.py gcp/runs/lfix3_pilot_v3_final/data --output gcp/runs/lfix3_pilot_v3_final
python3 -m runs.ladder_rescore gcp/runs/lfix3_pilot_v3_final/data gcp/runs/lfix3_pilot_v3_final/rescored
```

## C. Kết quả pilot

Mỗi ô có 2 HO quan sát với 2 biến thể hint trên cùng mỗi HO. Giữ chung mẫu số offered theo cell và window. Gap tính từ số frame có trọng số, chia cho 6 HO ở CarMap miền chính hoặc 8 HO ở sensitivity. Best theo từng giai đoạn chọn hồi cứu trong các rung đã tune đến giai đoạn đó. Best published gồm L0 đến L4. Sensitivity gộp EMP, SimApp và hai cell CarMap ngoài miền chính để tóm tắt chi phí và độ nhạy. Đây là kết quả mô tả từ 2 seed chung, chưa có khoảng tin cậy ngoài mẫu.
[Aggregate CSV](pilot_v3/aggregate.csv) · [Raw từng cell](pilot_v3/replay/raw/) · [Manifest](pilot_v3/replay/grid.csv)

### W200 · CarMap miền chính

| Giai đoạn và arm | Có trọng số | Hint đúng | Hint sai | Gap tới menu, frame/HO | Gap tới cận trên, frame/HO |
|---|---:|---:|---:|---:|---:|
| 1 · L0 | 275/441 | 275/441 | 275/441 | 34,787/6 | 34,858/6 |
| 1 · L1 | 264/441 | 264/441 | 264/441 | 45,787/6 | 45,858/6 |
| 1 · L2 | 280/441 | 280/441 | 280/441 | 29,787/6 | 29,858/6 |
| 1 · Best | 295/441 | 295/441 | 295/441 | 14,787/6 | 14,858/6 |
| 2 · L3 | 261/441 | 261/441 | 261/441 | 48,787/6 | 48,858/6 |
| 2 · Best | 295/441 | 295/441 | 295/441 | 14,787/6 | 14,858/6 |
| 3 · L1-ew | 247/441 | 247/441 | 247/441 | 62,787/6 | 62,858/6 |
| 3 · L4 | 298,328/441 | 301/441 | 264/441 | 11,459/6 | 11,53/6 |
| 3 · L1 cùng radio L4 | 264/441 | 264/441 | 264/441 | 45,787/6 | 45,858/6 |
| 3 · L1-ew cùng radio L4 | 247/441 | 247/441 | 247/441 | 62,787/6 | 62,858/6 |
| REF | 277,559/441 | 278/441 | 272/441 | 32,228/6 | 32,299/6 |
| REF-A3 | 277,559/441 | 278/441 | 272/441 | 32,228/6 | 32,299/6 |
| REF-timer | 284,417/441 | 285/441 | 277/441 | 25,37/6 | 25,441/6 |
| Best published | 301,012/441 | 303/441 | 275/441 | 8,775/6 | 8,846/6 |
| Copy-based menu oracle | 309,787/441 | 310/441 | 307/441 | 0/6 | 0,071/6 |
| Cận trên oracle | 309,858/441 | 310/441 | 308/441 | | |

### W200 · Sensitivity

| Giai đoạn và arm | Có trọng số | Hint đúng | Hint sai | Gap tới menu, frame/HO | Gap tới cận trên, frame/HO |
|---|---:|---:|---:|---:|---:|
| 1 · L0 | 209/602 | 209/602 | 209/602 | 306,716/8 | 321/8 |
| 1 · L1 | 453/602 | 453/602 | 453/602 | 62,716/8 | 77/8 |
| 1 · L2 | 429/602 | 429/602 | 429/602 | 86,716/8 | 101/8 |
| 1 · Best | 465/602 | 465/602 | 465/602 | 50,716/8 | 65/8 |
| 2 · L3 | 453/602 | 453/602 | 453/602 | 62,716/8 | 77/8 |
| 2 · Best | 465/602 | 465/602 | 465/602 | 50,716/8 | 65/8 |
| 3 · L1-ew | 435/602 | 435/602 | 435/602 | 80,716/8 | 95/8 |
| 3 · L4 | 479,956/602 | 482/602 | 453/602 | 35,76/8 | 50,044/8 |
| 3 · L1 cùng radio L4 | 453/602 | 453/602 | 453/602 | 62,716/8 | 77/8 |
| 3 · L1-ew cùng radio L4 | 432/602 | 432/602 | 432/602 | 83,716/8 | 98/8 |
| REF | 437,019/602 | 440/602 | 399/602 | 78,697/8 | 92,981/8 |
| REF-A3 | 437,019/602 | 440/602 | 399/602 | 78,697/8 | 92,981/8 |
| REF-timer | 417,941/602 | 420/602 | 391/602 | 97,775/8 | 112,059/8 |
| Best published | 487,296/602 | 489/602 | 465/602 | 28,42/8 | 42,704/8 |
| Copy-based menu oracle | 515,716/602 | 516/602 | 512/602 | 0/8 | 14,284/8 |
| Cận trên oracle | 530/602 | 530/602 | 530/602 | | |

### W100 · CarMap miền chính

| Giai đoạn và arm | Có trọng số | Hint đúng | Hint sai | Gap tới menu, frame/HO | Gap tới cận trên, frame/HO |
|---|---:|---:|---:|---:|---:|
| 1 · L0 | 249/392 | 249/392 | 249/392 | 29,787/6 | 29,858/6 |
| 1 · L1 | 233/392 | 233/392 | 233/392 | 45,787/6 | 45,858/6 |
| 1 · L2 | 249/392 | 249/392 | 249/392 | 29,787/6 | 29,858/6 |
| 1 · Best | 267/392 | 267/392 | 267/392 | 11,787/6 | 11,858/6 |
| 2 · L3 | 230/392 | 230/392 | 230/392 | 48,787/6 | 48,858/6 |
| 2 · Best | 267/392 | 267/392 | 267/392 | 11,787/6 | 11,858/6 |
| 3 · L1-ew | 216/392 | 216/392 | 216/392 | 62,787/6 | 62,858/6 |
| 3 · L4 | 267,328/392 | 270/392 | 233/392 | 11,459/6 | 11,53/6 |
| 3 · L1 cùng radio L4 | 233/392 | 233/392 | 233/392 | 45,787/6 | 45,858/6 |
| 3 · L1-ew cùng radio L4 | 216/392 | 216/392 | 216/392 | 62,787/6 | 62,858/6 |
| REF | 246,559/392 | 247/392 | 241/392 | 32,228/6 | 32,299/6 |
| REF-A3 | 246,559/392 | 247/392 | 241/392 | 32,228/6 | 32,299/6 |
| REF-timer | 253,417/392 | 254/392 | 246/392 | 25,37/6 | 25,441/6 |
| Best published | 270,432/392 | 271/392 | 263/392 | 8,355/6 | 8,426/6 |
| Copy-based menu oracle | 278,787/392 | 279/392 | 276/392 | 0/6 | 0,071/6 |
| Cận trên oracle | 278,858/392 | 279/392 | 277/392 | | |

### W100 · Sensitivity

| Giai đoạn và arm | Có trọng số | Hint đúng | Hint sai | Gap tới menu, frame/HO | Gap tới cận trên, frame/HO |
|---|---:|---:|---:|---:|---:|
| 1 · L0 | 191/535 | 191/535 | 191/535 | 272,716/8 | 282/8 |
| 1 · L1 | 401/535 | 401/535 | 401/535 | 62,716/8 | 72/8 |
| 1 · L2 | 377/535 | 377/535 | 377/535 | 86,716/8 | 96/8 |
| 1 · Best | 415/535 | 415/535 | 415/535 | 48,716/8 | 58/8 |
| 2 · L3 | 401/535 | 401/535 | 401/535 | 62,716/8 | 72/8 |
| 2 · Best | 415/535 | 415/535 | 415/535 | 48,716/8 | 58/8 |
| 3 · L1-ew | 383/535 | 383/535 | 383/535 | 80,716/8 | 90/8 |
| 3 · L4 | 427,956/535 | 430/535 | 401/535 | 35,76/8 | 45,044/8 |
| 3 · L1 cùng radio L4 | 401/535 | 401/535 | 401/535 | 62,716/8 | 72/8 |
| 3 · L1-ew cùng radio L4 | 380/535 | 380/535 | 380/535 | 83,716/8 | 93/8 |
| REF | 385,019/535 | 388/535 | 347/535 | 78,697/8 | 87,981/8 |
| REF-A3 | 385,019/535 | 388/535 | 347/535 | 78,697/8 | 87,981/8 |
| REF-timer | 365,941/535 | 368/535 | 339/535 | 97,775/8 | 107,059/8 |
| Best published | 437,296/535 | 439/535 | 415/535 | 26,42/8 | 35,704/8 |
| Copy-based menu oracle | 463,716/535 | 464/535 | 460/535 | 0/8 | 9,284/8 |
| Cận trên oracle | 473/535 | 473/535 | 473/535 | | |

### W200 từng cell và chứng nhận oracle

| Cell | Best published có trọng số | Menu có trọng số | Cận có trọng số | Từ menu tới cận, hint đúng | Từ menu tới cận, hint sai |
|---|---:|---:|---:|---:|---:|
| CarMap 2,30 MB | 65,432/107 | 68/107 | 68/107 | 68 đến 68 trên 107 | 68 đến 68 trên 107 |
| CarMap 4,30 MB | 75/161 | 76/161 | 76/161 | 76 đến 76 trên 161 | 76 đến 76 trên 161 |
| CarMap 5,40 MB | 160,58/173 | 165,787/173 | 165,858/173 | 166 đến 166 trên 173 | 163 đến 164 trên 173 |
| EMP 0,46 MB | 77,645/107 | 80/107 | 80/107 | 80 đến 80 trên 107 | 80 đến 80 trên 107 |
| SimApp 100% | 119/161 | 141/161 | 142/161 | 141 đến 142 trên 161 | 141 đến 142 trên 161 |
| CarMap 5,40 MB link 10 Gb/s | 151/161 | 153,929/161 | 154/161 | 154 đến 154 trên 161 | 153 đến 154 trên 161 |
| CarMap 5,40 MB radio stress | 139,651/173 | 140,787/173 | 154/173 | 141 đến 154 trên 173 | 138 đến 154 trên 173 |

Trên CarMap chính, L1 cùng radio L4 đạt 264/441 và L1-ew cùng radio đạt 247/441, giảm 17 frame trên 6 HO. L4 hint đúng đạt 301/441, chênh 54 frame trên 6 HO so với L1-ew cùng path và radio. L4 hint sai đạt 264/441 sau Cold fallback. Ở sensitivity, L1 cùng radio L4 đạt 453/602 và L1-ew cùng radio đạt 432/602, giảm 21 frame trên 8 HO. L4 hint đúng đạt 482/602, chênh 50 frame trên 8 HO so với L1-ew cùng path và radio. L4 hint sai đạt 453/602 sau Cold fallback. EMP trượt 5/6 điểm Table 5 và SimApp trượt 3/3 tỷ số Fig. 13 theo biên ±10% đã khóa.
[Calibration](CALIBRATION.md) · [Bảng ghép radio](pilot_v3/aggregate.csv)

L3 đã tune dùng Cold fallback tại 14/14 HO pilot. Cấu hình đã tune đạt target ở 0/14 HO trên mỗi nhánh. Trên toàn bộ ứng viên L3 của pilot ở W200, 224/608 lượt Cold fallback và 64/64 lượt pre-copy có thời lượng trong target. Hai mẫu số này tính riêng hai nhánh. Với CarMap 2,30 MB, seed 88100, radio (3 dB, 0 ms), target 100 ms đổi từ 30 vòng FIX2 sang Cold. Target 200 ms đổi từ 230 xuống 4 vòng. Raw ghi residual 0,0943 MB, freeze 27,5 ms, duration 193 ms và 15/53 frame W200. Đây là kết quả trong mô hình aggregate theo logic MOSE-MD. [Raw FIX3](pilot_v3/replay/raw/main_carmap23_umi_v30_f60_d15_x5_b1_h100_driving.jsonl.gz) · [Blocking từng episode](pilot_v3/replay/episode_blocking.csv)

## D. Tệp bàn giao và chi phí

- Mã plan, link, scorer và oracle ở [code/p3m/ladder.py](code/p3m/ladder.py), [ladder_link.py](code/p3m/ladder_link.py), [coupling.py](code/p3m/coupling.py), [ladder_oracle.py](code/p3m/ladder_oracle.py), [mobility.py](code/p3m/mobility.py) và [migration.py](code/p3m/migration.py). Runner, phép thử link và rescorer ở [code/runs](code/runs/). Hồi quy ở [tests/test_ladder.py](tests/test_ladder.py).
- Toàn bộ pilot ở [pilot_v3](pilot_v3/), gồm [log VM](pilot_v3/pipeline.log), [mô hình link đối chiếu](pilot_v3/link_audit.csv), [CSV aggregate](pilot_v3/aggregate.csv), [raw](pilot_v3/replay/raw/), [blocking mỗi lượt](pilot_v3/replay/episode_blocking.csv) và [manifest](pilot_v3/replay/grid.csv). Lượt này dùng bảng và CSV, không tạo biểu đồ.
- Decision run dự phóng 476.817 CPU-s cho 785 cell, so với 175.924 CPU-s ở FIX2. Ước lượng 4,60 giờ trên 32 vCPU hoặc 12,26 giờ với giới hạn 12 workers, giả định hiệu suất 90%. Train mất 15,76 CPU-s mỗi episode trong 70 episode so với 7,79 của FIX2. Pilot mất 26,49 CPU-s mỗi episode trong 14 episode so với 10,20 của FIX2. Chênh lệch gồm toàn bộ sửa đổi FIX3. [Dự phóng theo vùng](pilot_v3/decision_projection.csv) · [RUN_PLAN.md](RUN_PLAN.md) · [Pipeline](gcp/pipeline_ladder.sh) · [Merge L5](MERGE_NOTES.md)

## E. Kết luận

Pilot v3 xác nhận hồi quy C01, kết quả hai nhánh, tính nhất quán của raw và dominance trong tập copy-based đã định nghĩa. W200 miền chính có headroom từ 8,775/6 đến 8,846/6 frame/HO so với best published. Sensitivity có headroom từ 28,42/8 đến 42,704/8 frame/HO. Radio stress seed 88101 đóng góp phần lớn khoảng giữa oracle khả thi và cận trên ở sensitivity. Chưa suy rộng từ 2 seed pilot sang decision. L5 chưa nhập và seed decision chưa chạy.
