**Người thực hiện** Codex (job V_LADDER, review độc lập theo brief do Claude soạn). Tác giả chưa đọc.

# Kiểm toán baseline ladder hướng B

Ngày 09/12/2026. Phạm vi là snapshot `../ladder_v1_pilot/`. Có **1 CRITICAL, 7 MAJOR và 4 MINOR**. Bản đếm độc lập khớp 8/8 tổng W200 trong brief. Phép chấm slot tìm được một lịch khả thi ngoài menu oracle đã lưu, nên cần sửa cách đo headroom trước decision run.

## A. Đã kiểm tra

| Hạng mục | Kết quả đối chiếu |
|---|---|
| Tuning | Tám cặp radio và 10 seed train dùng chung. Luật tối đa tổng frame đạt W200, rồi tối đa tổng rival frame đạt, rồi đến thứ tự khai báo. W100 dùng lại cấu hình đã tune trên W200. Cả cap fallback và RLF đều được chấm. Ngân sách cấu hình lần lượt là 8, 8, 24, 24, 8 và 40 cho L0 đến REF. `code/runs/ladder.py:93–115,185–187` và `code/p3m/ladder.py:26–39`. |
| Kế toán chi phí | L0 không gửi state và chịu old path khi qua site. L1 đóng băng và gửi toàn bộ state tại HO. L2, L3 và REF ghi cả partial copy qua `sent`. L4 cộng static gửi trước HO và chuyển Cold nếu hint sai. Inter-edge MB cộng state, bao gồm byte gửi nhầm đã nằm trong state, payload remote và FIFO. Freeze lấy `end_break` trừ `commit`. Radio và rival tranh tài nguyên RAN theo EDF. Hạn chế chính là contention giữa state và payload tại inter-edge link cùng việc tách hai copy path. `code/p3m/ladder.py:81–178`, `code/p3m/mobility.py:305–326,357–362`, `code/p3m/coupling.py:150–218` và `code/runs/ladder.py:67–85`. |
| Oracle | Biết đích thật từ mốc chuẩn bị, có toàn bộ trace radio, arrival, deadline, dirty progress và kết quả slot của các lịch được xét. Menu gồm toàn bộ 112 plan của arm và tối đa 72 cặp hold/commit. Hợp bao gồm L0 đến L4 và REF. L5 được đánh dấu NOT_RUN. Raw có 994 plan bổ sung hợp lệ, 58 được chấm slot và 936 được tỉa. Không có cửa sổ nào trong 28 cửa sổ raw mà phần menu bổ sung nâng số frame đạt. Mỗi episode chấm assert 112 ứng viên trên từng cửa sổ. Phản ví dụ C01 nằm ngoài menu và giữ nguyên cơ chế, link, seed và cohort. `code/p3m/ladder.py:38–42,181–228` và `code/runs/ladder.py:103–128,203–213`. |
| Cận solo | Mỗi frame được cấp giả định toàn bộ PRB ở các slot khả dụng sau ingress đến deadline, qua đúng site và các gap của plan. Slot engine cộng số byte được cấp qua đúng các slot và mang phần FIFO còn lại sang site đích. Bỏ cạnh tranh, drop và giới hạn hàng đợi chỉ có thể làm cận riêng từng frame rộng hơn. Tổng indicator solo trong cùng cohort vì vậy là cận trên số frame đạt với cùng plan. Tỉa khi cận không vượt incumbent ở cả hai cửa sổ hợp lệ cho mục tiêu số frame. Điểm đồng hạng có thể khác rival hoặc byte. Argmax của 112 plan dùng rival làm tiêu chí phụ. Với menu mở rộng, code giữ incumbent nếu đồng hạng về frame. `code/p3m/coupling.py:83–105,150–194,225–238`, `code/p3m/traffic.py:216–225`, `code/p3m/sim.py:365–392` và `code/p3m/ladder.py:195–217`. |
| Cohort và metric | Cùng cell và seed, hai cửa sổ bắt đầu tại anchor trừ 50 ms và kết thúc ở biên chung cộng 100 hoặc 200 ms. Các điểm W200 đo trên toàn cohort này. Mỗi protected frame dùng một ID logic, đạt nếu mọi packet thành phần đạt. ID packet của site B được dịch để tách khỏi site A. Rival nhóm theo `(UE, frame)` riêng trong từng site. Met trên HO lấy số đạt chia số episode. Miss share lấy số trượt chia tổng offered. Rival loss là trung bình ghép cặp của `100 × (L1 đạt − arm đạt) / rival offered`, âm khi rival được lợi. Raw chỉ lưu số đếm và plan, nên kiểm ID theo đường code. `code/p3m/mobility.py:233–271,365–371`, `code/p3m/traffic.py:75–85,210–225`, `code/p3m/coupling.py:194–218,225–238` và `code/runs/ladder.py:63–65,143–162`. |
| Seed và biến thiên | Train 18000 đến 18009, pilot 88100 và 88101, test cấu hình 88000 đến 88019. Raw có 12 chữ ký radio phân biệt trong mỗi cell. Shadow, fading, rival trace và phase, jitter, kích thước frame thay đổi theo seed. A3, RLF và thời điểm HO phụ thuộc trace. Tất cả arm trong cùng episode dùng chung các đầu vào ngoại sinh đã tạo, và có thể tạo lại với cùng seed. Một cấu hình tĩnh biết profile, đường copy và dirty rate cố định nên có thể suy ra progress khi biết copy start, nhưng không thể biết trước mọi thời điểm HO, trạng thái radio và tải từng seed chỉ từ cell. Trong W200, hindsight dùng một cấu hình mỗi cell đạt 517/709, còn chọn riêng theo seed đạt 528/709. `code/p3m/mobility.py:112–158,173–179,223–275`, `code/p3m/migration.py:54–89` và `code/runs/ladder.py:103–138,203–210`. |
| Nguồn của arm | L0 khớp cơ chế giữ edge nguồn mô tả trong `ARMS.md:7`. L1 khớp Cold ở mức freeze, gửi đủ state và phục vụ tại đích. L2 khớp pre-copy reactive giản lược theo đặc tả, với sai khác heuristic nguồn ở N01. L3 khớp cấu trúc nhánh MD Fig. 5 với mô hình vòng copy giản lược ở M07. REF khớp ngưỡng ready và first ghi trong `ARMS.md:19`, còn trigger và chuẩn bị khác S_WAIT_P tại M06. MOSE, ReSync và Clark được đối chiếu bằng bản nguồn cục bộ. |

## B. Lệnh và kết quả kiểm tra

Các lệnh dùng từ `V_ladder/`, ngoại trừ lệnh SHA chạy tại thư mục snapshot.

```bash
python3 -B recount.py > recount.txt
cmp recount.txt <(python3 -B recount.py)
```

PASS. Bản đếm dùng thư viện chuẩn, đọc 7 tệp gzip gồm 18.816 dòng candidate, chọn lại 42 cấu hình train và so với cấu hình raw. Sau đó tính best published từ L0 đến L4 đã tune, kiểm 3.136 so sánh dominance trên hai cửa sổ và đối chiếu 8/8 tổng W200. Chạy lại cho output khớp byte. Raw có cả script đối chiếu độc lập cũ `pilot/rescore_independent.py:118–193` và rescorer dùng lại code runner `code/runs/ladder_rescore.py:10–12`. Bản đếm của job này được viết riêng, chỉ sử dụng candidate outcome đã lưu. Các lịch đã tỉa không có packet trace riêng trong raw.

```bash
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
export R1A_M10_INPUTS=/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_math
export PYTHONPATH=../ladder_v1_pilot/code
ladder_python="$R1A_M10_INPUTS/M10_v23/.venv/bin/python3"
"$ladder_python" -B -m pytest -q -p no:cacheprovider ../ladder_v1_pilot/tests/test_ladder.py -k 'not unpruned and not against_itself'
(
    ulimit -t 14
    exec "$ladder_python" -B -m pytest -q -p no:cacheprovider ../ladder_v1_pilot/tests/test_ladder.py
)
(
    ulimit -t 6
    exec "$ladder_python" -B -m pytest -q -p no:cacheprovider ../ladder_v1_pilot/tests/test_ladder.py -k against_itself
)
```

PASS cho 10 test nhẹ và test đối chiếu no cutover với chính nó. Lượt chạy đủ file có trần CPU 14 giây và kết thúc với mã 137, nên kiểm thử vét cạn menu trong snapshot chưa hoàn tất ở lượt kiểm này. Log lịch sử của tác giả snapshot ghi 86 test đã pass. SHA của snapshot code khớp khi chạy `sha256sum -c --quiet gcp/code.sha256` trong `../ladder_v1_pilot/`.

Dùng `"$ladder_python" -B -` với cùng môi trường để chạy probe nhỏ. Probe thứ nhất sàng các hold theo bước 20 ms và các commit theo bước 5 ms bằng cận solo, sau đó chấm slot các ứng viên có thể cải thiện. Probe xác nhận lại dưới đây chỉ cần một lần chấm slot. Mốc commit sớm 60 ms không có trong menu. Điểm đã lưu là 62/71 ở W100 và 71/80 ở W200.

```python
from p3m.coupling import Evaluation
from p3m.ladder import GRIDS, arm_plan, cell_for, oracle_menu

evaluation = Evaluation(cell_for("sim100", "uma", 3, 90, 15, 10), 88100, "slot")
episode = evaluation.ep
plan = episode.plan(episode.anchor, min(episode.anchor, episode.hint),
                    episode.anchor - 120, "oracle_off_grid_probe")
key = evaluation.score_key(plan)
assert key not in {evaluation.score_key(candidate) for _, candidate in oracle_menu(episode)}
assert key not in {evaluation.score_key(arm_plan(episode, arm, knobs))
                   for arm, grid in GRIDS.items() for knobs in grid}
assert [(row.met, row.offered) for row in evaluation.score(plan)] == [(63, 71), (72, 80)]
```

Trong probe thứ hai đã đọc nhãn seed bằng `default_rng(seed + 103001).random()` và ép `hint_correct=False` trên cùng episode CarMap 5,40 MB để xem `arm_plan` ghi byte sai đích của L4 và REF. Kiểm logic fallback có byte thực theo model. Đánh giá pilot và tập test cấu hình vẫn thiếu mẫu sai đích tự nhiên. Decision run toàn lưới chưa chạy.

## C. Số đếm từ raw

Miền chính có 5 cell tại 1 Gb/s, 2 seed pilot mỗi cell và 10 HO. W200 gồm 709 protected frame và 1.416 rival frame. W100 gồm 630 protected frame và 1.264 rival frame. Hai cell sensitivity tách riêng và có 334 offered W200. Số liệu là mô tả pilot với 2 seed chung, chưa ước lượng độ tin cậy ngoài mẫu.

| Arm | W200 đạt trên 709 | Frame đạt mỗi HO ở W200 | Miss W200 | Rival loss W200 (điểm %) | W100 đạt trên 630 |
|---|---:|---:|---:|---:|---:|
| L0 | 346 | 34,6 | 51,20% | −0,691 | 316 |
| L1 | 458 | 45,8 | 35,40% | 0,000 | 407 |
| L2 | 472 | 47,2 | 33,43% | 0,000 | 421 |
| L3 | 469 | 46,9 | 33,85% | 0,000 | 418 |
| L4 | 508 | 50,8 | 28,35% | 0,000 | 457 |
| REF | 475 | 47,5 | 33,00% | 0,173 | 424 |
| Best published hồi cứu | 510 | 51,0 | 28,07% | 0,000 | 462 |
| Oracle trên menu đã lưu | 528 | 52,8 | 25,53% | −0,008 | 478 |

## D. Tệp kết quả

- [FINDINGS.md](FINDINGS.md) ghi severity, vị trí mã và nguồn, bằng chứng, ảnh hưởng và đề xuất sửa cho từng phát hiện.
- [recount.py](recount.py) là mã đếm độc lập. [recount.txt](recount.txt) lưu số đếm mỗi cell, hai panel, hai cửa sổ và các kiểm tra raw.
- [grid.csv](../ladder_v1_pilot/pilot/replay/grid.csv) là cấu hình của pilot đã kiểm. [Raw pilot](../ladder_v1_pilot/pilot/replay/raw/) chứa bảy tệp JSONL gzip. [tests_delivery.log](../ladder_v1_pilot/pilot/tests_delivery.log) là log test có sẵn của snapshot.
- Lượt review ghi kết quả lệnh trong báo cáo và `recount.txt`. Không tạo log riêng, CSV/JSON mới hoặc biểu đồ.

## E. Kết luận trước decision run

**TỆ cho quyết định dựa trên benchmark hiện tại.** Tái lập được tổng pilot và dominance trong menu. Một lịch off-grid khả thi vượt oracle đã lưu 1 frame ở mỗi cửa sổ của cùng episode. Với riêng lịch đó, cận dưới đã quan sát của tổng oracle W200 là 529/709. Giá trị cực đại trên toàn miền khả thi còn mở.

Trước decision run cần khóa tập hành động và độ phân giải oracle hoặc báo cận trên. Thiết kế lại mẫu hint để có ca đúng, sai và trễ, ghi lead theo HO thực và xác nhận seed mới. Cân ngân sách tune, chạy đúng biến thể S_WAIT_P, đối chứng L4 trên cùng copy path và mô hình hóa hay xác nhận tài nguyên inter-edge. Hiệu chuẩn chi phí từng vòng L3 hoặc giới hạn diễn giải theo mô hình aggregate. Sau các sửa đổi, chạy lại pilot nhỏ để kiểm cohort, chi phí, dominance và chấm độc lập trước khi dùng kết quả toàn lưới.
