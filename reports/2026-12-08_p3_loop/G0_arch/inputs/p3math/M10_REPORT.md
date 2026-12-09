**Người thực hiện** Codex (job M10, theo brief do Claude soạn). Tác giả chưa đọc.

# M10 · Deadline theo nhánh và lưới hai clock

## A. Thay đổi

- Arrival clock lấy ingress đầu tiên của frame ở gNB từ trace gốc của từng nhánh, cộng PDB theo quy ước slot cuối `ingress + budget − 1`. Mọi PDU của frame chia sẻ deadline. Chính sách, trọng số, pacing, edge action và oracle đều dùng deadline của nhánh đó. Release clock dùng `release + budget − 1`. Frame không có ingress dùng fallback `release + path_b` làm mốc PDB. Screening kiểm hai nhánh có cùng cohort frame được chấm theo release.
- Manifest giữ 448 thiết kế M9 production và thêm 144 cell release cho G1, G2 và G5. Hai clock có 296 cell mỗi clock. [Manifest M10](screen/production_manifest_6.jsonl) · [Manifest M9](../M9_v22/screen/production_m9/s6/manifest.jsonl)
- Bảng sanity giữ cùng I1 `c_ctrl` được chọn trên train để so hai nhánh trong từng W. Một mức tăng được ghi là phù hợp với ingress sớm hơn ở G1/G6 release nếu tất cả frame chỉ met ở cutover đều đến gNB sớm hơn trong trace gốc ghép theo seed. Các mức tăng khác được liệt kê để Claude rà soát. [Mã và kiểm thử](FIXES.md)

## B. Lệnh và kiểm chứng

Chạy từ thư mục P3-math với `PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1`. Trong các lệnh dưới đây, `P` là `M10_v23/.venv/bin/python3 -B` và `D` là `M10_v23/screen/pilot_m10`.

| Bước | Lệnh |
|---|---|
| Cấu hình | `P M10_v23/screen/screen.py pilot-manifest --seeds 10` và `P M10_v23/screen/screen.py manifest --seeds 6` |
| Full pytest | `/usr/bin/time -v P -m pytest -q -p no:cacheprovider M10_v23/tests M10_v23/screen` |
| Pilot | `timeout 1190 /usr/bin/time -v P M10_v23/screen/screen.py pilot --workers 4 --seeds 10` |
| Checkpoint | `timeout 30 P M10_v23/screen/screen.py pilot --workers 1 --seeds 10` |
| Tổng hợp | `/usr/bin/time -v P M10_v23/screen/<script> --raw D/raw --manifest D/manifest.jsonl --out D`, với `own_summary.py`, `aggregate.py`, `m8_diagnostics.py` |
| Đối chiếu M9 | `P M10_v23/screen/compare_m9.py --m9 M9_v22/screen/production_m9/s6/own_summary.csv --m10 D/own_summary.csv --out D/compare_m9.csv` |
| Chiếu thời gian | `P M10_v23/screen/project.py --pilot D --pytest-log M10_v23/logs/pytest_final.log --manifest M10_v23/screen/production_manifest_6.jsonl --m9-projection M9_v22/screen/pilot_m9/projection.json` |
| Cú pháp cloud | Trích block Bash từ `RUNPLAN.md` bằng `awk`, kiểm với `bash -n`. |
| Kiểm độc lập | `P -` đọc manifest, kiểm trace và tính lại kết quả từ raw bằng script qua stdin. |

**74/74 pytest PASS** trong 59,27 s. Pilot hoàn tất **4/4 cell**, **40 cặp train và 40 cặp test**, trong **336,76 s wall** và **957,73 CPU-s** cộng trên bốn worker. Lượt gọi tiếp nhận lại **4/4 checkpoint**. Trong 510 điểm oracle test phân biệt theo seed, nhánh, cửa sổ và sàn competitor, có **266 MILP**, **244 witness đạt trần offered** và **0 điểm chỉ có cận LP**. Ba script tổng hợp và lệnh kiểm cú pháp Bash đều thoát mã 0. [Pytest](logs/pytest_final.log) · [Pilot](screen/pilot_m10/pilot.log) · [Checkpoint](screen/pilot_m10/resume.log) · [Thống kê oracle](screen/pilot_m10/projection.json) · [Bash](logs/cloud_shell.log)

Rà soát độc lập tính lại **8/8 dòng đối chiếu M9–M10**, **96/96 lựa chọn train** và **1.920/1.920 dòng điểm đã chọn** của pilot. Kiểm input ở **592/592** thiết kế với một seed mỗi cell và kênh tổng hợp MCS cố định xác nhận hai nhánh có cùng ID và release của cohort ở cả hai W. Trong kiểm input này, deadline muộn nhất còn cách `stop` ít nhất 11 slot. [Log rà soát độc lập](logs/independent_review.log)

## C. Protected frame đúng hạn trước và sau sửa

Các ca đều là NR UMa VR, arrival clock, slot 0,5 ms, PDB protected 10 ms và HARQ off. G4 stress dùng hold 66,5 ms, tối đa 4 frame và drain 120 frame/s theo giả định sensitivity đã có. Mỗi cặp số là **control → cutover / protected frame offered**. Trong mỗi lượt, dùng cùng I1 `c_ctrl` ở cả hai nhánh. Ghép **8/8** dòng cell–W theo cùng cấu hình kịch bản. M9 production dùng 6 test seed `28000–28005`. M10 pilot dùng 10 test seed `49000–49009` sau khi chọn cấu hình trên train seed `48000–48009`. ID checkpoint phụ thuộc tập seed. Bảng đối chiếu ghi ID và cấu hình của hai lượt. Các chênh lệch giữa cột M9 và M10 vì vậy chỉ có ý nghĩa mô tả. [M9 production](../M9_v22/screen/production_m9/s6/own_summary.csv) · [CSV đối chiếu](screen/pilot_m10/compare_m9.csv) · [Manifest pilot](screen/pilot_m10/manifest.jsonl)

| Cell, tải / số đối thủ | M9 W=200 | M10 W=200 | M9 W=100 | M10 W=100 |
|---|---:|---:|---:|---:|
| G1 max-gap, 0,7 / 4 | 3 → 52 / 78 | 101 → 101 / 128 | 3 → 27 / 42 | 51 → 51 / 68 |
| G1 nominal, 0,7 / 1 | 45 → 68 / 78 | 104 → 103 / 128 | 23 → 37 / 42 | 53 → 52 / 68 |
| G4 stress, 1,1 / 4 | 87 → 74 / 96 | 130 → 122 / 160 | 56 → 42 / 60 | 79 → 71 / 100 |
| G6 hold 5 ms, 1,1 / 4 | 46 → 64 / 78 | 104 → 104 / 128 | 25 → 34 / 42 | 53 → 53 / 68 |

**Đối chiếu cùng seed ở G4.** Hai JSON pilot M9/M10 có cùng design ID, cùng 10 test seed, cùng hash kênh từng seed và cùng danh sách frame được chấm. Khi giữ `EDF-drop-530@1` ở cả hai phiên bản, M9 → M10 cho **135 → 130/160** ở control tại W=200, và **84 → 79/100** tại W=100. Nhãn từng frame ở cutover khớp **160/160** và **100/100**, tương ứng **122/160** và **71/100** met. Phép kiểm đọc output đã lưu của hai pilot. [Log đối chiếu G4](screen/pilot_m10/g4_same_seed_check.log)

**Sanity theo generator và clock.** Tại mỗi W, M10 có **0/2 G1 arrival**, **0/1 G4 arrival** và **0/1 G6 arrival** có cutover met cao hơn control. Tổng **0/4** cell có mức tăng ở mỗi cửa sổ. Hai cell hòa và hai cell giảm ở mỗi W. Bảng sanity cũng ghi các nhóm chưa chạy và hiện có 0 dòng cần Claude rà soát theo tiêu chí này. [Bảng sanity](screen/pilot_m10/own_summary.md) · [CSV theo cell](screen/pilot_m10/deadline_sanity.csv)

## D. Đầu ra và dự toán cloud

- [Vị trí sửa và bài test](FIXES.md) · [Raw JSON từng cell](screen/pilot_m10/raw/) · [Own-point CSV](screen/pilot_m10/own_summary.csv) · [Điểm theo seed](screen/pilot_m10/own_points.csv) · [Frontier CSV](screen/pilot_m10/screen_frontier.csv) · [Tag G4](screen/pilot_m10/own_g4_tags.csv).
- [Lệnh `n2-highcpu-32`](screen/RUNPLAN.md) · [Manifest 592 cell, 6+6 seed](screen/production_manifest_6.jsonl) · [Dự toán JSON](screen/pilot_m10/projection.json). Calculation ước tính **146.176 CPU-s** cho simulation, **84,59 phút wall** cho simulation và **99,55 phút** gồm tổng hợp và ngân sách pytest. Assumption là CPU-s tỷ lệ theo seed và 32 vCPU đạt 90% hiệu suất song song.

## E. Kết luận

Deadline nội nhánh đã được kiểm bằng các ca G1/G4, cả hai clock, các edge action và đầu vào oracle. Pilot arrival sau sửa có 0/4 cell tăng protected met ở mỗi W. Kết luận của pilot giới hạn ở bốn cell và các seed đã chạy. Screening đầy đủ theo lệnh cloud và các nhóm release chưa được đánh giá bằng scheduler ở quy mô lưới. Với horizon tùy chỉnh, điều kiện `deadline < stop` của v2 có thể loại frame khỏi một nhánh nếu trace dừng quá sớm. Runner screening cấp thêm thời gian và kiểm khớp cohort trước khi chấm.
