# Kiểm prior gần nhất cho ứng viên kênh yếu (C1/K3) · Claude, 08/12/2026

Mức đọc là AI-T (Claude đọc có mục tiêu các đoạn liên quan). Tác giả chưa đọc. PDF nằm ngoài Git, ở `~/papers/r2/prior/weakchannel/` và `~/papers/r2/prior/`.

| Nguồn | Định danh đã kiểm | Đoạn đã đọc | Làm gì liên quan | Khác ứng viên ở đâu |
|---|---|---|---|---|
| SMEC, NSDI 2026 | PDF USENIX, text `ws_G3_ideas/sources/SMEC_nsdi26.txt` | §4.2 (dòng 700–720 của text), §5.3, §8 "Admission control for poor wireless channel conditions" | Lập lịch uplink theo ngân sách thời gian còn lại, request đã trễ được ưu tiên tối đa, quản lý RAN không xét kênh, early drop chỉ ở edge server | Tự nêu admission theo kênh là vấn đề mở, gợi ý ngắt dịch vụ theo kênh và dẫn Zipper |
| Zipper, NSDI 2024 | `https://www.usenix.org/system/files/nsdi24-balasingam.pdf` | §2 (tr. 843, đoạn Admission control), §4.3 và Hình 8 (tr. 847) | Slicing RAN đảm bảo SLA app, admission khi app đến theo bucket SNR và DNN dự báo phân bố băng thông, hợp đồng cỡ 5 phút | Tự nói không đề xuất phương pháp admission mới. Quyết định ở cấp app hoặc slice, không ở cấp từng request |
| O-JARA, arXiv 2612.07056v1 (04/12/2026) | arXiv API, tiêu đề khớp | Tóm tắt, §I, §II (PDF tr. 1–4) | HRL hai cấp, cấp cao chọn tỷ lệ admission theo lớp dịch vụ, cấp thấp cấp phát radio và compute. Kênh dùng giá trị trung bình trong mỗi bước, chú thích ở PDF tr. 4 nói biến thiên kênh trong khoảng đó chỉ 0,0057 dB. Chỉ mô phỏng | Admission theo UE và lớp, không drop hay giảm chất lượng từng request theo chi phí PRB tức thời |

Kết luận tạm. Trong ba nguồn đã đọc, quyết định cấp từng request dựa trên chi phí PRB tức thời và slack ở edge chưa được xác nhận là đã có. Đây không phải kết luận novelty. Chưa tìm forward citation của SMEC và Zipper, chưa đọc Tutti, ARMA, EdgeRIC ở góc admission. Việc này cần làm nếu phép thử R2 cho KEEP.

## Lượt tìm thêm lúc khoảng 14:09 (Claude, công cụ paper-search)

| Loại | Truy vấn hoặc hạt giống | Nguồn | Số trả về | Giữ |
|---|---|---|---:|---|
| keyword | `uplink scheduling deadline drop weak channel edge offloading 5G per-request admission` | arXiv (paper-search) | 0 | 0 |
| keyword | `channel-aware early drop frames uplink MAC scheduler augmented reality offloading SLO cell edge` | arXiv, xếp theo ngày | 0 | 0 |
| keyword | `deadline-aware uplink scheduling edge offloading admission` | arXiv | 0 | 0 |
| keyword | `channel-aware admission control latency-critical uplink offloading 5G deadline` | OpenAlex 15, Crossref 13, Semantic Scholar lỗi 429, dblp 0 | 28 | 0, phần lớn là tối ưu offload bằng mô phỏng, không drop theo kênh ở MAC |
| forward | SMEC arXiv 10.48550/arxiv.2601.19162 | OpenAlex | 6 | 2, xem dưới |

Ba truy vấn arXiv trả 0 kết quả có thể do công cụ lỗi, chưa xác nhận là không có bài. Cần chạy lại bằng arXiv API trực tiếp nếu ứng viên được giữ.

| Nguồn | Định danh | Mức đọc | Liên quan | Khác ứng viên ở đâu (tạm, chỉ từ tóm tắt) |
|---|---|---|---|---|
| AEGIS | arXiv 2605.02179 | AI-A | Admission theo ngân sách rủi ro từng user cho suy luận edge liên tục khi kênh suy giảm và edge quá tải | Cấp phát băng thông và compute tập trung, mô phỏng. Chưa rõ có drop từng request ở MAC không, cần đọc full text |
| Risk-Aware UAV scheduling | arXiv 2610.07101 | AI-A | Lập lịch uplink cân rủi ro vận hành với chi phí phục vụ update một hay nhiều slot, Max-Weight | Bài toán UAV thông tin tươi, không phải offload có deadline tới edge. Ý tưởng chi phí theo số slot gần với P5 |
