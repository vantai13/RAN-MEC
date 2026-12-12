# R15 · Kết quả rà soát và gộp khảo sát

**Doan Van Tai · 11/12/2026**

R15 gộp **211 công trình và nguồn** từ S1–S3 và 32 hàng mã hóa bổ sung. Bảng có **14 bảng chéo** và **144 ô có 0–1 công trình** với hai margin từ 3 trở lên. Xem nhận định theo từng phần và bảng lỗi từng lane trong [REVIEW.md](REVIEW.md).

| Hạng mục | Kết quả |
| --- | --- |
| Định danh, seed 20261211 | 33 hàng. MATCH 24, FIXABLE 8, WRONG 1. |
| Mã hóa, seed 20261212 | 28 PDF và 204 ô. AGREE 171/204 (83,8%). |
| Độ phủ G6 | 11/18 công trình vắng ở snapshot cuối. R15 mã hóa 9 công trình phù hợp. |
| Chuyển giao từ S2 | Mã hóa 7/7. Hai công trình được bổ sung, năm công trình đã có trong S1. |
| Độ phủ VLM/video | 12 hàng C1 VLM-LLM-video. Trong tập đã rà, 0 hàng có C6 radio-and-compute. |

Mức đồng thuận thấp nhất là gain_regime (**64,3%**). Cần giữ đúng điều kiện, baseline và đại lượng khi dùng số liệu của từng bài. Các ô ít công trình trong bảng mô tả độ phủ nguồn đã kiểm. Các hàng cần thêm toàn văn được ghi riêng trong danh mục truy cập.

- [Bảng gộp](merged.csv) · [Excel](SURVEY.xlsx) · [Ô thưa](sparse_cells.md)
- [Mã hóa R15](TABLE.md) · [Handoff](handoff_core.csv) · [Nguồn cần toàn văn](PAYWALLED.md)
- [Nhật ký tìm](SEARCH_LOG.md) · [Số đếm](metrics.json) · [Xác minh](VALIDATION.log)
