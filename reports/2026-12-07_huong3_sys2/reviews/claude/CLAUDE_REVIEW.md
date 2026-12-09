# Đánh giá độc lập SYS2: Đánh giá độc lập SYS2 (RAN–MEC, deadline 12 ms)

**Phạm vi:** chỉ đọc phần trích trong brief, chưa chạy lại mã và chưa đối chiếu file gốc. Đây không phải replay đầy đủ, cũng không phải chấp nhận reviewer. Thông tin nào không có trong brief thì được ghi là "không có".

## 1. Phán quyết ngắn

NARROW là đúng, thậm chí nên thận trọng hơn. Với rule pooled và rule ≤360 m, coverage tại 12 ms bằng 0 và gate 25% đã khóa trượt (`frontier/eval01/report.json`). Kết quả 120 m không đủ để nâng gate, vì miền đó được chọn sau khi đã thấy dữ liệu. Chi tiết ở mục 2.

## 2. Vấn đề đã xác nhận (theo mức nghiêm trọng)

**[Cao] "Validity 240/240" của rule joint (0,11) là hệ quả của sentinel, không phải bằng chứng thực nghiệm.**
- Hạng 229/240 tương ứng `ceil(0,95·241)`, nên tối đa 11 ca calibration được vượt điểm số. Calibration có 38/240 ca (15,8%) không giữ nổi sàn 1 SDU, và nhánh ≤360 m có 13/167 (7,8%). Cả hai đều vượt ngân sách 5%, nên sàn dương bị loại ngay từ cấu trúc (`frontier/cal01/calibrators.json`).
- Với k=0 và L=11, cutoff chứng minh chỉ còn D−L=1 ms. Rule không cam kết gì, nên không thể sai. Kết quả 0 duyệt đúng và 0 duyệt sai là tautology. Mẫu số conditional risk bằng 0 cũng cho thấy điều này.
- Rủi ro fail-closed: rule không phân biệt được ca an toàn với ca nguy hiểm. Nó vẫn bỏ 129 ca thực sự compliant. Vì vậy câu "giữ validity thực nghiệm" có thể gây hiểu nhầm.
- Cận conformal là cận marginal trên hỗn hợp khoảng cách. Nó che đi sự bất đồng nhất thực tế: ca mất sàn là 1/81 ở 120 m, 8/83 ở 360 m và 22/76 ở 650 m (`report.json`). Kết quả pooled chủ yếu phản ánh thiết kế grid khoảng cách (120–650 m), chưa chắc phản ánh chất lượng phương pháp.

**[Cao] Miền 120 m được chọn hậu nghiệm.**
- Brief nói rõ miền này được chọn "sau khi tìm thấy tập trung vi phạm theo khoảng cách". Thông tin đó đến từ dữ liệu held-out đã bị lộ.
- Panel mới (160 calibration + 160 truth) là xác nhận mới hợp lệ cho miền đã cố định. Nó chưa xác nhận việc chọn miền, và không cho thấy rule hoạt động khi chưa biết khoảng cách.
- Khoảng cách là biến cấu hình của lab, không quan sát được trước cutover. Tác giả đã thừa nhận điều này.
- Các con số 56/95 và 0/65 là thật trong phạm vi đó. Cận trên rủi ro contract sai là 3,43%.
- So sánh với SYS1 trên cùng 160 ca (+18/−0, `guard120/comparison.json`) là so sánh ghép thật, vì cùng trace và chỉ khác tham số verifier. Kết quả này gần như đơn điệu khi tăng k trên contract hợp lệ, nên không nên đọc như bằng chứng cơ chế.

**[Trung bình] Lẫn "validity của contract" và "nhãn compliance".** Cột "duyệt đúng" của SYS1 gồm cả ca được duyệt khi contract bị vi phạm: 4/57 ở nominal và 20/24 ở shift. Ở shift, phần lớn approval SYS1 là "đúng nhãn nhưng sai lý do". Đây là chẩn đoán đã đúng, nhưng không nên đếm chúng như chứng nhận thành công.

**[Trung bình] Ghép RNG không tương đương can thiệp khớp thứ tự.**
- Tác giả tự nêu rằng số lần gọi RNG có thể đổi giữa các treatment. Khi đó luồng ngẫu nhiên lệch dần sau điểm rẽ nhánh đầu tiên, và "cùng run ID" chỉ còn là cùng seed khởi tạo, không phải cùng realization.
- Hệ quả: các số "21 cặp đổi sang compliant", "thêm 4 cặp" và "một ca đổi nhãn khi chỉ bật fading" (`native/summary_e1.json`, `summary_e2.json`) lẫn hiệu ứng treatment với nhiễu lệch luồng. Ngoài ra không có cận bất định nào được báo cho các số này.
- Trường hợp ngoại lệ là so sánh verifier trên cùng trace (guard120 vs SYS1), vốn là ghép thật.

**[Trung bình] Reserved50 vs Shared50 bị lẫn topology, công suất và phân nhóm PRB.**
- Reserved50 dùng hai cell với cùng công suất mỗi eNB, nên tổng công suất gấp đôi và nhiễu liên cell khác. Brief tự thừa nhận điểm này.
- Ở ca control, Shared50 và Reserved50 cho đúng 40/72 compliant và cùng goodput protected 11,673. Cách ly không đem lại gì khi không có lỗi.
- Với EPA/lỗi/HARQ, lợi thế chỉ là 38 so với 34 ca compliant và 16 so với 14 approval đúng, cộng thêm 5 approval sai ở Shared (3 và 2). Đây là số đếm nhỏ, không có CI, và lẫn nhiễu RNG ở trên. Không thể quy hiệu ứng cho "cách ly carrier" như một cơ chế.
- Chi phí 0,680 Mb/s goodput nền và 6,81 điểm PRB cũng bị lẫn với việc dùng hai cell. Chưa nên diễn giải đây là giá của việc cách ly.

## 3. Các điểm cần thận trọng, chưa xác nhận được là lỗi

- **Right edge.** Một gói đến sớm trong bucket có hạn sớm hơn right edge. Nếu cutoff D−L tính từ right edge, phần bất định có thể bằng độ rộng bucket. Tick 1 ms của LTE so với cutoff chỉ 9 ms thì sai lệch này không nhỏ. Brief không nêu độ rộng bucket hay chiều bảo thủ thực sự. `model/MODEL.md` có chứng minh và phản ví dụ, nhưng phần trích không cho kiểm tra hướng bất đẳng thức. Các bằng chứng gián tiếp là 21.660 cận khớp scorer độc lập, 0 vi phạm bất đẳng thức và 0 duyệt sai trên 111 và 53 ca noncompliant. Tuy vậy scorer độc lập dùng cùng quy ước của tác giả, nên nó kiểm tra tính nhất quán, không kiểm tra quy ước. Mức kết luận: chưa thấy lỗi, chưa chứng minh được là đúng.
- **Premise whole-SDU FIFO.** Premise được kiểm theo từng opportunity trên trace chứ không được giả định. Việc này xử lý đúng, và nó đã phát hiện 28 opportunity thiếu sàn, tất cả là DCI chỉ cấp cho retransmission. Điều chưa rõ là chế độ RLC (AM hay UM) và việc không-drop có kiểm riêng không. AM có thể thêm retransmission ARQ ngoài tail L mà HARQ không bao phủ. Brief không có thông tin này.
- **In-flight và censored.** Mọi ca held-out đều có in-flight tại 320 ms. Quy tắc "completion thiếu chỉ tính trễ khi capture đã qua hạn, ngược lại chưa xác minh" là fail-closed hợp lý. Ở các panel chính, 129+111=240 và 43+53=96, nên không còn ca chưa xác minh nào. Censoring không ràng buộc ở các panel này. Brief không cho thấy số ca bị cắt capture sớm ở các panel khác.
- **E1 với flag PHY/HARQ.** Ba hàng có tắt fading cho các số hoàn toàn giống nhau (0/2.762, 0/9.768, 24/48). Điều này phù hợp với việc BLER gần 0 ở SINR cao, nhưng cũng phù hợp với việc flag không có tác dụng. Brief không có bộ đếm NACK hay retransmission để phân biệt hai khả năng. Chưa phải lỗi, nhưng cần kiểm bằng counter.
- **Shift.** Khoảng cách và profile fading đổi cùng nhau, nên 75/96 ca mất sàn dương không quy được cho biến nào.

## 4. Gate

Quyết định NARROW là hợp lý. Rule pooled trượt gate coverage ở 12 ms. Hướng "sàn dương theo từng opportunity" dừng trong law đã thử, vì ngân sách 5% không đủ chỗ cho 15,8% ca mất sàn. Kết quả 120 m cho thấy contract có thể đủ trong một miền hẹp, nhưng miền đó xác định bằng biến lab. Không nên nâng gate dựa vào nó. Replay 121/129 là hậu kiểm dùng submit thực, nên nó chỉ cho thấy phần dư của verifier. Nó không chứng minh sự sẵn sàng của dịch vụ phản thực.

## 5. Hai follow-up đề xuất

### A. Chẩn đoán trace-only: cutoff 12 ms có làm yêu cầu tail/sàn nhẹ hơn toàn horizon không?

Phép thử này nhẹ và dùng được ngay `audit/diagnose.py`. Đây là khám phá, không phải xác nhận, vì held-out đã lộ.

- **Counterfactual.** Với từng ca (calibration 240, held-out 240, shift 96), tính hai đại lượng:
  - số ca mất sàn 1 SDU chỉ trong cửa sổ [320, cutoff cuối cần cho chứng minh 12 ms];
  - L tối thiểu cần để mọi SDU trong cửa sổ đó có tail ≤ L.
  So chúng với phiên bản toàn horizon.
- **Ngưỡng cụ thể từ số liệu.** Calibration cần giảm từ 38 xuống ≤11 ca mất sàn để sàn dương có thể sống sót qua hạng 229. Held-out hiện đã cho thấy phiên bản có scope chỉ cứu 2 ca (205→207, nhìn từ `audit/diagnostic.json`), nên dự đoán là cải thiện không đủ.
- **Giới hạn an toàn.** Chỉ đọc trace. Không chọn lại (k,L), không đổi nhãn, không dùng kết quả để sửa ngưỡng đã khóa. Báo cáo cả kết quả âm.
- **Kết quả đổi khung.**
  - Nếu số ca mất sàn trong cửa sổ ≤11 trên calibration, thì sentinel k=0 là hệ quả của việc kiểm toàn horizon. Khi đó cần calibration deadline-scoped, và xác nhận phải trên panel seed mới đã khóa trước.
  - Nếu vẫn ≈30–38 ca, kết luận là chỗ mất sàn nằm trong cửa sổ hữu ích. Khi đó yêu cầu tail không phải nút thắt, và nút thắt là gián đoạn DCI do retransmission.

### B. Xem mất sàn có dự báo được từ trạng thái trước cutover không

Đây là câu hỏi mà kết luận SYS2 đã tự đặt ra ("contract dự báo được khoảng thiếu phục vụ"), nhưng chưa được thử.

- **Counterfactual.** Từ trace sẵn có, trích tối đa 2–3 đặc trưng quan sát được tại 320 ms (số HARQ process đang chờ, tỷ lệ NACK trong 40 ms gần nhất, qIF). Không dùng khoảng cách.
  - So sánh nhóm 38/240 ca calibration mất sàn với nhóm còn lại.
  - Chọn ngưỡng một lần trên calibration, rồi đánh giá trên held-out (exploratory, vì đã lộ).
- **Giới hạn an toàn.** Chỉ dùng đặc trưng đọc-chỉ, không đổi scheduler hay giao thức. Đặc trưng và ngưỡng khai báo trước khi nhìn held-out. Không dùng nhãn compliance. Báo cáo cả khi tách kém.
- **Kết quả đổi khung.**
  - Nếu một đặc trưng tách được mất sàn (không gate ca nào quá ngưỡng 5% invalid trong tập được duyệt, nhưng vẫn giữ được >25% coverage), thì "guard quan sát được" có cơ sở thay cho khoảng cách. Khi đó cần panel fresh với seed khóa trước để xác nhận.
  - Nếu không tách được, khung nên chốt rằng contract chỉ là kiểm toán hậu nghiệm, không phải chứng nhận trước cutover. Điều này mạnh hơn NARROW hiện tại.

**Không nằm trong hai follow-up:** việc tách topology/công suất khỏi cách ly (cần mô phỏng mới với công suất cân bằng) và việc cố định luồng RNG theo từng UE/fading. Cả hai nên ghi là hạn chế, và nên hạ cấp các tuyên bố về hiệu ứng cách ly carrier trong E2 tới khi có chúng.
