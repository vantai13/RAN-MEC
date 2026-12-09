**Người thực hiện** Codex (job M9, theo brief do Claude soạn). Tác giả chưa đọc.

# M9 · Headroom tại điểm riêng và khi đổi cấu hình

## A. Đã thực hiện

- Mỗi cấu hình gồm scheduler, trọng số protected/competitor và edge action nếu có. Trong từng nhánh, oracle tối đa hóa số protected frame đúng hạn khi phải đáp ứng ít nhất số competitor frame đúng hạn mà cấu hình đó đã thực hiện. Gap là hiệu số protected của oracle và cấu hình.
- Chọn riêng `c_ctrl` và `c_cut` cho I0, I0+C, I1, I2, E và toàn panel, theo từng cửa sổ. Train dùng tối đa 5 mốc C đã đạt được mỗi seed, nhánh và cửa sổ. Giữa các mốc, dùng tính đơn điệu của frontier để kẹp gap. Khi còn khoảng, xếp theo cận trên của mean gap, rồi ưu tiên mean protected met control cao hơn và tên theo thứ tự từ điển. Kết quả ghi rõ khi hai cận đủ để chứng nhận cấu hình thắng.
- Test giải tại đúng C thực tế, dùng MILP có PRB liên tục hoặc cận LP cùng witness scheduler nếu solver dừng trước tối ưu. `H_fixed` lấy gap cutover trừ gap control của `c_ctrl`. `H_switch` lấy gap cutover của `c_cut` trừ gap control của `c_ctrl`. Calculation cho frame/ca dùng trung bình số frame trên mọi cặp test. Calculation cho pp chia tổng hiệu frame cho tổng protected offered trong cửa sổ của cùng các cặp. Cận RBG dùng witness khả thi và cận trên oracle. Các khoảng báo cáo là cận mô hình.
- `pace-always` áp cùng cap 2× tại nguồn trong cả control và cutover, từ đầu trace. Tại cutover, replica cũ và mới dùng bộ đếm pacing riêng. Deadline lấy từ trace gốc và pacing giữ nguyên tập frame chấm. Pacing có thể đổi hàng đợi warm-up. Mọi release được chấm đều nằm từ cuối warm-up trở đi, nên oracle unpaced vẫn có thể bỏ qua công việc cũ ngoài cửa sổ khi lập cận.
- `H_switch` chấm cấu hình cutover từ `t0` theo công thức của brief. Để đo hiệu quả chuyển có trạng thái đúng tại `t_c`, cần mô phỏng prefix theo `c_ctrl` và giữ hàng đợi cùng trạng thái scheduler khi đổi cấu hình. Bảng sàn M8 dùng C chung và giữ quy tắc coverage riêng để đối chiếu.

[Mã và kiểm thử theo từng yêu cầu](FIXES.md) · [Brief M9](../briefs/M9_ownpoint.md) · [Mô hình v2](../PROBLEM_v2.md)

## B. Đã chạy và kiểm tra

Pilot dùng sáu cell và cùng thiết kế với M8, train seed `48000–48009`, test seed `49000–49009`, slot 0,5 ms, HARQ off. Cấu hình nguồn và kênh được ghép theo seed. G4 stress dùng hold 66,5 ms, cap 4 frame và drain 120 frame/s theo giả định sensitivity M2. Hai cửa sổ W=200 và W=100 ms đều đưa toàn bộ cohort hold vào biên trái để chấm.

[Manifest pilot](screen/pilot_m9/manifest.jsonl) · [Tham số G4](../M2_params/params.yaml#L225)

Các lệnh chạy từ thư mục P3-math với `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1`. Trong bảng, `P` là `M9_v22/.venv/bin/python3 -B` và `D` là `M9_v22/screen/pilot_m9`.

| Bước | Lệnh đã chạy | Kiểm chứng |
|---|---|---|
| Manifest | `P M9_v22/screen/screen.py pilot-manifest --seeds 10`, `P M9_v22/screen/screen.py manifest --seeds 6` và cùng lệnh với `--seeds 5` | Manifest pilot và production 6+6 khớp từng byte với M8. |
| Full pytest | `/usr/bin/time -v P -m pytest -q -p no:cacheprovider M9_v22/tests M9_v22/screen` | Lượt cuối **64/64 PASS**, 68,36 s theo pytest. Lượt đầu có một fixture thiếu metadata `design`, đã bổ sung. [Log cuối](logs/pytest_final.log) · [Log đầu](logs/pytest_initial.log) |
| Pilot | `timeout 1190 /usr/bin/time -v P M9_v22/screen/screen.py pilot --workers 6 --seeds 10` | [Log pilot](screen/pilot_m9/pilot.log) |
| Tổng hợp | `/usr/bin/time -v P M9_v22/screen/<script> --raw D/raw --manifest D/manifest.jsonl --out D`, lần lượt với `own_summary.py`, `aggregate.py`, `m8_diagnostics.py` | [Own-point](screen/pilot_m9/own_aggregate.log) · [Bảng sàn](screen/pilot_m9/aggregate.log) · [Tag oracle bảng sàn](screen/pilot_m9/g4_oracle.log) |
| Dự toán | `P M9_v22/screen/project.py --pilot D --pytest-log M9_v22/logs/pytest_final.log` | [Dự toán JSON](screen/pilot_m9/projection.json) |
| Đối soát | `/usr/bin/time -v P M9_v22/screen/check_pilot.py --m9 D --m8 M7_v21/screen/pilot_m8 --replay` | [Log kiểm](screen/pilot_m9/verification.log) |
| Cú pháp lệnh VM | Trích khối Bash trong `RUNPLAN.md` và đưa vào `bash -n`. | Mã thoát 0. [Log](logs/cloud_shell.log) |

Raw pilot giữ fingerprint của lần chạy ban đầu. Sau khi job khởi chạy, rà soát phát hiện guard warm-up nên kiểm mốc release được chấm, và bảng tag sàn cần lọc các điểm chỉ phát sinh từ own-point. Full pytest đã kiểm các chỉnh sửa này. Chạy lại seed train và test đầu tiên ở mỗi cell bằng code cuối cho **1.720/1.720** bản ghi policy khớp với raw. Đối soát với M8 cho **22.200/22.200** bản ghi dùng chung khớp. [Log đối soát và chạy lại](screen/pilot_m9/verification.log)

## C. Kết quả đo được

Pilot hoàn tất **6/6 cell**, với **60 cặp train và 60 cặp test**, trong **414,87 s wall** và **2.170,45 CPU-s** cộng trên các worker. Có **144/144** lựa chọn train được chứng nhận bởi các cận. Trong **890** điểm oracle test khác nhau đã lưu theo seed, nhánh và W, có **511 MILP**, **379 witness đạt trần số frame offered** và **0 LP**. Các lookup theo cấu hình có thể dùng chung điểm. Cấu hình control và cutover khác nhau ở **11/72** dòng cell–cửa sổ–mức, gồm **9** dòng I0+C và **2** dòng I0. [Raw pilot](screen/pilot_m9/raw/) · [Thống kê oracle](screen/pilot_m9/projection.json) · [Điểm test theo seed](screen/pilot_m9/own_points.csv)

**0/6 cell đạt cờ sàng lọc.** Trong bảng, mỗi cell và cửa sổ dùng đủ 10 cặp test. Cột I1 ghi `H_switch` theo pp, theo frame/ca và cận RBG theo pp. E và mức toàn panel cho cùng headroom ở cả 12 cell–cửa sổ, dù số competitor met có thể khác. I1, I2, E và toàn panel đều chọn cùng một cấu hình cho control và cutover trong từng cửa sổ, nên `H_fixed = H_switch` ở bốn mức này. [Bảng đủ mọi mức và gap tuyệt đối](screen/pilot_m9/own_summary.csv) · [Cờ theo cell](screen/pilot_m9/own_flags.csv)

| Cell | Protected offered W200 / W100 | I1 W200 pp · frame/ca · cận RBG pp | I1 W100 pp · frame/ca · cận RBG pp | Min `H_switch` qua mức W200 / W100 (pp) |
|---|---:|---:|---:|---:|
| G2 n78, 1,1 / 4, arrival | 129 / 69 | 0,00 · 0,00 · [0,00; 0,00] | 0,00 · 0,00 · [0,00; 0,00] | 0,00 / 0,00 |
| G3 UMa, 1,1 / 4, arrival | 128 / 68 | −0,78 · −0,10 · [−1,56; 0,00] | −2,94 · −0,20 · [−2,94; −1,47] | −15,63 / −22,06 |
| G4 UMa, 1,1 / 4, arrival | 160 / 100 | +2,50 · +0,40 · [−0,63; +3,13] | +4,00 · +0,40 · [−1,00; +5,00] | −1,25 / 0,00 |
| G4 UMa, 0,9 / 1, arrival | 160 / 100 | +3,75 · +0,60 · [0,00; +3,75] | +6,00 · +0,60 · [0,00; +6,00] | +1,875 / +3,00 |
| G4 UMa, 1,1 / 4, release | 160 / 100 | 0,00 · 0,00 · [−3,13; +3,13] | 0,00 · 0,00 · [−2,00; +2,00] | −7,50 / −10,00 |
| G5 UMa, 1,1 / 4, arrival | 128 / 68 | +0,78 · +0,10 · [−1,56; +1,56] | +1,47 · +0,10 · [−2,94; +2,94] | −4,69 / −5,88 |

Ví dụ ở G2, I0+C chọn lending trên RR ở w=4 cho control và w=8 cho cutover. Tại W=200, `H_fixed` là **+8,53 pp** và `H_switch` là **0 pp**. Tại W=100, hai số là **+15,94 pp** và **0 pp**. Cặp cấu hình này cho ví dụ về tác động của việc chọn riêng cấu hình cutover lên estimator. [Kết quả I0+C](screen/pilot_m9/own_summary.csv)

### So với M8 ở G4

| G4, W=200 ms | M8 I1 theo sàn chung | M9 I1 tại điểm riêng | M9 protected met control → cutover | M9 competitor met control → cutover | M9 gap oracle control → cutover, tổng frame |
|---|---|---|---:|---:|---:|
| Tải 1,1 / 4, arrival | +12,50 pp tại S và D, mỗi sàn 5/10 cặp | +2,50 pp, 10/10 cặp | 135 → 122/160 | 460 → 431/644 | 2 → 6 |
| Tải 0,9 / 1, arrival | +11,61 pp tại S, 7/10 cặp | +3,75 pp, 10/10 cặp | 137 → 123/160 | 120 → 110/162 | 0 → 6 |
| Tải 1,1 / 4, release | 0,00 pp tại D, 4/10 cặp | 0,00 pp, 10/10 cặp | 105 → 79/160 | 464 → 470/644 | 5 → 5 |

Bảng sàn phụ M9 tái lập các kết quả I1 tại sàn trong bảng trên. Ở sàn S, I0 vẫn có **0/12** cell–cửa sổ có cấu hình hợp lệ trên train, I2 có **2/12**. Trên các dòng có cấu hình tại sàn S, M8 và M9 đều có **156/270** cặp mức–cửa sổ qua sàn test. Sàn D đạt **117/260** trong M8 và **116/260** trong M9, sau khi thêm cấu hình E. Own-point đánh giá mọi cặp song cho phép số đối thủ met thay đổi theo nhánh và cấu hình. Vì khác cấu hình, mẫu và ràng buộc oracle, chênh lệch giữa hai bảng không quy trực tiếp thành tác động của một can thiệp. [Đối chiếu 120 dòng M8–M9](screen/pilot_m9/compare_m8.csv) · [Bảng sàn M9](screen/pilot_m9/screen_summary.csv)

### G4 · Cùng scheduler `shed-16@8`

| G4 W=200 ms | Cấu hình | Other control → cutover | Protected control → cutover | Competitor control → cutover |
|---|---|---:|---:|---:|
| Arrival, 1,1 / 4 | Gốc | 45 → 45/91 | 98 → 72/160 | 470 → 477/644 |
| Arrival, 1,1 / 4 | pace-2x | 45 → 74/91 | 98 → 105/160 | 470 → 466/644 |
| Arrival, 1,1 / 4 | pace-always | 73 → 73/91 | 132 → 112/160 | 458 → 443/644 |
| Arrival, 0,9 / 1 | Gốc | 45 → 45/91 | 98 → 72/160 | 120 → 118/162 |
| Arrival, 0,9 / 1 | pace-2x | 45 → 74/91 | 98 → 105/160 | 120 → 120/162 |
| Arrival, 0,9 / 1 | pace-always | 73 → 73/91 | 132 → 112/160 | 120 → 115/162 |

Ở hai cell arrival, pace-always tăng Other ngay trong control lên **73/91** so với **45/91** của shed gốc. Ở cell release tải 1,1, Other của shed gốc là **33 → 33/91**, pace-2x là **33 → 10/91**, pace-always là **9 → 9/91**. Điều này xác nhận pacing có ảnh hưởng cả trong vận hành bình thường của shed, và dấu hiệu phụ thuộc clock. Trong hai cell arrival, cấu hình E được chọn lại là EDF-drop với delay theo chênh lệch path bằng 0. [Raw theo cell và seed](screen/pilot_m9/raw/) · [Toàn lưới policy](screen/pilot_m9/screen_frontier.csv)

Tag của các cấu hình đã chọn và oracle được lưu cho từng mức, vai trò và nhánh. Ví dụ G4 arrival tải 1,1 tại W=200, I1 cutover đạt **9/10 held, 20/29 drained, 17/30 first-three-new, 76/91 Other**. Oracle ở đúng C của từng seed đạt lần lượt **9/10, 22/29, 21/30, 76/91**. [Bảng tag own-point](screen/pilot_m9/own_g4_tags.csv)

## D. Tệp và lệnh cloud

- [Mã, vị trí sửa và test](FIXES.md) · [Tóm tắt đầy đủ](screen/pilot_m9/own_summary.md) · [JSON pilot](screen/pilot_m9/raw/) · [Log pilot](screen/pilot_m9/pilot.log).
- [CSV own-point](screen/pilot_m9/own_summary.csv) · [Điểm oracle theo seed](screen/pilot_m9/own_points.csv) · [CSV tag G4](screen/pilot_m9/own_g4_tags.csv) · [CSV so M8](screen/pilot_m9/compare_m8.csv). Báo cáo dùng bảng số trực tiếp, không tạo biểu đồ.
- [Lệnh cloud](screen/RUNPLAN.md) giữ **448 cell, 6+6 seed** và tag ở **cả hai W**. Dự toán **75,79 phút wall** trên **32 vCPU**, cùng **3,76 GiB** RSS cộng các worker. Đây là phép chiếu từ pilot local. [Manifest 6+6](screen/pilot_m9/production_manifest_6.jsonl) · [Dự toán JSON](screen/pilot_m9/projection.json)

## E. Kết luận

Pilot 6 cell cho thấy headroom I1/E nhỏ hơn 10 pp ở cả hai cửa sổ và chưa có cell nào qua cờ sàng lọc. Kết quả G4 arrival ở sàn chung M8 và tại điểm riêng M9 phản ánh hai phép so khác nhau. Rà soát độc lập đã tính lại 2.880 điểm own-point, 144 lựa chọn và 6 cờ từ raw. Full screening, thời gian thực trên VM, hiệu quả chuyển cấu hình giữ trạng thái tại `t_c` và stop rule toàn lượt của PROBLEM_v2 chưa được kiểm chứng. [Cờ sàng lọc](screen/pilot_m9/own_flags.csv) · [Stop rule](../PROBLEM_v2.md#L41)
