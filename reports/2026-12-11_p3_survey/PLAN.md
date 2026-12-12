# Vòng khảo sát bài toán: nhiều thiết bị gửi video qua uplink dùng chung tới GPU edge dùng chung (11/12/2026)

Claude soạn, theo yêu cầu tác giả tối 11/12: "khảo sát thật kĩ bài toán đó đi xem ngta đã làm gì và có kỉ thuật gì các thứ, điểm hạn chế bài toán đó ở đâu mà tôi có thể khai thác hay tôi có thể tích hợp gì vào Digital Twin, 6G, LLM, RL, Worldmodel, ... những vấn đề đang quan tâm hiện nay của bài toán".

**Đang ở bước nào trong quy trình của bạn:** bước 1, tìm rộng và hiểu bài toán. Chưa thiết kế thí nghiệm hay đề xuất hệ thống.

## Câu hỏi một dòng
Các hệ thống 2021–2026 cho bài toán "nhiều thiết bị gửi video/frame qua uplink không dây tới GPU edge dùng chung, có deadline và mục tiêu chất lượng" đã quyết định gì, dùng kỹ thuật gì, giúp được trong điều kiện nào, bỏ sót gì; và DT, 6G/AI-RAN, LLM/VLM, RL, world model đã thêm được gì thật vào bài toán này.

## Cách làm
- **Một bảng tiêu chí cố định** ([codebook](briefs/CODEBOOK.md)): quyết định gì, tài nguyên nào được mô hình cùng nhau, nhiều người dùng có ràng buộc chéo không, mô hình radio và GPU, thước đo trễ và chất lượng, động học, cách đánh giá, có so với luật đơn giản và oracle không, giúp ở vùng nào, hạn chế tự nêu và giả định ẩn, vai trò DT/6G/LLM/RL/world model. Mọi lane điền cùng bảng, gap đọc từ ô trống.
- **Ba lane Codex chạy song song** (tối đa 3):
  - **S1** bài toán lõi: 8 nhánh (thích nghi cấu hình, phân bổ băng thông + compute, edge inference biết RAN, GPU serving cho nhiều luồng, AR/XR nhiều người, split computing, VLM/LLM video ở edge, di động). [Brief](briefs/S1_core.md)
  - **S2** hướng tích hợp: DT, AI-RAN, phục vụ LLM/VLM ở edge, LLM làm bộ điều khiển, RL, world model, truyền thông ngữ nghĩa. Tách cái đã đo thật với cái chỉ là tầm nhìn. [Brief](briefs/S2_integration.md)
  - **S3** xu hướng và tài nguyên: survey và thách thức mở, đếm bài theo năm ở các venue lớn, chuẩn 3GPP Rel-18–20 và AI-RAN Alliance, dataset/trace/simulator/profile GPU có sẵn. [Brief](briefs/S3_trends.md)
- **Một lane Gemini Neon độc lập** (G6): ý kiến chuyên gia riêng, không thấy kết quả Codex. Claude kiểm mọi nguồn nó đưa. [Brief](briefs/G6_gemini.md)
- **Brief trung lập:** không nhắc hồ sơ của bạn, SMR hay ORAN, để các agent không bị dẫn hướng.
- **Claude khóa dự đoán trước** ([CLAUDE_VIEW.md](CLAUDE_VIEW.md), sha256 8ce067c9…) để thấy khảo sát làm đổi nhận định chỗ nào.

## Sau khi các lane xong
1. Một lane review độc lập (Codex) kiểm danh tính bài, locator và mã hóa trên một mẫu ngẫu nhiên, và mã hóa nốt các bài S2 chuyển sang S1.
2. Claude gộp bảng, làm bảng chéo, đọc gap từ ô trống, đối chiếu với G6 và với kết quả phát lại của ta (luật đơn giản đã gỡ phần lớn frame trễ).
3. Báo cáo tổng hợp tiếng Việt: bản đồ bài toán, kỹ thuật, khi nào hệ thống giúp, hạn chế khai thác được, cơ hội tích hợp DT/6G/LLM/RL/world model, xu hướng, vài hướng bài hệ thống ứng viên kèm điều kiện "phải xảy ra gì thì hệ thống mới cần" và lối thoát đơn giản cần kiểm trước. Tối đa 3 câu hỏi cho bạn.

Thời gian dự kiến: các lane 3–5 giờ, review khoảng 1–2 giờ.

## Trạng thái 21:05
- 20:57 Codex hết credit ("Your workspace is out of credits"). Đã lưu: S1 báo cáo + bảng 58 bài + 10 bài nên đọc; S3 báo cáo + xu hướng + thách thức + chuẩn + tài nguyên; S2 bảng 60 bài + nhật ký, **chưa có báo cáo S2**.
- G6 xong, Claude đã kiểm 38/38 mã nguồn ([G6/CLAUDE_CHECK.md](G6/CLAUDE_CHECK.md)).
- Chờ tác giả đổi tài khoản Codex. Sau đó chạy: S2 viết nốt báo cáo ([ghi chú](S2/CLAUDE_NOTE.md)); R15 review độc lập + gộp + Excel ([brief](briefs/R15_review_merge.md)). Claude không làm thay Codex.

## Trạng thái 21:55
Xong. S2 chạy nốt và R15 review/gộp chạy lại lúc 21:03 sau khi tác giả nạp lại credit Codex, xong lúc 21:15 và 21:40. Claude kiểm lại các số và mã trích dẫn với `R15/merged.csv` và bảng của từng lane, rồi viết [báo cáo tổng hợp](REPORT.md).
