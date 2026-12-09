# Quan điểm của Claude về hướng duy nhất (khóa 09/12/2026 trước khi đọc Codex D và Gemini D)

Claude chấm theo bộ tiêu chí trong `PLAN.md`, chỉ dùng `FACTS.md` và các báo cáo cũ. Chưa tra literature mới. Đây là dự đoán để so với hai agent, có thể sai.

| Hướng | K1 độ lớn | K2 tần suất | K3 khả thi | K4 thang baseline | K5 chỗ cho phương pháp | K6 tiềm năng | K7 prior (ngược) | Tổng | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|
| A scheduler biết cutover | 1 | 3 | 5 | 3 | 1 | 2 | 3 | 18 | Đỏ ở K5. Cận 0,67 frame mỗi lần |
| B migration gắn handover | 4 | 2 | 4 | 5 | 3 | 4 | 2 | 24 | Tổn thất lớn mỗi lần (khoảng 12 frame ở copy dài) nhưng chỉ xảy ra khi qua ranh giới edge. Rủi ro lớn nhất là EdgeWarp báo 0% miss trên CarMap |
| C codec qua cutover | 3 | 2 | 3 | 3 | 2 | 2 | 3 | 18 | Tổn thất codec chỉ đo trong mô hình, cần đường cong bitrate thật |
| D RAN và compute theo SLO | 5 | 5 | 2 | 4 | 2 | 5 | 2 | 25 | Vấn đề lớn và liên tục, nhưng không có dữ liệu cho quyết định thay thế. SMEC cố định đã bằng oracle 6/6 ở chọn scheduler |
| E nhiều migration chung đường | 2 | 2 | 3 | 3 | 4 | 3 | 2 | 19 | Chưa đo gì. Cần dựng harness mới |
| F cutover bảo trì | 2 | 2 | 4 | 2 | 1 | 2 | 3 | 16 | Đỏ ở K5. Oracle bằng baseline 30/72 |

## Chọn
Claude chọn **B**, migration state edge gắn với handover cho XR/AR. D có tổng cao hơn một điểm nhưng K3 bằng 2 (thiếu dữ liệu cho quyết định thay thế, thư mục kết quả testbed của SMEC rỗng) và K5 thấp, nên trong hai tuần khó ra bằng chứng đáng tin. B có mô hình cài được, tham số lấy được từ chuẩn và paper, và thang baseline dày từ đơn giản tới mới (không di trú, di trú khi handover, live pre-copy, pre-sync theo gợi ý handover kiểu EdgeWarp, các cơ chế 3GPP CHO và DAPS, ReSync TMC 2026).

## Điều kiện để B còn tiềm năng
- Baseline mới nhất cài đúng theo paper phải còn cách oracle rõ ràng trong vùng tham số thực tế. Nếu pre-sync theo gợi ý đã sát oracle thì K5 tụt về 1 và hướng chỉ còn giá trị tối ưu tham số.
- Mô hình phải có bất định từng lần có nguồn (thời điểm handover do kênh và di chuyển, tốc độ copy backhaul, tốc độ ghi đè bộ nhớ, sai số dự đoán ô đích). Mô hình tất định cũ không đủ.
- Kích thước state và băng thông giữa các edge phải có nguồn. Nếu state thực tế của dịch vụ XR chỉ vài MB thì tổn thất nhỏ.

## Dự đoán để so
- Ít nhất một trong hai agent cũng xếp B hoặc D đứng đầu. Khả năng khoảng 70%.
- Pre-sync theo gợi ý (kiểu EdgeWarp) sẽ đứng gần oracle khi state nhỏ và gợi ý đến sớm, còn cách oracle nhiều nhất khi state lớn so với thời gian báo trước. Khả năng khoảng 60%.

## Phụ lục 10:01, viết trước khi đọc bất kỳ đầu ra nào của Codex D hoặc Gemini D
Lúc đọc lại code mô hình, Claude thấy 24/25 cell tổn thất lớn của vòng 3 nằm ngoài vùng có nguồn của mô hình. Trong vùng có nguồn chỉ 7/40 cell UMa mất từ 0,5 frame, lớn nhất 4,5 frame. FACTS.md bản đầu thiếu chi tiết này nên Claude dừng hai job (chưa ghi đầu ra nào), sửa FACTS.md rồi chạy lại. Hash bản khóa ở trên giữ nguyên trong `logs/claude_view.sha256`.
Sửa điểm của Claude. B ở K1 hạ từ 4 xuống 2 (tổn thất lớn chỉ có ở tham số chưa có nguồn), tổng còn 22, thấp hơn D (25). Claude vẫn nghiêng về B vì K3 của D bằng 2, nhưng độ chắc giảm. Hướng B chỉ còn tiềm năng nếu tìm được nguồn cho dịch vụ có state lớn hoặc tốc độ ghi đè cao (ví dụ Falcon báo truyền state 600 tới 1.500 ms). Nếu không có nguồn, Claude sẽ theo hướng mà hai agent chấm cao hơn khi bằng chứng của chúng đứng.
