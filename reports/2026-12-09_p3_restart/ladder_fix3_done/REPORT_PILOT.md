**Người thực hiện** Codex (job L_LADDER, theo brief do Claude soạn). Tác giả chưa đọc.

# L_LADDER · Pilot baseline migration và oracle

Doan Van Tai phụ trách nghiên cứu. Ngày 09/12/2026.

## A. Đã thực hiện

Đã tiếp tục bản sao code_b và tests từ lượt bị dừng. So với snapshot, các tệp code và test kế thừa khớp. So với code_b read-only, lượt trước đã thêm module ladder, hiệu chuẩn và sửa memo cùng lượng FIFO chuyển site trong coupling. Lượt này thêm runner, seed split, scoring, raw và summary, kiểm thử, lưới và pipeline GCP. Mở rộng commit horizon dùng chung của ladder để đủ cửa sổ 200 ms cho MOSE và oracle. Giữ lại artifact cũ và tạo kết quả mới trong pilot. [Migration arms](code/p3m/ladder.py) · [Runner](code/runs/ladder.py) · [Kiểm thử](tests/test_ladder.py) · [Lưới](GRID.md)

### Baseline và trạng thái used-by

**L0 No migration.** Khi A3 và RLF kích hoạt radio handover, ứng dụng vẫn ở edge nguồn. Lưu lượng gửi sau HO chịu penalty qua site. Tám cấu hình radio, quan sát RSRP và trạng thái radio. ShareOn §IV.D Fig. 6 dùng đối chứng no migration. Li et al. 2019 §III.A và §IV.B dùng đối chứng giữ ứng dụng ở fog gốc, kể cả khi giao tiếp qua cell mới. [Code L0](code/p3m/ladder.py#L144) · [ShareOn](https://winlab.rutgers.edu/~sumitm/documents/Sumit_container_migration.pdf) · [Li et al.](https://research.chalmers.se/publication/509196/file/509196_Fulltext.pdf)
**L1 Reactive stop-and-copy.** Khi radio bắt đầu handover và biết đích thật, đóng băng state, gửi đủ state theo đường Cold đã fit rồi phục vụ ở đích. Tám cấu hình radio. MOSE §II.A định nghĩa Cold, §V.B Tables I–II và §VI.A Table III dùng Cold làm đối chứng. EdgeWarp §6.2 Fig. 8 dùng coordinated reactive. ReSync §V.C Fig. 15 dùng Cold, với trigger chủ động riêng trong panel cộng handover penalty. [Code L1](code/p3m/ladder.py#L86) · [MOSE](https://doi.org/10.1109/TNSM.2025.3579051) · [EdgeWarp](https://doi.org/10.1145/3769102.3770610) · [ReSync](https://doi.org/10.1109/TMC.2026.3716750)
**L2 Reactive iterative pre-copy.** Khi radio tiết lộ đích, bắt đầu snapshot và giữ phục vụ từ nguồn qua đường cũ. Dùng snapshot hoàn tất và residual quan sát được để chốt sau 1, 2 hoặc 3 vòng, có thể chốt sớm khi residual bằng 0. Lúc chốt, đóng băng và gửi dirty residual. Tám cặp radio nhân ba giới hạn vòng thành 24 cấu hình. Clark et al. §2.1 và §4 định nghĩa pre-copy. MOSE §V.B Tables I–II và §VI.A Table III dùng Iterative PreCopy. ReSync §V.C Fig. 15 dùng Pre-copy một vòng sau khi đo bão hòa checkpoint. Trigger của L2 là reactive theo brief. [Code L2](code/p3m/ladder.py#L149) · [Clark et al.](https://www.usenix.org/conference/nsdi-05/live-migration-virtual-machines) · [MOSE](https://doi.org/10.1109/TNSM.2025.3579051) · [ReSync](https://doi.org/10.1109/TMC.2026.3716750)
**L3 MOSE-MD.** Thực thi nhánh giảm downtime trong Fig. 5 và §IV.A.3, trang 4831–4832. Dùng size, dirty-set, dirty rate và tốc độ link để tính cận tổng thời gian. Khi predump cộng final stop-and-copy vượt target, chuyển Cold. Nếu đạt, chọn số vòng tối đa trong target. Một predump là PreCopy với I bằng 0, còn nhiều vòng là Iterative PreCopy. Có 24 cấu hình từ tám cặp radio và target tổng thời gian 50/100/200 ms. Dùng profile trước HO và tiến độ snapshot khi chạy. Đây là logic chọn MOSE-MD trên copy model của harness với dirty-set aggregate và overhead chung tại final stop. Việc tái lập PAM theo CPU, CRIU, COAT và nhánh MOSE-MR cần dữ liệu khác. CORMO-RAN §IV dùng MOSE cho SM-MD và SM-MR, rồi đánh giá các arm với SDL ở §V. [Code L3](code/p3m/ladder.py#L104) · [MOSE](https://doi.org/10.1109/TNSM.2025.3579051) · [CORMO-RAN](https://research.chalmers.se/publication/553297/file/553297_Fulltext.pdf)
**L4 EdgeWarp hai pha.** Khi nhận hint, gửi phần static tới đích dự báo. Tại HO, biết đích thật và gửi phần còn lại, gồm dynamic state. Hint sai gây Cold fallback và cộng byte đã gửi nhầm. Tám cấu hình radio. Lead và độ đúng là đầu vào episode. §4.3 của bản gốc dùng LSTM trên RSRP/RSRQ với N bằng 6, ngưỡng 0,37 và top 1 mặc định. Replay lấy độ đúng theo Fig. 9 và lead sensitivity Fig. 12. §4.4 còn gửi một số key dynamic theo tần suất cập nhật, còn brief ấn định bản static-only. HAPS v1 Fig. 12 sửa code EdgeWarp để nghiên cứu geometry NTN, còn việc dùng EdgeWarp làm đối chứng độc lập là *not confirmed in the sources checked*. [Code L4](code/p3m/ladder.py#L158) · [EdgeWarp](https://doi.org/10.1145/3769102.3770610) · [HAPS v1](https://arxiv.org/abs/2608.16828)
**L5 ReSync, NOT_RUN.** Interface nhận episode và knobs, trả Plan khi tích hợp. §III mô tả checkpoint/restore và replay. §III.C và §IV mô tả coordinator ghép với handover. §V là nguồn các mốc định lượng cần trích cùng knobs và telemetry trước khi đưa vào menu. Dùng ReSync làm đối chứng ở bài sau, *not confirmed in the sources checked*. [Interface](code/p3m/ladder.py#L76) · [ReSync](https://doi.org/10.1109/TMC.2026.3716750) · [Phần cần đọc](PAYWALLED.md)
**REF static.** Tham chiếu ablation của họ S_WAIT_P, một cấu hình cho mỗi cell. Menu ghép hold 0/80/160/320 ms với ready, thêm first tại hold 80 ms, tổng 40 lựa chọn. Ready chờ snapshot đã cài đặt rồi commit khi residual cần tối đa 2 ms truyền hoặc đã xong ba vòng. First chốt từ lúc có snapshot đầu tiên và đã tới HO. Dùng A3, hint và progress, tính byte lãng phí nếu hint sai. Trạng thái used-by không áp dụng. [Code REF](code/p3m/ladder.py#L127) · [S_WAIT_P](code/p3m/readiness.py#L42)

Mỗi arm tune trên cùng lưới tám cặp A3/TTT, cùng 10 seed train. Chọn theo W200 met frames, số rival frame mất và thứ tự cấu hình đơn giản. Candidate chạm cap vẫn được chấm. REF là ablation. Oracle xét tất cả 112 cấu hình và menu hold/commit tối đa 72 cặp mỗi episode. Có tám cấu hình mỗi arm L0, L1, L4, 24 mỗi arm L2, L3 và 40 cho REF. [Chi tiết tuning, oracle và nguồn](ARMS.md)

## B. Đã chạy và kiểm

Các lệnh dưới dùng R1A_M10_INPUTS trỏ tới 2026-12-08_p3_math, PYTHONPATH trỏ tới ladder/code và Python từ M10_v23/.venv/bin/python3. Biến PY trong đoạn lệnh đại diện cho executable đó.

```bash
"$PY" -m p3m.ladder_calibration > pilot/calibration_recheck.csv 2> pilot/calibration_recheck.log
cmp pilot/calibration.csv pilot/calibration_recheck.csv
/usr/bin/time -v timeout 1100 "$PY" -u -m runs.ladder --mode pilot --workers 7 --output pilot/replay
"$PY" -m runs.ladder_rescore pilot/replay pilot/rescored
"$PY" -m runs.ladder_pilot_ledger pilot/replay --summaries pilot/rescored
"$PY" -m pytest -q -p no:cacheprovider --basetemp "$PWD/pilot/pytest_delivery" tests
"$PY" pilot/rescore_independent.py
bash -n gcp/pipeline_ladder.sh
sha256sum -c --quiet gcp/code.sha256
```

Calibration PASS 3/3 hàng, 6/6 ô thời gian trong ±10% và CSV recheck khớp byte với lượt trước. Pytest cuối PASS 86/86 trong 24,05 giây, gồm calibration, common random numbers, đối chứng tự so 0 loss, zero dynamic converges sau một vòng, shared tuning và oracle so với menu chạy đủ trên một ca. Pilot PASS 7/7 cell. Kiểm độc lập khớp 18.816 dòng ứng viên, 42 lựa chọn tune, 126 dòng summary và 70 dòng headroom. Oracle ≥ từng cấu hình ở 3.136/3.136 phép so sánh qua 14 episode và 2 cửa sổ. Margin nhỏ nhất là 0 frame. Trong 994 plan hold/commit hợp lệ, 58 plan được chấm slot và 936 plan được tỉa bằng cận solo. Raw lưu winner và số plan tỉa. Kiểm độc lập xác nhận dominance trên candidate raw, còn kiểm exactness menu chạy đủ được thực hiện trong unit test. [Calibration log](pilot/calibration_recheck.log) · [Pytest](pilot/tests_delivery.log) · [Pilot log](pilot/replay.log) · [Kiểm độc lập](pilot/rescore_independent.log)

Tiêu chí phụ ban đầu của pilot dùng tổng điểm phần trăm rival loss theo seed. Đã sửa thành số rival frame mất theo brief, rồi chấm lại từ raw trên cùng 112 điểm mỗi seed. Kết quả 0/42 lựa chọn train thay đổi và 4/4 CSV chấm lại khớp byte với CSV gốc. [Log chấm lại](pilot/rescore.log) · [Diff rỗng](pilot/rescore.diff)

## C. Kết quả

### Hiệu chuẩn blocking state migration

| CarMap | Cold gốc → mô hình, ms | Sai số / trị nguồn | EdgeWarp gốc → mô hình, ms | Sai số / trị nguồn |
|---|---:|---:|---:|---:|
| 2,30 MB, 4,1% dynamic | 82,40 → 82,60 | 0,24% | 6,80 → 6,81 | 0,17% |
| 4,30 MB, 47,1% dynamic | 134,20 → 132,70 | 1,12% | 45,50 → 44,02 | 3,25% |
| 5,40 MB, 57,3% dynamic | 158,90 → 160,26 | 0,85% | 62,80 → 64,61 | 2,89% |

Table 4 đo từ lúc bắt đầu radio HO tới hoàn tất state. Một đường copy và overhead chung không âm không thể đạt sai số ±10% ở hàng 5,4 MB. Fit kế thừa dùng hai đường xử lý hiệu dụng trên cùng link 1 Gb/s và lấy hỗn hợp 97% hint đúng, 3% fallback của Table 4. Các tỷ lệ theo từng trace class chỉ dùng khi replay. Bảng là kiểm in-sample trên 3 hàng hiệu chuẩn. [Giải thích hiệu chuẩn](CALIBRATION.md) · [CSV](pilot/calibration.csv)

### Miền chính, W200

5 cell × 2 seed chấm tạo 10 handover. Mỗi arm có 709 protected frame và 1.416 rival frame trong cohort. Train dùng 18000–18009, chấm dùng 88100–88101. Mỗi cell chính có link 1 Gb/s, profile và lớp hint như GRID.md. Với hai seed, số liệu mô tả pilot.

| Arm | Đạt / offered | Đạt / HO | Miss share | Blocking ms/HO | Inter-edge MB/HO | Rival đạt / offered | Rival loss pp | RLF / HO chấm | Gap oracle frame/HO |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| L0 | 346/709 | 34,6 | 51,20% | NA | 3,393 | 1.406/1.416 | −0,691 | 0/10 | 18,2 |
| L1 | 458/709 | 45,8 | 35,40% | 102,8 | 3,129 | 1.395/1.416 | 0 | 0/10 | 7,0 |
| L2 | 472/709 | 47,2 | 33,43% | 145,5 | 5,195 | 1.395/1.416 | 0 | 0/10 | 5,6 |
| L3 | 469/709 | 46,9 | 33,85% | 118,7 | 3,833 | 1.395/1.416 | 0 | 0/10 | 5,9 |
| L4 | 508/709 | 50,8 | 28,35% | 35,9 | 3,121 | 1.395/1.416 | 0 | 0/10 | 2,0 |
| REF | 475/709 | 47,5 | 33,00% | 96,1 | 6,573 | 1.392/1.416 | 0,173 | 0/10 | 5,3 |
| Best published hồi cứu | 510/709 | 51,0 | 28,07% | NA | 2,960 | 1.395/1.416 | 0 | 0/10 | 1,8 |
| Oracle | 528/709 | 52,8 | 25,53% | NA | 2,715 | 1.395/1.416 | −0,008 | 0/10 | 0 |

Blocking gộp để NA khi dòng chứa plan giữ edge nguồn. Rival loss là trung bình chênh lệch tỷ lệ ghép cặp từng episode, nên có thể khác chênh lệch của hai tỷ lệ gộp. L4 hơn L1 50/709 frame, tương đương 5,0 frame/HO qua 10 episode. L4 đứng đầu 3/5 cell, L2 và L0 mỗi arm đứng đầu 1/5. Ở W100, L1 đạt 407/630, L4 đạt 457/630, best published đạt 462/630 và oracle đạt 478/630. Gap best published là 1,6 frame/HO qua 10 episode. [CSV từng cell và hai cửa sổ](pilot/rescored/summary_main.csv) · [Ledger](pilot/aggregate.json)

### Headroom theo cell, W200

Mỗi hàng chấm 2 handover. Các số ở năm cột kết quả cùng chia cho offered trong hàng. Best published dùng điểm tune train của L0–L4 rồi chọn arm hậu kiểm. Best static chọn một cấu hình theo toàn bộ seed chấm. Best per seed chọn độc lập theo từng seed.

| Miền chính | Offered | Best published | REF | Best static | Best per seed | Oracle |
|---|---:|---:|---:|---:|---:|---:|
| CarMap 2,30 MB | 107 | L2 63 | 62 | 68 | 68 | 68 |
| CarMap 4,30 MB | 161 | L0 75 | 69 | 75 | 76 | 76 |
| CarMap 5,40 MB | 173 | L4 162 | 150 | 164 | 166 | 166 |
| EMP 0,46 MB | 107 | L4 80 | 78 | 80 | 80 | 80 |
| SimApp 100% dynamic | 161 | L4 130 | 116 | 130 | 138 | 138 |
| Tổng, 10 handover | 709 | 510 | 475 | 517 | 528 | 528 |

Gap W200 là 18/709 frame, tương đương 2,54 điểm phần trăm hay 1,8 frame/HO trên 10 episode. Lợi ích hồi cứu chọn cấu hình cố định là 7/18 frame. Chọn theo từng seed thêm 11/18 frame. Menu hold/commit thêm 0/18 frame trong pilot. W100 có thang gộp 462, 424, 469, 478 và 478 trên 630 frame. [Headroom miền chính](pilot/rescored/headroom_main.csv)

| Sensitivity | Offered | Best published | REF | Best static | Best per seed | Oracle |
|---|---:|---:|---:|---:|---:|---:|
| CarMap 5,40 MB, link 10 Gb/s | 161 | L4 154 | 145 | 154 | 156 | 156 |
| CarMap 5,40 MB, 4 rival mỗi site, X 20 ms, interruption 50 ms | 173 | L4 141 | 122 | 141 | 141 | 141 |

Hai cell sensitivity và bốn episode được giữ riêng khỏi mẫu chính. [Summary sensitivity](pilot/rescored/summary_sensitivity.csv) · [Headroom sensitivity](pilot/rescored/headroom_sensitivity.csv)

## D. Artifact và dự phóng

Runner mất 362,856 giây wall time với 7 worker và 1.614,07 CPU-s của worker. Đồng hồ ngoài đo 383,43 giây. Cell chậm nhất radio stress mất 350,66 giây wall và 340,98 CPU-s. Toàn lưới có 756 cell main và 35 sensitivity, 23.730 episode train cộng test, dự phóng 411.559 CPU-s. Tương đương khoảng 10,6 giờ trên 12 vCPU với hiệu suất giả định 90%. [Timing](pilot/replay/timing.csv) · [Kế hoạch và công thức](RUN_PLAN.md) · [Pipeline](gcp/pipeline_ladder.sh)

Mỗi cell có một JSONL gzip trong [raw](pilot/replay/raw/). Tệp [grid.csv](pilot/replay/grid.csv) chứa đúng các cấu hình pilot. [Summary main](pilot/rescored/summary_main.csv), [summary sensitivity](pilot/rescored/summary_sensitivity.csv) và [aggregate.json](pilot/aggregate.json) chứa số liệu. [Search log](SEARCH_LOG.md) và [PAYWALLED](PAYWALLED.md) ghi nguồn và phần cần đọc. Các bảng là hình thức báo cáo pilot, chưa tạo biểu đồ.

## E. Kết luận và giới hạn

Pilot cho thấy L4 có số frame đạt cao nhất trong 3/5 cell chính, và headroom quan sát được nằm trong menu 112 cấu hình, trước khi thêm hold/commit của oracle. Hai seed dùng chung tạo 14/14 lượt hint đúng, nên fallback sai đích được kiểm bằng test và chưa được đo hiệu ứng trên pilot. Target tải 0,9 khả thi ở 5/10 episode chính và 2/4 episode sensitivity. Các episode dùng cùng luật chấm, kể cả khi tải đích bất khả thi.

Ở EMP và SimApp 100% dynamic, static bytes bằng 0. L4 vẫn hưởng đường copy hiệu dụng WARP đã fit từ CarMap, nên chênh lệch ở các profile này bao gồm chênh lệch đường xử lý. Blocking 0,04 ms của prototype EMP ở Table 5 nằm ngoài khả năng tái lập của biến thể static-only. Kết quả còn chịu các giả định old-path penalty, dirty rate và tính độc lập giữa hint với radio. Pilot chưa xác minh một mức headroom đại diện cho toàn lưới. [Giới hạn calibration](CALIBRATION.md) · [Giả định](GRID.md)

Kế hoạch cũ từng ghi 88000–88009 là dải dành cho một phép chạy khác. Audit trong reports chưa tìm thấy bản ghi thực thi seed đó trong các định dạng đã kiểm. Pilot giữ 88100–88101 và chưa chạy dải test. Full run 791 cell chờ Claude chạy GCP sau đối chiếu seed. L5 ReSync vẫn NOT_RUN theo brief dù đã có PDF hợp lệ. [Audit seed](SEARCH_LOG.md) · [Phần cần đọc cho L5](PAYWALLED.md)
