Đã hoàn thành khảo sát L3. Tôi sàng lọc **109 bài**, giữ **27 bài có số đo kiểm được**, và lập **32 dòng bằng chứng**.

1. **AR nhiều người.** Just a Line mất **5,6–309 giây** để đồng bộ đầu phiên trong các lượt đo qua LTE và 5G. [AsyncAR, tr. PDF 5, Hình 5a](https://doi.org/10.1145/3609395.3610598)
2. **Video tương tác.** Bitrate có thể mất **vài phút** để phục hồi sau khi năng lực đường 5G giảm, dù đường 4G dự phòng vẫn còn dung lượng ước tính. [QCON, tr. PDF 3–5, Hình 1, §4](https://www.usenix.org/conference/nsdi26/presentation/lee)
3. **AR trên MEC thương mại.** Tỷ lệ yêu cầu trượt deadline **100 ms** tăng từ khoảng **5%** trong các lượt tải thấp lên **hơn 98%** ở Dallas-Busy khi thêm UE tạo tải. [SMEC, tr. PDF 18, Hình 22](https://www.usenix.org/conference/nsdi26/presentation/zhang-xiao)
4. **Điều khiển xe từ xa.** Camera trước chưa nén có **29,2% frame** vượt **100 ms**. H.265 qua RTSP giảm tỷ lệ còn **0,487%**, nhưng **17% frame** vẫn vượt ngân sách trễ mạng **45 ms** trong cấu hình nén. [Teleop5G, tr. PDF 6–7, §5.1](https://doi.org/10.1109/TON.2026.3686751)
5. **Gọi video.** Một cell T-Mobile FDD có gián đoạn RRC khoảng **300 ms**, có lúc lặp **3–4 lần/phút**. Trong một trace khác, video cần thêm khoảng **1,8 giây** kể từ lúc đường truyền bắt đầu hồi để trở lại **30 FPS**. [Domino, tr. PDF 10–11, Hình 20–21](https://doi.org/10.1145/3730567.3764434)

**Kiểm chứng** `python3 -I build.py` và `python3 -I verify_findings.py` đều PASS. Đã kiểm **41 PDF cục bộ**, đối chiếu trực tiếp **16 trang** và render **4 trang** để đọc hình, bảng. Không chạy mô phỏng hoặc phát lại trace.

**Tệp** [REPORT.md](/home/vantai/brainstorm_idea/r2/reports/2026-12-10_rediscovery/L3_survey/REPORT.md) · [TABLE.csv](/home/vantai/brainstorm_idea/r2/reports/2026-12-10_rediscovery/L3_survey/TABLE.csv) · [SOURCES.csv](/home/vantai/brainstorm_idea/r2/reports/2026-12-10_rediscovery/L3_survey/SOURCES.csv) · [SEARCH_LOG.md](/home/vantai/brainstorm_idea/r2/reports/2026-12-10_rediscovery/L3_survey/SEARCH_LOG.md) · [PDF](/home/vantai/papers/r2/rediscovery/survey/) · [Log kiểm chứng](/home/vantai/papers/r2/rediscovery/survey/work/verification.log)

**Còn thiếu** Toàn văn của **5 bài**. Các nguồn đã kiểm chưa đủ để cô lập tác động của DRX, ngủ cell hoặc GPU dùng chung với vRAN lên QoE. Báo cáo cũng đánh dấu một bảng XR có số lần freeze, tổng thời gian và trung bình không khớp nhau.