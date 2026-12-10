**Người soạn** Claude, 10/12/2026. Lane L3. Thư mục output `~/brainstorm_idea/r2/reports/2026-12-10_rediscovery/L3_survey/`. Đọc `briefs/BRIEF_COMMON.md` trước.

# L3. Khảo sát thất bại phía người dùng đã đo trên mạng di động có edge

## Câu hỏi
Trên mạng di động thật (4G, 5G NSA hoặc SA, thương mại hoặc testbed có stack thật), ứng dụng tương tác dùng edge hoặc cloud gần (AR, XR, cloud gaming, video thời gian thực, gọi video, suy luận AI từ xa, điều khiển từ xa, xe kết nối, trợ lý AI trên điện thoại) **thất bại ở đâu theo cách người dùng thấy được**, thất bại đó **kéo dài hay lặp lại bao lâu**, và **tầng nào gây ra** theo bằng chứng của bài.

## Phạm vi và ưu tiên
- Ưu tiên bài đo đạc và bài hệ thống năm 2022–2026 ở IMC, SIGCOMM, MobiCom, NSDI, MobiSys, CoNEXT, PAM, SenSys, INFOCOM, IEEE/ACM ToN, IEEE TMC, IEEE JSAC, và preprint arXiv gần đây. Bài cũ hơn chỉ khi là nguồn đo gốc được dùng nhiều.
- Gồm các nguyên nhân ở mọi tầng, ví dụ lập lịch uplink và BSR, tranh chấp với người dùng khác trong cell, cấu hình TDD, tiết kiệm năng lượng (DRX ở UE, ngủ cell hay giảm sóng mang ở trạm), kết hợp sóng mang, chuyển giao, đường truyền về core, điều khiển tắc nghẽn trên kênh di động, tranh chấp tính toán ở edge (GPU, CPU), chia sẻ phần cứng giữa RAN ảo hóa và ứng dụng, đa thuê bao, chính sách của nhà mạng. Không chọn trước nguyên nhân nào.
- Sàng lọc ít nhất 60 bài, giữ ít nhất 25 bài có số đo cụ thể. Không có giới hạn trên.

## Bảng tiêu chí cố định (`TABLE.csv`, kèm bản đọc được trong REPORT.md)
Mỗi dòng là một thất bại được đo trong một bài (một bài có thể có nhiều dòng). Cột:
1. id nguồn (khớp `SOURCES.csv`), locator;
2. ứng dụng và chỉ số người dùng (ví dụ trượt deadline, P99 latency, FPS, freeze, lỗi điều khiển);
3. mạng (nhà mạng, quốc gia, 4G hay 5G, NSA hay SA, thương mại hay testbed), điều kiện (cell bận, di động, giờ cao điểm);
4. độ lớn ở đuôi so với mục tiêu của ứng dụng;
5. tính kéo dài (thất bại kéo dài bao lâu, lặp bao thường xuyên, chiếm bao nhiêu phần thời gian). Không có số thì ghi "không báo";
6. tầng gây ra theo bài và loại bằng chứng (thí nghiệm có kiểm soát, tương quan, suy luận của tác giả);
7. cách khắc phục đã có (trong chính bài hoặc bài khác bạn tìm được), ai triển khai được (ứng dụng, nhà mạng, nhà sản xuất thiết bị, chuẩn), có cần sửa RAN không;
8. phần thất bại còn lại sau cách khắc phục nếu có số;
9. dữ liệu hoặc mã có công khai không.

## Việc thêm
- Mục riêng về các tính năng mạng có thể làm hại ứng dụng tương tác một cách lặp lại, mỗi mục có số đo nếu có (ví dụ DRX, ngủ cell, cấu hình TDD, giới hạn uplink, chính sách QoS mặc định của nhà mạng, chia GPU giữa vRAN và ứng dụng). Không có số đo thì ghi "chưa tìm thấy số đo".
- Mục riêng về các dataset và trace công khai có độ phân giải đủ để thấy thất bại theo từng frame hoặc từng giây trên mạng di động (tên, nội dung, độ phân giải, có thông tin RAN như PRB, MCS, BSR, cell ID không, license).

## Cấu trúc REPORT.md
Mục 1 tóm tắt 15 dòng gồm các thất bại kéo dài nhất có bằng chứng. Mục 2 bảng. Mục 3 tính năng mạng gây hại lặp lại. Mục 4 dataset và trace. Mục 5 những gì không tìm thấy hoặc không truy cập được. Mục 6 hạn chế.
