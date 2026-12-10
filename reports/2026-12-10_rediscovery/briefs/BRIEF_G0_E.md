**Người soạn** Claude, 10/12/2026. Lane G0-E. Output `G0/E_params/`, tài liệu tải về ở `~/papers/r2/rediscovery/g0/E/`. Đọc `briefs/BRIEF_COMMON.md`, `briefs/BRIEF_G0_COMMON.md`.

# G0-E. Tham số cho tính tay lối thoát và tần suất

Bạn chỉ tra và ghi tham số có nguồn. Claude sẽ tự tính lối thoát. Mỗi dòng trong `PARAMS.md` có: tham số, giá trị hoặc khoảng, đơn vị, điều kiện, nguồn và locator (với mã nguồn ghi repo, commit, file, dòng), mức chắc chắn (đo, tài liệu, suy luận).

## Cần tra
1. **GCC trong libwebrtc ở một commit cố định gần nhất.** Hệ số giảm khi overuse, tốc độ tăng nhân và cộng, điều kiện chuyển giữa hai chế độ, ước lượng dung lượng liên kết và cách kẹp phương sai, ngưỡng overuse thích nghi, điều kiện và tham số của probe sau khi rơi, field trial `WebRTC-BweRapidRecoveryExperiment` (mặc định bật hay tắt, có trong Chrome stable không, từ khi nào), pushback theo cửa sổ, ALR.
2. **Bộ điều khiển trong sản phẩm thật**: Chrome và Google Meet, Zoom, FaceTime, Microsoft Teams, Discord, GeForce Now, Xbox Cloud Gaming, Tencent (Pudica). Mỗi sản phẩm dùng gì nếu có nguồn công khai (bài, blog kỹ thuật, tài liệu). Không có thì ghi "chưa tìm thấy".
3. **Tần suất và độ dài sự cố vô tuyến ngắn** trên 4G và 5G thương mại: HARQ và RLC retransmission, RRC release và thiết lập lại, chờ grant, tải chéo, handover, theo từng nguồn đo (Domino, Teleop5G, RemoteUAV, Wheels IMC'23, các bài đo khác 2022–2026). Đơn vị là số sự kiện mỗi phút và độ dài.
4. **Dung lượng khả dụng** cho một UE trên 5G thương mại theo loại cell (FDD hẹp, TDD mid-band rộng, mmWave), UL và DL, trung vị và phân vị thấp, theo từng nguồn.
5. **Bitrate mục tiêu thường dùng** của gọi video, cloud gaming, video điều khiển từ xa (min, điển hình, max), có nguồn.
6. **Hiện trạng triển khai** của L4S trên 5G thương mại, 3GPP ANBR, và tín hiệu dung lượng phía thiết bị (Android, iOS) mà ứng dụng dùng được năm 2025–2026.

## Đầu ra
`PARAMS.md`, `SOURCES.csv`, `SEARCH_LOG.md`, tin nhắn cuối tiếng Việt tối đa 20 dòng.
