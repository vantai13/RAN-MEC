**Người thực hiện** Codex (job M7, theo brief do Claude soạn). Tác giả chưa đọc.

# M7 · Mô hình v2.1 và pilot screening E3

Pilot hoàn tất **4/4 cell × (10 train + 10 test seed)**. Ca G4 hold dài có headroom từ oracle PRB liên tục là **+12/112 protected frame (+10,71 pp)** ở cửa sổ W=200 ms, trên **7/10 cặp test có cùng số competitor đúng hạn**. Cận cho chênh lệch của lịch RBG thật trên chính các cặp đó là **[−3,57; +13,39] pp**. Dự toán screening đủ 265 cell là **13.869 CPU-s**, khoảng **8,03 phút** trên 32 vCPU ở hiệu suất giả định 90%. [So sánh pilot](screen/pilot_comparison.csv) · [RUNPLAN](screen/RUNPLAN.md)

## A. Đã thực hiện

- Sao chép source, test và runner M5 vào `M7_v21/`, và chuyển runner M6 vào `M7_v21/screen/` để chạy cùng package v2.1. Giữ lịch sử M5/M6 tại chỗ. [FIXES](FIXES.md)
- Chấm XR theo một deadline mỗi PDU set. Clock release dùng slot phát frame. Clock arrival dùng ingress PDU đầu của trace cutover chưa pace. Control, edge-only và oracle dùng cùng deadline; frame đã hết hạn ở nguồn vẫn nằm trong mẫu số và dùng mốc dự phòng là thời điểm release cộng path danh định. Gate expiry/receiver lấy giao giữa danh sách old-replica được báo và ingress quan sát được tại cutover, rồi chờ feedback theo cấu hình. EXP-rule chỉ lấy mean HOL từ UE đủ điều kiện có deadline-bearing HOL. [Traffic](p3m/traffic.py#L180) · [Simulator](p3m/sim.py#L107) · [Policy](p3m/policies.py#L199)
- Áp dụng các mục được RV-M6 đánh dấu trước cloud. Sàn đối thủ lấy từ share train thấp hơn trong hai nhánh của policy I1 `shed`. Chọn policy có protected met cutover cao nhất trong các ứng viên đạt sàn ở cả hai nhánh train, rồi giữ cố định trên test. So oracle tại cùng ràng buộc `competitor met ≥ C`; độ nhạy dùng các cặp có đúng cùng số met thực tế. Thêm G4 UMa VR hold 66,5 ms, cap 4 frame và drain 120 frame/s theo dải giả định M2. Mở biên trái G4 đủ cho toàn bộ hold. Siết schema checkpoint và fingerprint môi trường, trộn tải và cấu hình qua shard, đặt HiGHS một luồng mỗi worker. [RV-M6](../RV_M6/codex_last.md) · [Chi tiết và test từng sửa đổi](FIXES.md)

## B. Đã chạy và kiểm tra

Các lệnh bên dưới chạy từ thư mục vòng P3-math với `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1`.

| Kiểm tra | Lệnh thực tế | Kết quả |
|---|---|---|
| Pytest | `M7_v21/.venv/bin/python3 -B -m pytest -q -p no:cacheprovider M7_v21/tests M7_v21/screen/test_screen.py` | **51/51 PASS** gồm các ca M5/M6 và ca mới. Lượt đầu chọn fixture có cap pace lớn hơn 1, sau đó một lượt dừng ở tên biến trace ngoài scope khi ghi JSON. Hai lỗi đã được sửa và chạy lại. [Log cuối](logs/pytest_verified.log) · [Log lượt đầu](logs/pytest_initial.log) · [Log trace](logs/pytest.log) |
| NR và mô hình cũ | `M7_v21/.venv/bin/python3 -B ../2026-12-08_ranmec_lever/R2_weakchannel/code/test_nr.py` và `M7_v21/.venv/bin/python3 -B -` gọi V2/V5 qua stdin | NR **3/3 PASS**, khớp **256 vector**. V2 khớp **672/672 cấu hình**, với **572/15.120** lượt gói lỡ hạn. V5 dùng **1.038.800/2.152.080 B = 48,27%** grant competitor, so với **4.121.280/8.553.492 B = 48,18%** ở M3. [Log NR](logs/nr_r2.log) · [Log hồi quy](logs/regression_metrics.log) |
| Manifest và pilot | `M7_v21/.venv/bin/python3 -B M7_v21/screen/screen.py manifest --seeds 10` và `timeout 1190 /usr/bin/time -f 'pilot_wall_seconds=%e user_seconds=%U system_seconds=%S' M7_v21/.venv/bin/python3 -B M7_v21/screen/screen.py pilot --workers 4 --seeds 10` | **265** cell trong manifest. Pilot **4/4 complete** trong **53,60 s wall**, dùng **200,75 worker CPU-s**. Chạy lại cùng lệnh pilot ở chế độ resume nhận **4/4 checkpoint**. [Log pilot](logs/pilot.log) · [Log resume](logs/resume.log) |
| Tổng hợp và đối soát | `M7_v21/.venv/bin/python3 -B M7_v21/screen/aggregate.py --raw M7_v21/screen/pilot --manifest M7_v21/screen/pilot_manifest.jsonl --out M7_v21/screen` | **16 dòng** cell–window–band. Rà soát độc lập bằng script đọc JSON trực tiếp khớp **432 trường trên 16 dòng CSV**, đồng thời tính lại policy train, sàn và số đếm pilot. [Log aggregate](logs/aggregate_manifest.log) · [Log số đo](logs/pilot_metrics.log) |
| HiGHS và lệnh VM | `M7_v21/.venv/bin/python3 -B -` giải MILP và LP qua stdin, `bash -n` kiểm block lệnh VM và `regenerate.sh` | **1/1/1 luồng** trước solve, sau MILP, sau LP. Hai solve cùng objective −1. Cú pháp shell đạt. [Log HiGHS](logs/highs_threads.log) · [Log shell](logs/shell_check.log) |

## C. Số đo pilot

Tất cả cell dùng tải danh định 1,1, 4 competitor, NR 0,5 ms/slot, PDB arrival và HARQ off. Mỗi hàng có 10 cặp test. Mẫu số là số frame được chấm trong cửa sổ của mỗi nhánh. W là phần cửa sổ sau cutover. Cửa sổ G4 bắt đầu từ `t_c − 66,5 ms`. Biên cũ ở `t_c − 10 ms` bao phủ 8/39 frame bị giữ trong pilot, biên mới bao phủ 39/39. Dấu cộng của headroom cho biết khoảng cách oracle–I1 tăng ở cutover so với control. Trong hai cột cuối, pp được chia theo protected offered của tập cặp tương ứng. [CSV so sánh](screen/pilot_comparison.csv) · [Pilot raw](screen/pilot/) · [Kiểm cửa sổ G4](logs/g4_window_check.log)

| Cell | W (ms) | Protected I1 control → cutover / offered | Competitor I1 control → cutover / offered | Cùng số met · cặp · frame/ca · pp | Sàn chung · cặp · frame/ca · pp |
|---|---:|---:|---:|---:|---:|
| n78 SMEC G2 overlap 20 ms | 200 | 129 → 129 / 129 | 414 → 399 / 520 | 1/10 · 0,00 · 0,00 | 7/10 · 0,00 · 0,00 |
| n78 SMEC G2 | 100 | 69 → 69 / 69 | 222 → 210 / 279 | 1/10 · 0,00 · 0,00 | 5/10 · 0,00 · 0,00 |
| UMa VR G3 break 159 ms | 200 | 62 → 18 / 128 | 380 → 391 / 505 | 6/10 · −2,83 · −22,37 | 5/10 · −5,00 · −38,46 |
| UMa VR G3 | 100 | 33 → 4 / 68 | 199 → 200 / 264 | 9/10 · −1,89 · −27,87 | 5/10 · −3,00 · −42,86 |
| UMa VR G4 hold 66,5 ms | 200 | 97 → 70 / 160 | 475 → 480 / 644 | 7/10 · +1,71 · +10,71 | 5/10 · +2,00 · +12,50 |
| UMa VR G4 | 100 | 69 → 42 / 100 | 293 → 298 / 403 | 7/10 · +1,71 · +17,14 | 5/10 · +2,00 · +20,00 |
| UMa VR G5 I/P = 3 | 200 | 61 → 56 / 128 | 381 → 381 / 505 | 10/10 · 0,00 · 0,00 | 5/10 · −0,40 · −3,08 |
| UMa VR G5 | 100 | 33 → 28 / 68 | 199 → 199 / 264 | 10/10 · 0,00 · 0,00 | 5/10 · −0,40 · −5,71 |

- **Tải thực.** Mỗi cell UMa VR có **2/10 seed** (`49004`, `49005`) vượt tải danh định 1,1 khi chỉ tính XR, với load **1,2432** và **1,1614** so với capacity tham chiếu. G2 có **0/10**. Tổng cộng **6/40 lượt cell–seed**, tương ứng hai seed khác nhau được dùng chung giữa ba cell VR. Ở W=200 ms, G4 có headroom cùng số met **+9,38 pp trên 4/7 cặp** ở band `[1,0;1,1)`, và **+12,50 pp trên 3/3 cặp** ở band `≥1,1`. [Tổng hợp theo band](screen/screen_summary.csv) · [Log tải từng seed](logs/pilot_metrics.log)
- **Độ phủ.** Mỗi cửa sổ có **0/4 cell** thiếu hoàn toàn cặp I1 theo sàn chung hoặc theo số met bằng nhau. Theo band, **1/8 dòng** ở mỗi cửa sổ thiếu cặp bằng đúng số met, thuộc G2 band `[1,0;1,1)`. Trong pilot, **0 cặp** có cả hai nhánh I1 đúng bằng sàn train; G5 cho thấy kết quả theo ràng buộc tối thiểu có thể khác kết quả cùng số met thực. Tại sàn tham chiếu này, các candidate I0 và I0+C không có cấu hình đủ điều kiện train trong bốn cell pilot. Kết quả thô của các candidate vẫn có đủ trong JSON. [Tổng hợp](screen/screen_summary.md) · [Pilot raw](screen/pilot/)
- **Oracle.** Có **326/675** điểm MILP tối ưu, **349/675** điểm đạt trần offered bằng lịch witness và **0/675** điểm LP. Cả hai cột headroom trong bảng là trên mô hình cho phép PRB liên tục và đổi thứ tự. Với G4 cùng số met, khoảng suy ra bằng witness của scheduler và cận trên oracle cho lịch RBG là **[−4; +15]/112 frame** ở W=200 và **[+1; +13]/70 frame** ở W=100. [CSV so sánh](screen/pilot_comparison.csv) · [Projection và số đếm oracle](screen/projection.json)

### Đối chiếu M5 và M6

M6 dùng cùng 10 test seed ở ba cell trùng cấu hình. Tại W=200 ms, G2 giữ **129 → 129/129**, G5 giữ **61 → 56/128**, còn G3 thay từ **61 → 18/128** thành **62 → 18/128**. Headroom cùng số competitor của G3 là **−20/89 frame (−22,47 pp, 7/10 cặp)** ở M6 và **−17/76 frame (−22,37 pp, 6/10 cặp)** ở M7. G4 hold dài là cell mới. Pilot M7 dùng G4 thay cho G1 nhẹ để định cỡ ca mới. Ba ca trùng tăng từ **35,99 / 30,82 / 32,93 CPU-s** ở M6 lên **48,61 / 47,96 / 51,84 CPU-s** ở M7 cho G2/G3/G5, với train riêng và oracle tại sàn chung trong M7. [M6 pilot](../M6_screen/REPORT.md) · [So sánh pilot](screen/pilot_comparison.csv)

M5 dùng cửa sổ toàn lượt của pilot, danh sách policy rộng hơn, tải danh định 1,2 ở G2/G5, và test **1 seed** `39000`. M5 đo G2 release clock **10 → 10/10 protected** và **22 → 22/38 competitor**. G5 arrival clock có **10 → 9/10 protected** và **7 → 7/38 competitor**. M7 vẫn thấy hụt protected ở G5 (**5/128** frame cửa sổ W=200), với số competitor giữ **381 → 381/505**. Các mẫu số, clock ở G2 và seed khác nhau giữa M5 và M7, nên số đo này chỉ đối chiếu định tính. [M5 pilot](../M5_v2/REPORT.md#L62)

## D. Tệp kết quả

- Mã mô hình và runner trong [p3m](p3m/), [runs](runs/), [screen](screen/). Bản kê từng sửa đổi và test ở [FIXES.md](FIXES.md).
- [JSON pilot](screen/pilot/), [CSV theo tải thực](screen/screen_summary.csv), [CSV so sánh M6/M7](screen/pilot_comparison.csv), [bảng tổng hợp](screen/screen_summary.md) và [log](logs/).
- [Manifest pilot](screen/pilot_manifest.jsonl), [manifest production](screen/manifest.jsonl), [projection JSON](screen/projection.json) và [lệnh 32 vCPU](screen/RUNPLAN.md). Configuration của mỗi cell được lưu cùng JSON pilot. Pilot không tạo biểu đồ.

## E. Kết luận

M7 đã xác nhận đường chạy frame deadline chung, gate có tính nhân quả ở phản ví dụ RV-M5, cách tính tải theo seed, phép so tại sàn đối thủ và resume trên pilot. G4 hold dài là ca đáng kiểm tra tiếp vì oracle nới lỏng có headroom dương ở cả hai cửa sổ và theo cả hai cách ghép. Độ lớn hold/cap/drain là giả định sensitivity M2. Cận RBG của W=200 còn chứa 0, và mẫu số cửa sổ khác với share toàn lượt trong stop rule 10 pp của v2. Kết quả định hướng khám phá, mức **ỔN để sàng lọc**. Full screening, thời gian thực trên VM và stop rule toàn lượt chưa được kiểm chứng trong M7. [RUNPLAN](screen/RUNPLAN.md) · [Stop rule v2](../PROBLEM_v2.md#L41)
