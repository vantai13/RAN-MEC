**Chọn B, di trú trạng thái edge gắn với handover cho XR/AR.** B và D cùng đạt **25/35**, nhưng B có mô hình mức slot sẵn và đạt **5/5 về khả thi trong hai tuần**, so với **2/5 của D**. Kiểm lại CSV cũ cho thấy baseline mất ít nhất **0,5 frame mỗi cutover ở 7/40 cell UMa** trong miền tham số neo nguồn, tối đa **4,5 frame mỗi cutover**. Khoảng cách giữa ReSync và oracle vẫn chưa xác minh được. [Báo cáo và bằng chứng](/home/vantai/brainstorm_idea/r2/reports/2026-12-09_p3_restart/D_codex/REPORT.md)

| Hướng | K1 | K2 | K3 | K4 | K5 | K6 | K7 | Tổng /35 | Cờ đỏ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| A · Lập lịch RAN biết cutover | 1 | 2 | 5 | 3 | 1 | 3 | 1 | 16 | Có |
| **B · Di trú state gắn handover** | 3 | 3 | 5 | 5 | 2 | 5 | 2 | **25** | |
| C · Giữ chuỗi codec qua cutover | 4 | 2 | 3 | 3 | 2 | 4 | 2 | 20 | |
| D · Lập lịch RAN và edge compute | 5 | 4 | 2 | 5 | 2 | 5 | 2 | **25** | |
| E · Lập lịch nhiều lượt di trú | 1 | 2 | 3 | 4 | 2 | 3 | 2 | 17 | |
| F · Phối hợp RAN khi bảo trì replica | 1 | 2 | 2 | 2 | 1 | 3 | 2 | 13 | Có |

**Hai thang baseline**

- **B** · 3GPP A3/TTT và di trú phản ứng → stop-and-copy → iterative pre-copy → CSM → MOSE → EdgeWarp → ReSync → oracle biết trước theo từng handover. EdgeWarp giảm thời gian chuyển trạng thái còn chặn ứng dụng từ **82,4 xuống 6,8 ms mỗi handover** với CarMap **2,3 MB** và hint trước **100 ms**. Abstract ReSync báo giảm downtime tới **90% so với pre-copy**, còn thiếu số tuyệt đối và điều kiện để đối chiếu oracle. [EdgeWarp, Bảng 4](https://doi.org/10.1145/3769102.3770610) · [ReSync, Abstract](https://www.computer.org/csdl/journal/tm/2026/11/11622883/2inFVAKGXGo)
- **D** · PF và lịch edge mặc định → PARTIES → Tutti → ARMA → SMEC → Pendulum → oracle chung cho radio và compute. Pendulum **bằng vét cạn về chi phí** trong cấu hình **10 người dùng**, trần tổng **20 Mb/s** và sàn **mIoU 0,5/1**. Khoảng cách về tỷ lệ miss khi radio và GPU cùng nghẽn vẫn chưa được báo cáo. [Pendulum, Hình 23](https://daehyeok.kim/assets/papers/pendulum-infocom26.pdf)

**Phép thử rẻ nhất** là replay ghép cặp trong harness hai cell sẵn có, với hai profile state **2,3 và 5,4 MB** và ba mức hint **0, 50 và 100 ms**. So EdgeWarp với cấu hình tĩnh chọn trên train và oracle vét cạn trên cùng trace, deadline và ngân sách. Đo số frame đúng hạn mỗi cutover, bytes liên edge và SLO của UE cạnh tranh. Đưa ReSync vào cùng phép so khi có đủ toàn văn để cài đúng.

**Cần truy cập qua thư viện trường** gồm **ReSync, CSM, Tutti, CASM và Sonata**. Chưa xác minh được thuật toán và điều kiện đánh giá đầy đủ của ReSync, chi phí chạy chồng hai renderer của CSM, hay phân phối kích thước state của phiên XR/AR thực tế. [Danh sách DOI và phần cần đọc](/home/vantai/brainstorm_idea/r2/reports/2026-12-09_p3_restart/D_codex/PAYWALLED.md)

**Đã kiểm** bằng `python3`, `pdftotext -layout` và `wc -l`. Kết quả kiểm đạt **42/42 ô căn cứ**, **15 dòng thang baseline** và **5 mục paywall**. Phép tính lại trên CSV cũ khớp **25 cell và 191 cặp** trong phân tích khoảng cách tới oracle. Pha này chưa chạy mô phỏng mới. Cơ chế phê duyệt từ chối yêu cầu ghi PDF ra thư mục ngoài Git, nên các bản mở mới được đọc trực tuyến và không có PDF mới được lưu. [SCORES.csv](/home/vantai/brainstorm_idea/r2/reports/2026-12-09_p3_restart/D_codex/SCORES.csv) · [BASELINES.csv](/home/vantai/brainstorm_idea/r2/reports/2026-12-09_p3_restart/D_codex/BASELINES.csv) · [SEARCH_LOG.md](/home/vantai/brainstorm_idea/r2/reports/2026-12-09_p3_restart/D_codex/SEARCH_LOG.md)