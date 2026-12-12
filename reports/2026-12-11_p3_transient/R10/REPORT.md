# Báo cáo R10

**Người phụ trách:** Doan Van Tai. Rà soát độc lập do Codex thực hiện ngày 11/12/2026 theo brief R10.

- **Định danh:** 13/15 khớp, 2/15 cần sửa tên venue hoặc tên theo phiên bản. Mẫu được lấy với seed 20261211.
- **Claim K2:** 8/10 khớp PDF, 1/10 sai locator (RemoteUAV) và 1/10 sai mô tả điều kiện (Yeregui). Cả 6 claim số trong K2/REPORT.md khớp trong phạm vi thí nghiệm gốc. RuralUL P99 là 191 ms (CI 99% 171–227) và 1.105 ms (911–1.475) cho PAAF PD và Switching, cùng anchor MNO1 trong replay 4 Mbps rural.
- **Counter-search:** 16 hàng so đối chứng gần, 14 hàng thiếu ít nhất một cột và 2 hàng thiếu bằng chứng đủ mức đọc. Chưa xác nhận được late share của frame UL quanh handover đồng bộ queue GPU đích với nhiều UE trên một mạng 4G/5G thương mại.
- **G3:** 3/22 VERIFIED, 14/22 PARTLY, 2/22 WRONG, 3/22 NOT FOUND. Các nhãn là trên các mục/nhóm phát biểu được kiểm. GBR-CC giảm freeze hơn 40% trong thử đi bộ, và playout latency giảm 35% trên 5G TDD. Dữ liệu chưa định lượng tỷ lệ frame trễ được cứu. CellReplay và 5G-MeMU phù hợp nhất cho bước đo transient UL capacity theo tiêu chí đã khóa.

[Review đầy đủ và các locator](REVIEW.md) · [Truy vấn và snowball](SEARCH_LOG.md) · [49 hồ sơ nguồn](sources.csv) · [Tiêu chí và seed](CHOICES.md)

## Kiểm chứng và giới hạn

Đã chạy `python3 -I fetch.py raw/official_urls.tsv` và các batch URL ở raw, `pdftotext -layout`, `pdftoppm`, `python3 -I verify.py`, `python3 -I verify.py --check`, `python3 -I -B test_verify.py` và `sha256sum -c` cho các manifest. Ba test đều PASS, hai bản JSON kiểm tra khớp byte. Rà soát dùng số đếm tài liệu cố định và CI do từng bài báo công bố. Không có mẫu trace/session độc lập cho bootstrap mới. Không phát sinh mô phỏng hoặc biểu đồ kết quả mới.

Các lượt máy cục bộ có bấm giờ dùng **15,09 CPU-s**, tổng **143,10 s wall**. Từ lúc khóa tiêu chí đến lần kiểm cuối đo được **1.207 s** (**20 phút 07 giây**), gồm thời gian đọc và tra cứu. Chi phí phía web và Semantic Scholar chưa đo. [Thời gian](/home/vantai/papers/r2/p3tr/R10/raw/timing.tsv), [test log](/home/vantai/papers/r2/p3tr/R10/raw/tests.log), [JSON số liệu](/home/vantai/papers/r2/p3tr/R10/raw/verification.json)

Các lỗi ảnh hưởng mức bằng chứng được giữ trong raw.

- Berlin IEEE DataPort, lần retry trả `curl: (28) Failed to connect to ieee-dataport.org port 443 after 11230 ms: Connection timed out`. DataCite xác nhận DOI và CC BY 4.0. Kích thước và quyền tải raw ẩn danh còn chưa rõ. [HTTP log](/home/vantai/papers/r2/p3tr/R10/raw/public3_fetch.tsv)
- SAGE và Handling Data Handoff, các cặp URL PDF trả **HTTP 403**. SAGE kiểm bằng abstract ACM và slide tác giả. Handling Data Handoff giữ mức abstract. [HTTP log lần 1](/home/vantai/papers/r2/p3tr/R10/raw/public3_fetch.tsv), [lần 2](/home/vantai/papers/r2/p3tr/R10/raw/public4_fetch.tsv)
- Wheels, lần đầu trả `curl: (28) Operation timed out after 22000 milliseconds with 6647893 out of 6726588 bytes received`. Lần sau tải đủ 6.726.588 byte, PDF hợp lệ 18 trang. [HTTP log](/home/vantai/papers/r2/p3tr/R10/raw/public2_fetch.tsv), [kiểm PDF](/home/vantai/papers/r2/p3tr/R10/raw/pdf_validation.tsv)
- ULR-MC5G, trang có HTTP 200, nút tải ghi `LOGIN TO ACCESS DATASET FILES`. Chưa tải raw ULR. [Metadata đã lưu](/home/vantai/papers/r2/p3tr/R10/raw/official/ULR.dataport.html)

Phép đo tiếp theo giảm bất định nhiều nhất là chênh lệch late-frame share UL giữa cửa sổ quanh HO và cửa sổ đối chứng trên cùng tuyến, gắn frame ID với RRC/MAC và enqueue/start/end tại GPU đích khi nhiều UE cùng sử dụng.

## Tệp

- [Mã tải nguồn](/home/vantai/papers/r2/p3tr/R10/fetch.py), [mã kiểm](/home/vantai/papers/r2/p3tr/R10/verify.py), [tests](/home/vantai/papers/r2/p3tr/R10/test_verify.py)
- [Manifest báo cáo](SHA256SUMS), [manifest riêng cho raw/code/PDF](/home/vantai/papers/r2/p3tr/R10/SHA256SUMS), [fingerprint các đầu vào tái dùng](/home/vantai/papers/r2/p3tr/R10/raw/reused_inputs.sha256)
