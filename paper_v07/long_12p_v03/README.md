# Long paper RAN–MEC v03

Người phụ trách **Doan Van Tai**. Bản thảo ghi **Tai Van Doan** và **Dang Van Huynh, Member, IEEE** theo xác nhận của tác giả ngày 07/12/2026. Affiliation và email theo author block SMR và O-RAN. [SMR](../../state-model-regret-papers/smr_letter_github/main_v1.tex) · [O-RAN](../../oran-papers/overleaf_oran/main_v1.tex)

## Cấu trúc và văn phong

Introduction theo bố cục của SMR long paper, từ Related Work đến Motivation and Contributions và Paper Organization. System Model mô tả topology và luồng thông tin trong Fig. 1 trước khi định nghĩa contract và bài toán, theo cách triển khai trong O-RAN. Evaluation Methodology và Results and Discussion đặt ba phép đánh giá theo vai trò của chúng. Cơ chế timing được khảo sát trong FIFO có kiểm soát. Benchmark FIFO lớn so sánh coverage ở cùng ngân sách. Mô phỏng LTE đánh giá khả năng quan sát service ở ranh giới socket-to-terminal. Hai bài long paper của Dang Van Huynh cung cấp mẫu trình bày cho kiến trúc và cách đi từ mô hình đến kết quả. [SMR long](../../state-model-regret-papers/paper_smr/sections/01_introduction.tex) · [O-RAN System Model](../../oran-papers/letter_oran/sections/02_system_model.tex) · [Bài mẫu JSAC](../../state-model-regret-papers/papers-ref/JSAC_DTMN_SI_1570869353_Huynh.pdf) · [Bài mẫu IEEE IoT Journal](../../state-model-regret-papers/papers-ref/J-2024-IEEE-IoT-Joint-Sensing-Communications-and-Computing-Design-for-6G-URLLC-Service-Oriented-MEC-Networks.pdf)

## Kiểm số và phạm vi kết quả

Ở panel P1, oracle và certificate dùng input đầy đủ cùng duyệt 520/540 ca compliant. Split 3/3 tại 64 byte duyệt 450/540. Hai vị trí burst trong cặp đảo chiều đều có 1/22 gói trễ thực. Ở vị trí −3 ms, cận khi bổ sung record của Edge và RAN lần lượt là một và ba gói. Ở vị trí +2 ms, hai cận là bốn và một gói. Bản v03 đối chiếu các kết quả với dữ liệu cố định của v02. Bằng chứng tiếp theo cần thiết là kiểm tra timing độc lập và đo service tại protected queue. [Số liệu đối chiếu](p1_numbers.json) · [Kiểm P1](p1_check.log) · [Unit test](p1_regression.log)

## Fig. 1 và biên dịch

Gemini 4 Hydrogen High đọc ba ảnh mẫu và dựng sơ đồ vector RAN–MEC. Phiên kết thúc vì giới hạn thời gian sau khi đã tạo và kiểm cú pháp bản SVG. Bản được chọn lấy từ lệnh kiểm trong nhật ký phiên. Codex chỉnh nhãn và kiểm sơ đồ với Section II, rồi đưa hình vào trang 2 ngay trước System Model. Các ảnh mẫu từ SMR, O-RAN và Fig. 1 của bài IEEE IoT Journal phục vụ thiết kế. Bản SVG xuất bản chứa các hình vẽ vector và nhãn của bài RAN–MEC. Lịch sử tham khảo gồm SMR `ce71bbc` (Hình Canva của tác giả, chỉnh notation) và O-RAN `7559f0b`/`608e51b` (chọn Fig. 1 của Gemini Neon). [Brief](figure_design/brief.txt) · [SVG Gemini](figure_design/candidate_hydrogen_tool.svg) · [SVG sau hiệu đính](figure_design/system_v03.svg) · [PDF của hình](figures/system_v03.pdf)

Biên dịch trong thư mục này bằng `latexmk -pdf -interaction=nonstopmode -halt-on-error -outdir=build main.tex`. Gói Overleaf dùng `main.tex` và pdfLaTeX. [Kiểm bản thảo và số liệu](manuscript_check.log) · [Kiểm văn phong](lint.log) · [Log biên dịch](build/compile.log) · [Log biên dịch lại archive](archive_compile.log)
