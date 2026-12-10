**Người soạn** Claude, 10/12/2026. Brief cho một agent độc lập. Bạn làm trong workspace này, không có đầu ra của agent nào khác.

# Giai đoạn 2. Tìm hiện tượng còn chưa được giải, lấy người dùng làm trung tâm

## Bối cảnh
Workspace của bạn chỉ có các bài gốc, bạn tự đọc:
- `papers/` chứa PDF và bản text của SMEC (NSDI 2026, hệ thống quản lý tài nguyên RAN và edge theo SLO), QCON (NSDI 2026, dùng kết nối kép để giữ chất lượng video thời gian thực), EdgeRIC (NSDI 2024), Zipper (NSDI 2024), ARMA (MobiSys 2025). Đọc SMEC kỹ nhất, rồi QCON, rồi ba bài còn lại.

## Việc phải làm
Đề xuất **tối đa ba hiện tượng** chưa được giải, theo thứ tự bạn tin nhất. Hiện tượng là một thất bại người dùng thấy được, không phải một phương pháp. Với mỗi hiện tượng, viết:
1. **Thất bại ở người dùng.** Ứng dụng, chỉ số, độ lớn ở đuôi, điều kiện mạng. Có locator (tên bài, trang, hình, hoặc bảng).
2. **Tính kéo dài.** Thất bại kéo dài bao lâu hoặc lặp bao thường xuyên. Một sự kiện ngắn và hiếm (vài chục ms, vài lần mỗi phút) thường không đủ chỗ để cải thiện. Nếu không có số thì ghi rõ.
3. **Chuỗi nguyên nhân.** Từ chỉ số người dùng truy ngược về tầng gây ra. Mỗi mắt xích ghi là đã đo, đã suy luận trong bài, hay là giả thuyết của bạn.
4. **Vì sao hệ thống đã có không gỡ được.** SMEC, QCON và các cách khắc phục khác bạn biết có nguồn. Chỉ ra giả định cụ thể của chúng bị vi phạm, có locator.
5. **Lối thoát rẻ nhất.** Cách đơn giản nhất mà người vận hành hoặc nhà phát triển ứng dụng đã có thể dùng (ví dụ hạ bitrate, đặt server gần hơn, cấu hình tĩnh, mua thêm tài nguyên). Tính tay xem lối thoát đó đủ hay không, với tham số có nguồn.
6. **Phép kiểm trong một ngày.** Một phép đo hoặc phân tích dữ liệu có sẵn, làm được trong một ngày không cần SDR, cho biết hiện tượng có thật và đủ lớn hay không. Nêu kết quả nào sẽ làm bạn bỏ hiện tượng này.
7. **Điều gì sẽ giết nó.** Bằng chứng nào, nếu tìm thấy, cho thấy hiện tượng đã được giải hoặc không quan trọng.

Sau ba hiện tượng, thêm một mục ngắn về **các hiện tượng bạn đã cân nhắc rồi loại**, mỗi hiện tượng một dòng kèm lý do.

## Luật
- Không đề xuất thuật toán hay hệ thống. Không viết "novel", "chưa ai làm", "research gap". Dùng "chưa tìm thấy trong các nguồn đã kiểm".
- Mọi con số phải có locator hoặc ghi rõ là ước lượng của bạn.
- Có thể tra web nếu cần, ghi rõ URL. Không bịa DOI hay venue. Không chắc thì ghi "chưa kiểm".
- Đầu ra là `out/PHENOMENA.md`, tiếng Việt, tối đa khoảng 4 trang.
