## A. Đã hoàn thành

Báo cáo S2 trả lời đủ **6 câu hỏi của brief**. Tôi đối chiếu 60 hàng bàn giao, bổ sung AoRA ở mức AI-A, hiệu chỉnh mã hóa của Eunoia và Dual-Mind, rồi đồng bộ bảng, nhật ký và checksum. Bảng chuyển S1 có **7 công trình**. [REPORT.md](/home/vantai/brainstorm_idea/r2/reports/2026-12-11_p3_survey/S2/REPORT.md)

## B. Đã chạy và kiểm tra

Đã chạy `python3 build.py`, `python3 search_log.py`, `python3 render_report.py` và `sha256sum --strict -c SHA256SUMS`. **PASS** cho schema, định danh, liên kết cục bộ, số đếm theo hướng, chữ ký của **58 PDF** và checksum của **6 file**. Phạm vi kiểm chứng là tài liệu và dữ liệu khảo sát. [Log kiểm chứng](/home/vantai/papers/r2/p3survey/S2/verification_resume.log)

## C. Kết quả

| Hướng | Sàng lọc | Giữ | Có đo | Mô phỏng | Vision |
|---|---:|---:|---:|---:|---:|
| DT | 176 | 10 | 6 | 3 | 1 |
| AIRAN | 178 | 10 | 7 | 2 | 1 |
| LLMSERVE | 173 | 9 | 4 | 4 | 1 |
| LLMCTRL | 189 | 8 | 6 | 1 | 1 |
| RL | 148 | 9 | 3 | 5 | 1 |
| WM | 174 | 7 | 0 | 6 | 1 |
| SEM | 227 | 8 | 4 | 3 | 1 |
| **Tổng** | **1.265** | **61** | **30** | **24** | **7** |

Số sàng lọc cộng theo hướng. Trong **30 bài có đo**, **27 bài** được đối chiếu toàn văn theo mục và **3 bài** chỉ có abstract. Cả bảy hướng đều đạt yêu cầu tối thiểu **5 bài AI-T ngoài một survey AI-T**.

1. **AI-RAN đã đo được chia GPU giữa vRAN và LLM.** Beaver giữ p99.9 UL L1 ở **1,467 và 1,426 ms** dưới deadline **1,5 ms**, đồng thời giữ **74% và 73%** throughput Llama-3.3-70B so với mức không giới hạn trên hai trace tải.
2. **LLM có thể tạo bộ điều khiển nhẹ để chạy trên fast path.** Ở ca congestion S2-035, LightGBM đạt **97,7% accuracy** so với **84%** của luật ngưỡng. Suy luận của classifier nhanh hơn gọi LLM trực tiếp khoảng **384×** trong thiết lập của bài.
3. **World model có bằng chứng từ dữ liệu thực nhưng thiếu đo vòng kín trong bài toán khảo sát.** Cả **6** nghiên cứu thực nghiệm thuộc mô phỏng hoặc replay. StarWorld báo giảm **76%** sai số dự đoán tác động của việc đổi ABR lên QoE trong replay.

## D. File bàn giao

- [Bảng đọc TABLE.md](/home/vantai/brainstorm_idea/r2/reports/2026-12-11_p3_survey/S2/TABLE.md) · [Dữ liệu table.csv](/home/vantai/brainstorm_idea/r2/reports/2026-12-11_p3_survey/S2/table.csv) · [Bảng chuyển S1](/home/vantai/brainstorm_idea/r2/reports/2026-12-11_p3_survey/S2/HANDOFF_TO_S1.csv)
- [Nhật ký 247 lượt tra cứu](/home/vantai/brainstorm_idea/r2/reports/2026-12-11_p3_survey/S2/SEARCH_LOG.md) · [Ledger sàng lọc CSV](/home/vantai/papers/r2/p3survey/S2/search/screened.csv) · [Bảy DOI cần toàn văn](/home/vantai/brainstorm_idea/r2/reports/2026-12-11_p3_survey/S2/PAYWALLED.md) · [SHA256SUMS](/home/vantai/brainstorm_idea/r2/reports/2026-12-11_p3_survey/S2/SHA256SUMS)

## E. Kết luận và giới hạn

Trong các nguồn đã kiểm, S2 chưa xác nhận được phép đo đồng thời **tranh chấp uplink giữa nhiều camera, chia GPU với vRAN L1 và frame deadline gắn với chất lượng**. Abstract AoRA báo giảm transport latency **hơn 30% so với MEC** và **70% so với cloud**. Các đường PDF ACM trả **403**, nên thiết lập đo và việc PHY với inference có thực sự dùng chung GPU vẫn chưa được xác nhận. [Abstract SIGCOMM](https://conferences.sigcomm.org/sigcomm/2025/program/papers-info/)

Nhật ký ghi lượt trước hết credits lúc **20:57**, **8** lượt MCP bị từ chối và các lỗi HTTP **429/503**. Lượt tiếp tục mất khoảng **10 phút**. Thời gian theo đồng hồ từ lúc bắt đầu lane đến khi kiểm tra xong khoảng **56 phút**, gồm thời gian gián đoạn.