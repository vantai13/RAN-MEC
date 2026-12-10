**Người soạn** Claude, 10/12/2026. Lane G0-L. Output `G0/L_prior/`, PDF ở `~/papers/r2/rediscovery/g0/L/`. Đọc `briefs/BRIEF_COMMON.md`, `briefs/BRIEF_G0_COMMON.md`.

# G0-L. Bài trước gần nhất cho H-AMP

## Câu hỏi
Những công trình nào (2018–2026, ưu tiên 2022–2026) đã đo hoặc xử lý việc bộ điều khiển tốc độ của video tương tác (WebRTC, cloud gaming, gọi video, video điều khiển từ xa) **phản ứng sai với sự cố ngắn ở RAN** hoặc **hồi chậm sau sự cố** trên mạng di động? Phần nào còn chưa được xử lý?

## Bắt buộc kiểm (lookup) rồi mở rộng (keyword, backward, forward)
PAVE, L4Span, OCC, Pudica, ACE (SIGCOMM 2025), Zhuge, PBE-CC, SCReAM, GCC và các field trial liên quan trong libwebrtc, Salsify, Sprout, Verus, ABC, Vidaptive, Mowgli, OnRL, Loki, Converge, Tambur, Hairpin, StreamGuard, Media-over-Multipath-QUIC, Athena (HotNets 2024), Domino, QCON, 3GPP ANBR (RAN-assisted codec adaptation), L4S trên 5G (ECN marking theo 3GPP Rel-18). Trích dẫn xuôi của Domino, PAVE, QCON, Pudica. Ít nhất 40 bài sàng lọc.

## Bảng tiêu chí cố định (`TABLE.csv` và trong REPORT)
Cột: id, bài, năm, venue, DOI hoặc arXiv; vấn đề nhắm (kích sai do trễ không tắc nghẽn, hồi chậm sau sự cố, cả hai, khác); thông tin dùng (chỉ đầu cuối, cần RAN hoặc RIC, nghe lén PHY, cần nhà mạng); ai phải thay đổi gì để triển khai; đánh giá ở đâu (5G thương mại, trace replay, testbed, mô phỏng); có báo thời gian hồi sau sự cố không và bao nhiêu; phần còn lại theo chính bài; mức đọc và locator.

## REPORT.md
Mục 1 tóm tắt 10 dòng, gồm câu trả lời trực tiếp: có bài nào xử lý hồi chậm sau sự cố, chỉ dùng thông tin đầu cuối, đánh giá trên 5G thương mại không. Mục 2 bảng. Mục 3 ba bài gần nhất, mỗi bài nửa trang (làm gì, giả định, phần còn lại, locator). Mục 4 những gì chưa tìm thấy trong các nguồn đã kiểm. Mục 5 bài cần tác giả tải qua trường.
