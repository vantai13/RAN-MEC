**Người thực hiện** Codex (job L_FIX, theo brief do Claude soạn). Tác giả chưa đọc.

09/12/2026. Tác giả phụ trách nghiên cứu Doan Van Tai. Hướng B, pilot thăm dò ở mức slot 0,5 ms.

## A. Công việc đã hoàn tất

EdgeWarp dùng quá trình đồng bộ theo key và đường cold riêng theo họ ứng dụng. Mô hình lấy kỳ vọng byte của key chưa đến hoặc đã bị ghi đè từ lúc snapshot, với giả định một lượt background và cập nhật Poisson. Dynamic key dùng 20 cập nhật/s cho CarMap và 50 cho EMP theo giả định, còn SimApp dùng 50 theo nguồn. Hint sai vẫn gửi đủ state qua đường cold và ghi một lần lượng byte đã gửi nhầm. L0 đến L4 và REF dùng cùng radio, frame, deadline và tải rival trong mỗi episode. [Mô hình](CALIBRATION.md) · [EdgeWarp §4.4, §6.4.1, §6.4.2 và §6.5.2](https://doi.org/10.1145/3769102.3770610).

Copy-based oracle chấm toàn bộ 112 plan thực thi của các arm, gồm 8 L0, 8 L1, 24 L2, 24 L3, 8 L4 và 40 REF, cộng tối đa 72 plan hold/commit. Tối đa hóa frame đạt hạn riêng cho W100 và W200. Nó biết trước đích đúng, radio, RLF, arrival, deadline và tiến trình copy tương ứng với từng plan. Cận solo tỉa các plan menu không thể tăng số frame đạt hạn. Code kiểm trội trên cả 112 plan trong mỗi cửa sổ. ReSync và CSM chuyển sang giai đoạn 4 vì chuyển tiếp input hoặc hai renderer nằm ngoài không gian plan copy hiện tại. [Các arm và phạm vi copy-based oracle](ARMS.md) · [Scorer](code/p3m/ladder.py).

## B. Hiệu chuẩn và kiểm giữ ngoài fit

Fit CarMap trên Table 4 và fit riêng EMP trên Table 5. Toàn bộ Fig. 13 giữ ngoài quá trình fit. Mỗi ô dùng thời gian gốc làm mẫu số sai số. Thời gian trong bảng theo ms và mỗi hàng có hai ô kiểm với ngưỡng 10%. [EdgeWarp §6.4.1 và §6.4.2, Tables 4 và 5](https://doi.org/10.1145/3769102.3770610) · [Bảng GCP](pilot_v2/calibration.csv).

| Họ, state MB | Cold nguồn → mô hình | EdgeWarp nguồn → mô hình | Trong ±10% |
|---|---:|---:|---:|
| CarMap 2,30 | 82,4 → 82,60 | 6,8 → 6,81 | 2/2 |
| CarMap 4,30 | 134,2 → 132,70 | 45,5 → 44,55 | 2/2 |
| CarMap 5,40 | 158,9 → 160,26 | 62,8 → 63,99 | 2/2 |
| EMP 0,46 | 77 → 72,55 | 0,04 → 21,62 | 1/2 |
| EMP 0,71 | 89 → 101,13 | 28 → 33,33 | 0/2 |
| EMP 0,95 | 145 → 128,57 | 59 → 44,53 | 0/2 |

CarMap đạt 6/6 ô sau fit. EMP đạt 1/6 ô. Đường cold tuyến tính EMP không thể qua cả ba khoảng 10%. Với EMP 0,46 MB, cận dưới do serialization residual ở 1 Gb/s khoảng 3,65 ms trong mô hình một lượt. Con số này đã vượt 0,04 ms của Table 5 trước khi tính xử lý. Vì vậy chạy EMP trong `emp_model_sensitivity`. [Lập luận và giả định](CALIBRATION.md) · [EdgeWarp §6.4.2 Table 5](https://doi.org/10.1145/3769102.3770610).

| Dynamic trong SimApp 3 MB | Median cold/EdgeWarp đọc từ hình, ms | Tỷ số nguồn | Cold/EdgeWarp mô hình, ms | Tỷ số mô hình |
|---|---:|---:|---:|---:|
| 20% | ≈91/31 | 2,9× | 100,14/23,93 | 4,18× |
| 60% | ≈90/39 | ≈2,31× | 100,14/70,89 | 1,41× |
| 100% | ≈89/53 | 1,7× | 100,14/119,32 | 0,84× |

Fig. 13 đạt 0/3 tỷ số trong ±10%. Số 2,9× và 1,7× lấy từ văn bản, còn tỷ số ở 60% và các median tuyệt đối đọc xấp xỉ từ trục log. Hai pha fit trên Redis CarMap dự báo blocking quá thấp khi dynamic ít và quá cao khi dynamic nhiều. SimApp nguồn chạy modified Memcached. Dùng cả ba profile SimApp trong `sim_model_sensitivity` và giữ hệ số đã fit. [Hình đã render](pilot_v2/source/edgewarp-12.png) · [EdgeWarp §6.5.2 Fig. 13, trang PDF 12 và 13](https://doi.org/10.1145/3769102.3770610).

## C. Pilot theo giai đoạn

W200 là cửa sổ chính. Mỗi ô ghi `frame đạt hạn / frame offered` và gap tới copy-based oracle tính theo frame/HO trong ngoặc. CarMap ghép cặp dùng cùng ba cell chính. Tập năm cell v1 thêm EMP 0,46 MB và SimApp 100%. Best published chọn hồi cứu theo cell trong năm cấu hình L0 đến L4 đã tune trên train. [Tổng hợp raw v1 và v2](pilot_v2/aggregate.csv) · [Các định nghĩa](ARMS.md).

| Giai đoạn và arm | v1, 5 cell, 10 HO | v2, cùng 5 cell, 10 HO | v1, 3 CarMap, 6 HO | v2, 3 CarMap, 6 HO |
|---|---:|---:|---:|---:|
| 1 · L0 No migration | 346/709 (18,20) | 346/709 (17,90) | 283/441 (4,50) | 283/441 (4,50) |
| 1 · L1 Reactive cold | 458/709 (7,00) | 453/709 (7,20) | 261/441 (8,17) | 261/441 (8,17) |
| 1 · L2 Reactive pre-copy | 472/709 (5,60) | 464/709 (6,10) | 284/441 (4,33) | 284/441 (4,33) |
| 2 · L3 MOSE | 469/709 (5,90) | 466/709 (5,90) | 274/441 (6,00) | 274/441 (6,00) |
| 3 · L4 EdgeWarp | 508/709 (2,00) | 499/709 (2,60) | 298/441 (2,00) | 296/441 (2,33) |
| REF | 475/709 (5,30) | 462/709 (6,30) | 281/441 (4,83) | 281/441 (4,83) |
| Best published | 510/709 (1,80) | 503/709 (2,20) | 300/441 (1,67) | 300/441 (1,67) |
| Copy-based oracle | 528/709 (0) | 525/709 (0) | 310/441 (0) | 310/441 (0) |

| Giai đoạn và arm | v2 EMP, 2 HO | v2 SimApp, 2 HO | v2 link và radio stress, 4 HO |
|---|---:|---:|---:|
| 1 · L0 No migration | 9/107 (35,00) | 54/161 (41,00) | 161/334 (32,25) |
| 1 · L1 Reactive cold | 73/107 (3,00) | 119/161 (8,50) | 261/334 (7,25) |
| 1 · L2 Reactive pre-copy | 68/107 (5,50) | 112/161 (12,00) | 254/334 (9,00) |
| 2 · L3 MOSE | 73/107 (3,00) | 119/161 (8,50) | 268/334 (5,50) |
| 3 · L4 EdgeWarp | 79/107 (0) | 124/161 (6,00) | 285/334 (1,25) |
| REF | 65/107 (7,00) | 116/161 (10,00) | 267/334 (5,75) |
| Best published | 79/107 (0) | 124/161 (6,00) | 286/334 (1,00) |
| Copy-based oracle | 79/107 (0) | 136/161 (0) | 290/334 (0) |

Trên đủ 7 cell, v1 đạt 805/1.043 ở best published và 825/1.043 ở copy-based oracle, gap 20/14 HO. V2 đạt 789/1.043 và 815/1.043, gap 26/14 HO. Ở W100, cùng năm cell v1 cho gap 16/10 HO và v2 cho 20/10 HO. Ba cell CarMap v1 và v2 cùng 272/392 và 280/392, gap 8/6 HO. Các cửa sổ dùng chung episode và các cell dùng lại hai seed, nên bảng trình bày quan sát pilot. [Tổng hợp W100 và W200](pilot_v2/aggregate.csv).

## D. Nguồn gap và thông tin ở run time

Trong 18 frame thiếu của v1, phép phân rã trên các plan đã chấm quy 8/18 cho thay cơ chế tại cùng HO và 10/18 cho đổi mốc radio. CarMap 2,30 MB đóng 5 frame qua background đúng đích và kết thúc freeze sớm. CarMap 4,30 MB thêm 1 frame khi dời radio sang cap 320 ms. CarMap 5,40 MB thêm 4 frame, gồm 3 khi bỏ freeze ở HO cũ và 1 khi dời HO sang 40 ms. SimApp 100% thêm 8 frame khi dời HO và freeze tới cap. Hint đúng ở 14/14 pilot episode. Raw có byte của đường cũ và số frame gộp, nên chưa định lượng riêng ảnh hưởng của X trong các ca đổi cả radio và freeze. [Từng cell và seed v1](HEADROOM_SOURCES.md) · [Ledger v1](pilot_v2/episodes_v1.csv).

Trong v1, quy tắc chọn giữa các cấu hình train theo hint tới trước A3 đạt 513/709, đóng ròng 3/18 frame. Best static hindsight đạt 517/709, gồm tiềm năng 7/18 khi chọn đúng một cấu hình sẵn có theo cell, và riêng cấu hình cố định chọn từ train đạt 508/709. Chọn theo từng seed sau khi biết kết quả thêm 11/18. Phần còn lại sau quy tắc hint là 15/18 trong mẫu này. Chưa có cận cho chính sách dùng thêm radio quan sát được và tiến độ copy. [Phân tích tín hiệu](HEADROOM_SOURCES.md).

V2 giữ gap CarMap 10/6 HO, gồm 5 ở 2,30 MB, 1 ở 4,30 MB và 4 ở 5,40 MB. Cùng quy tắc hint đóng ròng 1/10 frame trong CarMap chính, từ 300 lên 301 trên 441. 12/22 frame gap của năm cell cũ nằm ở SimApp chưa đạt hiệu chuẩn. Trong SimApp seed 88100, menu copy-based oracle chọn hold 0 và commit sớm 40 ms, thêm 3 frame. Seed 88101 dùng REF, HO 280 ms, thêm 9 frame. Ở năm cell cũ gap v2 phân thành 7/22 giữa best published và best static hindsight, 12/22 từ best static tới chọn từng seed, và 3/22 từ menu hold/commit. [Ledger v2](pilot_v2/episodes_v2.csv) · [Tổng hợp](pilot_v2/aggregate.csv).

## E. Kiểm chứng và decision panel

GCP n2-highcpu-32 chạy `LADDER_NO_POWEROFF=1 LADDER_WORKERS=7 LADDER_MODE=pilot LADDER_RUN_ID=lfix_pilot_verify bash gcp/pipeline_ladder.sh`. Lượt đo ban đầu `lfix_pilot_v2` hoàn thành 70 train episode seed 18000–18009 và 14 pilot episode seed 88100–88101. Lượt kiểm pipeline hoàn thành cùng lưới 7/7, exit 0. Hai lượt khớp 18.956/18.956 dòng logical raw sau khi loại hai trường timing, 4/4 bảng summary và headroom, và 3/3 file calibration và grid. [Log đo](pilot_v2/pipeline.log) · [Log kiểm pipeline](pilot_v2/pipeline_verify.log) · [Đối chiếu](pilot_v2/replay_verify.log).

`python3 -m pytest -q -p no:cacheprovider --basetemp <thư mục riêng> tests` đạt 97/97 trên GCP với fixture cũ đã ghép. Các lần thất bại trước đó do thiếu hoặc chọn sai fixture của bộ regression trước job, được lưu trong thư mục pilot. Python 3.10 kiểm cú pháp 63/63 file sau khi sửa cú pháp tuple index của hai script cũ. Pytest và replay thực tế dùng Python 3.14.5 được cài tại đường dẫn venv của brief. Calibration xuất Fig. 13 để đọc kết quả. Dominance đạt 3.136/3.136 so sánh trên 14 episode chấm v2 qua hai cửa sổ. CRN được kiểm trong từng phiên bản. [Pytest](pilot_v2/pytest_final_revision.log) · [Kiểm cú pháp](pilot_v2/python310.log) · [Audit raw](pilot_v2/audit.log).

So giữa v1 chạy local và v2 chạy GCP, metadata radio và hint khớp 84/84 episode và kết quả L0 khớp 1.344/1.344 bộ số frame trên cả hai cửa sổ. Hash radio gộp có cả mảng số thực và khớp 0/84, dù code tạo radio cùng checksum. Raw lưu hash gộp nên chưa xác định được mảng gây sai khác. So sánh giữa hai phiên bản vì vậy là ghép cell và seed với đối chứng L0, chưa xác nhận radio đồng nhất từng byte. [Log v1](../ladder_v1_pilot/pilot/replay.log) · [Audit raw](pilot_v2/audit.log).

Giữ 7 profile, UMa/UMi và tốc độ 3/30/60 km/h. Panel có 785/791 cell. Sáu cell cắt là driving trong sweep tại các lead ngoài 100 ms. Cả ba ngưỡng dự báo cho cùng hint đúng trên 12/12 seed đã xem, nên theo CRN mọi cấu hình có cùng plan khi chỉ thay lớp tại một lead cố định. Thứ tự L1/L2/L3 đã đổi giữa 1 và 10 Gb/s trong cặp CarMap 5,40 MB. Giữ fps, budget và X vì pilot thiếu cặp đối chứng riêng cho ba trục này. [Lưới](GRID.md).

GCP đo 7,79 CPU-s trên mỗi train episode trung bình trong 70 episode và 10,20 CPU-s trên mỗi pilot episode trung bình trong 14 episode. Radio stress cần 169,80 CPU-s cho 12 episode, với 30,23 CPU-s ở pilot seed 88101. Dự phóng 7.850 train cùng 15.700 test episode cần 175.924 CPU-s. Ở hiệu suất giả định 90%, tương ứng 4,52 giờ trên 12 vCPU và 1,70 giờ trên 32 vCPU. Đây là ước lượng điểm từ 7/785 cell. [Timing episode](pilot_v2/episodes_timing.csv) · [Timing theo cell](pilot_v2/replay/timing.csv) · [Dự phóng CSV](pilot_v2/decision_projection.csv) · [Run plan](RUN_PLAN.md).

## F. Bàn giao

Mã thay đổi của ladder và công cụ audit ở `code/`, regression trong `tests/test_ladder.py` và pipeline cùng checksum trong `gcp/`. Thư mục `pilot_v2/replay/` chứa manifest, bảng và 7 raw gzip có checksum khớp GCP. `REPORT_PILOT.md` giữ nguyên byte. Không tạo biểu đồ mới. Hai lần gọi agent phản biện riêng gặp lỗi thread store, và CLI dự phòng bị hệ thống file chỉ đọc chặn khi khởi tạo. Script tách khỏi scorer đã kiểm lại bảng từ raw. [Mã model](code/p3m/ladder_calibration.py) · [Unit test](tests/test_ladder.py) · [Pipeline](gcp/pipeline_ladder.sh) · [Checksum raw](pilot_v2/replay.sha256) · [Log CLI](pilot_v2/independent_review.log).

Kết luận thăm dò hướng B là CarMap giữ gap 10 frame trên 6 HO trong miền đã fit. Phép thử hint đơn giản đóng 1/10 frame ở v2 và chưa cho bằng chứng tổng quát hóa. Decision run và seed 88000–88019 chờ Claude chạy theo kế hoạch. VM vẫn chạy với 32 vCPU.
