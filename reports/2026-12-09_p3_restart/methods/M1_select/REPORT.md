**Người thực hiện** Codex (job M1_SELECT, khám phá theo brief do Claude soạn). Tác giả chưa đọc.

# M1_SELECT · Chọn cơ chế di trú tại mỗi handover

Doan Van Tai phụ trách nghiên cứu. Mục tiêu là kiểm liệu một bộ chọn dùng thông tin tại thời điểm có hint hoặc HO có thu được khoảng lợi ích của chọn theo episode khi đã cố định radio. Thử thêm chế độ chuyển giữa cell để định lượng chi phí mất dữ liệu tuning tại cell đích.

## Thiết kế

Dữ liệu pilot v5b có bảy cell. CarMap chính gồm ba profile 2,3 MB, 4,3 MB và 5,4 MB. CarMap sensitivity gồm link 10 Gb/s và radio stress. Hai cell còn lại là EMP 0,46 MB và SimApp 100%. Mỗi HO được chấm một lần theo cặp nhánh đúng và sai. Hai nhánh có cùng cohort và cùng cấu hình được chọn. Kỳ vọng dùng trọng số Fig. 9 theo lớp driving 929/1.000 và miscellaneous 924/1.000. Lớp train 977/1.000 có trong bộ chấm nhưng không xuất hiện ở bảy cell này. Tính frame đến hạn trên một HO. W200 là mục tiêu chọn và W100 dùng cùng policy khi chấm. Các dòng E hồi cứu tối ưu kỳ vọng riêng theo cửa sổ. MB là 10^6 byte xuyên edge, gồm state, replay input, payload và FIFO theo ladder. Blocking là thời gian từ HO tới lúc state sẵn sàng. Khi không di trú, đóng góp blocking trên mỗi HO là 0. CSV ghi thêm trung bình có điều kiện trên khối lượng HO có di trú. [Hiệu chuẩn](../../ladder/CALIBRATION.md) · [Lưới cell](artifacts/pilot_grid.csv) · [Bộ tính điểm v5b](code/runs/ladder.py#L94)

T xếp toàn bộ 144 cấu hình công bố L0–L5 theo tổng protected W200 kỳ vọng, tiếp đến rival W200 kỳ vọng và thứ tự grid. Mỗi fold train giữ lại đúng một seed trong 18000–18009. Fit trên cả 10 seed khi chấm pilot 88100–88101 và explore. Cặp r của T giữ nguyên trong episode. Ở mỗi r, S_r dùng mục tiêu W200 trên tập fit và E_r dùng hai điểm nhánh của episode để tối đa kỳ vọng tại cửa sổ đang chấm. S_best và E_best dùng r tối đa tổng E_r W200 trên tập fit. S_static_pair và E_static_pair dùng r của S tốt nhất trên tập fit. S_r_hindsight và S_best_hindsight ghi thêm cấu hình tĩnh hồi cứu, chung theo cell và radio trong tập được chấm. [Chọn radio](code/m1_selectors.py#L44) · [Các dòng chấm](code/m1_run.py#L220)

Tám cặp radio chung có 16 cấu hình mang cùng nhãn cặp trong miền xếp hạng, gồm 12 cấu hình công bố. Hai REF first và REF anchor timer đổi lịch HO nên menu cố định giữ 14 cấu hình. Mười sáu cặp còn lại có bốn cấu hình tại mỗi cặp, gồm ba cấu hình công bố. Menu cố định có tổng 176/192 cấu hình. Khi đọc raw, code kiểm các mốc HO, resume, RLF và target outage cho từng cấu hình đủ điều kiện theo cả hai nhánh. Đồng hồ quyết định là clock L0 của cặp radio. Khi có hint, chỉ đọc snapshot cùng thời điểm hint. Khi hint chưa đến lúc HO, lấy snapshot tại HO nếu có và biết cờ RLF lúc đó. Lead thực, RLF tương lai và snapshot đến sau mốc quyết định chỉ phục vụ audit. Raw v5b theo dõi hai site radio. Các trường target RSRP và SINR ở đây là số đo neighbor site 1 đã biết trước của mô hình. Tích hợp nhiều neighbor cần xác định phép đo tương ứng tại mốc quyết định. [Action set](code/m1_data.py#L24) · [Đồng hồ và kiểm timeline](code/m1_data.py#L52) · [Số cấu hình từng cặp](artifacts/pilot_v5b_frozen/menu_counts.csv)

O là điểm khả thi của oracle mở rộng, lấy hợp oracle copy và 24 cấu hình L5 trong mỗi nhánh và cửa sổ. Cận trên ghi riêng. O_copy bị giới hạn trong miền copy nên có thể thấp hơn L5. Trên pilot mỗi điểm trong menu được kiểm với O hoặc O_copy theo đúng miền của từng oracle. E_r chỉ là trần hồi cứu cho mục tiêu có trọng số khi giữ r và chọn một plan cho cả hai nhánh. Explore dùng lại menu và chỉ chấm arm đã có trong ladder. [Định nghĩa oracle](../../ladder/ARMS.md) · [Kiểm cận](code/m1_data.py#L150)

## Các phương pháp

Luật một biến chia theo median train của A3 margin, serving SINR hoặc target SINR trừ serving SINR. Hai ngưỡng support là 2 hoặc 3 seed mỗi phía. kNN dùng tập đặc trưng nhỏ hoặc đầy đủ, k bằng 1, 3 hoặc 5. Ridge dự báo lợi thế so với T theo cùng hai tập biến và α bằng 1, 10 hoặc 100. Đặc trưng số được chuẩn hóa theo phần fit, cùng cờ thiếu nếu tập fit có cả giá trị quan sát và giá trị thiếu. Ba họ chọn hyperparameter bằng nested leave-one-seed-out. Một rule guard bổ sung thử ba láng giềng, chỉ đổi khỏi S_r nếu có ít nhất hai lợi thế dương trong ba ca và không có ca âm. Tổng 19 cấu hình within-cell và 5 cấu hình transfer. Thứ tự đồng hạng của selector giữ T khi T nằm trong các lựa chọn có điểm protected cao nhất. [Các cấu hình và tie-break](code/m1_selectors.py#L15)

LOCO giữ cell đích ngoài tập train. LORO giữ cả region của cell đích ngoài tập train. Với điểm train CV, thi hành thêm cùng một held-out seed ở tất cả source cell để tránh tận dụng cùng đường radio. Pilot và explore fit đủ 10 seed của source. So sánh với T có dữ liệu train của target, cấu hình global tĩnh tốt nhất trên source và T của source gần nhất. Thử prior tĩnh ba source gần nhất, kNN k=5, trộn nửa điểm kNN với prior, ghép các source cùng bandwidth, rivals, interruption, và giới hạn đổi quyết định global theo đồng thuận của ít nhất hai source. Các phép chuyển chỉ chọn radio từ nguồn trước khi đọc feature của episode đích. Đồng hạng ưu tiên cấu hình tham chiếu đã cố định từ source. [Chuyển giữa cell](code/m1_selectors.py#L157) · [Các source từng fold](artifacts/pilot_v5b_frozen/transfer_sources.csv)

## Kết quả sẵn có từ pilot

H_SPLIT v5b ghi E−S khi còn chọn radio theo episode là 5,710 frame trên 6 HO ở W200 CarMap chính. T và O đạt lần lượt 298,328 và 309,787 frame trên 441 offered, cận trên O là 312,858. Với radio của T, E_r đạt 305,646 frame. Chênh lệch E_r−T là 7,318/6 = 1,220 frame/HO pilot và 23,843/30 = 0,795 frame/HO train CV. Hai mức đều vượt 0,3 frame/HO. Nếu so với S tĩnh hồi cứu cùng radio, phần E_r−S_r_hindsight trên pilot là 4,634/6 = 0,772 frame/HO. Radio chọn theo E trên train cho cùng điểm đánh giá trên các cell đã đo. [H_SPLIT v5b](../../ladder/pilot_v5b/h_split/decomposition.csv) · [Đối chiếu raw](logs/audit_pilot_frozen.log)

E_r ở W200 CarMap chính chọn L0 6/30, L1 2/30 và L4 22/30 trên train CV. Trên pilot chọn L0 2/6 và L4 4/6. E_r ở sensitivity chọn L0 4/40, L1-ew 10/40, L4 10/40 và L5 16/40 trên train CV. Trên pilot chọn L0 1/8, L1-ew 2/8, L4 2/8 và L5 3/8. Đồng hạng xử lý theo protected, rival và thứ tự grid. CSV lưu mọi cơ chế đồng hạng protected từng episode. [Lựa chọn E từng HO](artifacts/pilot_v5b_frozen/e_winners.csv) · [Tổng hợp theo arm](artifacts/pilot_v5b_frozen/e_winner_counts.csv)

Cả ba selector trong lượt đầu chọn cùng điểm với S_r trên 14 HO pilot. Phần tăng duy nhất là EMP 0,46 MB. Chọn L1-ew dùng đường BlockingSync trực tiếp. Với hai pilot seed, nhánh đúng vẫn blocking 22 ms và không đổi số frame. Nhánh sai tránh cold fallback 73 ms, giảm blocking 51 ms mỗi HO và cứu lần lượt 3 và 2 frame, tương ứng 5/2 frame/HO sai và 0,355/2 frame/HO kỳ vọng. L1-ew gửi 0,460–0,550 MB, còn L4 gửi 0,916–1,010 MB trong các nhánh đó. Cùng một cấu hình L1-ew thắng tĩnh S_r và được cả hai bucket của rule chọn. EMP thuộc sensitivity vì hiệu chuẩn đạt 1/6 điểm. [So sánh từng nhánh](artifacts/pilot_v5b_frozen/episodes.csv) · [Hiệu chuẩn EMP](../../ladder/CALIBRATION.md)

Giả thuyết radio được kiểm bằng dấu target SINR trừ serving SINR tại hint. Nếu lợi thế radio đích báo trước lợi ích chuẩn bị di trú, nhóm trên median train theo cell phải có lợi thế L4−L0 cao hơn. Ở CarMap chính, nhóm cao đạt 208,720/15 = 13,915 frame/HO, nhóm thấp 282,759/15 = 18,851 trên train CV. Pilot cho 16,114/4 = 4,029 và 8,214/2 = 4,107. Kiểm này chưa ủng hộ dấu dự đoán. Với kNN, seed 18007 CarMap 4,3 MB dùng L0 thay L4 và mất 29 frame đúng, 21 frame sai. Một HO chiếm toàn bộ khoản −28,392 frame trên 30 HO của kNN trong CarMap chính. Ridge ở seed 18008 CarMap 5,4 MB dùng L2 hai vòng, blocking 366 ms ở cả hai nhánh. T dùng L4 với 61,5 ms đúng và 160,5 ms sai. Ridge mất 7 frame đúng và thêm 2 frame sai, thành −6,361 frame kỳ vọng. Guard bỏ các khoản lỗ đó trên train và giữ điểm đúng bằng S_r. [Kiểm đặc trưng và hậu quả](artifacts/pilot_v5b_frozen/mechanism.csv) · [Điểm episode](artifacts/pilot_v5b_frozen/episodes.csv)

## Trạng thái chạy

Python 3.14.5 trong venv M10. Chấm raw và test cục bộ với `nice -n 10`. Pytest chạy 8 test trong 1,05 s, gồm mốc quyết định, RLF, dữ liệu trước crop, tie-break, support, menu và một smoke trên seed train. Đối chiếu riêng dùng Python chuẩn đọc JSONL và CSV, không nhập scorer M1. Khớp 1.008 lựa chọn T, 336 điểm mỗi dòng S_r, S_best, E_r, E_best, 62.496 trường điểm và chi phí, 36.036 trường tổng hợp và 168 trường T/O với H_SPLIT trên train và pilot đã lưu. [Pytest](logs/pytest.log) · [Audit](logs/audit_pilot_frozen.log) · [SHA-256 đầu vào](artifacts/input.sha256)

## Explore 58000–58019

Chạy lại bảy cell v5b trên dt4n-gcp2, 20 seed mỗi cell, tối đa 4 worker. Mỗi seed chấm đầy đủ 192 cấu hình xếp hạng, hai nhánh và hai cửa sổ. Chấm 140/140 HO explore, gồm 60 CarMap chính và 80 sensitivity. Dùng fit cố định từ 18000–18009 và không chọn lại theo điểm explore. 70/70 tệp nén khớp SHA-256 của VM. Runtime wall 938,63 s. Lần replay đầu trả mã 1 khi truyền tuple của hai cửa sổ thay vì phần tử baseline tương ứng. Đã sửa chỉ số và giữ riêng log lỗi. Lần replay hoàn chỉnh trả mã 0. [Lỗi lần đầu](logs/gcp_explore_attempt1.log) · [Replay hoàn chỉnh](logs/explore_v2.log) · [Checksum](artifacts/explore_v2_raw/SHA256SUMS)

### Tiền đề E_r−T theo cell

Mỗi ô ghi frame tăng trên số HO tại W200 có trọng số. E_best và E_static_pair cho đúng điểm của E_r trong cả ba split này. CSV lưu lựa chọn hồi cứu và các đồng hạng cho từng cặp. [Chênh lệch theo cell](artifacts/results/differences.csv) · [Cấu hình thắng từng episode](artifacts/results/e_winners.csv)

| Cell hoặc miền | Train CV | Pilot | Explore |
|---|---:|---:|---:|
| CarMap link 10 Gb/s | +9,343/10 | +0,639/2 | +11,112/20 |
| CarMap 2,3 MB | 0,000/10 | 0,000/2 | 0,000/20 |
| CarMap 4,3 MB | +5,216/10 | +3,608/2 | +6,900/20 |
| CarMap 5,4 MB | +18,627/10 | +3,710/2 | +34,461/20 |
| EMP 0,46 MB | +1,633/10 | +0,355/2 | +3,272/20 |
| SimApp 100% | 0,000/10 | 0,000/2 | 0,000/20 |
| CarMap radio stress | 0,000/10 | 0,000/2 | +0,929/20 |
| CarMap chính | +23,843/30 | +7,318/6 | +41,361/60 |
| Sensitivity | +10,976/40 | +0,994/8 | +15,313/80 |
| Toàn bộ | +34,819/70 | +8,312/14 | +56,674/140 |

CarMap chính explore còn +0,689 frame/HO hồi cứu, khoảng t 95% theo 20 block seed [0,305, 1,074]. HO có khoảng tăng là 13/60. Khoảng t dùng trung bình chênh lệch theo mỗi seed trên cùng tập cell, điều kiện trên fit đã chọn. Khoảng này không bao phủ biến thiên do thay bộ cell.

### Điểm W100 và W200

Bảng ghi frame/HO trên CarMap chính. Số offered dùng chung trong mỗi dòng của mỗi nhánh. O là oracle mở rộng khả thi, chỉ có ở pilot. Bảng đủ theo cell, region, cửa sổ, nhánh và phương pháp nằm trong CSV. [Điểm đầy đủ](artifacts/results/scores.csv) · [Điểm và chi phí hai nhánh của từng HO](artifacts/results/episodes.csv)

| Split | W | Nhánh | HO | Offered | T | S_r | E_r | Luật | O |
|---|---:|---|---:|---:|---:|---:|---:|---:|---:|
| train | 100 | Kỳ vọng | 30 | 1966 | 51,249 | 51,249 | 52,044 | 51,249 | ∅ |
| train | 100 | Đúng | 30 | 1966 | 51,700 | 51,700 | 52,367 | 51,700 | ∅ |
| train | 100 | Sai | 30 | 1966 | 45,500 | 45,500 | 47,933 | 45,500 | ∅ |
| train | 200 | Kỳ vọng | 30 | 2204 | 57,083 | 57,083 | 57,877 | 57,083 | ∅ |
| train | 200 | Đúng | 30 | 2204 | 57,533 | 57,533 | 58,200 | 57,533 | ∅ |
| train | 200 | Sai | 30 | 2204 | 51,333 | 51,333 | 53,767 | 51,333 | ∅ |
| pilot | 100 | Kỳ vọng | 6 | 392 | 44,555 | 44,555 | 45,774 | 44,555 | 46,465 |
| pilot | 100 | Đúng | 6 | 392 | 45,000 | 45,000 | 46,000 | 45,000 | 46,500 |
| pilot | 100 | Sai | 6 | 392 | 38,833 | 38,833 | 42,833 | 38,833 | 46,000 |
| pilot | 200 | Kỳ vọng | 6 | 441 | 49,721 | 49,721 | 50,941 | 49,721 | 51,631 |
| pilot | 200 | Đúng | 6 | 441 | 50,167 | 50,167 | 51,167 | 50,167 | 51,667 |
| pilot | 200 | Sai | 6 | 441 | 44,000 | 44,000 | 48,000 | 44,000 | 51,167 |
| explore | 100 | Kỳ vọng | 60 | 3927 | 44,329 | 44,329 | 45,062 | 44,329 | ∅ |
| explore | 100 | Đúng | 60 | 3927 | 44,750 | 44,750 | 45,333 | 44,750 | ∅ |
| explore | 100 | Sai | 60 | 3927 | 38,950 | 38,950 | 41,617 | 38,950 | ∅ |
| explore | 200 | Kỳ vọng | 60 | 4408 | 49,696 | 49,696 | 50,385 | 49,696 | ∅ |
| explore | 200 | Đúng | 60 | 4408 | 50,117 | 50,117 | 50,667 | 50,117 | ∅ |
| explore | 200 | Sai | 60 | 4408 | 44,317 | 44,317 | 46,800 | 44,317 | ∅ |

### Các selector trong cell so với T

Đơn vị frame/HO W200 có trọng số. Mỗi ô ghi CarMap chính / toàn bộ. Mẫu số CarMap chính là 30 / 6 / 60 HO lần lượt cho train CV, pilot và explore. Mẫu số toàn bộ là 70 / 14 / 140 HO. Kết quả 19 cấu hình và từng lần đổi cơ chế được lưu kèm. [Biến thể cố định](artifacts/results/variants.csv) · [Hyperparameter trong từng fold](artifacts/results/hyperparameters.csv)

| Selector | Train CV | Pilot | Explore |
|---|---:|---:|---:|
| Luật median | 0,000 / +0,023 | 0,000 / +0,025 | 0,000 / +0,018 |
| kNN | −0,946 / −0,382 | 0,000 / +0,025 | 0,000 / +0,018 |
| Ridge | −0,212 / −0,202 | 0,000 / +0,025 | 0,000 / +0,016 |
| Guard | 0,000 / +0,023 | 0,000 / +0,025 | 0,000 / +0,018 |

Trên explore, cả bốn họ ngang T đều 60/60 HO CarMap chính về protected W200. Luật median trùng S_r trên 140/140 HO. Phần tăng của luật là +2,485/20 frame tại EMP với 17/20 HO thắng. Nhánh đúng cộng 0 frame và nhánh sai cộng +35,000/20 frame. Blocking của EMP giảm từ 25,621 xuống 22,000 ms/HO, inter-edge từ 0,963 xuống 0,507 MB/HO. Kiểm dự đoán theo target SINR trên explore cho 338,896/29 = 11,686 frame/HO ở nhóm cao và 370,851/31 = 11,963 ở nhóm thấp. Dấu dự đoán tiếp tục thiếu hỗ trợ. Tại radio của T, toàn bộ 224/224 HO quyết định tại hint và queue quan sát bằng 0. Đường fallback HO đã qua test tổng hợp. [Dữ liệu cơ chế](artifacts/results/mechanism.csv)

### Chuyển sang cell và region khác

Bảng ghi chênh lệch frame/HO W200 có trọng số trên explore cùng T của từng cell. Theo thứ tự cột, mẫu số là 60 HO CarMap chính và 140 HO toàn bộ. Pilot và train CV của mọi biến thể nằm trong LOG. [Điểm từng protocol](artifacts/results/scores.csv) · [Chênh lệch và khoảng t theo seed](artifacts/results/differences.csv)

| Phương pháp | LOCO CarMap | LOCO toàn bộ | LORO CarMap | LORO toàn bộ |
|---|---:|---:|---:|---:|
| Global tĩnh | +0,132 | −0,089 | +0,132 | −0,089 |
| Nearest-cell | +0,132 | −1,570 | +0,132 | −1,570 |
| Prior tĩnh ba source | +0,132 | −1,682 | +0,132 | −1,238 |
| Transfer kNN | +0,132 | −1,623 | −0,274 | −1,764 |
| Transfer trộn prior | +0,132 | −1,669 | +0,132 | −1,238 |
| Transfer ghép hạ tầng | +0,132 | −1,669 | +0,132 | −1,238 |
| Transfer đồng thuận | +0,132 | −0,334 | +0,132 | −0,235 |

Trên LOCO CarMap, cả năm biến thể chuyển giao cùng global và nearest-cell đạt +0,132 frame/HO so với T, khoảng t 95% [−0,217, 0,481]. Dấu ở train CV và pilot âm. Không có biên tương đương định trước. Global tĩnh trên toàn bộ explore đạt −0,089 với khoảng [−0,247, 0,068]. Ứng viên chuyển giao tốt nhất theo điểm explore, đồng thuận, đạt −0,334 với khoảng [−0,614, −0,055]. Kiểm deployment matching nằm trong năm biến thể đã chạy. Với held-out CarMap 5,4 MB, nearest-cell chọn source 10 Gb/s dù target dùng 1 Gb/s. Thêm matching cho cùng hạ tầng không phục hồi điểm trên toàn bộ bảy cell. [Nguồn mỗi fold](artifacts/results/transfer_sources.csv)

## Tái lập

Từ thư mục job, đặt `M1_PYTHON` tới venv M10. Dùng lệnh đầu trên GCP với raw pilot đã đồng bộ vào `input/` và `R1A_M10_INPUTS=$HOME/p3math`. Chạy các lệnh sau cục bộ với raw đã khớp checksum. Đặt ba biến số thread BLAS/OMP/MKL bằng 1. Với pytest, đặt `PYTHONPATH=code` và `R1A_M10_INPUTS` tới thư mục M10 cục bộ có bộ tham số ladder.

```bash
"$HOME/p3math/M10_v23/.venv/bin/python3" -B code/explore.py --raw-dir input --cells artifacts/pilot_grid.csv --workers 4 --output explore_v2_raw
nice -n 10 "$M1_PYTHON" -B code/m1_run.py --raw-dir ../../ladder/pilot_v5b/replay/raw artifacts/explore_v2_raw --cells artifacts/pilot_grid.csv --frozen-method rule --output artifacts/results
nice -n 10 "$M1_PYTHON" -B tests/audit_scores.py --raw-dir ../../ladder/pilot_v5b/replay/raw artifacts/explore_v2_raw --cells artifacts/pilot_grid.csv --scores-dir artifacts/results --reference ../../ladder/pilot_v5b/h_split/episodes.csv
nice -n 10 "$M1_PYTHON" -B -m pytest -q -p no:cacheprovider tests
```

Mã thoát 0 cho replay, scorer, audit và pytest. Chấm đủ 224 HO và 27.216 dòng nhánh/cửa sổ. Audit chấm lại 2.688 lựa chọn T, 896 dòng của mỗi S_r, S_best, E_r và E_best, 163.296 trường điểm/chi phí, 52.416 trường tổng hợp, 1.680 phép kiểm O mở rộng, 4.480 phép kiểm giới hạn selector và 448 danh sách source. Audit là một script riêng do cùng phiên thực hiện. Rà của agent khác và kiểm cuối của Claude chưa có. [Replay](logs/explore_v2.log) · [Scorer](logs/score_all.log) · [Audit](logs/audit_all.log) · [Pytest](logs/pytest_final.log) · [Raw explore](artifacts/explore_v2_raw/)

## Kết luận và đường mở rộng

Đánh giá TỆ cho mục tiêu tăng protected frame bằng chọn cơ chế nhân quả theo episode trên CarMap chính. Tập cố định radio vẫn có dư địa W200, tập trung ở hai cell state 4,3 và 5,4 MB. Quan sát tại hint chưa phân biệt được các episode có lợi và có hại khi đổi arm. Lợi ích thực đo ở EMP tái lập bằng một arm tĩnh cùng radio. Đối với giảm nhu cầu tune, số liệu CarMap explore hỗ trợ tiếp tục đánh giá global tĩnh như đối chứng, với độ bất định theo seed và bằng chứng yếu khi chuyển ra sensitivity.

Freeze để tái lập là luật median A3 margin với support 2 ở cả bảy cell, theo quy tắc chọn hyperparameter trên train. Khi có raw train của 324 cell CarMap chính, chương trình nhận trực tiếp thư mục raw và manifest. Cần đo phân bố E_r−T và lợi thế thật khi đổi lựa chọn trên nhiều cell cùng dải cấu hình, cùng baseline global. LOCO phù hợp panel CarMap 324 cell. LORO theo region của ladder cần thêm vùng. Tín hiệu có thể cải thiện nếu lịch sử radio nhân quả hoặc backlog RAN tại hint dự báo được hậu quả của giữ nguồn và chuẩn bị di trú trên nhiều seed. Các đặc trưng đó chưa được kiểm ở đây. [Định nghĩa freeze](FREEZE.md) · [Danh sách biến thể](LOG.md)
