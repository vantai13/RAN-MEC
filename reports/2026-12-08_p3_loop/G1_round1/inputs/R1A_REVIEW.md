**Người thực hiện** Codex (review độc lập job R1A, theo brief do Claude soạn). Tác giả chưa đọc.

### 1. Tính lại số liệu

Mình đọc **1.969.540 dòng CSV thô**, tính lại **94.830 so sánh** bằng script Python qua stdin, không import code của R1A. Mỗi so sánh dùng 10 seed đánh giá ghép cặp và 2.000 lượt bootstrap cho CI 95%. Các trị số `L`, `G`, median, `r`, CI và số ô trong hai bảng chính của báo cáo đều khớp. [REPORT.md](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_loop/R1A_commit/REPORT.md:37)

| Ca | Baseline → phương pháp | Loss trước → sau | G trung bình / median, CI 95% | r |
|---|---|---:|---:|---:|
| Upstream, 2,3 MB, W200 | B1 → M3 | 0,9 → 0 | 0,9 / 1 [0,7 đến 1,0] | 100% |
| Upstream, 200 MB, W200 | B2 → M4 | 7,5 → 5,6 | 1,9 / 2 [1,0 đến 2,8] | 25,3% |
| Slot, 2,3 MB, mobility, W100 | B1 → M1 | 0,5 → 0 | 0,5 / 0,5 [0,2 đến 0,8] | 100% |
| Slot, 2,3 MB, maintenance, W200 | B2 → M1 | 0,4 → 0 | 0,4 / 0 [0,1 đến 0,7] | 100% |
| Slot, 10 MB, W200 | B1 → M4 | 8,5 → 7,8 | 0,7 / 1 [−0,2 đến 1,5] | 8,2% |
| Slot, 200 MB, W200 | B1 → M4 | 6,9 → 6,0 | 0,9 / 1 [0,7 đến 1,0] | 13,0% |

Loss và gain tính bằng frame/cutover. Các dòng slot lần lượt có XR rival met/offered **80/89 → 80/89**, **93/121 → 89/120**, **213/240 → 213/240** và **223/240 → 222/240**. Khi giữ cửa sổ đối thủ cố định từ trigger, chênh lệch lần lượt là **0**, **−2,50**, **+0,42** và **−0,42** điểm phần trăm. Ở ca 10 MB, best effort giảm từ **1.647.385 xuống 1.614.948 byte/cutover** trên 4/10 seed có BE. [Upstream](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_loop/R1A_commit/results/upstream_scored/contrasts.csv:27187) · [Slot core](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_loop/R1A_commit/results/slot_core_scored/contrasts.csv:350) · [Slot focus](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_loop/R1A_commit/results/slot_focus_scored/contrasts.csv:109)

### 2. Quy tắc KEEP và mẫu số

| Tập chính | W | Loss cell / số ô | Qua ngưỡng số học / loss cell | Thêm CI theo trigger dương |
|---|---:|---:|---:|---:|
| Upstream, có neo nguồn | 100 ms | 13/270 | 3/13 | 2/13 |
| Upstream, có neo nguồn | 200 ms | 14/270 | 4/14 | 3/14 |
| Upstream, sensitivity | 100 ms | 286/810 | 27/286 | 15/286 |
| Upstream, sensitivity | 200 ms | 286/810 | 27/286 | 23/286 |
| Slot, có neo nguồn | 100 ms | 3/11 | 1/3 | 0/3 |
| Slot, có neo nguồn | 200 ms | 2/11 | 0/2 | 0/2 |
| Slot, sensitivity | 100 và 200 ms | 4/4 mỗi W | 0/4 mỗi W | 0/4 mỗi W |

Mẫu số trong báo cáo đếm mỗi ô một lần nếu có comparator đủ ngân sách overlap của biến thể và `L ≥ 0,5`. Khi tính lại với một comparator **0 ms overlap** chung cho mỗi ô, hoặc kiểm ngân sách theo từng seed, các mẫu số chính vẫn giữ nguyên. Nếu bỏ giới hạn overlap cho B3, mẫu số neo nguồn slot W100 giảm từ **3/11 xuống 2/11**. So sánh cùng ngân sách phù hợp với kill test của R1A. [Quy tắc chung](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_loop/briefs/R1_COMMON.md:32) · [Kill test R1A](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_loop/briefs/R1A.md:39) · [Mẫu số slot](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_loop/R1A_commit/results/slot_combined/regions.csv:2)

**Bảng chính bỏ sót một cụm upstream đáng kiểm.** Panel cơ chế có **21/22 loss cell qua ngưỡng số học** ở cả hai W, trong đó **17/22** có thêm CI theo trigger dương. Cả 21 ô cùng nằm ở **2,3 MB, 1 Gb/s, overhead 10 ms, giới hạn chờ 50 ms**, và **0/21** có lượt slot trùng cấu hình. Gộp các ô thuộc grid chính sau khi loại trùng cho **24/35** ở W100 và **25/36** ở W200. Đây là phép gộp hậu kiểm trên một panel có chủ đích, nên tỷ lệ đó chỉ mô tả các ô đã chạy. [Panel cơ chế](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_loop/R1A_commit/results/mechanisms_scored/regions.csv:3) · [Ví dụ M1](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_loop/R1A_commit/results/mechanisms_scored/contrasts.csv:6353)

Ở ô slot W100 duy nhất qua ngưỡng số học, gain bằng **0 trên cả hai cohort cố định**. Với seed 28001, B1 và M1 cùng giao đúng hạn **7 frame**, còn matched control của hai cửa sổ lần lượt đạt **8/10** và **7/9**. Kết quả này cùng với các dự đoán phụ chưa đạt khiến **KEEP chưa có đủ bằng chứng**. [Raw B1](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_loop/R1A_commit/results/slot_core/2.3_0.041_1_5_90_10_0.9_1_mobility_5_50_uniform_50.csv:956) · [Raw M1](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_loop/R1A_commit/results/slot_core/2.3_0.041_1_5_90_10_0.9_1_mobility_5_50_uniform_50.csv:990)

### 3. Baseline và tuning

| Baseline | Đối chiếu với brief |
|---|---|
| B0 | Commit ngay ở trigger và sao chép toàn bộ state. Một cấu hình phù hợp vì baseline này không có knob. |
| B1 | Commit khi có snapshot và residual đạt ngưỡng hoặc đủ số vòng. Có 6 cấu hình danh nghĩa, nhưng 3 ngưỡng cho cùng hành động khi giới hạn là 1 vòng. |
| B2 | 7 mốc chờ từ 0 đến 200 ms. Với `T_max=50 ms`, chỉ còn 5 mốc khác nhau. Lưới chưa thử các delay gần pha frame hoặc gần mốc xong snapshot. |
| B3 | 6 margin. Giữ nguồn đến release kế sau khi đích được coi là sẵn sàng. Readiness và overlap là xấp xỉ, thiếu mô hình replay backlog và thiếu biến thể giới hạn 8 ms để đối chiếu trực tiếp với M4. |

Tính lại từ train khớp **26.160 lựa chọn cấu hình** và **13.080 lựa chọn comparator**. Các CSV đã chấm dùng train **18000–18009**, test **28000–28009** và không có seed **68000–68999**. Việc bổ sung mốc 200 ms cho B2 và chọn panel slot diễn ra trong exploration, còn các knob cuối được chọn từ train. Grid tương đương về số cấu hình danh nghĩa. B1 đến B3 vẫn còn dư địa để làm đối chứng mạnh hơn. `cmp` xác nhận scheduler và slot loop trùng M10. [Grid](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_loop/R1A_commit/code/p3m/migration.py:93) · [Controller](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_loop/R1A_commit/code/p3m/migration.py:115) · [Tuning](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_loop/R1A_commit/code/runs/r1a.py:272) · [Nhật ký](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_loop/R1A_commit/TRIALS.md:13)

### 4. Sanity và khả năng tái lập

`diff -r` trên `p3m/` chỉ thấy thay đổi ở `config.py`, `traffic.py` và module mới `migration.py`. Lệnh `./run.sh 45 -m pytest -s -q -p no:cacheprovider tests/test_r1a.py -k 'not manifest_round_trip'` cho **14 PASS**, gồm matched control bằng 0 ở cả hai engine và hai clock. Regression chỉ đọc cho **84 PASS**, loại 5 test cần ghi file tạm sau khi lần chạy đầu gặp lỗi thư mục tạm. Log của job ghi **89/89 PASS**. Tính riêng từ raw cho **0/461.940** cặp action và seed vượt oracle tương ứng. Với overlap, phép kiểm chỉ áp dụng cho các action đã thử. [Test R1A](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_loop/R1A_commit/code/tests/test_r1a.py:120) · [Log regression](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_loop/R1A_commit/results/r1a_tests_final.log:3) · [Oracle](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_loop/R1A_commit/code/runs/r1a.py:207)

Replay S1 khớp **160/219, 0/219, 0/219** frame hết hạn tại nguồn với break **159, 7, 0 ms**, và lần lượt **2/219, 1/219, 0/219** frame đến gNB khi hết budget. EdgeWarp khớp **82,4 và 6,8 ms** theo phép fit hai điểm. Bốn điểm giữ lại bị dự báo cao hơn **16,75 đến 46,82 ms**. Quy đổi `BW/8` sang MB/ms đúng. Làm tròn lên **0,5 ms** được ghi rõ và dữ liệu wait, break khớp lưới này. Script review chỉ chạy qua stdin. Các file nguồn, CSV, log và cấu hình dẫn trong review là artifact có sẵn của job. [Replay S1](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_loop/S1_migration/evidence/G3_INGRESS.csv:1) · [Hiệu chuẩn](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_loop/R1A_commit/results/calibration_edgewarp.csv:2) · [Đơn vị và slot](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_loop/R1A_commit/code/p3m/migration.py:7)

### 5. Rò rỉ thông tin

Các quyết định online đã rà chỉ đọc release quan sát được, residual đến thời điểm quyết định hoặc EWMA từ lịch sử. `minimum_air` lấy từ kích thước frame danh định và TBS đỉnh, không dùng CQI hay service tương lai. Release clock dùng budget ứng dụng mà controller giả định biết. B1 và B3 giả định đọc được residual chính xác, còn M4 giả định nguồn vẫn có thể phục vụ frame sau commit và đồng bộ input với đích. Hai giả định sau ảnh hưởng khả năng triển khai. Kết quả arrival clock chỉ là độ nhạy của phép chấm. [Telemetry và quyết định](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_loop/R1A_commit/code/p3m/migration.py:74) · [Cận airtime](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_loop/R1A_commit/code/runs/r1a.py:74) · [Fallback](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_loop/R1A_commit/code/p3m/traffic.py:163)

### 6. Cơ chế

- **Alignment.** Khi không có dirty writes, gain bằng 0 tại `D/T_frame=0` và đạt đỉnh **0,5 / 0,6 / 0,8 frame/cutover** ở **60 / 90 / 120 fps**. Trong 58 ô hỗn hợp có tỷ số từ 1,5 đến dưới 2,5, gain trung bình đổi từ **+1,35** theo commit thành **−0,79** theo trigger. Lưới pha thưa của B2 và việc đổi cohort vẫn có thể giải thích một phần lợi thế. [Sweep](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_loop/R1A_commit/results/mechanisms_scored/alignment.csv:1) · [Các bin](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_loop/R1A_commit/results/mechanisms_scored/alignment_binned.csv:12)
- **Gating.** Burst 2 ms tăng gain M3 so với M1 ở **11/221** cặp, giữ nguyên ở **201/221** và giảm ở **9/221**. Chênh trung bình **+0,00045 frame/cutover**. EMA, margin được tune riêng và việc chưa xong snapshot có thể làm tín hiệu gate biến mất. Ở ca 10 MB, cùng wait **25 ms** và break **85 ms**, fallback 8 ms giảm **0,5 frame** so với M3, CI **[0,2 đến 0,8]**. Trên cohort đầy đủ **301 frame**, B2 đạt loss **8,9**, M4 **9,0** và B1 **10,2** frame/cutover. [Cặp dirty](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_loop/R1A_commit/results/mechanisms_scored/dirty_pairs.csv:1) · [M4 so B2](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_loop/R1A_commit/results/slot_focus_scored/contrasts.csv:112) · [M4 so M3](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_loop/R1A_commit/results/slot_focus_scored/contrasts.csv:116)
- **Mobility.** Trên 88 cấu hình ghép, oracle theo trigger giảm wait từ **25,40** xuống **0,04 ms** khi `X` tăng từ 0 lên 20 ms. Tại 20 ms, B1 còn chờ **26,76 ms**, M1 **29,90 ms** và M2/M3/M4 **20,85 ms**. Dữ liệu ủng hộ dự đoán về giá của chờ, còn hội tụ về B1 chưa xảy ra. [Mobility](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_loop/R1A_commit/results/mechanisms_scored/mobility.csv:66)

### 7. Tính thực tế của tham số

`PARAMS.md` ghi nguồn hoặc giả định cho các tham số chính. EdgeWarp hỗ trợ cỡ CarMap và tỷ lệ dynamic, MOSE hỗ trợ cỡ state 10 MB và đường testbed 1 Gb/s. Các biến chi phối kết quả slot là **overhead so với slack**, **thời gian hoàn tất snapshot so với `T_max`**, **penalty `X`** và **tải RAN thực**. Overhead 2/5/10 ms là sweep quanh intercept fit. Giả định mỗi update ghi toàn vùng dynamic, BW hữu ích 10/25 Gb/s, deadline ứng dụng suy từ budget RAN và chi phí GPU overlap đều thiếu đo đồng thời trên workload XR thực. [Sổ tham số](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_loop/R1A_commit/PARAMS.md:7) · [Cấu hình mô phỏng](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_loop/R1A_commit/code/runs/r1a_config.py:94)

### 8. Phạm vi và vùng thua

Báo cáo giới hạn kết luận ở **1.080/139.968** ô screen chính và **15 ô slot**. Có **75/150** cặp slot × seed vượt tải mục tiêu ngay với XR tối thiểu, trong đó **15/150** có capacity tham chiếu bằng 0. B3 thắng trung bình cả bốn M ở **39/1.080** và **40/1.080** ô upstream theo W100 và W200, với **13,3 đến 39,0 ms** overlap. Ở slot W200, B3 thắng **2/15** ô với **14,25** và **25,95 ms** overlap, và cả hai CI đều chạm 0. Ca arrival clock cho M1 gain **−0,2**, CI **[−0,4 đến 0]**. Các vùng thua này có trong báo cáo. Khi đọc vùng thắng, lưu ý **720/1.080 ô upstream chính** thiếu chỉ số cohort đầy đủ `T_max+W`, và cụm 21 ô của panel cơ chế vẫn chờ kiểm slot. [Phạm vi](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_loop/R1A_commit/REPORT.md:90) · [B3 upstream](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_loop/R1A_commit/results/upstream_scored/b3_wins.csv:2) · [B3 slot](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_loop/R1A_commit/results/slot_combined/b3_wins.csv:2) · [Arrival clock](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_loop/R1A_commit/results/slot_arrival_scored/contrasts.csv:2)

### 9. Thí nghiệm có thể đổi kết luận

Chạy **một panel slot ghép cặp trên đúng cụm 21 ô** 2,3 MB, 1 Gb/s, overhead 10 ms và `T_max=50 ms`, kèm các ô lân cận có overhead 5 ms. Dùng các seed đánh giá mới, giữ nguyên tập confirmation dành riêng. Tune B1/B2 với các mốc gần pha frame và gần lúc xong snapshot. So M1 ở 0 ms overlap và M4 với keep-source cùng giới hạn 8 ms. Chấm đồng thời cửa sổ từ commit và cohort cố định `T_max+W` cho frame protected, XR rival và BE. Nếu gain qua ngưỡng vẫn xuất hiện trên cohort cố định ở cùng ngân sách, bằng chứng cho alignment sẽ mạnh hơn đáng kể. [Thiết kế panel hiện có](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_loop/R1A_commit/code/runs/r1a_config.py:81) · [Ví dụ trong cụm](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_loop/R1A_commit/results/mechanisms_scored/contrasts.csv:6353)

**ĐỒNG Ý MỘT PHẦN với nhãn REFORM.** Số liệu slot hiện có ủng hộ giữ nhãn này. Căn cứ để chọn bước cải biên cần bổ sung cụm **21/22** loss cell upstream qua ngưỡng số học. Cụm đó có tín hiệu theo cohort cố định, vẫn chưa được kiểm ở slot và là nơi có khả năng phân biệt lợi ích của alignment với hiệu ứng lấy mẫu hoặc đổi cohort.