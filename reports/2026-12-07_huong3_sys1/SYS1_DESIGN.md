# SYS1 · Tính khả thi của radio service contract

Người phụ trách **Doan Van Tai**. Thiết kế theo phần VII của tài liệu nhận xét v05. Đây là feasibility audit và space kiểm soát với ns-3 native. RQ hệ thống là cách hai miền tạo và trao đổi contract hợp lệ trước khi chuyển phiên. SYS1 chỉ hỏi liệu RAN có thể quảng bá một cận phục vụ vừa hợp lệ vừa có giá trị chứng nhận tại một ranh giới đã xác định. V05 là mốc bất biến. Quy trình và dữ liệu trong ba nhánh con tách riêng với kết quả cũ.

## Giả thuyết và phạm vi

- H1. Giữ tài nguyên cho lớp bảo vệ vẫn cần mapping từ grant tới công việc packet ở RLC và tới reassembly. Giả thuyết khả thi là dưới ràng buộc scheduler, kích thước SDU, loss và bound của thời gian từ lần chuyển fragment cuối tới reassembly, có thể kiểm một floor dương. Trong arm native bật lỗi/ảnh hưởng kênh hoặc tải cạnh tranh, dự báo có thể thất bại.
- H2. Một floor dương không đủ. Tại 12 ms và SLO 5%, cần tạo chứng nhận trên các ca compliant và phân biệt được ca noncompliant, dùng duy nhất input có sẵn lúc ra quyết định. 12 ms là điểm chính có cả hai lớp trong P6 và nằm trong các deadline cũ. Công bố đủ 8/12/20 ms, không đổi SLO.
- H3. Cận FIFO v05 có thể bao hàm bước TX nếu work là số SDU hoàn tất chuyển và queue đó tuân FIFO. Nếu có một cận tail riêng và hợp lệ, có thể giảm deadline của bước TX để bảo đảm completion của UE. Chứng minh dưới đây phân biệt cận cấu trúc, số đo kiểm và giả định cấu hình simulator.

## So sánh và quyết định trước chạy

Đối chứng gồm proxy grant cũ, replay sau ca có biết completion, baseline full-input sau ca ở boundary đã xác minh nếu áp dụng được, và contract lập trước ca. Dùng hai tập kiểm: cấu hình có ràng buộc đã nêu rõ và các cấu hình nới giả định giữ nguyên cách chấm. Không gọi departures là available service khi thiếu demand. Kiểm floor điều kiện trên số công việc sẵn sàng ngay trước service opportunity. Bảo toàn byte, thứ tự hoàn thành TX, in-flight đầu kỳ, điều kiện loss và tail được đối chiếu riêng. Tài nguyên ghi rõ số resource units giữ cho lớp được bảo vệ và mẫu số vật lý, hoặc chi phí cách ly nếu dùng carrier riêng. Duyệt sai và violation là count riêng. Nêu explicit nếu full-input chỉ là tham chiếu chẩn đoán sau ca.

- **GO** nếu có lập luận bao dưới scheduler và tail cho miền khai báo, thông tin đều có trước cutover, có đủ hai lớp tại 12 ms, không có violation hoặc duyệt sai trong miền, coverage lớn hơn 0 và ít nhất 25% số ca compliant, và ràng buộc tài nguyên/điều kiện radio có ý nghĩa ngoài fixture lý tưởng.
- **NARROW** nếu có bằng chứng kỹ thuật có ích trong miền hẹp, ví dụ floor dương đạt ít nhất một lượt duyệt hay có thể tái lập mapping TX–completion có điều kiện, nhưng giả định loss/tail độc lập với tải chỉ đóng dưới cấu hình lý tưởng hoặc chưa chứng minh được toàn miền vận hành. Dưới cận cấu trúc, 0 violation trên mẫu là phép kiểm, không thay thế chứng minh. Thiếu một lớp được báo riêng cho điểm đó.
- **STOP** đối với abstraction thử nếu không có floor dương hoặc mọi floor có kiểm định không duyệt được ca nào trong các cấu hình có ý nghĩa, hoặc dự báo lỗi không thể được đóng bằng các điều kiện đầu vào quan sát được. Kết luận giới hạn ở abstraction và test đã khóa, không suy rằng tất cả contract đều không thể.

Mốc 25% là tiêu chí khám phá để quyết định công sức của SYS1, không phải mức SLO triển khai hay thước đo đã áp dụng trong v05. Niêm phong thiết kế này và thiết kế arm native trước khi xem raw mới. Các sửa lỗi preflight và phép đo bổ sung sau outcome giữ provenance riêng.

## Cách kiểm cầu nối lý thuyết độc lập

Đặt các service opportunity tại các sự kiện cố định $e_i$ cách nhau $\Delta$. Gán arrival xảy ra trong $(e_{t-1},e_t]$ vào batch của opportunity $e_t$, với event cùng timestamp được xử lý theo thứ tự arrival trước service đã khai báo. Bước TX đếm SDU đã chuyển hết byte xuống MAC theo thứ tự FIFO. Với tail cận trên $\tau$ từ TX completion đến UE reassembly, đặt $D_\mathrm{tx}=\lfloor (D-\tau)/\Delta\rfloor$ trong verifier, chỉ xét $D_\mathrm{tx}\ge1$. Với gói đến ở batch t, truyền hết muộn nhất ở $e_{t+D_\mathrm{tx}-1}$ thì UE completion không quá $e_{t-1}+D$, không muộn hơn deadline thật. Khi một SDU bị drop hoặc tail bound không đúng, hàm bao này mất premise. Work còn byte tại TX là backlog của bước TX, còn SDU in-flight đã chuyển hết cần được tính trong điều kiện bảo đảm tail. Nếu ranh giới dùng trực tiếp UE completion như service một stage thì outstanding phải gồm cả hai nguồn.

Kiểm vét cạn bằng mọi arrival 0–2 SDU trong ba batch, mọi capacity 0–2 trong bốn opportunities, backlog 0/1/2, hai cận TX deadline sau khi trừ tail, và hai thời điểm ingress trong mỗi batch. Đối chiếu trace TX và UE đúng timestamp với bound từ verifier cũ. Dùng ba phản ví dụ cố định để tách tail vượt cận, credit service trước ingress, và bỏ work in-flight khi dùng completion boundary. Đây là phép kiểm tính đúng của cầu nối, tách với thí nghiệm native. Lịch capacity khai báo ở fixture không được dùng làm bằng chứng RAN native đáp ứng floor.
