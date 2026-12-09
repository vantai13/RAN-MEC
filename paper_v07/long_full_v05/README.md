# Long paper RAN–MEC v05 · bản dài cho tác giả rút gọn

Người phụ trách **Doan Van Tai**. Đây là bản thảo hỗ trợ soạn bằng AI, tiếp nối bản v04 ngày 07/12/2026. Bản dài giữ cấu trúc IEEEtran và author block đã xác nhận. Giải thích riêng lý thuyết và phương pháp đo, P1/P4, kết quả profile mới, block service, phép đo socket, và sự kiện RLC native. Giữ các kết quả phân biệt được gói trễ theo FIFO, cận dưới hợp đồng, và dữ liệu grant/completion.

## Provenance

- Codex thực hiện thí nghiệm P5 và tích hợp kết quả vào bản thảo.
- Agent radio thực hiện instrument ns-3 LTE và replay C++ của panel P5.
- Agent general chạy thí nghiệm khớp theo nhóm trên profile mới và audit wire.
- Agent prior đối chiếu prior work và lưu nhật ký dưới P7.
- Gemini 4 Hydrogen soạn các đoạn về P4, panel block và timing mới, và phần LTE native từ ba brief tách riêng. Bản trả lời lưu trong `briefs`. Codex đối chiếu số với dữ liệu, sửa thuật ngữ và viết lại các đoạn cần chuyển từ báo cáo sang paper. Các quyết định khoa học và tên tác giả lấy từ hồ sơ dự án.

[Phạm vi claim](ledger/CLAIMS.md) · [Kiểm ledger](ledger/check_evidence.py) · [Nguồn chính](main.tex)

## Build

Chạy `latexmk -pdf -interaction=nonstopmode -halt-on-error -outdir=build main.tex`. Gói Overleaf dùng pdfLaTeX. Gói nghiên cứu lưu dữ liệu, mã, cấu hình và script kiểm lại từ raw. Mô phỏng native yêu cầu ns-3.47 nếu cần sinh lại trace.
