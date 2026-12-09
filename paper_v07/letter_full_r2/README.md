# RAN–MEC bản viết đầy đủ v2

Người phụ trách **Doan Van Tai**. Codex soạn ngày 07/12/2026 theo yêu cầu đọc lịch sử sửa SMR và O-RAN rồi viết lại bản RAN–MEC đầy đủ bằng IEEEtran. Bản biên tập xuất phát từ [bản letter đầu](../letter/main.tex) và [bản nghiên cứu dài có đánh giá LTE](../MAIN_RAN.md). Độ dài theo lượng nội dung của bản thảo.

## Tài liệu đã đối chiếu

- SMR, từ câu hỏi và phạm vi bằng chứng đến bản trước khi nộp. Đọc các điểm vào của repo nghiên cứu, hai PDF nhận xét của thầy ngày 16/11 và 20/11, lịch sử R5–R13, các tổng hợp v10.15–v10.18b, năm file review ngôn ngữ theo từng section và bản IEEEtran hiện hành. Các commit tiêu biểu là 8134551 về trình bày bằng chứng, 0f684c5 về câu dẫn và cơ chế, 362ff1e về cách diễn đạt phạm vi, b757bcb về caption thông số vật lý. [Repo nghiên cứu](../../state-model-regret/README.md) · [Nhận xét 16/11](<../../state-model-regret-papers/review of teachers/2026-11-16_NhanXet_PaperDraft_SMR_TaiDV.pdf>) · [Nhận xét 20/11](<../../state-model-regret-papers/review of teachers/2026-11-20_NhanXet_Letter_v8.4_TaiDV.pdf>) · [Review v10.18b](../../state-model-regret-papers/letter_smr_v10/briefs/review_1204/SYNTHESIS.md) · [Bản hiện hành](../../state-model-regret-papers/smr_letter_github/main_v1.tex)
- O-RAN, từ nguyên tắc và kết quả xác nhận đến bản đầy đủ R3, loạt L1–L15 và bản Overleaf. Đối chiếu các lỗi của baseline xTRUCE trong audit C22/C23, phân rã CONF2, bảng chuyển bài học SMR sang O-RAN và đính chính thực nghiệm L14 → L15. [Nguyên tắc](../../ORAN_Arbiter/docs/PRINCIPLES.md) · [Audit baseline](../../ORAN_Arbiter/reviews/xt_audit/SYNTHESIS.md) · [CONF2](../../ORAN_Arbiter/reports/2026-11-24_18_conf2_result.md) · [Bản đầy đủ và các vòng viết](../../oran-papers/letter_oran/ROADMAP.md) · [Bài học viết](../../oran-papers/letter_oran/notes/SMR_LESSONS_ORAN.md) · [Review L14](../../oran-papers/letter_oran/reviews/L14/SYNTHESIS.md) · [Bản Overleaf](../../oran-papers/overleaf_oran/main_v1.tex)

Cây thư mục của cả bốn repo được rà để tìm đúng bản và nhật ký. Phạm vi đọc chuyên sâu là bản thảo, review, quyết định, file bằng chứng và thay đổi liên quan trực tiếp đến bài viết. Các tập mô phỏng cũ, cache, binary và bản sao được dùng để định vị khi cần truy xuất.

## Các bài học được áp dụng

| Nguồn kinh nghiệm | Cách áp dụng trong bản RAN–MEC |
| --- | --- |
| SMR v10, câu chuyện Introduction và điều kiện của chứng minh | Nêu một quyết định trước cutover. Tiêu đề nói rõ edge cutover và radio service. Đặt công thức FIFO, byte budget, clock offset và điều kiện cho service floor trước mệnh đề. |
| SMR G4–G6 và coauthor review 22/11 | Cuối phần II nêu bài toán. Phần III mở bằng câu dẫn, có chứng minh, thuật toán và chi phí tính toán. Phần IV có tiêu đề theo câu hỏi và bảng ghi mẫu số. |
| SMR v8.4 và review v10.18b, bằng chứng CTMC và GÉANT phục vụ các claim khác nhau | FIFO đánh giá chứng chỉ khi contract đúng. TCP loopback kiểm sequence và deadline theo lịch phần mềm. LTE đo payload tới socket nhận, với bài toán admission và hiệu chuẩn riêng. |
| O-RAN L14 từng gán lợi ích của hai thay đổi cho riêng risk allocation | Tách hai phép so sánh tại 64 byte và 8 ms. Đổi split cho hybrid tăng 281 → 322. Ở split 2/4, đổi multi-bucket sang hybrid tăng 309 → 322. Bỏ giới hạn tích lũy khỏi chính message hybrid 3/3 làm 281 → 11. |
| O-RAN L14/L15, cùng target vẫn có mức vi phạm thực tế khác nhau | Báo riêng số duyệt trên tập đạt yêu cầu, duyệt sai trên tập vi phạm và tỷ lệ probe hụt reserve. Nêu điều kiện exchangeability cho phát biểu marginal và điều kiện IID cho tolerance. |
| SMR v10.18b, mất mẫu số và tham số khi cắt trang | Giữ toàn bộ ma trận độ nhạy FIFO, ngưỡng 5%, điều kiện tải, mốc cutover, hai cấu hình calibration, và kết quả tại deadline 4 ms. Bảng kết quả LTE giữ cả flat forecast và recent goodput. |

## Dựng và kiểm tra

    python3 make_figures.py
    python3 /home/vantai/.codex/skills/writing-tai-papers/lint_paper.py --lang en main.tex
    latexmk -pdf -interaction=nonstopmode -halt-on-error -outdir=build main.tex

Chạy make_figures.py với môi trường có Matplotlib và repo brainstorm_idea đặt cạnh brainstorm_idea-h3-paper. Script đếm lại lượt duyệt theo split, đối chiếu bảng sensitivity, đếm miss từ event TCP, tính lại rank của 720 quyết định LTE và dựng ba hình PDF/EPS. Bài self-check gốc chạy bằng python3 experiment_v2.py selfcheck tại thư mục nguồn FIFO và bao phủ 11.673 lịch nhỏ. [Nguồn FIFO](../../brainstorm_idea/r2/reports/2026-12-07_huong3_long_paper/REPORT.md) · [Nguồn LTE](../../brainstorm_idea/r2/reports/2026-12-07_huong3_ran_validation/REPORT.md) · [Kết quả số và SHA-256 của dữ liệu đã đọc](numbers.json) · [Biên bản kiểm số](verify.log) · [Self-check FIFO](fifo_selfcheck.log)

Gói Overleaf dùng main.tex với pdfLaTeX và chứa hình vector đã dựng, nên có thể biên dịch độc lập. Bản v2 giữ tám tài liệu đã trích ở bản đầu. Hai nguồn Khaldi và Falk vẫn được dùng trong phạm vi kiểm từ abstract. [Ghi chú bản đầu](../letter/README.md)

Con số thực nghiệm trong bài đến từ các lần chạy đã lưu. Các phép đo ở hàng đợi thật, đặc biệt service floor tại cùng ranh giới đo và khoảng thời gian đến hạn, vẫn là điều kiện cho đánh giá triển khai.
