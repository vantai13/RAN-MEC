# Brief W: viết một bản thuyết minh đầy đủ cho một RQ (12/12/2026)

Bạn viết bản thuyết minh đề tài NCKH sinh viên (mẫu UIT) cho **một** RQ, làm cơ sở cho một bài long paper hệ thống. Người đọc là tác giả (sinh viên năm 3, Khoa Mạng máy tính và Truyền thông, UIT) và cán bộ hướng dẫn (TS. Huỳnh Văn Đặng). Văn bản viết bằng tiếng Việt.

## Đọc trước, theo thứ tự
1. `W_OUTLINE.md`: dàn ý bắt buộc, độ dài, văn phong.
2. `RULE_3C.md`: quy tắc viết 3C của cán bộ hướng dẫn (đúng, rõ, nhất quán, sở hữu đóng góp).
3. `SELECTION.md`: vì sao RQ này được chọn, các hướng bị loại.
4. `dossier/DOSSIER.md`, `dossier/refs.csv`, `dossier/SEARCH_LOG.md`, `dossier/PAYWALLED.md` (nếu có): bằng chứng chính. **Mọi số và mọi trích dẫn trong thuyết minh phải lấy từ đây hoặc từ `inputs/`.** Không lấy số từ trí nhớ.
5. `ideation/`: ba đề xuất độc lập; đọc phần của RQ này (ghi ở `SELECTION.md`). Số trong ideation chưa được kiểm; chỉ dùng khi dossier xác nhận.
6. `inputs/SURVEY_REPORT.md`, `inputs/PRIOR_EVIDENCE.md`, `inputs/SYSTEM_CHECKS.md`, `inputs/CLAUDE_CHECK_S1.md`, `inputs/merged.csv` (đếm lại số liệu khảo sát nếu cần, lõi là 108 hàng có `C1` khác `na` và `nr`).
7. `EXAMPLE_InSecLab_v3.2.md`: một thuyết minh cũ của tác giả, chỉ để tham khảo khung và mức chi tiết; không chép nội dung.

## Yêu cầu nội dung
- Theo đúng dàn ý A, B1–B4 và các phụ lục trong `W_OUTLINE.md`.
- **Nội dung I là phép thử tiền đề có cổng dừng**, lấy từ mục 8 của dossier. Ghi rõ: nếu không qua thì báo kết quả, quay lại bước chọn bài toán, không làm tham số khắc nghiệt hơn để cứu.
- Nêu rõ lối thoát đơn giản và luật đơn giản mạnh nhất (mục 5 dossier), và vì sao chúng có thể thất bại trong vùng tải đã nêu. Nếu dossier nói một luật có thể thắng, viết đúng như vậy và để phép thử tiền đề quyết định.
- Bảng baseline có nhãn cách tinh chỉnh (trên dữ liệu phát triển hay hậu kiểm).
- Mô hình hệ thống có công thức: biến quyết định, mục tiêu, ràng buộc. Ký hiệu nào cũng được giải thích ngay sau công thức.
- Thiết kế hệ thống có bảng thành phần × thách thức và mã giả cho thành phần chính.
- Tích hợp DT, 6G/AI-RAN, LLM, RL, world model: chỉ đưa vào nơi `SELECTION.md` và dossier cho thấy có lý do. Nếu không có lý do thì viết một đoạn ngắn nói rõ vì sao chưa dùng và điều kiện để dùng sau.
- Kế hoạch 9 tháng theo tháng, có cổng đi tiếp. Dự toán GPU theo giá đã tra trong dossier.
- B4: chuẩn IEEE, đánh số theo thứ tự trích, mỗi mục có DOI hoặc arXiv ID hoặc URL lấy từ `refs.csv`. Mục nào trong `refs.csv` ghi UNVERIFIED thì không trích cho nội dung; nếu cần nhắc thì ghi "(chưa kiểm được toàn văn)".

## Quy tắc không được vi phạm
- Không bịa số, kết quả, trích dẫn, trang hay câu nói. Số ước lượng ghi "ước lượng" và cách tính.
- Không viết "mới", "đầu tiên", "độc đáo", "lần đầu". Viết "chưa thấy trong các nguồn đã kiểm (tính đến 12/12/2026)".
- Không ghi tác giả đã đọc, đã hiểu hay đã duyệt. Đầu file ghi dòng nguồn gốc như dàn ý yêu cầu.
- Không ghi MSSV, e-mail, số điện thoại.
- Văn phong: không gạch ngang làm dấu câu, không ";", không "chứ không phải", không mở đoạn bằng chữ in đậm, câu ngắn.

## Đầu ra
Ghi `out/THUYET_MINH.md` (Markdown cho pandoc: bảng pipe, công thức `$...$` và `$$...$$`, không dùng HTML). Ghi dần theo từng phần lớn để không mất khi bị ngắt. Khi xong, ghi `out/NOTES.md`: những chỗ bạn không chắc, số nào thiếu nguồn, câu hỏi cho Claude. Không gọi `claude` CLI, không chạy agent khác.
