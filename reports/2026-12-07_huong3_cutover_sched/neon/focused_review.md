**Đánh giá cho Đoàn Văn Tài**

**1. Trùng lặp với nghiên cứu trước**
- *Trùng cao:* **ETSI TS 36.213** đã chuẩn hóa partial RBG cuối (Type 0), nên sửa ns-3 cắt xuống 24 PRB chỉ là tuân chuẩn mô phỏng, không phải đóng góp mới. **Falk (RTNS'19)** (dịch vụ biến thiên) và lý thuyết lập lịch quá tải cổ điển (tối đa hóa số gói đúng hạn) trùng mạnh với chọn SDU theo hạn chót.
- *Trùng thấp:* **SMEC (NSDI'26)** và **Khaldi (OJCOMS'26)** tách độ trễ và kiểm thử MEC trên Containernet, không chạm khớp nối RBG–RLC. **Cohen (SPL'23)** và **Peralta (VTC'22)** xử lý bất định kênh/OLLA; pilot hiện không mất gói nên cần kiểm chứng thêm khi bật nhiễu và OLLA.
- *Rủi ro:* Chỉ nêu mốc 24/25 PRB (6/12→12/12) tại 29 SDU cũ (15.302 byte) dễ bị bác là hiệu ứng biên của lỗi ns-3; cần quét đa tải và băng thông.

**2. Hai baseline mạnh nhất**
Đều giữ phát hành ứng dụng gốc, bảo vệ hạn chót SDU cũ, tính từ chối là miss và xác minh PHY chạy partial RBG:
1. **25-PRB chuẩn TS 36.213 + EDF loại gói không khả thi (drop-if-late):** Vượt xa 25-PRB FIFO; bác nghi vấn lợi ích chỉ nhờ sửa ns-3 hay vượt FIFO.
2. **24-PRB (ns-3 RBG floor) + chính bộ admission nhận biết số hạn chót:** Cô lập độ mịn tài nguyên, chứng minh admission tối ưu một mình vẫn gãy (6/12).

**3. Một đóng góp duy nhất có thể bảo vệ**
*Đồng thiết kế admission tối đa hóa số SDU đúng hạn (bảo vệ tồn đọng cũ) khớp chính xác độ mịn dịch vụ cấp PRB/partial-RBG khi quá tải cutover.* Giá trị nằm ở chứng minh **ràng buộc kép**: thiếu một vế đều thất bại.

**4. Hai tựa bài để Codex xác minh trước khi trích dẫn (chưa kiểm chứng)**
1. *"An n Job, One Machine Sequencing Algorithm for Minimizing the Number of Late Jobs"* (Moore) — lý thuyết tối đa hóa số tác vụ đúng hạn.
2. *"Two-Level Downlink Scheduling for Real-Time Multimedia Services in LTE Networks"* (Piro et al.) — chuẩn lập lịch MAC LTE theo hạn chót.
