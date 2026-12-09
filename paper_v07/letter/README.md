# Bản letter IEEEtran cho hướng RAN–MEC

Người phụ trách **Doan Van Tai**. Codex chỉnh từ bản long paper ngày 07/12/2026, theo yêu cầu dùng mẫu các paper cũ. Các kết quả lấy từ các panel đã lưu. [Long paper hiện hành](../MAIN_RAN.md) · [Báo cáo LTE](../../brainstorm_idea/r2/reports/2026-12-07_huong3_ran_validation/REPORT.md) · [Báo cáo FIFO](../../brainstorm_idea/r2/reports/2026-12-07_huong3_long_paper/REPORT.md)

Bản này dùng cùng `IEEEtran.cls` của SMR và O-RAN, định dạng journal hai cột và thứ tự section của bản SMR. `Definition.tex` giữ preamble của SMR với hai tinh chỉnh cục bộ để đọc hình PDF và cân hai cột cuối. Khung số trang và abstract theo quy cách IEEE Communications Letters để kiểm định dạng bản thảo. Venue nộp và danh sách đồng tác giả vẫn là quyết định của tác giả. [Mẫu SMR](../../state-model-regret-papers/smr_letter_github/main_v1.tex) · [Mẫu O-RAN](../../oran-papers/overleaf_oran/main_v1.tex) · [Quy cách IEEE Communications Letters](https://www.comsoc.org/publications/journals/ieee-comml/policies-guidelines)

## Quyết định biên tập và nguồn

- Bài giữ một câu chuyện về giá trị của thông tin hữu hạn ở biên. Kết quả FIFO 8 ms kiểm thuật toán khi các cận đúng theo mô hình. Kết quả LTE mô phỏng đo cận proxy payload và dùng objective socket-to-terminal 20 ms trong so sánh dự báo. Đây là hai phép kiểm có ranh giới đo riêng. Việc hiện thực cận dịch vụ cho queue thật cần dữ liệu triển khai.
- Giữ baseline nhiều token bucket, chiều nhạy bất lợi ở deadline 4 ms, kết quả LTE về độ phủ ngang nhau, và phép so dung sai có lợi thế gần 0. Kết quả TCP loopback, quá trình thử cấu hình và raw truy vết trong bản dài cùng các report.
- Trích [Do-Duy và cộng sự](https://doi.org/10.1109/LWC.2022.3146207) theo bản local, [SMEC](https://www.usenix.org/conference/nsdi26/presentation/zhang-xiao) theo PDF local và [Stress2Twin](https://arxiv.org/abs/2611.30699) theo bản tác giả local. [Khaldi](https://doi.org/10.1109/OJCOMS.2026.3686199) và [Falk](https://doi.org/10.1145/3356401.3356411) dùng kết luận đã kiểm từ abstract. [Network Calculus](https://doi.org/10.1007/3-540-45318-0), [RFC 9320](https://www.rfc-editor.org/rfc/rfc9320) và [Angelopoulos–Bates](https://doi.org/10.1561/2200000101) có vai trò nền phương pháp. Bản thảo giữ cùng phạm vi phát biểu về prior.
- Hình gồm một sơ đồ hệ thống và hai hình kết quả một cột. Số đầu vào cho hình và các câu kết quả nằm trong `numbers.json`, tạo từ JSON đã chấm và lưu SHA-256 của từng đầu vào.

## Biên dịch

```sh
latexmk -pdf -interaction=nonstopmode -halt-on-error -outdir=build main.tex
```

Trên Overleaf, đặt `main.tex` là main document và dùng pdfLaTeX. PDF vector đã có trong `figures/`. Nếu có repo kết quả đặt cạnh thư mục paper, `python3 make_figures.py` với Matplotlib tạo lại hình PDF, EPS và kiểm số liệu trong bài.

Bản xuất đã kiểm ba trang, abstract 94 từ khi tách từ ghép có dấu nối và tám tài liệu tham khảo. Kiểm văn phong có hai cảnh báo cùng về cách ghi RAN trong tiêu đề và định nghĩa lại trong thân bài. Đây là quy ước trình bày tiêu đề, abstract và thân bài đã dùng trong bản mẫu. LaTeX giải được toàn bộ trích dẫn và tham chiếu.
