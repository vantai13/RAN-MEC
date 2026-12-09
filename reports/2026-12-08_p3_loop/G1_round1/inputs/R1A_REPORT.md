**Người thực hiện** Codex (job R1A, theo brief do Claude soạn). Tác giả chưa đọc.

# R1A | Chọn thời điểm commit theo frame và mức sẵn sàng

**Người phụ trách** Doan Van Tai.

## Mục tiêu

Đo khả năng giảm frame trễ khi đổi replica RAN–MEC bằng chọn thời điểm commit sau pre-copy. Điểm chính là frame XR đúng hạn theo release clock và competitor service trên cùng seed, channel và workload.

## Mô hình và mã

Mỗi vòng copy cài snapshot ở đầu vòng. Byte ghi trong khi bản sao đang truyền nằm trong residual của vòng kế, giới hạn ở `f_dyn × S`. Commit có break `τ0 + V_res / (BW/8)` ms, làm tròn lên theo slot 0,5 ms. Mã giữ catch-up và source expiry của G3. Mẫu ghi đều và burst được cân theo cùng lượng ghi trung bình với mỗi cadence. Bước upstream dùng cận airtime solo từ TBS đỉnh, còn bước slot dùng M10 EDF-drop cùng TDD, trace CQI và workload ghép. [Copy và controller](code/p3m/migration.py) · [G3 và release deadline](code/p3m/traffic.py) · [Cấu hình](code/runs/r1a_config.py)

Control của hai engine giữ path danh định và phục vụ liên tục trên cùng radio trace. Penalty X thuộc nhánh migration nếu còn gửi từ old edge sau trigger. Cửa sổ chính tính từ commit riêng của mỗi arm và có hai đầu inclusive theo M10. Vì đổi commit cũng đổi cohort, CSV ghi thêm loss trong lúc chờ, tại cửa sổ cố định `[trigger, trigger+W]` và trong các lượt mới tại `[trigger, trigger+T_max+W]`. Ở pilot upstream 200 MB / 1 Gb/s, OR giảm L từ 24 xuống 23 chỉ bằng cách thay cohort từ 24 xuống 23 frame, cả hai arm giao 0 frame. [Pilot raw](results/pilot_upstream) · [Runner](code/runs/r1a.py)

Pilot 200 MB / 25 Gb/s, bốn rival, X=5 ms ở seed 28000 cho W=200 ms có control 1/24 và B0 2/24, tức L=−1 frame. Hai arm cùng đạt 96/96 frame rival. Tải thực 2,2905 so với đích 1,1. Replay thấy tám frame hết hạn tại nguồn, và không frame protected nào đến gNB sớm hơn. Kết quả phù hợp với việc thay đổi thứ tự và khối lượng vào hàng đợi trong overload. Ví dụ 200 MB / 1 Gb/s cùng tải có control 3/24, trong khi kiểm upstream solo có 24/24. [Replay từng frame](results/pilot_signed_loss.json) · [Pilot slot](results/pilot_slot_calibrated)

Hiệu chuẩn CarMap 2,3 MB, 4,1% dynamic của EdgeWarp Table 4 tái lập đúng 82,4 ms reactive và 6,8 ms presync khi fit BW hiệu dụng 0,233407 Gb/s cùng intercept 3,567883 ms. Giữ hai hệ số này cho các dòng 4,3 và 5,4 MB thì bốn dự báo đều cao hơn đo từ 16,75 đến 46,82 ms. Replay S1 ở W=200 ms khớp 160/219 hết hạn tại nguồn và 2/219 đến trễ ở break 159 ms. Ở 7 ms, hai số là 0/219 và 1/219. Ở 0 ms, cả hai đều 0/219. [EdgeWarp](https://doi.org/10.1145/3769102.3770610) · [CSV hiệu chuẩn](results/calibration_edgewarp.csv) · [Ca S1 trong test](code/tests/test_r1a.py)

## Baseline và cách tune

**B0** commit ở trigger và sao chép cả state trong break. Đây là reactive reference một cấu hình. [Mã](code/p3m/migration.py)

**B1** bắt đầu pre-copy tại trigger, commit sau khi có ít nhất một snapshot và đạt ngưỡng residual tương đương 0,5, 2 hoặc 5 ms truyền, hoặc tới vòng giới hạn 1/3. Tới `T_max` phải commit. B1 là abstraction theo EdgeWarp với telemetry residual. [Mã](code/p3m/migration.py)

**B2** pre-copy và commit sau delay cố định được tune. Lưới được mở tới 200 ms để bao deadline của ca `T_max=200`, các wait vượt deadline bị cắt ở `T_max`. Mốc mới trùng với mốc giới hạn có sẵn khi `T_max≤100`. [Mã](code/p3m/migration.py)

**B3** giữ source tiếp tục render và phục vụ. Target bắt đầu warm khi snapshot đầu hoàn tất. Mốc ready đòi đủ overhead, thời gian xử lý residual tại BW và margin. Handoff chọn frame đầu tiếp theo nếu còn kịp. Mô hình tính thêm overlap từ snapshot đầu đến commit và ghi riêng chi phí này. [Mã](code/p3m/migration.py)

**M1/M2/M3/M4** lần lượt căn một slot sau release theo frame period dự kiến, gate EWMA, kết hợp hai điều kiện và kết hợp thêm fallback lọc theo dự báo miss. Fallback giữ nguyên reservation 2/4/8 ms và chỉ gửi từ source khi đường cũ còn hữu ích. [Mã](code/p3m/migration.py) · [Fallback G3](code/p3m/traffic.py)

Mỗi arm có 6 cấu hình tune, ngoại trừ B0 có 1 và B2 có 7 trong các lượt có mốc 200 ms. Train 18000–18009 chọn arm vận hành theo `L + loss trước commit` và giữ metric commit-relative làm tie-break. Comparator chính lấy L thấp nhất trên train từ tất cả cấu hình B1/B2/B3 đủ budget overlap trung bình của method. Summary kiểm tra lại budget trung bình trên test và xuất số seed comparator dùng overlap nhiều hơn. Chi phí B3 và M4 có phân tán khác nhau theo seed. RAN chỉ tune weight của EDF-drop-530 ở control, dùng own-point gap upper endpoint của M10 trên grid weight rồi giữ cùng weight cho mọi arm trong cell và W. Test 28000–28009. CI ghép theo seed dùng 2.000 lần resample. Competitor có met/offered, chênh lệch pp theo cả cutover và trigger, và delivered bytes nếu có BE. [Tuning](code/runs/r1a.py) · [Own-point M10](code/screen/ownpoint.py) · [Scoring](code/runs/r1a_score.py)

OR duyệt mọi mốc 0,5 ms đến `T_max` cho stop-and-copy. Pruning ở slot chỉ bỏ những mốc mà cận airtime đỉnh vẫn thua ở cả hai W. Oracle chính áp dụng cho các arm stop-and-copy. Kiểm tra arm dùng thêm compute dùng envelope trên tập action B3/M4 đã thử. [Oracle](code/runs/r1a.py) · [Kiểm thử](code/tests/test_r1a.py)

## Khảo sát upstream theo vùng

Giữ kết quả 1.080 cell có đủ 10 train và 10 test seed. Dùng rerun bổ sung để cập nhật 360 cell có `T_max=200` sau khi B2 thêm mốc 200 ms. Design local bao phủ từng mức của grid, bằng 1.080/139.968 tổ hợp Cartesian. Mẫu số mỗi W tính theo cell. Một loss cell có comparator đủ compute với `L≥0,5`. Cột đạt ngưỡng kiểm cùng lúc gain tuyệt đối, gain tương đối, CI và competitor service của brief. Upstream chấm airtime solo của từng UE, còn slot đo contention.

| W | Vùng | Loss cell / tổng | Đạt ngưỡng / loss cell | Đạt ngưỡng và CI trigger dương / loss cell |
|---:|---|---:|---:|---:|
| 100 ms | Có neo nguồn | 13/270 | 3/13 | 2/13 |
| 200 ms | Có neo nguồn | 14/270 | 4/14 | 3/14 |
| 100 ms | Stress/sensitivity | 286/810 | 27/286 | 15/286 |
| 200 ms | Stress/sensitivity | 286/810 | 27/286 | 23/286 |

Ở ca neo nguồn 2,3 MB, 1 Gb/s, τ0=10 ms, 90 fps, X=0 và T=200 ms, W=200 ms, B1 có L=0,9 và M3 có L=0 frame/cutover, CI gain 95% có cận dưới 0,7. Một ca stress 200 MB, 25 Gb/s, 120 fps, X=5 và T=50 ms cho B2 7,5 và M4 5,6 frame/cutover, gain 1,9 frame bằng 25,3%, CI [1,0, 2,8]. Cả hai so trên 10 test seed. [Bảng theo vùng](results/upstream_scored/regions.csv) · [Từng so sánh](results/upstream_scored/contrasts.csv)

## Kết quả slot theo vùng

Hoàn tất 15/15 cấu hình local, gồm 9 core và 6 focus, mỗi cấu hình 10 train và 10 test seed. Miền neo nguồn có 11 cấu hình. Tải XR tối thiểu của M10 vượt tải đích ở 75/150 cặp cell × seed đánh giá. Với 15/150 cặp, capacity tham chiếu trước trigger bằng 0 và tỷ số tải thực không xác định. Toàn bộ các cặp này vẫn nằm trong bảng. [Manifest core](results/slot_core/manifest.csv) · [Manifest focus](results/slot_focus/manifest.csv) · [Mẫu số theo vùng](results/slot_combined/regions.csv)

| W | Vùng | Loss cell / tổng | Đạt ngưỡng / loss cell | Đạt ngưỡng và CI trigger dương / loss cell |
|---:|---|---:|---:|---:|
| 100 ms | Có neo nguồn | 3/11 | 1/3 | 0/3 |
| 200 ms | Có neo nguồn | 2/11 | 0/2 | 0/2 |
| 100 ms | Stress/sensitivity | 4/4 | 0/4 | 0/4 |
| 200 ms | Stress/sensitivity | 4/4 | 0/4 | 0/4 |

Mỗi dòng dưới có 10 test seed. Gain và CI đo bằng frame/cutover. Mẫu số rival lấy từ cửa sổ tương ứng của từng arm, cột cuối thể hiện chênh lệch tỷ lệ met khi giữ cùng cửa sổ từ trigger. [So sánh core](results/slot_core_scored/contrasts.csv) · [So sánh focus](results/slot_focus_scored/contrasts.csv)

| Cấu hình và W | Arm | L base → L method | Gain trung bình / median và CI 95% | Rival met/offered base → method | Rival Δ cố định |
|---|---|---:|---|---|---:|
| 2,3 MB, 90 fps, X=5, T=50 ms, ghi đều, W100 | B1 → M1 | 0,5 → 0 | 0,5 / 0,5 [0,2 đến 0,8] | 80/89 → 80/89 | 0 pp |
| 2,3 MB, 60 fps, maintenance, T=100 ms, W200 | B2 → M1 | 0,4 → 0 | 0,4 / 0 [0,1 đến 0,7] | 93/121 → 89/120 | −2,50 pp |
| 10 MB, 1 Gb/s, 120 fps, X=5, T=50 ms, W200 | B1 → M4 | 8,5 → 7,8 | 0,7 / 1 [−0,2 đến 1,5] | 213/240 → 213/240 | +0,42 pp |
| 200 MB, 25 Gb/s, 120 fps, X=5, T=50 ms, W200 | B1 → M4 | 6,9 → 6,0 | 0,9 / 1 [0,7 đến 1,0] | 223/240 → 222/240 | −0,42 pp |

Ca W100 duy nhất qua ngưỡng có gain 0 ở cả hai cửa sổ cố định theo trigger. Ở seed 28001, B1 cùng M1 giao đúng hạn 7 frame trong cửa sổ riêng. Hai control tương ứng đạt 8/10 và 7/9. M1 duy trì competitor service, còn đổi cohort giải thích phần gain quan sát được. [Raw ca W100](results/slot_core/2.3_0.041_1_5_90_10_0.9_1_mobility_5_50_uniform_50.csv)

Hai cải biên thay dirty đều bằng burst 2 ms và đổi cadence từ 90 sang 120 fps được chạy cùng các điều kiện slot core còn lại. Ở W100, cell 2,3 MB của M1 chuyển từ gain 0,5 frame khi ghi đều sang 0,4 khi burst 2 ms hoặc 0,1 ở 120 fps. Hai cell focus 10 MB chỉ có 50 ms để chờ vòng đầu cần 80 ms và có cùng véc tơ gain theo seed ở hai dạng ghi. M4 dùng thêm 8 ms overlap và gain 0,7 frame/cutover so B1, tức 8,2% hoặc 2,63 pp offered ở W200. [Raw core](results/slot_core) · [Raw 10 MB](results/slot_focus/10_0.041_1_5_120_15_0.9_1_mobility_5_50_uniform_50.csv)

Ở ca 10 MB, cohort W200 từ trigger tới `trigger+T_max+W` có 301 frame offered trên 10 seed. Loss của B1 là 10,2 và M4 là 9,0 frame/cutover, gain 1,2 với CI [0,5 đến 1,9]. B2 đã tune có loss 8,9 trên chính cohort đó và overlap 0 ms. Khi đối chiếu M3 cùng wait và cùng break, M4 giảm 0,5 frame loss với CI [0,2 đến 0,8] nhờ fallback 8 ms. Ở cohort rival `[trigger, trigger+W]` với W200, B1 đạt 212/240 và M4 213/240. BE giao trung bình 1.647.385 → 1.614.948 B trong W200 từ commit trên 4/10 seed có BE. Số XR rival và BE chưa được chấm trên cohort kéo dài qua hết `T_max+W`. [So sánh B1/B2/M3 với M4](results/slot_focus_scored/contrasts.csv) · [Frontier BE](results/slot_combined/competition_frontier_be.png) · [Dữ liệu frontier](results/slot_focus_scored/frontier.csv)

B3 có L trung bình thấp hơn cả bốn M ở 40/1.080 cell upstream W200 và 39/1.080 W100, với 13,3 đến 39,0 ms overlap. Ở W200, 38/40 cell đó là mobility và 37/40 thuộc sensitivity. Slot có 2/15 cell W200 với B3 thấp hơn cả bốn M theo trung bình. Tại 10 MB / 25 Gb/s, B3 có L=0 so với M tốt nhất L=0,3, đổi lấy 14,25 ms overlap. Tại 2,3 MB / 1 Gb/s, hai L là 0 và 0,1 với 25,95 ms overlap cho B3. CI gain của M tốt nhất chạm 0 ở cả hai ca slot. Hàng chọn B3 làm comparator chính trong upstream vượt overlap M4 ở 2/10 seed và không qua ngưỡng. Tất cả các cell qua ngưỡng đều thoả cả kiểm ngân sách theo từng seed. [B3 upstream](results/upstream_scored/b3_wins.csv) · [B3 slot](results/slot_combined/b3_wins.csv) · [Đồ thị frontier](results/slot_combined/competition_frontier.png) · [Frontier core](results/slot_core_scored/frontier.csv) · [Frontier focus](results/slot_focus_scored/frontier.csv)

**Arrival clock phụ.** Dùng lại ca 2,3 MB, 90 fps, X=5 ms, T=50 ms và 10 test seed, M1/M3 có L=0,3 so với B1 0,1 frame/cutover ở cả W100 và W200. Gain là −0,2 với CI từ −0,4 đến 0. Rival cùng 79/89 ở W100 và 157/179 ở W200. [Summary arrival](results/slot_arrival_scored/summary.csv) · [Cặp arrival](results/slot_arrival_scored/contrasts.csv)

## Dự đoán phụ

1. **Alignment và độ dài break.** Trong sweep maintenance không có dirty write, W200, gain M1 so B2 bằng 0 tại `D/T_frame=0` ở cả ba cadence. Đỉnh ở 60, 90 và 120 fps lần lượt là 0,5 tại tỷ số 0,90, 0,6 tại 0,99 và 0,8 tại 1,20 frame/cutover, trên 10 seed mỗi điểm. Ở tỷ số lớn nhất của từng cadence, gain lần lượt là 0, −0,3 và −0,2. Trong nhóm hỗn hợp `1,5≤D/T_frame<2,5`, gain W200 là +1,35 frame/cutover nếu tính từ commit và −0,79 nếu tính từ trigger, trên 58 cell. Với `D/T_frame≥2,5`, hai số này là +1,06 và +0,80 trên 162 cell. Dạng đỉnh hẹp của sweep kiểm soát chưa khái quát sang mọi cell. [Biểu đồ](results/mechanisms_scored/alignment.png) · [Dữ liệu](results/mechanisms_scored/alignment.csv) · [Trung bình theo bin](results/mechanisms_scored/alignment_binned.csv)
2. **Gate và burstiness.** So M3 với M1 tại 50 update/s và W200, khi thay dirty đều bằng burst 2 ms với các yếu tố khác cố định, mức gain tăng ở 11/221 cặp, giữ nguyên ở 201/221 và giảm ở 9/221. Chênh trung bình khoảng +0,0005 frame/cutover. Sweep 10/25/50/100 update/s cùng burst 1/2/4 ms không cho xu hướng tăng nhất quán. [Cặp theo dạng ghi](results/mechanisms_scored/dirty_pairs.csv)
3. **Giá của chờ khi mobility.** Trên 88 cấu hình đủ cả năm mức X ở W200, oracle tối ưu loss theo cohort trigger giảm wait trung bình từ 25,40 ms tại X=0 xuống 17,87 ms tại X=5 và 0,04 ms tại X=20. Các controller chưa hội tụ về cùng thời điểm của B1. Ở X=20, B1 chờ 26,76 ms, M1 29,90 ms, M2/M3/M4 20,85 ms. [Wait và loss theo X](results/mechanisms_scored/mobility.csv)

## Nhãn REFORM

Tỷ lệ đạt ngưỡng upstream có neo nguồn là 3/13 ở W100 và 4/14 ở W200, dưới một phần ba. Slot W100 có 1/3 loss cell đạt số học của ngưỡng. Cell này có gain 0 trên hai cohort cố định, còn W200 có 0/2 loss cell đạt. M4 giảm loss so M3 trên cohort cố định ở 10 MB và so B1 trên metric chính ở ca stress 200 MB / 25 Gb/s. Hiệu ứng dùng overlap và còn dưới 20% tương đối so comparator chính. Kết quả về dạng ghi và hội tụ theo X chưa hỗ trợ cơ chế của controller kết hợp trong toàn miền. Các số đủ cho REFORM theo brief trong phạm vi local đã chạy.

## Phạm vi còn mở và biến thể tiếp theo

Grid Cartesian 139.968 cấu hình và xác nhận trên tập seed 68000–68999 còn chờ. 15 cell slot là một mẫu exploration chọn tín hiệu từ upstream và giữ một số ca đối chứng. Tải, thời gian ghi, băng thông sao chép hữu ích và chi phí GPU overlap cần dữ liệu XR thực để áp dụng ngoài mô hình. Envelope overlap giới hạn ở policy đã thử, còn cận OR stop-and-copy kiểm toàn bộ lưới thời gian của từng cell. [Manifest đầy đủ](results/full_manifest.csv) · [Kế hoạch GCP](RUNPLAN.md)

Biến thể tiếp theo đáng so là B3 giữ source với cùng giới hạn overlap 8 ms như M4. Tune thêm B2 theo cohort cố định đủ cả T và W. Chấm cohort này cùng metric bắt buộc sau commit, XR rival và BE delivered bytes. So sánh đó kiểm phần gain đến từ giữ source và phần tăng thêm của alignment/gate trong các ca replica chưa sẵn sàng ở T. [Nhật ký](TRIALS.md) · [Rà độc lập](REVIEW.md)

## Lệnh, kiểm chứng và đầu ra

Từ `R1A_commit/code`, wrapper dùng Python của M10 và đặt một thread cho mỗi thư viện số. Bộ M10 trước sửa có 74/74 pass sau khi sửa đường dẫn input. Regression cuối có 89/89 pass trong 67,67 s. `cmp` cho scheduler và slot loop trùng với M10. Raw audit kiểm số liệu ghép và bất đẳng thức oracle trên từng dòng test. Reviewer tính lại train selection và bootstrap từ raw bằng script riêng. [Regression](results/r1a_tests_final.log) · [Audit raw](results/raw_audit.log) · [Audit focus](results/slot_focus_audit.log)

```bash
./run.sh 230 -m pytest -q -p no:cacheprovider tests screen/test_screen.py screen/test_ownpoint.py
./run.sh 1050 -m runs.r1a upstream --design local --workers 1 --out ../results/upstream_local_rechecked
./run.sh 1050 -m runs.r1a upstream --cells ../results/upstream_deadline_manifest.csv --workers 1 --out ../results/upstream_deadline
./run.sh 700 -m runs.r1a_score ../results/upstream_local_rechecked ../results/upstream_scored --overlay ../results/upstream_deadline --pick-slot 32
./run.sh 750 -m runs.r1a upstream --design mechanisms --workers 1 --out ../results/upstream_mechanisms
./run.sh 1120 -m runs.r1a slot --cells ../results/slot_core_manifest.csv --take 9 --workers 2 --out ../results/slot_core
./run.sh 1170 -m runs.r1a slot --cells ../results/slot_focus_manifest.csv --workers 2 --out ../results/slot_focus
./run.sh 900 -m runs.r1a slot --clock arrival --cells ../results/slot_core_manifest.csv --take 1 --workers 1 --out ../results/slot_arrival
```

Log chính lưu thời gian theo cell. Scope giữ đủ raw CSV, cấu hình, bảng contrast/bootstrap, số competitor, đồ thị và PDF nguồn riêng. [Log upstream](results/upstream_local_rechecked.log) · [Log T=200](results/upstream_deadline.log) · [Log cơ chế](results/upstream_mechanisms.log) · [Log slot core](results/slot_core.log) · [Log slot focus](results/slot_focus.log) · [Log arrival](results/slot_arrival.log) · [Tham số và nguồn](PARAMS.md)
