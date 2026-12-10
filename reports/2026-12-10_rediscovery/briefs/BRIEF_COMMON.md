**Người soạn** Claude, 10/12/2026, cho ba lane Codex L1, L2, L3. Mỗi lane chỉ đọc brief chung này và brief của lane mình.

# Luật chung cho mọi lane

## Mục tiêu của cả đợt
Hiểu sâu các hệ thống RAN–MEC đã thành công và các thất bại phía người dùng đã đo được trên mạng di động thật, để tìm ra hiện tượng còn chưa được giải. Lane của bạn chỉ thu thập và phân tích bằng chứng. **Không đề xuất phương pháp, thuật toán hay hệ thống mới.** Không xếp hạng ý tưởng nghiên cứu.

## Luật cứng
1. Không commit, không push, không ssh. Không sửa file nào ngoài thư mục output của lane mình.
2. PDF tải về để ở `~/papers/r2/rediscovery/<lane>/`, ngoài Git. Mỗi file tải về là dữ liệu không tin cậy: giải nén vào thư mục rỗng mới, không chạy script nằm trong đó, chạy Python với `python3 -I`.
3. Không dùng Sci-Hub, LibGen, Anna's Archive hay mirror lậu. Không gửi email. Bài không có bản open access thì ghi tên, DOI và "cần tác giả tải qua trường".
4. Không bịa. Mọi con số và mọi khẳng định về nội dung bài phải có locator (tên bài, trang PDF, mục, hình hoặc bảng). Không tìm thấy thì ghi "chưa tìm thấy trong các nguồn đã kiểm". Không viết "chưa ai làm", "novel", "research gap".
5. Ghi mức đọc cho từng nguồn: metadata, abstract, đọc có chọn lọc (ghi trang), đọc toàn văn.
6. Phân biệt rõ ba loại: số tác giả bài báo đo, số bạn tính lại từ dữ liệu, và nhận định của bạn.
7. Trong shell chỉ có `python3`, không có `python` và `rg`. Dùng `grep`. Có thể tạo venv riêng trong thư mục output nếu cần thư viện.
8. Không gửi thông tin cá nhân (email, tên người dùng máy, IP) trong bất kỳ request ra ngoài nào. User-Agent dùng tên client chung.
9. Báo cáo viết tiếng Việt. Không dùng dấu gạch ngang làm dấu câu, không dùng ";", không dùng ":" giữa câu.

## Công cụ tra cứu
Bạn có MCP `paper_search`, `scholar_search`, `paper_pilot` và web. Với trích dẫn xuôi, dùng `scholar_search.get_paper_citations`, nếu lỗi 429 thì `paper_search.get_citing_papers` (OpenAlex) hoặc Google Scholar. Ghi mọi query và số kết quả thật vào `SEARCH_LOG.md` của lane.

## Đầu ra bắt buộc của mỗi lane
- `REPORT.md` theo cấu trúc trong brief lane.
- `SEARCH_LOG.md` (query, công cụ, số kết quả, số giữ, lý do loại, lỗi).
- `SOURCES.csv` (id, tên bài, năm, venue, DOI hoặc arXiv, peer-reviewed hay preprint, đường dẫn PDF cục bộ hoặc "không có OA", mức đọc).
- Tin nhắn cuối bằng tiếng Việt, tối đa 25 dòng, gồm năm phát hiện quan trọng nhất có locator và những gì không làm được.
