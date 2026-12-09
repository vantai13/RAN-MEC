**Người thực hiện** Codex (job M2_FRUGAL, khám phá theo brief do Claude soạn). Tác giả chưa đọc.

# M2 FRUGAL

Doan Van Tai phụ trách nghiên cứu. Ngày 09/12/2026.

## Tiền đề từ raw pilot v5b

Ladder v5b có 7 cell với 70 HO train từ seed 18000–18009 và 14 HO pilot từ seed 88100–88101. CarMap chính đóng góp 30 HO train và 6 HO pilot. Mỗi HO có hai nhánh phản thực, chấm trên cùng cohort W100 và W200. Trung bình kỳ vọng dùng xác suất đúng theo Fig. 9 của từng cell. Pilot có trọng số 0,924 cho miscellaneous và 0,929 cho driving. Các cell hint sweep mới còn có lớp train với trọng số 0,977. Một HO được tính một lần sau khi cộng hai nhánh theo trọng số. [Manifest và trọng số](code/p3m/ladder.py#L20) · [Raw v5b](../../ladder/pilot_v5b/replay/raw/) · [Kiểm SHA-256](results/saved_raw_sha256.log)

T chọn cấu hình của từng arm L0 đến L5 và danh tính arm thắng trên W200 train, với thứ tự phá hòa là rival frames rồi thứ tự lưới. Mỗi fold LOSO dùng 9 seed để chọn và 1 seed để chấm. Hai seed pilot dùng lựa chọn từ đủ 10 seed train. Với mỗi mức phạt λ, mỗi arm, Tλ và M2 đều tối ưu cùng số frame W200 trừ λ nhân inter-edge MB. Báo cả T cố định ở λ = 0 và Tλ đã tune lại. Bộ 192 cấu hình xếp hạng gồm L0 đến L5, L1-ew và REF. Frontier ba trục ghi từng cấu hình và vị trí T theo đúng cell, tập seed và cửa sổ. Hàng tĩnh chọn trên train W200 được chiếu sang W100. Lượt chọn riêng theo W100 là phân tích tiền đề. Hàng hồi cứu chọn cấu hình từ điểm trên chính tập được mô tả. [Luật và đơn vị](code/runs/frugal_score.py#L138) · [CSV frontier](results/v2_saved_pilot/frontier.csv) · [PDF 14 trang](results/v2_saved_pilot/frontier.pdf) · [CSV parity](results/v2_saved_pilot/parity.csv)

### CarMap chính

Mỗi cặp số ε bên dưới là mức tiết kiệm theo MB/HO và % inter-edge MB của T. Δ là chênh số frame đúng hạn mỗi HO so với T. Trên train CV gồm 30 HO, T đạt 51,249 frame/HO ở W100 và 57,083 ở W200, với 4,969 MB/HO. Trên pilot gồm 6 HO, T đạt 44,555 và 49,721 frame/HO, với 4,986 MB/HO.

| Tập chấm | W | Luật chọn | ε = 0, MB / % / Δ | ε = 0,5, MB / % / Δ |
|---|---:|---|---:|---:|
| Train CV | 100 và 200 | Chọn theo train | 0,020 / 0,408 / −0,031 | 0,203 / 4,085 / −0,636 |
| Train CV | 100 và 200 | Hồi cứu | 0 / 0 / 0 | 0,205 / 4,118 / −0,031 |
| Pilot | 100 và 200 | Chọn theo train | 0 / 0 / 0 | 0,205 / 4,105 / −0,154 |
| Pilot | 100 | Hồi cứu | 1,743 / 34,952 / +0,851 | 1,743 / 34,952 / +0,851 |
| Pilot | 200 | Hồi cứu | 0,815 / 16,347 / +0,793 | 1,003 / 20,120 / +0,638 |

Phần tiết kiệm tĩnh có thể chuyển sang tập chấm còn dưới 10% của T trong CarMap chính. Trên train CV, giới hạn 0,5 frame dùng lúc chọn cấu hình đã thành mất 0,636 frame/HO khi chấm fold giữ ngoài. Trên pilot, mất 0,154 frame/HO và giảm 4,105% MB. Kết quả hồi cứu trên 6 HO cho thấy tồn tại tổ hợp tốt hơn trong mẫu nhỏ này. Với tuning đối xứng, chẳng hạn λ = 2 trên W200 train CV, Tλ mất 0,371 frame/HO và giảm 6,706% MB, còn trên pilot Tλ mất 0,619 frame/HO và giảm 7,791% MB. [Đường đánh đổi trên các fold và pilot](results/v2_saved_pilot/summary.csv)

## M2 và phép kiểm cơ chế

M2 dùng 8 cặp A3/TTT chung nhân 3 ngưỡng từ offset và hysteresis 1 dB của ladder. Margin tại hint là bản mẫu L3 khả dụng gần nhất của chênh RSRP neighbor và serving, trừ offset và hysteresis. Ba biến thể mở gate khi margin lớn hơn −1 dB, 0 dB hoặc +1 dB. Ngưỡng −1 dB yêu cầu vượt offset, ngưỡng 0 dB yêu cầu đạt bất đẳng thức A3, ngưỡng +1 dB cần thêm đúng một hysteresis. Lúc có hint, chọn L4 nếu qua gate và L1 nếu không qua gate. Khi chưa có hint tại HO, chạy L1. Danh tính nhánh chỉ ảnh hưởng cách tiếp tục của L4 tại HO. Tất cả state transfers, payload forwarding, thứ tự phục vụ link và chi phí theo họ lấy từ các arm có sẵn. [Gate và thông tin đầu vào](code/p3m/frugal.py#L10) · [Mục hiệu chuẩn](../../ladder/CALIBRATION.md) · [Shared link](code/p3m/ladder_link.py#L54)

Hint của ladder là đầu vào ngoại sinh, dựng bằng mốc A3/TTT yêu cầu trừ lead danh định. Tín hiệu gate dùng mẫu sẵn có tại mốc này và cùng lựa chọn trên hai nhánh. Độ chính xác hint cố định theo cell, áp như nhau cho các lần gate mở và đóng. Thí nghiệm kiểm giá trị của việc bỏ sync theo trạng thái radio với đầu vào hint này. Nó chưa xác thực bộ sinh hint theo thời gian thực hay khả năng dự đoán hint sai. [Mốc hint của ladder](code/p3m/ladder.py#L140) · [Lịch radio](code/p3m/mobility.py#L110)

Cơ chế dự đoán bỏ sync sẽ cắt đúng lượng state đã gửi tới đích sai của L4 cùng radio ở nhánh sai, đồng thời giữ đường Cold và blocking ở nhánh này. Ở W200, λ = 0 trên CarMap chính, gate đóng 15/30 HO train CV và 4/6 HO pilot. Trên các HO đóng gate, tổng byte sai tránh được là 49,2 MB và 13,2 MB tương ứng. Tổng frame mất ở nhánh đúng là 77 và 17. Nhánh sai đổi 0 frame và 0 ms blocking ở hai tập. Đây là tổng theo từng nhánh trước khi áp trọng số. Trên train, giữ L4 chạy với chính radio của M2 đạt 55,390 frame/HO, rồi gate đưa điểm xuống 53,012. T dùng menu radio rộng hơn đạt 57,083. Tách hai bước này cho thấy phần mất frame do gate còn hiện diện khi khóa radio. [Điểm cùng radio](results/v2_saved_pilot/summary.csv) · [Đo trên từng HO](results/v2_saved_pilot/mechanism.csv) · [Tổng phép kiểm](results/v2_saved_pilot/mechanism_summary.csv)

| CarMap chính W200, λ = 0 | HO | Frame/HO | MB/HO | Wrong MB/HO | Blocking ms/HO | Rival frame/HO |
|---|---:|---:|---:|---:|---:|---:|
| Train CV T | 30 | 57,083 | 4,969 | 0,282 | 42,506 | 143,533 |
| Train CV M2 | 30 | 53,012 | 4,619 | 0,161 | 81,836 | 143,298 |
| Pilot T | 6 | 49,721 | 4,986 | 0,282 | 42,506 | 146,167 |
| Pilot M2 | 6 | 45,966 | 4,502 | 0,118 | 94,843 | 145,667 |
| Pilot oracle copy | 6 | 51,631 | 3,620 | 0 | 14,028 | 146,000 |
| Pilot oracle mở rộng | 6 | 51,631 | 3,620 | 0 | 14,028 | 146,000 |

CarMap chính W200 có 2.204 frame offered và 4.408 rival frame offered trên 30 HO train CV. Pilot tương ứng có 441 và 879 trên 6 HO. Wrong MB trong bảng là MB kỳ vọng mỗi HO sau khi nhân xác suất nhánh sai. Blocking dùng trung bình trên mọi HO, với L0 đóng góp 0 ms. Cột `blocking_ms_migrating_only` giữ trung bình điều kiện của ladder. Service freeze và early freeze có cột riêng. Cùng một HO trong từng cell và seed giữ nguyên số offered giữa các arm. [CSV các arm và cửa sổ](results/v2_saved_pilot/cell_scores.csv) · [Cách hạch toán](code/runs/ladder.py#L94) · [CSV oracle ghép cặp](results/v2_saved_pilot/oracle_summary.csv)

M2 chọn đúng một plan L1 hoặc L4 cùng radio trên mỗi episode và nhánh. Hai plan đều có trong action set của copy oracle. Replay đã so 1.344 lượt M2 với điểm khả thi và cận của mỗi oracle trên 56 tọa độ episode, nhánh, cửa sổ của pilot. T có thể chọn L5 nên cột tham chiếu chung cho T và M2 là oracle mở rộng. CarMap chính W200 pilot có cận 52,143 frame/HO. M2 kém điểm khả thi của oracle 5,666 frame/HO trong khi T kém 1,910 frame/HO. [Chứng chỉ và phép đối chiếu](results/v2_saved_pilot/audit.json) · [Cận và từng cặp](results/v2_saved_pilot/oracle_pairs.csv)

## Thí nghiệm GCP

Thiết kế chọn 24 cell CarMap chính và 16 cell sensitivity từ lưới. Khởi đầu bằng các vị trí trong manifest pilot, rồi ưu tiên phủ mức factor còn thiếu và số cặp mức còn thiếu. Việc chọn cell dùng cấu hình gốc và không dùng điểm trên tập chấm. CarMap chính phủ 23 mức đơn và 235/235 cặp mức khả thi. Sensitivity phủ 42 mức đơn và 408/477 cặp mức. Bốn cell oracle gồm ba cell CarMap chính gốc của pilot và một cell radio stress. Mỗi cell có 10 seed train 18000–18009 và 10 seed explore 58000–58009. [Cấu hình](config/design.csv) · [Coverage và seed](config/design.json) · [Mã chọn cell](code/runs/frugal_run.py#L28)

Bản chạy trên `dt4n-gcp2` đo ba cell trước, gồm CarMap 5,4 MB, SimApp 100% và radio stress. Chạy tiếp tối đa 14 workers sau phép đo thời gian. Cấu hình và SHA-256 được kiểm trên VM trước lượt chạy. [Pipeline](scripts/run_vm.sh) · [Log tiến độ](results/gcp2_progress.log)

## Lệnh đã dùng ở lượt raw

```bash
export R1A_M10_INPUTS="$(realpath ../../../2026-12-08_p3_math)"
export PYTHONPATH=code OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
m2_python="$R1A_M10_INPUTS/M10_v23/.venv/bin/python3"
nice -n 10 "$m2_python" -B -m runs.frugal_run design config
nice -n 10 "$m2_python" -B -m runs.frugal_score ../../ladder/pilot_v5b/replay/raw results/v2_saved_pilot --split pilot --frozen-lambda 0
nice -n 10 "$m2_python" -B -m pytest -q -p no:cacheprovider tests/test_ladder.py
nice -n 10 "$m2_python" -B -m pytest -q -p no:cacheprovider tests/test_ladder_fix4.py tests/test_resync_slot.py tests/test_frugal.py
nice -n 10 python3 -B scripts/report_stats.py results/v2_saved_pilot --penalty 0
MPLCONFIGDIR="$PWD/results/mpl_cache" OPENBLAS_NUM_THREADS=1 nice -n 10 python3 -B scripts/plot_premise.py results/v2_saved_pilot/frontier.csv results/v2_saved_pilot/frontier.pdf
```

Hai lượt pytest local đạt 33/33 và 31/31. Các test hồi quy giữ fixture seed pilot vốn có, gồm witness oracle SimApp 88100. Điểm và frontier pilot trong báo cáo lấy từ raw v5b. Lượt chạy shell Python mặc định gặp thiếu PyYAML, đã dùng venv M10 và chạy lại. Review độc lập trước bản cập nhật cờ Pareto khớp 1.008 lựa chọn, 3.360 điểm theo λ, 168 hàng parity và 5.376 hàng cơ chế. Reviewer phát hiện hai cờ ở wrong MB SimApp đảo tại mức sai số dấu phẩy động. Scorer phiên bản dùng trong báo cáo lượng tử hóa so sánh Pareto ở 10 chữ số thập phân và giữ các metric nguyên trong CSV. [Log ladder](results/pytest_ladder.log) · [Log link, ReSync và gate](results/pytest_link_resync_frugal.log) · [Log thiếu PyYAML](results/saved_train.log) · [Log chấm raw](results/v2_saved_pilot.log) · [Bộ chấm Pareto](code/runs/frugal_score.py#L233)
