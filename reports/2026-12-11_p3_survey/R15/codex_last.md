Đã hoàn tất R15 trong khoảng **35 phút**. Bảng gộp có **211 công trình và nguồn**, **14 bảng chéo** và **144 ô có 0–1 công trình** với ít nhất 3 công trình ở mỗi biên. Đã mã hóa **7/7** hàng bàn giao từ S2.

### Kiểm tra và độ phủ

- **Định danh, seed `20261211`** — 33 hàng, gồm **24 MATCH, 8 FIXABLE và 1 WRONG**. Hàng S3-089 ghép nhan đề và PDF của hai bài Colosseum. Bảng gộp phục hồi đúng hồ sơ DySPAN 2021.
- **Mã hóa, seed `20261212`** — 28 PDF, **171/204 ô đồng thuận (83,8%)**. Theo cột, C3 **75,0%**, C4 **92,9%**, C6 **96,4%**, C7 **89,3%**, C14 **82,1%**, C15 **82,1%**, `gain_regime` **64,3%** và I6 **100% trên 8 ô**.
- **Tìm kiếm** — Đã sàng 218 lượt nhan đề qua 8 lượt quét DBLP. Lượt keyword theo nhánh G, C, D và AI-RAN lần lượt là **40, 60, 133 và 80**. R15 có **32 hàng mã hóa**, trong đó 4 thuộc G, 3 thuộc C, 13 thuộc D và 3 thuộc AI-RAN. Danh sách G6 còn thiếu **11/18** công trình sau khi S2 bổ sung AoRA. R15 mã hóa **9** công trình phù hợp trong số đó.

### Ba phát hiện chính

1. **Bốn công trình** có coupling radio–compute, RAN thật và GPU thật. **Hai công trình**, SMEC và ARMA, có cả mã điều độ uplink và điều độ GPU.
2. **12 hàng** thuộc VLM/video. Trong nguồn đã rà, **0 hàng** xác nhận coupling giữa nhiều UE ở cả radio và compute. R15-019 đo VLM với tối đa **20 inference client** trên testbed AI-RAN dùng MIG cố định. Phép đo bao phủ hit rate và latency, còn chất lượng tác vụ chưa được đo. [R15-019](https://arxiv.org/abs/2602.23722)
3. `gain_regime` có tỷ lệ đồng thuận thấp nhất, **18/28 ô**. Ví dụ, DeVA báo **RMSE độ sâu giảm tới 47,48%** trong điều kiện của bài. Đại lượng này cần được giữ nguyên khi trích kết quả. [DeVA](https://doi.org/10.1109/TMC.2025.3588864)

### Kiểm chứng và tệp bàn giao

Đã chạy `python3 build_survey.py`, `python3 verify_survey.py` và `sha256sum -c SHA256SUMS`. **PASS** khi đối chiếu CSV với Excel, tính lại **633 ô bảng chéo** và kiểm ID lân cận của **144 ô thưa**. Các lỗi truy cập 403, 429 và lỗi chứng chỉ được ghi trong nhật ký. Một số công trình chỉ có abstract hoặc metadata. Khảo sát này không phát sinh cấu hình hay kết quả thí nghiệm mới.

- [Báo cáo REVIEW.md](/home/vantai/brainstorm_idea/r2/reports/2026-12-11_p3_survey/R15/REVIEW.md) · [Excel](/home/vantai/brainstorm_idea/r2/reports/2026-12-11_p3_survey/R15/SURVEY.xlsx) · [CSV gộp](/home/vantai/brainstorm_idea/r2/reports/2026-12-11_p3_survey/R15/merged.csv) · [Ô thưa](/home/vantai/brainstorm_idea/r2/reports/2026-12-11_p3_survey/R15/sparse_cells.md)
- [Script dựng bảng](/home/vantai/brainstorm_idea/r2/reports/2026-12-11_p3_survey/R15/build_survey.py) · [Số đếm JSON](/home/vantai/brainstorm_idea/r2/reports/2026-12-11_p3_survey/R15/metrics.json) · [Log kiểm chứng](/home/vantai/brainstorm_idea/r2/reports/2026-12-11_p3_survey/R15/VALIDATION.log) · [Nhật ký tìm kiếm](/home/vantai/brainstorm_idea/r2/reports/2026-12-11_p3_survey/R15/SEARCH_LOG.md) · [Danh mục cần toàn văn](/home/vantai/brainstorm_idea/r2/reports/2026-12-11_p3_survey/R15/PAYWALLED.md)