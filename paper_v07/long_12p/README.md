# Bản IEEEtran 12 trang về RAN–MEC

Người phụ trách **Doan Van Tai**. Codex phát triển ngày 07/12/2026 từ [bản letter v2](../letter_full_r2/main.tex) theo yêu cầu tác giả. Bản dài giữ trật tự Introduction, System Model and Problem Formulation, Proposed Solution, Simulation Results and Discussion, Conclusion. Phụ lục dành cho công thức workload, các mẫu số xác suất và tái lập.

## Phân công và kết quả

- Claude Code phản biện lập luận, các cặp so sánh và ranh giới xác nhận. [Brief](briefs/claude.md) · [Báo cáo Claude](reviews/claude_ideas.md)
- Gemini phản biện thông điệp và đề xuất cấu trúc, số liệu nên đưa vào bài. Gemini 4 Neon xhigh timeout sau 240 s. Lượt Gemini 4 Hydrogen high với gói rút gọn trả góp ý. [Brief](briefs/gemini.md) · [Log lượt đầu](reviews/gemini.log) · [Báo cáo Gemini](reviews/gemini_retry.md)
- Codex đối chiếu hai phản biện với mã và dữ liệu, tính lại các cặp quyết định, viết bản thảo, dựng hình, kiểm LaTeX và đóng gói. [Ba hướng nghiên cứu và quyết định biên tập](IDEAS.md)

## Nguồn và kiểm chứng

[Thí nghiệm FIFO](../../brainstorm_idea/r2/reports/2026-12-07_huong3_long_paper/REPORT.md) · [Đánh giá LTE](../../brainstorm_idea/r2/reports/2026-12-07_huong3_ran_validation/REPORT.md) · [Số liệu mở rộng](extended_numbers.json) · [Log kiểm](verify.log)

Tất cả kết quả hiệu quả trong bản thảo đến từ các panel đã lưu. Phép đếm cặp và phân tích ngưỡng dùng lại chính các ca đó. Phép vét cạn block service là kiểm công thức, tách khỏi bằng chứng thực nghiệm. Bản thảo giữ hướng thí nghiệm, baseline, contract và ngưỡng ban đầu. Điều kiện về service ở hàng đợi thực và hiệu quả của telemetry thích nghi vẫn cần bằng chứng mới.

Hình dựng bằng extend_evidence.py từ dữ liệu gốc và bộ sinh hình bản v2. Gói Overleaf chứa ảnh PDF vector và các section để tự biên dịch. Lệnh thực tế dùng trong lượt này đi kèm dưới đây.

    PYTHONDONTWRITEBYTECODE=1 /home/vantai/safe_te/.venv/bin/python extend_evidence.py
    python3 check_manuscript.py
    latexmk -pdf -interaction=nonstopmode -halt-on-error -outdir=build main.tex

## Phạm vi kiểm trích dẫn

Câu hỏi tra cứu là hai nguồn kiến trúc có giúp giải thích vai trò của interface giữa edge và RAN trong một truy vấn what-if hay không. Dùng hai nguồn đã có trong thư viện và đã nằm trong [khảo sát trước](../../brainstorm_idea/r2/reports/2026-12-07_huong3_prior_survey/REPORT.md). Tra cứu theo DOI hoặc đúng tiêu đề ở trang dự án, kho đại học và arXiv. Hai record giữ lại, không thêm PDF hoặc nguồn mới ngoài thư viện.

- PREDICT-6G, AI-targeted PDF local §II–III. Kiến trúc có quản lý service ở từng domain và một tầng phối hợp liên miền. Metadata conference do Politecnico di Torino xác nhận, DOI có trong CORDIS. Lượt mở DOI trực tiếp lỗi. Dùng bản tác giả local để kiểm nội dung và năm sự kiện 2024 trong BibTeX. [Kho đại học](https://iris.polito.it/handle/11583/2992674) · [Metadata dự án](https://cordis.europa.eu/project/id/101095890/results/de)
- Modular Multi-Domain Digital Twin Architecture, AI-targeted PDF local §IV–VI. Orchestrator ghép module twin và simulator theo truy vấn what-if. Ghi phiên bản v1 đã đọc. Trang arXiv và DBLP xác nhận preprint. Có một record cơ sở trường gắn nhãn JSAC, chưa tìm được bản chính thức ở IEEE nên bản thảo trích theo bản arXiv. [arXiv v1](https://arxiv.org/abs/2606.13069v1) · [DBLP](https://dblp.org/rec/journals/corr/abs-2606-13069)

Hai nguồn bổ sung chỉ dùng để định vị, không dùng xác nhận novelty. Tám nguồn còn lại theo phạm vi tham chiếu của letter v2. Khaldi và Falk vẫn ở mức kiểm abstract. Tình trạng tác giả tự đọc không thay đổi trong lượt này. Dừng ở hai lookup vì đủ cho đoạn định vị; bản thảo vẫn cần rà prior sát nhất và kiểm full text trước khi nộp. [Ghi chú bản v2](../letter_full_r2/README.md)
