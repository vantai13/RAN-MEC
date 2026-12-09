# Phản biện độc lập SYS2

Tôi chỉ dùng các trích đoạn trong brief và chưa replay mã. Đây không phải chấp nhận reviewer. Phần "xác nhận" là điều suy ra được từ chính các con số, phần "giả thuyết" cần dữ liệu mà brief không có.

## 1. Kết luận gate

NARROW là hợp lý, nhưng có hai chỗ diễn đạt dễ gây hiểu lầm.

- **Joint (0,11) không phải chứng nhận thực chất.**
  - Validity 240/240 và 0 duyệt sai đều đúng *theo cấu trúc*, vì sàn 0 không thể bị vi phạm và không duyệt ca nào (`frontier/eval01/report.json`).
  - Cụ thể, 38/240 ca calibration (15,8%) mất sàn 1 SDU, lớn hơn nhiều so với ngưỡng 5%. Với n=240, rank 229 = ⌈241·0,95⌉ nên quantile buộc rơi vào nhóm sentinel. Coverage 0 là hệ quả cơ học, không phải bằng chứng thực nghiệm về giới hạn của mọi rule.
  - Nhánh ≤360 m cũng vậy: 13/167 = 7,8% > 5%, nên cũng rơi vào k=0.
- **Panel 120 m không đảo ngược gate.**
  - Miền này được chọn *sau* khi thấy vi phạm tập trung theo khoảng cách (E1, held-out 1/81, 8/83, 22/76). Dữ liệu 160+160 ca mới là xác nhận hợp lệ *trong phạm vi đã cố định*.
  - Nhưng đó là vùng dễ nhất, và quyết định chọn miền là exploratory. Tôi không coi nó là bằng chứng về pooled hay về RAN thực. Tài liệu đã nói điều này, nên chỉ cần giữ nó trong tiêu đề phần kết quả.
- **Replay 121/129 nằm ở câu mở đầu nhưng là hindsight.** Nó dùng lịch submit và tail quan sát nên không phải năng lực dự báo. Tương tự, dòng "cặp hợp lệ chọn bằng hậu kiểm" (209/209 valid) chọn cặp sau khi biết kết quả nên validity ở đó là tautology.

## 2. Lỗi đã xác nhận và điểm cần sửa

1. **Cột "Duyệt đúng" trộn premise hợp lệ và không hợp lệ.** SYS1 nominal ghi 57 đúng, nhưng diagnostic ghi "giữ 53", tức 4 ca đúng do may mắn dù contract bị vi phạm. Shift: 24 duyệt, 20 vi phạm contract, nên chỉ 4 duyệt có premise đúng. Coverage hợp lệ của SYS1 trên shift là 4/43, không phải 24/43. Cần tách hai cột (`frontier/frontier.csv`).
2. **Rule tĩnh (3,3) có 2 và 3 duyệt sai.** Brief không nói các ca này có premise đúng hay không. Nếu có, đây là phản ví dụ trực tiếp của rule tĩnh và đáng được báo cáo thành kết quả âm.
3. **"Cận trên 95% là 2,82%" cho 0/129 thực ra là Clopper–Pearson hai phía.** Tôi tính lại: một phía cho 2,30%. Sai lệch nhỏ nhưng cần ghi rõ nhãn.
4. **0/65 duyệt sai ở 120 m chỉ chặn rủi ro duyệt sai có điều kiện ở khoảng 4,5–5,5%.** Nó không đủ để nói rủi ro có điều kiện thấp. Bảo đảm 5% của conformal là *marginal* (duyệt ∧ sai), không phải có điều kiện theo duyệt.
5. **E1: ba dòng có lỗi PHY/HARQ nhưng fading tắt cho số y hệt dòng tắt hết** (0/2.762, 0/9.768, 24/48). Mô hình lỗi có thể không kích hoạt ở ≤650 m không fading. Brief đã ghi nhận ("chưa kích hoạt"), nhưng nó có nghĩa là các cột "PHY" và "HARQ" gần như không có thông tin riêng. Mọi vi phạm đều đến từ tổ hợp fading + lỗi + HARQ ở 650 m.

## 3. Các mục được yêu cầu kiểm tra

**Right-edge alignment (chưa kết luận được).**
- Với cận trên số trễ, hạn bảo thủ cho gói trong bucket [a,b) là a+(D−L), tức cạnh *trái*. Dùng cạnh phải cho ingress cho hạn muộn hơn và sẽ *đếm thiếu* số gói có thể trễ.
- Mô tả nói "right edge của bucket ingress" mà không rõ đây là bucket ingress hay bucket submit. Nếu là bucket submit thì hợp lý. Nếu là ingress thì unsound.
- 373.248 bất đẳng thức và scorer độc lập (`audit/replay_result.json`, `model/TEST_RESULTS.json`) kiểm *cùng đặc tả*, nên không loại trừ được lỗi đặc tả. Đây là giả thuyết, chưa phải lỗi đã chứng minh. Có thể kiểm tra rẻ bằng thời điểm ingress từng gói trong trace.

**Whole-SDU FIFO.**
- Đây là premise vật lý, và nó bị phá đúng ở nơi dữ liệu cho thấy: cả 28 opportunity thiếu sàn đều có DCI chỉ dành cho retransmission (E1 dòng 5). Đó là cơ chế, không phải nhiễu.
- Việc qTX gồm SDU gửi một phần, và việc "đếm khi byte cuối qua RLC→MAC", nhất quán với cách định nghĩa SDU 530 B.
- Không có thông tin về chế độ RLC (UM/AM) hay khả năng đảo thứ tự do RLC retransmission, nên tôi không đánh giá được "không drop, đúng thứ tự".

**In-flight và censored.**
- Cả 240 ca held-out đều có in-flight, và 76 ca có qTX dương, nên đây là trạng thái thường gặp chứ không phải góc hiếm.
- Quy tắc "completion thiếu chỉ tính trễ khi capture đã qua hạn, ngược lại để chưa xác minh" là fail-closed hợp lý.
- Brief không cho độ dài capture, số ca bị censored hay cách gán nhãn compliance cho chúng (không duyệt hay loại khỏi mẫu). Đây là thông tin thiếu. Nếu loại khỏi mẫu thay vì tính là không duyệt, coverage có thể bị thổi phồng.

**Confound topology/power (đã xác nhận).**
- Shared50 một cell, Reserved50 hai cell cùng công suất mỗi eNB, nên tổng công suất gấp đôi và interference khác.
- Control cho thấy Reserved50 = Shared50 (40/72, goodput 11,673). Chỉ khi có lỗi/HARQ mới có thêm 4 cặp (34→38). Hiệu ứng này nhỏ và trùng với nhóm có fading, đúng nơi power/topology có thể ảnh hưởng.
- Do đó "reservation giúp" chưa được tách khỏi "thêm công suất". Cái giá 0,680 Mb/s goodput nền và 6,81 điểm phần trăm cấp phát là có thật.

**Ghép RNG không phải can thiệp ghép theo thứ tự (đã xác nhận từ chính tài liệu).**
- Ghép theo cấu hình và ID ngẫu nhiên, còn số lần gọi RNG có thể đổi giữa treatment. Vì vậy chuỗi fading/lỗi bị dịch sau điểm khác biệt đầu tiên.
- Các cặp "đổi sang compliant" (21, +4, 18 ở 120 m) trộn hiệu ứng treatment với nhiễu thực hiện. Đặc biệt +4 ròng ở E2 là thay đổi *ròng*, chưa rõ số cặp đổi hai chiều. Suy luận ghép kiểu McNemar không được biện minh. Cần báo cáo cả hai chiều.

**Kết quả 120 m (kiểm tra số học).**
- Các số khớp nhau: 56/95 = 58,9%, 1/160 = 0,625%, 56−38 = 18 lần tăng, 0 giảm. Brief không cho thấy cách chọn k=3 từ calibration ảnh hưởng đến so sánh với SYS1 (2,3). So sánh là giữa rule *đã hiệu chỉnh theo miền* và rule *không hiệu chỉnh*, nên 18 ca phản ánh một phần lợi ích của việc hiệu chỉnh.

## 4. Hai follow-up đề xuất

### Follow-up 1 (ưu tiên): tail/sàn theo cutoff trên trace hiện có

**Căn cứ.** Diagnostic hiện tại (`audit/diagnostic.json`) chỉ đổi validity của (2,3) từ 205 lên 207/240, tức chỉ cứu 2 trong 35 ca. Nó không hiệu chỉnh lại joint bằng score theo cutoff. Chứng minh 12 ms chỉ cần submit tới khoảng 368+(12−L) ms, trong khi sentinel hiện lấy toàn horizon.

**So sánh phản thực.** Trên 240 ca calibration (`frontier/cal01`), với L ∈ {3, 5, 8, 11}, tính hai thứ cho mỗi ca:
- (a) có mất sàn ≥1 SDU/ms trong cửa sổ [320, cutoff(L)] hay không;
- (b) tail lớn nhất của các SDU *cần* chứng minh.

Đối chiếu với score toàn horizon, rồi chọn lại rank 229. Kèm kiểm tra right-edge bằng cách tính cận với thời điểm ingress từng gói.

**Ranh giới an toàn.**
- Chỉ chạy trên calibration và coi là exploratory.
- Held-out đã lộ, chỉ dùng để mô tả, không dùng để chọn tham số.
- Không đổi contract hay verifier.

**Kết quả làm đổi framing.**
- Nếu tỷ lệ ca mất sàn trong cửa sổ cutoff xuống ≤11/240 (≤4,6%) với L ≤ 8 và rank chọn k ≥ 1 thì pooled positive-floor không phải bế tắc nội tại mà là artifact của horizon. Khi đó cần panel mới (seed mới, rule khóa trước) để xác nhận.
- Nếu vẫn ≈38/240 (kỳ vọng của tôi, dựa trên 205→207) thì mất sàn nằm trong cửa sổ hữu ích, nguyên nhân là HARQ-only DCI, và NARROW được củng cố: không rule pooled nào chứng nhận sàn dương mà không cần một điều kiện quan sát được trước cutover.

### Follow-up 2: Reserved50 cân bằng công suất

**Phương án.** Thêm một arm Reserved50 với công suất mỗi eNB giảm 3 dB (tổng công suất bằng Shared50) trên cùng ca EPA/lỗi/HARQ. Tăng mẫu lên khoảng 288 ca vì +4 trên 72 ca quá yếu. Dùng substream RNG riêng cho fading và lỗi, và báo cáo số lần gọi RNG. Chi phí thấp: mỗi split chạy tối đa 38 giây.

**Ranh giới.** Không thay contract, chỉ chạy exploratory. Báo cáo cả hai chiều chuyển nhãn và số vi phạm sàn/tail, không chỉ số ròng.

**Kết quả làm đổi framing.**
- Nếu arm này trở về mức Shared50 (≤ +1 cặp, vi phạm sàn quay lại) thì lợi ích của "carrier riêng" được quy cho công suất/topology, và phần kết luận về reservation phải thu hẹp.
- Nếu lợi ích giữ nguyên với 0 vi phạm sàn thì reservation có bằng chứng độc lập hơn.

## 5. Thông tin không có trong brief

- Chế độ RLC, độ dài capture và số ca censored.
- Điều kiện quan sát được trước cutover (CQI/SINR) có dự báo được sàn bị mất hay không.
- Định nghĩa chính xác của sentinel score và cách bucket right-edge được áp dụng.
- Số cặp đổi hai chiều ở E2.

Không có phân tích nào ở trên chạm tới protocol, paper mới hay mở rộng kiến trúc.
