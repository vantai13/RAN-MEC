**Người soạn:** Claude, 11/12/2026, theo ủy quyền của tác giả. Tác giả chưa đọc kế hoạch này. Câu hỏi bên dưới là bản nháp UNCONFIRMED.

Nguyên văn ủy quyền: "oke tiếp tục thực hiện tự do đi, bạn cứ thực hiện quyét các thứ, exploration hay funtune tìm thửu có mechanism nào không, rồi mới đưa giai pháp hay system hay các thứ, mà bạn quyét có đúng không á, quyét phải có ảnh hướng thật, đừng có quyét lúc bài toán ổn định vì lúc nó k cần hệ thống phức tạp hay khkoong có mechanism đeer khai thác đâu, tiếp tục đi".

# Paper 3, vòng khám phá chế độ không ổn định (P3-TR), 11/12/2026

## Vì sao vòng này
- **E2 vừa xong** ([báo cáo](../2026-12-11_p3_e2/REPORT.md)). Các ứng viên cũ hoặc là artifact của bộ mô phỏng R-slot, hoặc là kiến thức hàng đợi cơ bản. Chúng đều nằm ở chế độ dừng (tham số cố định trong mỗi regime), nơi mô hình hàng đợi đơn giản đã đủ.
- **Tác giả yêu cầu:** chỉ quét nơi bài toán không ổn định và có ảnh hưởng thật, và quét phải đúng.

Vòng này làm ba việc, theo thứ tự:
1. **Đo trên dữ liệu thật** xem chế độ không ổn định (lái xe, đi bộ, cell đông, tín hiệu yếu, handover) xảy ra bao nhiêu, kéo dài bao lâu và làm trễ bao nhiêu frame của ứng dụng edge tương tác. So với chế độ dừng (đứng yên, tín hiệu tốt).
2. **Xây công cụ đúng trước khi quét:** mô phỏng bám trace (trace-driven), kiểu Mahimahi hay CellReplay. Dung lượng lấy từ trace đo thật, nên không có luật MAC tự chế. Nó phải tái tạo được độ trễ đo thật trước khi dùng.
3. **Chỉ khi bước 1 thấy ảnh hưởng thật** mới quét các chính sách hiện có (bitrate cố định, bộ điều khiển kiểu GCC, bỏ frame cũ ở UE, bỏ frame quá hạn ở GPU) so với một oracle biết trước tương lai. Mục đích là tìm khoảng trống và cơ chế; chưa đề xuất giải pháp.

## Câu hỏi (nháp, UNCONFIRMED)
Với ứng dụng edge tương tác nặng đường lên (AR, điều khiển từ xa), trên trace 4G/5G thật:
- dung lượng đường lên rơi dưới tốc độ ứng dụng bao nhiêu phần thời gian, mỗi lần bao lâu, và làm trễ bao nhiêu frame so với deadline;
- chế độ nào thì ảnh hưởng đáng kể, chế độ nào thì ổn định đến mức không cần hệ thống phức tạp?

## Lane
| Lane | Agent | Việc |
|---|---|---|
| T0 | Codex | Tiền đề trên trace thật: thống kê các đợt sụt dung lượng UL theo chế độ (CellReplay 2 nhà mạng × 6 chế độ, Real-Time Uplink, Wheels, Remote Piloting, Lithuania; thêm bộ công khai mở nếu cần). Đo trễ frame với nguồn tốc độ cố định và với nguồn oracle |
| T1 | Codex | Công cụ bám trace và kiểm nó: phát lại gói đo thật của Domino qua grant thật, so OWD với đo thật; phát lại theo đúng ngữ nghĩa CellReplay. Chỉ dùng công cụ để quét khi nó đạt mốc |
| K2 | Codex | Bảng so sánh các nghiên cứu 2021–2026 về điều khiển tốc độ và xử lý frame đường lên trong biến động di động cho ứng dụng edge, cùng dataset và baseline họ dùng |
| G3 | Gemini Neon xhigh | Độc lập: chế độ không ổn định nào trong RAN–MEC có ảnh hưởng thật và có cơ chế khai thác được, chế độ nào đã giải quyết xong |

Tối đa 3 Codex cùng lúc. Sau đó review độc lập, Claude kiểm, rồi báo cáo giai đoạn.

## Luật dừng
- Nếu T0 thấy chế độ không ổn định chỉ chiếm phần nhỏ thời gian, hoặc gây ít frame trễ (dưới khoảng 2% frame ở deadline 100 ms trong mọi chế độ có nguồn), thì báo đúng như vậy và không quét tiếp.
- Nếu T1 không tái tạo được độ trễ đo thật thì không dùng công cụ đó để kết luận.
- Không mở rộng vùng tham số không có nguồn để tạo tín hiệu.
- Không đổi vùng RAN–MEC.
- Dự báo của Claude: [CLAUDE_FORECAST.md](CLAUDE_FORECAST.md), có sha256 trước khi giao việc.
