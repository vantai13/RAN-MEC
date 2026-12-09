# Vòng P3-math, phần 2 · Screening E3 trên NR/XR bằng mô hình toán

Claude điều phối. Codex thực hiện các job M6 tới M10, các review RV-M5, RV-M6, RV-M8, RV-M9, RV-M10 và bước tính lại độc lập RS-M10, ngày 08/12/2026 từ 16:08 tới 20:25. Tác giả chưa đọc các file con. Nhãn cho hướng "scheduler RAN biết cutover" là **TỆ**. Mô hình và quy trình kiểm đủ tin cậy để trả lời câu hỏi, và câu trả lời là không có đòn bẩy 10 điểm.

## 1. Mục tiêu
Trả lời câu hỏi còn mở sau phần 1. Trên NR với traffic XR, keyframe, kênh biến thiên và sáu cơ chế cutover có nguồn (G1 tới G6), quyết định có biết về cutover còn hơn được cấu hình tốt nhất của từng mức thông tin bao nhiêu so với oracle, sau khi trừ phần chênh lệch đã có khi không cutover. Ngưỡng dừng là 10 điểm phần trăm frame bảo vệ đúng hạn ([PROBLEM_v2.md](PROBLEM_v2.md), mục "Reading and stop rule").

## 2. Đã làm gì
| Việc | Ai | Kết quả | File |
|---|---|---|---|
| Thiết kế screening theo cửa sổ quanh cutover | Codex M6 | 264 cell, pilot 4 cell | [M6_screen/REPORT.md](M6_screen/REPORT.md) |
| Review M5 và M6 | Codex RV-M5, RV-M6 | Bốn lỗi phải sửa trước cloud, cách chọn policy lệch, thiếu ca G4 giữ frame dài | [RV_M5](RV_M5/codex_last.md), [RV_M6](RV_M6/codex_last.md) |
| Sửa v2.1 | Codex M7 | Deadline chung cho frame, gate nhân quả, EXP-rule, tải thực, chọn trên train | [M7_v21/REPORT.md](M7_v21/REPORT.md) |
| Quét trọng số | Codex M8 | 5 trọng số mỗi policy, G4 stress, clock release cho G3/G4/G6 | [M7_v21/REPORT_M8.md](M7_v21/REPORT_M8.md) |
| Review M7 và M8 | Codex RV-M8 | Lợi thế G4 dưới clock arrival chủ yếu do PDB mới cho frame cũ | [RV_M8](RV_M8/codex_last.md) |
| Đo tại điểm competitor riêng của từng cấu hình | Codex M9 | Mọi cặp seed được chấm, thêm pacing bật thường trực | [M9_v22/REPORT.md](M9_v22/REPORT.md) |
| Review M9 | Codex RV-M9 | Dùng H_fixed để sàng lọc, bỏ giới hạn 3 giây của MILP | [RV_M9](RV_M9/codex_last.md) |
| Full grid lần 1 | Claude trên GCP n2-highcpu-32 | 448 cell, 40,5 phút, Claude phát hiện lỗi deadline của bản không cutover | [production_m9](M9_v22/screen/production_m9/) |
| Deadline theo nhánh, clock release cho mọi generator | Codex M10 | 592 cell, pilot đạt | [M10_v23/REPORT.md](M10_v23/REPORT.md) |
| Review M10 | Codex RV-M10 | Không còn rò thông tin giữa hai nhánh, raw dùng được | [RV_M10](RV_M10/codex_last.md) |
| Full grid lần 2 | Claude trên GCP n2-highcpu-32 | 592 cell, 55 phút, checksum raw khớp hai phía | [production_m10](M10_v23/screen/production_m10/) |
| Tính lại độc lập | Codex RS-M10 | 802.752/802.752 trường khớp | [RS_M10/REPORT.md](RS_M10/REPORT.md) |

Lưới cuối gồm ba cấu hình NR (UMi CG 40 MHz, UMa VR 100 MHz, n78 SMEC 80 MHz), sáu cơ chế G1 tới G6 cùng các biến thể stress, tải 0,7 / 0,9 / 1,0 / 1,1, một hoặc bốn competitor, hai clock (PDB tính từ lúc tới gNB và budget tính từ lúc release), 6 seed train và 6 seed test mỗi cell. Mỗi policy chạy ở năm trọng số. Năm mức thông tin là I0 (scheduler chuẩn), I0+C (tín hiệu cutover, cho mượn PRB), I1 (biết deadline), I2 (biết kế hoạch release) và E (chỉ can thiệp ở edge).

## 3. Kết quả
Đại lượng sàng lọc là H_fixed. Mỗi mức chọn trên seed train cấu hình gần oracle nhất khi không cutover, rồi đo trên seed test xem khoảng cách tới oracle tăng thêm bao nhiêu khi có cutover. Oracle được đặt tại đúng số frame competitor mà cấu hình đó đạt. Ngưỡng cờ là mức tốt nhất vẫn còn ít nhất 10 điểm ở cả hai cửa sổ 200 ms và 100 ms, với cận dưới theo lịch RBG lớn hơn 0.

- **Cờ sàng lọc.** H_fixed gắn cờ 2/592 cell, H_switch gắn cờ 0/592 cell. RS-M10 tính lại độc lập và khớp cả hai con số.
- **Hai cell gắn cờ không phải đòn bẩy cutover.** Cả hai là G1 max-gap, clock release, UMa VR, bốn competitor, tải 0,7 và 0,9. Đường cũ trễ 10 ms, bằng đúng budget 10 ms của frame VR. Khi không cutover, cả I1 lẫn oracle đều đạt 0/78 frame, nên khoảng cách khi không cutover bằng 0. H_fixed vì vậy tính toàn bộ khoảng cách của bản cutover trên đường mới (2 frame mỗi lần ở tải 0,7) thành phần do cutover. Cùng cell dưới clock arrival, nơi bản không cutover chạy được, I1 đã cách oracle 1,67 frame ngay khi không cutover và 2,33 frame khi cutover. Phần riêng do cutover chỉ là 0,67 frame mỗi lần (5,1 điểm).
- **Theo cơ chế, giá trị lớn nhất của H_fixed ở mức tốt nhất (W=200 ms)** là G2 0, G3 0 ở cả hai clock, G4 4,17 (arrival) và 1,27 (release), G5 1,28, G6 1,28 (arrival) và 3,85 (release), G1 arrival 2,56. Ở W=200 ms, trung vị của mọi nhóm nằm trong khoảng −5,8 tới +2,6 điểm. [Bảng phân phối](RS_M10/distribution.csv)
- **G3 (migration gián đoạn 159 ms)** làm mất nhiều frame nhất, nhưng mọi frame mất đều hết hạn ngay tại nguồn trước khi tới RAN. Không mức RAN nào cứu được, và oracle cũng không.
- **G4 (giữ frame 66,5 ms rồi xả)** là tín hiệu dương đầu tiên ở pilot M7 (+10,7 điểm). Ở pilot M9, khi so đúng điểm vận hành, tín hiệu giảm còn +2,5 tới +3,75 điểm, và về 0 dưới clock release vì frame bị giữ đã quá hạn trước khi tới gNB. Trên toàn grid, G4 đạt tối đa 0,67 frame mỗi lần (4,17 điểm) dưới clock arrival và 1,27 điểm dưới clock release.
- **Phần lớn chênh lệch còn lại là kém hiệu quả trong vận hành bình thường.** Scheduler `shed` cắt nhầm frame lớn khi traffic tới thành cụm. Ở pilot M9 (G4, clock arrival, tải 1,1, bốn competitor, cùng scheduler `shed-16@8`), pacing bật thường trực tăng frame bảo vệ đúng hạn khi không cutover từ 98 lên 132/160, đổi lại competitor giảm từ 470 xuống 458/644. Cấu hình I1 tốt nhất của cell này (EDF-drop) đạt 135/160 khi không cutover. [M9 REPORT](M9_v22/REPORT.md)
- **Kiểm tính hợp lý.** Có 71/592 cell ở W=200 mà bản cutover đạt nhiều frame hơn bản không cutover. 62 cell trong số đó là G1 và G6 dưới clock release, nơi đường mới nhanh hơn nên frame có thêm thời gian trong cùng budget. 9 cell còn lại thuộc clock arrival. Tính cả W=100 thì có 14 dòng cell và cửa sổ như vậy, đều dùng EDF-drop, mỗi dòng chênh 1 tới 3 frame trên 6 seed và không frame nào đến gNB sớm hơn. Claude chưa kiểm nguyên nhân từng dòng. Giả thuyết là thời điểm frame đến thay đổi so với lịch TDD và competitor làm EDF-drop bỏ frame khác đi, chưa xác nhận. [sanity_gains.csv](RS_M10/sanity_gains.csv)
- **Oracle.** Trên 31.263 điểm test, có 11.373 MILP tối ưu, 19.888 điểm đạt trần offered bằng witness và 2 điểm LP. Hai điểm LP nằm ở một cell G1 nominal ngoài danh sách cờ.

## 4. Vấn đề gặp và cách xử lý
1. Codex không ghi được báo cáo khi thư mục output chưa tồn tại. M7 và RV-M6 chạy lại sau khi tạo thư mục.
2. Cách chọn policy "mất ít frame nhất" chọn nhầm policy vốn đạt thấp (ở G1, PF được chọn dù chỉ đạt 119/129, trong khi EXP-rule đạt 128/129). RV-M6 phát hiện, M7 chuyển sang chọn trên seed train.
3. Knob cố định cộng sàn competitor chung loại gần hết các mức (ở sàn S, I0 có 0/12 và I2 có 2/12 cặp cell và cửa sổ có cấu hình hợp lệ trên train) và khoảng nửa số cặp test hụt sàn (156/270 qua sàn S). Claude đếm lại từ raw và thấy headroom G4 bị đo so với policy I1 yếu nhất. M9 chuyển sang đo tại điểm competitor riêng của từng cấu hình.
4. H_switch ghép hai lượt chạy từ đầu episode, không phải đổi cấu hình thật tại t_c. RV-M8 và RV-M9 chỉ ra. Claude dùng H_fixed để sàng lọc, vì đây là cận trên cho mọi cách đổi cấu hình giữ trạng thái.
5. Giới hạn 3 giây của MILP có thể làm cùng bài toán ra MILP ở máy này và LP ở máy khác. Claude bỏ giới hạn wall-clock, giữ giới hạn node và cạnh (RV-M9).
6. **Lỗi tốn nhiều nhất.** Dưới clock arrival, bản không cutover dùng deadline lấy từ trace có cutover. Brief M7 của Claude viết "deadline giống nhau cho mọi nhánh so sánh", ý là các arm trên cùng trace, nhưng câu chữ mơ hồ. Claude phát hiện sau full grid lần 1 nhờ đếm số cell mà bản cutover thắng bản không cutover (G1 arrival 34/48, G1 max-gap bản không cutover chỉ đạt 3 tới 4/78 ở mọi mức tải). M10 sửa và chạy lại toàn grid. Chi phí là một lượt cloud 44 phút.
7. Bản không cutover bất khả thi (G1 max-gap dưới clock release) làm phép trừ hai khoảng cách mất ý nghĩa. Claude đọc hai cờ còn lại là artifact sau khi so với cùng cell dưới clock arrival.
8. Bỏ frame cũ ở edge chưa tác động tới frame đã bị replica cũ giữ lại (RV-M10). Điểm này chỉ ảnh hưởng tới các phương án đổi cấu hình, không ảnh hưởng H_fixed, và được ghi là giới hạn.
9. Lúc 17:23 tác giả đổi tài khoản Codex. M8 gặp lỗi kết nối tạm thời rồi tự chạy tiếp.

## 5. Dự đoán so với kết quả
Dự đoán lúc 14:59 nói không có đòn bẩy 10 điểm riêng cho cutover trong cấu hình thực tế, và hướng dự phòng (certificate như mô hình what-if) có khả năng thành bài. Kết quả đúng như vậy. Dự đoán lúc 17:17 nói headroom G4 sẽ dưới 1 frame mỗi lần cutover sau khi quét trọng số, và gần 0 dưới clock release. Kết quả là tối đa 0,67 frame (4,17 điểm) dưới clock arrival và 1,27 điểm dưới clock release, khớp dự đoán.

## 6. Bài học
- Phải dựng sẵn hai phép kiểm từ pilot đầu tiên. Thứ nhất là đếm số cell mà bản cutover thắng bản không cutover. Thứ hai là kiểm bản không cutover có khả thi không. Nếu có hai phép kiểm này ngay từ M7, lỗi deadline đã lộ trước lượt cloud đầu.
- Brief phải nói rõ hai nhánh dùng chung gì (seed, kênh, competitor, danh sách frame được chấm) và không dùng chung gì (thời điểm tới gNB, deadline).
- Với bài toán hai mục tiêu, đo khoảng cách tại điểm vận hành riêng của từng cấu hình. Sàn chung làm mất cấu hình và mất nửa số cặp.
- Review độc lập bắt được ba lỗi phương pháp (chọn policy, ngữ nghĩa H_switch, tính tất định của oracle). Claude tự đếm lại từ raw bắt được hai lỗi (sàn với knob cố định, deadline của bản không cutover). Cần cả hai.
- Hành động ở edge như pacing phải có cả phiên bản bật thường trực làm baseline, nếu không phần lợi của vận hành bình thường bị tính nhầm thành lợi của cutover.

## 7. Bước tiếp
1. Đã xong phần đóng vòng gồm raw, checksum, rescore độc lập và báo cáo này. VM đã về n2-custom-12-49152, trạng thái TERMINATED.
2. Theo stop rule của PROBLEM_v2, Paper 3 không thể dựa trên một scheduler RAN biết cutover. Tác giả chọn một trong ba hướng.
   - **B1 (Claude đề xuất).** Certificate thành mô hình what-if cho kế hoạch cutover. Mô hình dự đoán frame nào trễ hạn và hành động edge nào tránh được, đánh giá bằng độ chính xác dự đoán và thời gian tính so với vòng near-RT RIC, theo kiểu bài TNSM về SDN digital twin. Phải qua phép kiểm premise trước, là xem một luật đơn giản (ví dụ số frame phát ra trong lúc gián đoạn) có dự đoán tốt ngang certificate không. 592 cell vừa chạy dùng làm ground truth đầu tiên.
   - **B2.** Phương pháp phía edge giảm gián đoạn migration, nơi frame mất thật. EdgeWarp và các bài migration đã làm nên novelty yếu.
   - **B3.** Dừng Paper 3 ở dạng bài phương pháp, chuyển sang vấn đề khác trong vùng RAN-MEC.
3. Tác giả cần tải PDF bài TNSM (https://ieeexplore.ieee.org/document/11345480) để so sánh cách đánh giá cho B1.

## 8. Đọc lại sau một tháng
Paper 3 được dựng lại bằng mô hình toán mức slot, rồi chạy trên 592 cấu hình NR/XR với tham số có nguồn, năm mức thông tin, quét trọng số và oracle MILP. Sau năm vòng sửa phương pháp và hai lượt cloud, không cấu hình thực tế nào cho phép quyết định RAN biết cutover vượt cấu hình tốt nhất quá 10 điểm. Hai cell vượt ngưỡng đều do bản không cutover bất khả thi. Frame mất nhiều nhất là ở phía edge, khi migration gián đoạn, và phần chênh lệch còn lại phần lớn là kém hiệu quả của scheduler trong vận hành bình thường. Hướng còn lại cho Paper 3 là dùng certificate như một mô hình what-if, nếu qua được phép kiểm premise.
