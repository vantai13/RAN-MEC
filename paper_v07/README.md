# Long paper về kiểm cutover RAN–MEC

Bản IEEE letter ba trang được biên tập từ kết quả dưới đây theo mẫu SMR và O-RAN. [PDF letter](letter/LETTER_RAN_MEC.pdf) · [Mã nguồn Overleaf](letter/LETTER_RAN_MEC_OVERLEAF.zip) · [Quyết định biên tập](letter/README.md)

Bản đang dùng có phần ns-3 LTE/EPC, hiệu chỉnh cận theo block, chuyển miền EPA sang EVA và trần phân bổ động. Dựng phần bổ sung bằng `python3 ran_edition.py` và vẽ bằng `python3 ran_figure.py`. [Bản mới Markdown](MAIN_RAN.md) · [Bản mới PDF](LONG_PAPER_RAN.pdf) · [Report và raw](/home/vantai/brainstorm_idea/r2/reports/2026-12-07_huong3_ran_validation/REPORT.md)

Người phụ trách **Doan Van Tai**. Bản thảo nghiên cứu bằng tiếng Anh, soạn có hỗ trợ công cụ trí tuệ nhân tạo theo yêu cầu ngày 07/12/2026. Bản thảo chưa chọn tạp chí hoặc chuẩn trang nộp. [Manuscript](MAIN.md) · [Bảng số liệu tái tạo](NUMBERS.md) · [Báo cáo thực nghiệm](/home/vantai/brainstorm_idea/r2/reports/2026-12-07_huong3_long_paper/REPORT.md)

## Ranh giới claim và nguồn

| Nội dung | Cơ sở cần đi cùng |
|---|---|
| Điều kiện đủ cho chứng nhận | Chứng minh theo workload FIFO và đường bao điều kiện trong mục 3–4, kiểm vét cạn ca nhỏ và kiểm cận từ raw. Đo tỷ lệ miss bắt buộc có cận dưới dương cho số gói hợp lệ. |
| Lợi ích có giới hạn so với nhiều token bucket | Kết quả synthetic ở 64 byte và 8 ms với phân bổ khám phá trước, kèm độ nhạy mọi mức byte/deadline đã thử. Zero false approvals có điều kiện trên contract đã sinh. |
| Live TCP | Chỉ kiểm session dispatch, FIFO logic và định danh trên socket loopback. Mức phục vụ và clock deadline là lịch tổng hợp. |
| Tình trạng nguồn và novelty | Bản đọc local theo mục cho Do-Duy/Huynh, SMEC, Stress2Twin và Ding. Khaldi, Falk, Chu và Sun dựa vào abstract hoặc thông tin sàng chính thức theo hồ sơ prior. RFC 9320 và sách Network Calculus dùng cho cơ sở công cụ. Chưa xác lập novelty đối với lý thuyết cận. |

Trong phần tái lập, `python3 ledger.py` so số headline và bảng với artifact chấm. `python3 figure.py` với matplotlib sinh hình và JSON nguồn. Xuất bản PDF với Pandoc và Tectonic. Lưu thông tin công cụ đã dùng để hoàn thiện phần disclosure trước khi nộp. Điều kiện thực nghiệm còn mở là hai nguồn đo RAN–MEC độc lập có cận tải, cận phục vụ khi backlogged, mốc cutover và quan sát cùng packet ID.

Hai lượt yêu cầu Claude rà bản thảo và kiểm toán bị timeout, không có phản hồi dùng được. Bộ kiểm độc lập từ raw, phép vét cạn mô hình nhỏ và đối chiếu số liệu vẫn hoàn tất. Hồ sơ này chưa có thẩm định của người đọc ngoài nhóm thực hiện.
