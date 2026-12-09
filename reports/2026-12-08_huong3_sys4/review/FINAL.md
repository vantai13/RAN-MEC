# Phản biện SYS4 · Claude Opus 5.5 XHigh

08/12/2026. Phản hồi nguyên văn cho brief gọn đối chiếu số liệu SYS4.

**Lỗi suy luận lớn nhất cần tránh:** coi 1 win (+2.78 pp), hay 3 win ở sensitivity, là giá trị **do thông tin receiver**. MAC0 thắng đúng các case đó và cứu đúng 7 miss. Ideal và 1 ms cho cùng grant và packet ID. Vậy lợi ích đến từ cấp phát sớm hơn, không phải từ phối hợp RAN-MEC. Chiều ngược lại cũng sai: chỉ có 1 cặp bất đồng, p=0.5, nên đây là thiếu bằng chứng, không phải bằng chứng "vô giá trị".

**NARROW + STOP giảm RTT:** hợp lý, nhưng chỉ cho setup đã test. Mục tiêu tiền định (+10 pp, p<.05) không đạt. 0 ms và 1 ms trùng khớp hoàn toàn, nên không còn dư địa giảm RTT. Không suy rộng sang skew/stale thật (chỉ audit trong ideal model), nhiều epoch, hay airtime thật.

**Còn hỗ trợ System paper:**
1. 0 đảo timely→late cho old và rival so với incumbent.
2. Property 1, có điều kiện và chỉ áp dụng cho old.
3. Kết quả giới hạn: expiry lending bị chặn ngang đã thu gần hết giá trị. Đây là insight thiết kế.
4. Overhead logic thấp (median 416 B, chưa tính airtime).
5. Timeline tái lập chính xác.
