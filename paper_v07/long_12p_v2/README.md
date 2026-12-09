# Long paper RAN–MEC v02

Người phụ trách **Doan Van Tai**. Codex soạn ngày 07/12/2026 từ bản IEEEtran 12 trang và memo P1. [Bản trước](../long_12p/RAN_MEC_Long_Paper_12p.pdf) · [Memo P1](../../brainstorm_idea/r2/reports/2026-12-07_huong3_p1/P1_Memo_v01.md)

## Mạch lập luận

Bản mới tách phần phương pháp đánh giá khỏi phần kết quả. Phần lý thuyết đưa ra certificate, exact robust oracle và phép đo giá trị của một record. Phần kết quả mở bằng thí nghiệm FIFO có kiểm soát để trả lời câu hỏi cơ chế. Benchmark FIFO lớn so sánh coverage ở ngân sách chung. Mô phỏng LTE khảo sát điều kiện đo service ở một ranh giới riêng. Thứ tự trình bày theo vai trò bằng chứng. Panel FIFO 648 ca có trước P1 và phục vụ so sánh encoder. Xác nhận độc lập các kết quả timing và đo service tại hàng đợi RAN là hai bước nghiên cứu còn mở.

Dàn bài tham khảo bản SMR có Evaluation Methodology và Results riêng, bản O-RAN R3 có phần role of per-user uncertainty and risk allocation, và cách viết của hai bài mẫu JSAC 2023 và IEEE IoT Journal 2024 trong thư viện của tác giả. Đọc cách tổ chức mục, câu mở đầu, bảng tham số và thứ tự dẫn từ thiết lập đến phát hiện. Bản v02 tự viết câu chữ. [SMR](../../state-model-regret-papers/paper_smr/sections/04_methodology.tex) · [O-RAN R3](../../oran-papers/letter_oran/sections/04_results.tex) · [JSAC](../../state-model-regret-papers/papers-ref/JSAC_DTMN_SI_1570869353_Huynh.pdf) · [IEEE IoT Journal](../../state-model-regret-papers/papers-ref/J-2024-IEEE-IoT-Joint-Sensing-Communications-and-Computing-Design-for-6G-URLLC-Service-Oriented-MEC-Networks.pdf)

## Các kết quả mới trong bản v02

- Oracle và certificate với input đầy đủ cùng duyệt 520 trên 540 ca compliant trong P1. Split symmetric 3/3 ở 64 byte duyệt 450 ca. Giữ rõ phía trên là panel FIFO nhỏ, với mỗi ca có cùng cutoff nguyên một gói.
- So cùng ngân sách, gốc 2/2 cho RAN thắng Edge ở 658 cấu hình, hòa 14. Hậu kiểm gốc 3/3 cho RAN thắng 188, Edge thắng 25, hòa 459. Hình 2 hiển thị một nhóm có đảo chiều quyết định theo vị trí burst, với cùng số gói trễ thực.
- Bản v02 giữ tám nguồn đọc từ bản letter và hai nguồn kiến trúc đã kiểm ở bản dài v01, cùng giới hạn đọc của từng nguồn. Hai PDF mẫu ở trên phục vụ cách trình bày.

## Kiểm và tái lập

Đã dùng render_p1.py để kiểm SHA-256 dữ liệu P1, số duyệt, cặp đảo chiều và tạo hình vector. Chạy lại bốn unit test của P1 và kiểm 876 phép đối chiếu nhỏ. Các lần chạy P1 chính đã hoàn tất trước lượt viết, với 672 cấu hình và 373.632 cặp trace-offset được chấm độc lập. Lượt này đọc lại dữ liệu đã lưu để kiểm bản thảo.

Bản 12 trang biên dịch bằng latexmk -pdf -interaction=nonstopmode -halt-on-error -outdir=build main.tex. Gói Overleaf chứa main.tex, các section và hình cần để pdfLaTeX tự biên dịch.

[Số liệu P1](p1_numbers.json) · [Kiểm số P1](p1_check.log) · [Kiểm số bản trước](manuscript_check.log) · [Log unit test](p1_regression.log) · [Kiểm văn phong](lint.log) · [Biên dịch lại gói Overleaf](archive_compile.log)
