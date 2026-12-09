**Nhận định.** NARROW vẫn đúng. Lỗ hổng lớn nhất nằm ở cận. Oracle rate 4 đạt 12/12 nhờ bỏ qTX cũ, nên khoảng 6/12→12/12 chưa chứng minh có lịch nào đạt SLO mà không đẩy trễ sang gói cũ.

### Audit
1. **Backlog ban đầu:** đọc byte thực trong RLC đúng lúc cutover (TX, cộng retx/status nếu AM) và tuổi từng gói cũ. Ngưỡng 1.060 B của c14_q2 lấy từ report, nên cần đo độ trễ và độ lệch giữa report và byte thực.
2. **Gốc deadline:** đặt tại application release, rồi kiểm release = RLC enqueue cho mọi SDU. Đo từ RLC sẽ che mọi trễ do giữ gói phía trên.
3. **Gói cũ:** ghi sổ riêng gồm số trễ, trễ max và thời điểm xả xong. Mẫu số cohort là mọi SDU đã release; SDU chưa giao khi hết episode tính là trễ.
4. **PRB/công suất:** mọi arm, oracle và reference dùng 24 PRB, cùng công suất. 25 PRB/tail 0 chỉ dùng làm sensitivity.
5. **Release:** hash vector release từng SDU giữa các arm; lệch thì cặp vô hiệu.
6. **FIFO và ưu tiên:** với một server và deadline tương đối bằng nhau, FIFO theo release chính là EDF. Ưu tiên cohort chỉ thắng bằng cách lấy dung lượng của gói cũ.
7. **Candidate và reference:** oracle hiện tại là candidate nới lỏng, không phải reference. Reference công bằng dùng cùng grant thực, giữ mọi byte cũ và theo quy tắc không phân lớp. Baseline mạnh nên gồm PDCP discard timer 12 ms.

### Counterexample
- **Backlog:** gọi C là byte hữu ích/ms, ρ = λS/C, τ = 3 ms. Khi B₀ byte cũ được phục vụ trước, số SDU cohort trễ là K ≈ λ(B₀/C − 9)/(1 − ρ). Chỉ cần B₀ > 9C (≈19,8 kB khi C ≈ 2.196) là SDU đầu đã trễ. Oracle bỏ B₀ nên cho K = 0.
- **Ưu tiên cohort** đạt K = 0 bằng cách dời B₀ ra sau. Chi phí chỉ chuyển chỗ.
- **24/25 PRB:** nếu λS = 2.000 B/ms, headroom là 196 so với 292 B/ms, thời gian xả lệch khoảng 1,5 lần. Ca gần biên đổi nhãn chỉ vì cách chọn cận.
- **Gốc RLC:** giữ cohort 5 ms ở app rồi mới enqueue thì sojourn RLC 7 ms vẫn "đạt", dù trễ thật vượt 12 ms.

### Chức năng của cận
(i) Chứng nhận bất khả: nếu cận nới lỏng trượt (như rate 7), admission phải từ chối và không cần thử scheduler. (ii) Làm trần cho can thiệp, với điều kiện là cận *ràng buộc*: tối đa số cohort đúng hạn khi số gói cũ trễ ≤ stock, mọi byte đều được phục vụ, cùng grant, phân mảnh mức byte. Khi native đã sát trần thì dừng tuning. (iii) Cận không phải baseline và không chứng minh được khả thi nhân quả.

### Sáu ca: thang replay cùng grant
Cố định chuỗi TBS thực và kết quả HARQ từ trace stock. Cách này chỉ hợp lệ khi UE còn backlog suốt transient, nên cần kiểm điều kiện đó trước.
- L0: FIFO + B₀ thực, phải tái tạo đúng nhãn stock; lệch thì dừng.
- L1: bỏ overhead header/phân mảnh.
- L2: EDF không phân lớp, gói quá hạn xuống cuối.
- L3: ưu tiên cohort, tức trần dịch chi phí; báo số gói cũ trễ tăng thêm.
- L4: bỏ B₀.
- L5: TBS đỉnh mọi TTI.

Mỗi ca ghi mức đầu tiên chuyển sang đạt, và báo cả hai thứ tự L1/L2. Kèm theo B₀/C, phần byte cũ đã quá hạn lúc cutover, và K dự đoán so với K thực. Sáu ca này là dữ liệu phát triển, chỉ dùng để mô tả.

### Can thiệp native: expired-last trong RLC
Ở mỗi TX opportunity, phát SDU chưa quá hạn sớm nhất. SDU đã quá deadline chỉ được phát khi không còn SDU chưa quá hạn, hoặc khi tuổi vượt giới hạn D định trước. Không drop, không phân lớp, và không cắt ngang SDU đã phát segment, để tránh t-Reordering ở UE bỏ SDU.

Trên replay cùng grant, khi guard D chưa kích hoạt, mỗi SDU chưa quá hạn chỉ phải chờ một tập con của khối lượng nó phải chờ dưới FIFO. Vì vậy số gói cũ trễ và số cohort trễ đều không tăng. Chi phí là trễ thêm của gói vốn đã trễ; phần này được chặn bằng D và phải báo. Trên native, grant và RNG thay đổi, nên đây vẫn là giả thuyết.

Dự đoán định trước: lợi ích tăng theo lượng byte cũ đã quá hạn lúc cutover. Nếu phần này ≈ 0 thì expired-last trùng FIFO; khi đó lỗi là do năng lực và chỉ admission sửa được. So sánh với discard timer để tách riêng lợi ích của việc không drop.

### RQ
"Khi cutover một luồng deadline vào bearer LTE đang có backlog, với PRB/công suất cố định và deadline tính từ application release: cận ràng buộc (không tăng gói cũ trễ) cho 12 ms/5% phụ thuộc thế nào vào backlog sống và tải; và một quy tắc nhân quả (expired-last cùng admission/thời điểm cutover dựa trên byte sống, C hiệu dụng và K dự đoán) thu hẹp được bao nhiêu khoảng cách, với tỉ lệ chứng nhận sai bao nhiêu?"

RQ này nối kết quả validity hiện có với phần capacity. EDF, discard timer và admission theo tải đều đã có prior work; đóng góp chỉ nằm ở phép đo, phân rã và cận.

### Lần gửi tới
- Bảng sáu ca: B₀ thực, tuổi gói, độ trễ report, L0–L5, sổ gói cũ, hash release.
- Cận ràng buộc cho 12 ca rate 4.
- Bản tiền định cho fresh. Với Clopper–Pearson hai phía, 0 lỗi cần n ≥ 72 ca issued thì cận trên mới dưới 5%.
