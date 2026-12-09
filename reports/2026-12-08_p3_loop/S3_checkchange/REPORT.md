**Người thực hiện** Codex (job S3, theo brief do Claude soạn). Tác giả chưa đọc.

# Báo cáo S3 · Kiểm tra trước khi áp dụng thay đổi RAN–MEC

## A. Đã thực hiện

Sàng lọc **166 bản ghi, 157 công trình phân biệt** từ bảy lô truy vấn. Đọc có mục tiêu **28 PDF**, gồm 25 bài chính và ba đối chứng liền kề. Dùng 17 PDF có sẵn và tải 11 PDF mở. Số bài theo năm 2023–2026 lần lượt là **1, 4, 3, 18**, cộng hai bài nền tảng trước 2023. Trong mẫu chọn lọc, nhóm RAN/xApp tăng rõ nhất vào 2026. Phân bố này chịu ảnh hưởng của bộ lọc theo năm và việc dùng cả preprint. [Nhật ký](SEARCH_LOG.md) · [Tổng hợp](TREND.md)

## B. Đã chạy và kiểm tra

**PASS** `find`, `grep`, `pdftotext -layout`, `pdfinfo`, `cmp -s` và `pdftoppm -f 11 -l 11` cho việc rà kho, truy vết bản PDF và kiểm bảng kết quả bài TNSM. **PASS** `python3` với `csv.DictReader` và `json.loads` cho 28/28 dòng codebook, 11/11 PDF tải và mẫu số sàng lọc. Tính lại cờ M10 trên CSV đã lưu khớp **592/592 cell** tại cửa sổ 100/200 ms, 6 seed train và 6 seed test mỗi cell. `H_fixed` có 2 cờ G1 max-gap ở release clock, `H_switch` có 0. Bốn kill test trong TREND là thiết kế thí nghiệm. Lượt S3 chưa chạy simulation mới. [Chi tiết lệnh và lỗi](SEARCH_LOG.md)

## C. Kết quả định lượng từ nguồn

| Nguồn và điều kiện | Kết quả với đối chứng |
|---|---|
| Polverini, 1.000 lượt mô phỏng test | Delay conflict precision **95,6%**, recall **84,1%**, đối chiếu nhãn từ mô phỏng sự kiện. PoC POX/Mininet đo **9,6 ms** trung bình qua 5 mẫu cho mô hình throughput. |
| SafeSliceTwin, topology chưa thấy, trung bình 5 lượt train | Duyệt sai **0,7%**, fallback **15,1%**, so với **2,9%** duyệt sai và **0%** fallback khi dùng point threshold trên cùng mô hình. Suy luận trung bình **30,8 ms** so với **34,7 ms** của RouteNet-Fermi. |
| Stress2Twin, Kubernetes, ramp 50–1.650 request/s | **0/33** pha false-safe với guard, **21/33** với steady-state-only. Trên 1.650 request/s, cả hai **3/7**. Kết quả là của một ramp, có thêm một lượt tải không đơn điệu. |
| EdgeWarp, CarMap mặc định | Blocking migration **82,4 → 6,8 ms** so với reactive migration. Chênh **75,6 ms** (calculation), thuộc thiết lập handover của bài. |

[Vị trí bảng, baseline và phạm vi đánh giá](TABLE.md)

## D. Tệp kết quả

[LOCAL.md](LOCAL.md) · [TABLE.csv](TABLE.csv) · [TABLE.md](TABLE.md) · [SEARCH_LOG.md](SEARCH_LOG.md) · [search_records.json](search_records.json) · [PAYWALLED.md](PAYWALLED.md) · [TREND.md](TREND.md) · [Thư mục PDF](/home/vantai/papers/r2/p3loop/S3)

Tệp `codex_last.md` có sẵn nhưng rỗng. Nhật ký lần trước được đọc để xác định trạng thái. Lượt khảo sát dùng cấu hình M10 có sẵn làm căn cứ. Không có cấu hình thí nghiệm, mã nguồn hay biểu đồ mới.

## E. Kết luận

Độ trễ của dịch vụ đang chạy đã được kiểm trong SDN, slice admission và Kubernetes. Bằng chứng về deadline cấp frame qua một cutover bảo trì cùng RAN còn thiếu. Bốn phép thử tập trung vào **migration break**, **frame drain**, **điều kiện mở ingress** và **certificate có fallback**. Xếp migration break và frame drain trước vì chúng tác động trực tiếp đến thời gian frame nằm tại MEC. Hiệu quả trên Paper 3 vẫn cần kiểm chứng.

Hai MCP không chạy vì cơ chế phê duyệt tương tác không khả dụng. OpenAlex, Crossref, thư viện và nguồn chính thức bù phần tìm kiếm. Ba bài cần truy cập thư viện được ghi riêng. Một bài IEEE Access chưa lấy được PDF trong phiên. Bản đọc 6G-TWIN có hai giá trị không khớp cho tác động khi giảm một pod, nên phép tính đòn bẩy bỏ qua điều kiện đó. [Lỗi truy cập và số liệu mâu thuẫn](TREND.md) · [Danh sách lấy bài](PAYWALLED.md)
