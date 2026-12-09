**Người thực hiện** Doan Van Tai.

Codex triển khai và tổng hợp theo brief R1B do Claude soạn. Claude khởi động lại premise sau khi lượt đầu hết quota. Tác giả chưa đọc bản báo cáo này.

## Mục tiêu

Đo lượng frame XR đúng deadline ứng dụng có thể giữ lại khi edge truyền ngân sách còn lại cho gNB, khi edge bỏ sớm frame thiếu ngân sách, hoặc khi G6 mở hold sớm. Một frame đạt nếu tất cả PDU đến UE không muộn hơn `release + B_app − 1`. Loss là số frame đạt trong nhánh control trừ số frame đạt khi cutover, trên cùng seed và danh sách frame phát trong 100 hoặc 200 ms sau cutover.

## Premise với EDF-drop có trọng số 1

Lượt Claude khởi động lại kết thúc với `exit=0` sau 953,831 giây và 2.813,541 CPU-s của worker. CSV có 16.000 hàng ứng với 100 design × 10 seed × 4 mức CN × 2 cửa sổ × 2 arm. Lượt chạy dở trước đó vẫn nằm trong `results/premise_full.csv`.

| Generator | Cửa sổ ms | Cell | Loss S0, frame/cutover | Loss S2, frame/cutover | Gain trung bình | Gain ≥0,5 tất cả cell | Loss cell | Gain ≥0,5 trong loss cell, gộp hai cửa sổ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| G1 | 100 | 96 | −1,038 | −1,671 | +0,633 | 29/96 | 0/96 | 1/1 |
| G1 | 200 | 96 | −2,046 | −3,292 | +1,246 | 36/96 | 1/96 | |
| G3 | 100 | 96 | 2,201 | 2,467 | −0,266 | 0/96 | 44/96 | 0/88 |
| G3 | 200 | 96 | 3,334 | 3,725 | −0,391 | 0/96 | 44/96 | |
| G4 | 100 | 112 | 0,129 | 0,011 | +0,118 | 8/112 | 8/112 | 16/17 |
| G4 | 200 | 112 | 0,127 | 0,000 | +0,127 | 8/112 | 9/112 | |
| G6 | 100 | 96 | 0,307 | −0,046 | +0,353 | 25/96 | 32/96 | 21/64 |
| G6 | 200 | 96 | −0,175 | −0,967 | +0,792 | 37/96 | 32/96 | |

G1 thường có loss âm khi đường mới ngắn hơn, nên nhiều cell có gain dương nằm dưới ngưỡng phân tích. Với G3, tag tăng số frame đạt trung bình 0,479 trong cutover và 0,807 trong control so với S0, làm loss tương đối tăng 0,328 frame/cutover trên 192 cell. G4 phải xem thêm một cửa sổ có lookback vì các frame gốc bị giữ phát trước cutover. Số rival đúng hạn, điểm phần trăm, median gain và CI bootstrap theo từng cell nằm trong CSV tóm tắt.

## Mô hình và thay đổi code

Mỗi PDU giữ một deadline ứng dụng theo release và một deadline mà gNB sử dụng. Mốc ingress lấy từ PDU đầu đến gNB trong từng nhánh. Deadline gNB của S0 là `ingress + B_app − c_CN − 1`. S2 đưa deadline ứng dụng vào accessor mà scheduler và luật discard đọc. Packet bị bỏ ở nguồn hoặc ở gate vẫn thuộc tập offered. Cửa sổ bổ sung của M10 lùi trước cutover một khoảng bằng budget ứng dụng, hoặc hold nếu G4 có hold dài hơn budget. Đối thủ XR được chấm theo số frame đúng hạn. Lưu lượng best effort được đếm bằng byte payload đã cấp, gồm byte của PDU truyền dở.

S1 bỏ cả frame ở egress nếu số slot còn dùng được thấp hơn `L_min`. S3 ghép rule này với tag. S4 chỉ tác động G6 và có thể mở hold ở slot đầu dưới ngưỡng, giữ giới hạn ingress vật lý. Code ghi tách các cặp old/new đảo thứ tự tại ingress và tại lúc hoàn tất. RC0 và RC2 hiệu chỉnh budget CN theo bearer rồi so sánh khi chỉ protected được gắn tag. RG chuyển gate sang thời điểm ingress sau hold, giữ clock S0 cho lập lịch.

Source chính nằm trong bốn file bên dưới. PARAMS ghi nguồn, giả định và dải sweep. RUNPLAN ghi lệnh cho lưới đầy đủ vượt giới hạn local. [Traffic](code/p3m/traffic.py) · [Simulator](code/p3m/sim.py) · [Scheduler](code/p3m/policies.py) · [Lệnh chạy](code/screen/bridge_eval.py) · [PARAMS](PARAMS.md) · [RUNPLAN](RUNPLAN.md)

## Baseline và cách tune

S0 dùng clock ingress với CN nominal 3 ms cộng 0, 1, 2 hoặc 5 ms. Stale-edge chỉ loại frame ở egress khi quá deadline ứng dụng. S0w thử thêm luật giảm ngân sách đồng loạt trong một cửa sổ ingress biết trước. Nhánh control tắt luật cửa sổ cutover. Hai luật nằm trong [traffic.py](code/p3m/traffic.py#L202). Baseline gốc ở mỗi generator, offset và cửa sổ được chọn từ S0 và S0w bằng số frame protected đúng hạn trong cutover, sau khi ưu tiên đạt sàn rival ở cả cutover lẫn control. Tối ưu số frame tuyệt đối giúp tránh chọn policy có loss nhỏ do làm giảm số frame đúng hạn ở control.

EDF-drop và shed dùng đúng hai cấu hình I1 của M10, cùng sweep năm trọng số protected cho S0 và S2. EDF-drop bỏ frame nếu đã hết hạn hoặc residual byte vượt khả năng phục vụ lạc quan đến deadline cộng margin 530 B. Shed dựa trên tải PRB đến deadline và margin bằng kích cỡ một RBG. Sau lượt fit nominal, giữ tối đa hai cấu hình scheduler từ mỗi clock theo hai mục tiêu protected dưới sàn và ưu tiên rival. Mọi ngưỡng được chọn bằng seed 18000–18009 trên hai anchor mỗi generator. Lượt local quét đủ bốn CN, xoay 4/7 giá trị của mỗi ngưỡng cấu trúc theo CN. Các lựa chọn S0w có giảm PDB bật stale-edge, còn lựa chọn không giảm thử stale-edge bật và tắt. Các arm dùng lại nguyên cấu hình được chọn khi chạy seed 28000–28009. [Baseline M10](code/screen/screen.py#L145) · [Quy tắc fit](code/screen/bridge_tuning.py#L103) · [Quy tắc chọn](code/screen/bridge_eval.py#L124)

## Kiểm chứng

M10 sao chép nguyên trạng đạt 74/74 test sau khi chỉ đúng thư mục dữ liệu read-only. Bản có mixed clock đạt 83/83. Các ca tay gồm hai clock trùng khi delay đúng CN, cả frame rời egress theo cùng quyết định gate, giảm PDB chỉ trong cửa sổ, G6 mở sớm có thể đảo thứ tự, gate gNB giữ arrival vật lý và control ghép cặp cho loss bằng 0. Kiểm lại sau premise xác nhận đủ 8.000 cặp, cùng seed, cửa sổ và số frame offered. Fit local hoàn thành 60/60 cặp train trong 73,250 s wall. Tune compact hoàn thành 60/60 cặp train trong 482,895 s wall. Đánh giá oracle dùng deadline ứng dụng, cận earliest-ingress G6 và từng mức rival quan sát được.

## Kết quả sau tuning

Phạm vi local compact có 24/222 design vật lý từ manifest M10. Mỗi design được đánh giá bằng 10 seed, hai cửa sổ và bốn CN. Bảng có thêm phép so sánh mỗi arm dùng CN được chọn trên train. Cùng một design có thể xuất hiện ở nhiều cửa sổ và CN. Những cell này dùng chung seed và không phải các quan sát thống kê độc lập.

| Vùng | Cell CN cố định | Loss cell | Đủ cả gain 0,5, relative 20%, CI và rival | Đủ khi xét frontier | Cell CN đã tune | Loss cell | Đủ cả gain 0,5, relative 20%, CI và rival | Đủ khi xét frontier |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| G1 | 16 | 0 | 0 | 0 | 4 | 0 | 0 | 0 |
| G2 | 16 | 0 | 0 | 0 | 4 | 0 | 0 | 0 |
| G3 | 48 | 20 | 0 | 0 | 12 | 6 | 0 | 0 |
| G4 | 48 | 0 | 0 | 0 | 12 | 0 | 0 | 0 |
| G5 | 16 | 10 | 2 | 2 | 4 | 2 | 0 | 0 |
| G6 | 48 | 16 | 10 | 16 | 12 | 4 | 2 | 4 |
| Tổng | 192 | 46 | 12/46 | 18/46 | 48 | 12 | 2/12 | 4/12 |

Nếu chỉ xét hai ngưỡng độ lớn, arm chính đạt 14/46 ở CN cố định và 4/12 ở CN đã tune. Bảng đếm hợp các cell qua ngưỡng trong S1, S2, S3, S4. Frontier dùng tối đa sáu điểm S0/S0w từ ba mục tiêu chọn trên train. So sánh theo số rival đạt trong explore, có nội suy tổ hợp lồi giữa các điểm incumbent. Trong 18/46 cell CN cố định, 9 cell có điểm đạt trong dải rival đã đo. Chín cell còn lại chỉ có điểm method tốt hơn các điểm incumbent đã đo ở cả hai trục và nằm ngoài dải rival của chúng. Ở CN đã tune, cả 4/12 có đối chiếu trong dải và đều là G6. CI theo cell là CI thăm dò, giữ trọng số nội suy cố định khi bootstrap và chưa hiệu chỉnh khi xem nhiều cell. Hai reformulation có tag hoặc gate gNB không làm tăng số cell đạt. S0w là nhãn baseline ghi trong cả 48 cell đã tune CN. Trong 36/48 cell, offset cửa sổ bằng 0 và policy thuộc họ S0. Việc chọn S0w khi bằng điểm giữ nguyên nhãn arm.

| G6 với CN đã tune | S0w loss | S4 loss | Gain frame/cutover | CI bootstrap 95% theo seed | Protected met S0w → S4, frame/lần | Rival met S0w → S4, tổng trên offered |
|---|---:|---:|---:|---:|---:|---:|
| 100 ms, 60 cặp, 366 frame offered | −0,083 | −0,500 | +0,417 | [0,167, 0,683] | 4,233 → 4,683 | 667 → 648 trên 900 |
| 200 ms, 60 cặp, 726 frame offered | −1,017 | −1,217 | +0,200 | [0,083, 0,333] | 9,217 → 9,417 | 1.359 → 1.369 trên 1.800 |

Median gain bằng 0 ở cả hai cửa sổ G6 khi gộp 60 cặp mỗi cửa sổ. Loss tính theo frame offered của S0w và S4 lần lượt là −1,37 và −8,20 điểm phần trăm ở 100 ms, và −8,40 và −10,06 điểm phần trăm ở 200 ms. Loss âm có nghĩa là cutover trong mô hình có thêm frame đạt so với nhánh control riêng của policy. Toàn bộ cell có S4 qua ngưỡng trực tiếp hoặc frontier đều đến từ hai design n78 SMEC có G6 hold 20 ms. Ở CN đã tune, cả hai cell qua ngưỡng trực tiếp dùng cửa sổ 200 ms.

| Cell G6 hold 20 ms, 200 ms | S0w loss → S4 loss, frame/lần | Gain và relative gain | CI 95% | Rival gain |
|---|---:|---:|---:|---:|
| 142, tải 1,1, 1 rival, 10 seed, 121 frame offered | 1,10 → 0,50 | +0,60 và 54,5% | [0,20, 1,00] | +0,83 điểm phần trăm trên 120 frame rival |
| 278, tải 0,9, 4 rival, 10 seed, 121 frame offered | 1,10 → 0,60 | +0,50 và 45,5% | [0,20, 0,80] | +1,67 điểm phần trăm trên 480 frame rival |

Ở cùng hai design với cửa sổ 100 ms, S4 giảm loss từ 1,10 xuống 0,00 frame/cutover trong mỗi cell, đồng thời giảm rival 6,67 và 5,00 điểm phần trăm so với baseline chính. Tại mức rival của S4, frontier baseline đo được vẫn thấp hơn 1,10 frame protected/lần trong mỗi cell. Số byte best effort của S0w và S4 trên 60 cặp G6 lần lượt là 39.481.689 → 39.593.337 byte ở 100 ms và 80.577.452 → 80.511.823 byte ở 200 ms.

Hai design qua ngưỡng trực tiếp ở 200 ms đều dùng EDF-drop với trọng số 1, CN 3 ms và hold threshold của S4 là 3 ms. Cấu hình của S4 ở 100 ms dùng CN 4 ms và hold threshold 8 ms. Các ngưỡng này chung theo generator và cửa sổ, chọn trước trên train.

Với CN đã tune, gain trung bình S2 trên cả 48 cell là −0,031 frame/cutover, dải −0,90 tới +0,10. S1 trùng gain của S0 ở 192/192 cell CN cố định và 48/48 cell CN đã tune. S3 trùng gain của S2 ở các tập này. RG không đạt ngưỡng trong loss cell. Giá trị gain RG cao nhất là +11,7 ở G1 cell 0 có baseline loss âm. Cả hai cùng đạt 12,1 frame/lần lúc cutover, còn control RG giảm từ 11,7 xuống 0. Khi cố định CN, RC0 làm gain loss tăng 2,30 ở hai cell G3 200 ms, cùng lúc số frame cutover đúng hạn giảm từ 1,50 còn 0,80 và số frame control đúng hạn giảm từ 5,70 còn 2,70. Hai trường hợp cho thấy cần giữ cả số frame cutover tuyệt đối.

## Cơ chế và dự đoán phụ

Ở G6 100 ms, baseline có 50/366 frame urgent và 31/366 frame đến gNB sau deadline ứng dụng. S2 cứu 4/50 frame urgent, giảm tải gửi frame đã chết từ 2.095.739 byte xuống 0 byte trên 60 cặp. Theo số PRB đã cấp quy đổi tỷ lệ payload trong mỗi slot, mức tương ứng là 36.600 PRB-slot tương đương xuống 0. S2 tăng 0,067 frame đúng hạn tuyệt đối lúc cutover, trong khi control tăng 0,133 frame. Gain theo loss là −0,067 frame/cutover. RC2 khi so trực tiếp với RC0 có cùng gain −0,067, CI [−0,217, 0,083]. RG cứu 3/50 frame urgent, đưa byte đã chết xuống 0 và đạt gain 0,050 frame/cutover. Dữ liệu hỗ trợ cơ chế lọc frame đã chết trong G6. Hiệu ứng lên loss protected của tag và gate gNB vẫn nhỏ.

S4 ở G6 100 ms đưa 73/366 frame vào gNB sớm hơn khi đối chiếu với cùng cấu hình có hold chuẩn. Có 25/31 frame trước đó đến sau deadline và 10/50 frame urgent được cứu. Có 8/285 frame baseline thuộc nhóm fresh từ đúng hạn thành miss. Ở 200 ms, các số tương ứng là 43/726 vào sớm, 9/31 frame trước đó đã chết được cứu và 3/50 frame urgent được cứu. S4 không tạo đảo thứ tự quan sát được trong 0/312 và 0/624 cặp old/new tại ingress ở 100 và 200 ms. Khi chỉ xét cặp có cả hai frame hoàn tất, số đảo tại delivery là 0/233 và 0/501. Ca tay có thể tạo đảo thứ tự, nên kết quả trên chỉ xác nhận hai cửa sổ và cấu hình đã lấy mẫu.

G3 có 183/366 frame không vào gNB ở 100 ms và 269/726 ở 200 ms trong tập CN đã tune. Chuyển tag không cứu phần đã mất ở nguồn. Với G4, cửa sổ chính có 0/366 frame urgent ở 100 ms. Thêm lookback M10 thấy 9 frame urgent và loss S0w → S2 đổi từ 2,583 → 2,617 frame/cutover trên 60 cặp. Các frame được giữ ở G4 phần lớn phát trước cutover.

G2 và G5 cho gain S2 bằng 0 ở cả hai cửa sổ sau khi tune CN, trên 20 cặp mỗi generator và cửa sổ. Ở G5 cell 109 với CN 8 ms, gain đạt 0,60 frame/cutover ở cả hai cửa sổ. Rival đạt 0,70 → 5,10 frame/cutover ở 100 ms và 1,60 → 11,10 ở 200 ms. Khi chỉ hiệu chỉnh clock rival bằng RC0, rival đạt 5,60 và 11,60 frame/cutover. Sau khi thêm tag protected qua RC2, rival giảm 0,50 frame/lần ở cả hai cửa sổ. Baseline tune CN 3 ms cho cùng protected và rival outcome như S2 và RC2. Trên 192 cell CN cố định, rival giảm ở 25/192 cell S2 và giảm quá 1 điểm phần trăm ở 13/192. Sau tune CN, rival giảm ở 2/48 cell và không cell nào giảm quá 1 điểm phần trăm. Đối chiếu premise có ghép đúng các trục cho 0/8 CI dương khi tăng tải nominal từ 0,9 lên 1,1 và 0/8 CI dương khi tăng rival từ 1 lên 4. Dự đoán gain tăng với tải và số rival chưa được xác nhận.

## Kiểm độ nhạy theo mục tiêu loss

Đổi thứ tự chọn trên đúng tập train, giữ sàn rival và tối đa hóa chênh lệch protected met của cutover so với control. Trace và seed explore giữ nguyên trên 240 cặp. Có 50/192 loss cell ở CN cố định, 14/50 qua hai ngưỡng độ lớn, 12/50 qua trực tiếp. Có 14/50 qua frontier của các điểm đo, gồm 4 cell so được trong dải rival của incumbent. Ở CN đã tune, có 10/48 loss cell, 2/10 qua trực tiếp và 4/10 qua frontier, gồm 3 cell trong dải rival. Hai cell G6 200 ms qua trực tiếp giữ nguyên loss của S0w và S4, gain, CI và thay đổi rival như bảng chính. Kiểm độc lập khớp cả 19.800 hàng. Frontier của lượt theo loss chỉ dùng hai điểm S0/S0w, nên thay đổi số cell frontier phản ánh cả mục tiêu chọn và số điểm incumbent đã lấy mẫu. [Verdict](results/score_loss_verdict.csv) · [Từng cell](results/score_loss_cells.csv)

## Nhãn và phạm vi

**REFORM.** Kết quả đủ để giữ hướng S4 cho G6 hold dài. Ở CN đã tune, gain qua cả ngưỡng định lượng, CI và sàn rival trực tiếp trong 2/12 loss cell toàn tập. Frontier của các điểm đã thử đưa số này lên 4/12, với toàn bộ cell đạt nằm ở G6. Tín hiệu cho tag độc lập không đủ để giữ hướng bridge chung. Hiệu ứng trong G6 tập trung vào việc dịch ingress của frame bị hold. Hai cửa sổ khác nhau về đánh đổi với rival.

Local đã chấm 192/1.776 cell cấu hình sau tuning. Không dùng seed 68000–68999. Mô hình slot dùng tag lý tưởng và không đo overhead, sai số đồng hồ hoặc yêu cầu resequencing ở thiết bị thật. Có 42/240 cặp design và seed không đạt tải nominal theo cờ M10. Trong đó 14/240 cặp có capacity tiền cutover bằng 0, toàn bộ ở seed 28008. Những cặp này vẫn tham gia loss và CI. Tỷ lệ tải thực hiện chỉ lấy trên các cặp có capacity dương. Hai cell G6 đạt trực tiếp sau tune CN có 10/10 seed đạt tải mục tiêu theo cờ M10 ở mỗi cell.

Mẫu oracle sau tuning có 0/1.960 lượt kiểm vượt cận và gồm cả cutover lẫn control trên 6 design UMi, hai seed. Tất cả 85/85 test cuối đạt, cộng 11/11 test có liên quan sau khi chốt scorer. Lượt chấm CSV đầu vấp giá trị tải không xác định vì capacity bằng 0 và kết thúc với mã 1. Lượt chấm lại xử lý giá trị thiếu theo cờ capacity và giữ mọi kết quả simulation. Kiểm độc lập khớp 59.400 hàng test và 1.470 lựa chọn train. Kiểm này phát hiện đồng hạng làm tròn ở 4 hàng G4 khi nội suy frontier. Scorer cuối dùng phân số cho xếp hạng và ưu tiên loss baseline thấp hơn khi protected met bằng nhau. Toàn bộ số đếm verdict giữ nguyên.

Cần chạy lưới đầy đủ theo RUNPLAN để đo mẫu số loss cell ngoài compact. Nếu tiếp tục hướng S4, nên thử điều kiện mở hold dựa theo deadline nhưng giới hạn thời điểm mở bằng cận drain của đường cũ, rồi đo lại rival ở 100 ms và thứ tự nhận. Hướng này kiểm trực tiếp phần đánh đổi đã thấy ở 2 cell G6 hold 20 ms.

## Tái lập và vị trí kết quả

Các lệnh sau đã chạy từ `R1B_bridge/code`. Script shell đặt đủ biến môi trường và dùng Python M10. Các lệnh ghi CSV dùng chế độ tạo file mới, nên khi tái lập cần chọn tên output mới.

```bash
bash run_r1b.sh 60 screen/bridge_summary.py ../results/premise_full_run2.csv ../results/premise_cells.csv ../results/premise_regions.csv
bash run_r1b.sh 120 screen/bridge_premise_gradients.py ../results/premise_full_run2.csv ../results/premise_gradients.csv --check
bash run_r1b.sh 300 -m pytest -q tests screen/test_screen.py screen/test_ownpoint.py screen/test_bridge_results.py
bash run_r1b.sh 600 screen/bridge_eval.py fit --scope local --workers 3 --output ../results/fit_local.csv
bash run_r1b.sh 1170 screen/bridge_eval.py tune --scope compact --workers 3 --fit ../results/fit_local.csv --output ../results/tune_compact.csv
bash run_r1b.sh 420 screen/bridge_eval.py oracle --scope compact --workers 3 --fit ../results/fit_local.csv --tuning ../results/tune_compact.csv --output ../results/oracle_compact.csv
bash run_r1b.sh 1180 screen/bridge_eval.py test --scope compact --workers 3 --fit ../results/fit_local.csv --tuning ../results/tune_compact.csv --output ../results/test_compact.csv
bash run_r1b.sh 300 screen/bridge_results.py ../results/test_compact.csv ../results/score_final
bash run_r1b.sh 1180 screen/bridge_eval.py test --scope compact --target loss --workers 3 --fit ../results/fit_local.csv --tuning ../results/tune_compact.csv --output ../results/test_loss.csv
bash run_r1b.sh 300 screen/bridge_results.py ../results/test_loss.csv ../results/score_loss --primary loss
```

Premise và kiểm dự đoán theo tải. [CSV gốc](results/premise_full_run2.csv) · [Log premise](results/premise_full_run2.log) · [Từng cell](results/premise_cells.csv) · [Theo generator](results/premise_regions.csv) · [Tương phản ghép cặp](results/premise_gradients.csv)

Tuning và explore. [Fit](results/fit_local.csv) · [Tune](results/tune_compact.csv) · [CSV gốc explore](results/test_compact.csv) · [Log explore](results/test_compact.log) · [Từng cell và frontier](results/score_final_cells.csv) · [Tất cả vùng](results/score_final_regions.csv) · [Cơ chế](results/score_final_mechanism.csv) · [Mẫu số và verdict](results/score_final_verdict.csv)

Kiểm thử, cận và lỗi chấm ban đầu. [85 test](results/bridge_tests_final.log) · [11 test sau khi chốt scorer](results/bridge_tests_scoring.log) · [Oracle](results/oracle_compact.csv) · [Đối chiếu oracle](results/oracle_rescore.log) · [Lỗi trường load thiếu](results/score_compact.log) · [Log chấm cuối](results/score_final.log) · [Nhật ký](TRIALS.md)

Sensitivity ưu tiên loss. [CSV gốc](results/test_loss.csv) · [Log explore](results/test_loss.log) · [Verdict](results/score_loss_verdict.csv) · [Checksum](results/ARTIFACTS.sha256)
