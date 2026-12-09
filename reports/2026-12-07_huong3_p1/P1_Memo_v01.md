---
title: "Paper 3 — Kiểm độ chặt của certificate và giá trị thông tin"
subtitle: "Memo P1, phiên bản 01 · RAN–MEC"
author: "Doan Van Tai"
date: "07/12/2026"
---

## 1. Kết luận của vòng P1

**Ưu tiên Edge hay RAN phụ thuộc cả thời điểm burst so với outage lẫn độ chi tiết đã có của hai mô tả.** Trong panel FIFO khám phá, từ gốc 2 Edge / 2 RAN records, thêm một record RAN giảm cận trễ nhiều hơn thêm một record Edge ở 658/672 cấu hình. Khi xuất phát từ 3/3, ưu thế RAN còn ở 188/672 cấu hình, Edge hơn ở 25 và hai bên hòa ở 459. Phép so sánh thứ hai là hậu kiểm trên cùng panel. Một nhóm ghép cặp có cả hai chiều đổi quyết định ở cùng 68 byte, chỉ bằng cách dịch burst.

Oracle chính xác giúp định vị nơi mất độ phủ. Trên 540 ca đạt mục tiêu theo lịch thực, 520 ca có thể được bảo đảm cho mọi lịch được contract đầy đủ cho phép. Certificate với contract đầy đủ duyệt đúng 520 ca đó. Nén xuống split 3/3 làm còn 450 ca. Trên panel này, cải thiện mô tả có dư địa rõ hơn siết công thức tính cận.

## 2. Phạm vi và điều chỉnh từ nhận xét

| Nhận xét | Kiểm tra và quyết định của P1 |
|:--|:--|
| Lấy giá trị thông tin làm trọng tâm | Đo riêng mức giảm cận số gói và đổi trạng thái duyệt. Giữ cutover giữa hai replica, cùng mô hình FIFO, byte accounting và mục tiêu 5%. |
| Cần bốn tầng tham chiếu | Bổ sung oracle exact dưới contract. Giữ cùng lịch thực, deadline và tập clock offset cho ba chênh lệch số gói. |
| Cần hiểu temporal alignment và headroom | Dịch burst trong các nhóm ghép, giữ tổng traffic và service. Tính headroom thật để chẩn đoán và excess của certificate để phân tích quyết định. |
| Adaptive cần chứng minh còn cơ hội | Đếm trần hợp của các split cùng byte. Decision-aware segmentation thay đổi nội dung message và cần phép thử riêng. |
| Cần nối lý thuyết với radio và 6G edge | Bước radio tiếp theo cần đo service ở hàng đợi. Số đo payload ở socket từ bản 12 trang vẫn chỉ ra giới hạn của proxy. |
| Viết bài sau khi có finding | Bản Letter v2 và bản IEEEtran 12 trang đã ghi SHA-256 làm mốc. Phiên bản Windows này là memo nghiên cứu. |

## 3. Oracle và thiết kế phép đo

Với arrival trace cố định, tăng capacity ở một slot không thể làm gói FIFO hoàn thành muộn hơn. Nếu thêm $\Delta q$ gói ban đầu, tổng số gói hoàn thành đến bất kỳ deadline nào tăng nhiều nhất $\Delta q$, trong khi vị trí của từng gói đủ điều kiện trong FIFO tăng đúng $\Delta q$. Do đó tăng backlog đầu không thể làm gói đủ điều kiện hoàn thành sớm hơn. Với contract hiện tại, oracle chỉ cần đặt backlog bằng $q_{\max}$ và capacity bằng floor của từng offset. Các trường hợp cực biên đó thuộc contract. Oracle vét cạn arrivals nguyên thỏa tất cả interval bounds và $N \geq N_{\min}$, rồi quét mọi offset hợp lệ.

Gọi $M_{\mathrm{actual}}$ là số gói trễ của lịch thực, $M_{\mathrm{worst}}$ là số gói trễ lớn nhất trong contract đầy đủ, $U_{\mathrm{full}}$ là cận tính từ contract đầy đủ, và $U_{\mathrm{compact}}$ là cận sau nén. Kiểm tra theo từng ca
\[
M_{\mathrm{actual}} \le M_{\mathrm{worst}} \le U_{\mathrm{full}} \le U_{\mathrm{compact}}.
\]
Ba hiệu liên tiếp đo chênh do contract cho phép nhiều lịch, do cách tính cận, và do nén. Oracle tính riêng $\max(M/N)$ bằng mẫu số của từng trace. Test tổng hợp có hai lịch cực trị khác nhau, nên tối đa count chia $N_{\min}$ được ghi là một cận riêng.

Panel có 10 slot arrivals và 13 slot service. Mỗi slot bằng 1 ms theo đơn vị mô hình. Có bảy độ lệch burst từ −3 đến +3 ms so với đầu outage. Độ dài burst là 1 hoặc 2 ms, outage là 1 hoặc 3 ms, floor trong outage là 0 hoặc 1 gói/slot. Deadline là 2, 3 hoặc 4 ms, backlog đầu là 0 hoặc 2 gói, và bán kính sai lệch đồng hồ là 0 hoặc 1 slot. $N_{\min}=20$ và số đến thực là 22 hoặc 23 gói. Cấu hình ghép cặp chỉ dịch burst. Clock thực bằng 0 với mọi cấu hình.

Các so sánh dùng cùng hybrid codec và verifier. Tổng chi phí bằng hai header 20 byte cộng 4 byte mỗi record. Từ gốc 2/2 ở 56 byte, thêm Edge cho split 3/2 và thêm RAN cho split 2/3, cùng 60 byte. Phân tích hậu kiểm bắt đầu từ 3/3 ở 64 byte và thêm một record để thử 4/3 và 3/4 ở cùng 68 byte.

## 4. Phân rã độ bảo thủ

| Tầng | Ca duyệt hoặc có thể bảo đảm | Giảm so với hàng trên |
|:--|--:|--:|
| Lịch thực đạt mục tiêu | 540/672 |  |
| Exact robust, dùng tỷ lệ trễ lớn nhất | 520/540 | 20 ca |
| Exact robust count chia $N_{\min}$ | 520/540 | 0 ca |
| Certificate với thông tin đầy đủ | 520/540 | 0 ca |
| Certificate nén ở 3/3, 64 byte | 450/540 | 70 ca |

Trên 540 ca có lịch thực đạt mục tiêu, ba chênh lệch count trung bình lần lượt là **0,193**, **0,000** và **0,407 gói/ca**. Xét cả 672 ca, ba chênh là **0,445**, **0,024** và **1,516 gói/ca**. Công thức cận đầy đủ chênh oracle đếm gói ở 16 ca, đều nằm ngoài tập compliant. Kết quả bằng nhau ở cột quyết định giữa hai oracle cũng có một lý do thiết kế. Mọi trace khả thi trong panel có từ 20 đến 23 gói nên ngưỡng 5% luôn tương đương tối đa một gói trễ. Một panel có số gói sát hai phía của một bậc nguyên khác sẽ giúp quan sát riêng độ bảo thủ của $N_{\min}$.

## 5. Timing, độ chi tiết ban đầu và quyết định

![Panel A lấy trung bình trên 32 cấu hình tại mỗi cặp deadline và độ lệch. Panel B là nhóm duy nhất có cả hai chiều đổi duyệt khi thay bên nhận record ở 68 byte.](alignment.pdf){width=100%}

Dịch burst làm đổi số gói trễ trong **32/96** nhóm ghép cặp và đổi nhãn compliant trong **8/96** nhóm. Ở deadline 2 ms, khi burst bắt đầu đúng đầu outage, tỷ lệ trễ trung bình là **14,43%**, so với **5,56%** khi burst bắt đầu sớm 3 ms. Ở deadline 4 ms, mọi lịch thực trong panel đều có 0 gói trễ. Tổng arrivals và service giống nhau trong từng nhóm, nên phép dịch cô lập vai trò của timing trong mô hình này.

| Gốc | Thêm Edge giảm cận trung bình | Thêm RAN giảm cận trung bình | Edge / RAN / hòa về giảm cận |
|:--|--:|--:|--:|
| 2/2 → hai lựa chọn 60 byte | 1,387 gói | 16,542 gói | 0 / 658 / 14 |
| 3/3 → hai lựa chọn 68 byte, hậu kiểm | 0,342 gói | 1,338 gói | 25 / 188 / 459 |

Trong panel này, tổng service floor bị mất do nén trung bình là **14, 4 và 0 gói** tương ứng khi dùng 2, 3 và 4 RAN records. Với hai records, nhiều slot xung quanh outage phải chia sẻ mức floor thấp của outage. Record thứ ba khôi phục một phần lớn floor theo thời gian. Vì vậy việc RAN gần như luôn hơn khi bắt đầu từ 2/2 có cơ sở trong cách panel và codec biểu diễn thiếu hụt service. Đổi gốc sang 3/3 cho thấy thứ tự ưu tiên có thể thay đổi. Có **4/96** nhóm mà chỉ dịch burst đã đảo bên giảm cận nhiều hơn, trong đó một nhóm đổi cả bên được duyệt.

Ở nhóm đổi quyết định, outage dài 3 ms, floor bằng 1 gói/slot, backlog đầu 2 gói, deadline 2 ms, clock đúng. Khi burst sớm 3 ms, lịch thực trễ một gói trên 22 gói. Thêm Edge cho cận **1** và được duyệt, thêm RAN cho cận **3** và abstain. Khi burst muộn 2 ms, lịch thực vẫn trễ một gói trên 22. Thêm Edge cho cận **4** và abstain, thêm RAN cho cận **1** và được duyệt. So sánh này giữ byte, tổng arrivals, deadline, outage và service thực cố định.

### Headroom và cơ hội adaptive

Từ 2/2, trong số ca compliant đang abstain, có **0/44** ca với true headroom dưới 2,5 điểm phần trăm được cứu bởi một record. Nhóm headroom từ 2,5 điểm trở lên có **336/496** ca được cứu. Theo cận quan sát được từ message, có **14/14** ca được cứu khi cận cao hơn ngưỡng 2–3 gói, so với **322/526** khi cao hơn ít nhất 4 gói. Bin cao hơn đúng một gói vắng trong panel. H2 về *true headroom* theo hướng đã nêu chưa được hỗ trợ ở gốc này. Certificate excess có liên hệ với khả năng vượt ngưỡng trong panel và cần kiểm lại độc lập với các profile có loại độ bảo thủ khác.

| Panel và byte | Fixed tốt nhất | Hợp mọi split theo ca | Dư địa |
|:--|--:|--:|--:|
| FIFO gốc, hybrid, 64 byte và 8 ms | 322/550 | 322/550 | 0 |
| FIFO gốc, multiple buckets, cùng điểm | 309/550 | 313/550 | 4 |
| P1, hybrid, 60 byte | 336/540 | 336/540 | 0 |
| P1, hybrid, 64 byte | 476/540 | 488/540 | 12 |
| P1, hybrid, 68 byte, hậu kiểm | 506/540 | 516/540 | 10 |

Đối chiếu fixed theo từng deadline và bán kính clock ở 64 byte, dư địa lớn nhất trong lưới nhỏ là **5/74** ở deadline 2 ms và bán kính 1 slot, từ 42 lên 47 ca. Ở cả panel 64 byte, 12 ca tương ứng **2,22 điểm phần trăm**. Đây là trần offline trên các split đã đánh giá. Lượt xác nhận cần đối chứng fixed chọn trên development và panel độc lập với profile chưa thấy.

## 6. Giới hạn và câu hỏi tiếp theo

**Finding để phát triển** là sự phụ thuộc của giá trị biên vào độ chi tiết ban đầu và temporal alignment. P1 tạo được trường hợp phản chứng cho quy tắc luôn ưu tiên RAN, đồng thời cho thấy dư địa adaptive split trên cấu hình đã đo. Hướng cần kiểm tiếp là so hai mức gốc 2/2 và 3/3 khi thay hình dạng service recovery, backlog, độ dài arrival bursts và profile đầu kỳ trên các tổ hợp chưa dùng. Sau đó mới chọn đoạn service dựa trên cửa sổ deadline hoặc xây predictor. Khi so chế độ có query, tính cả byte truy vấn và thông tin phải chuyển miền.

Bằng chứng này thuộc FIFO mô hình. Mức RAN có ích do service floor được giả định hợp lệ. Muốn đi từ P1 sang radio, cần instrument cùng protected queue để đối chiếu đo service backlogged, arrival ingress, backlog đầu, deadline và clock alignment. Kết quả LTE ở socket của bản dài cũ tiếp tục được đọc ở ranh giới đo đó.

## 7. Kiểm chứng và tệp tái lập

- Kiểm SHA-256 của bản Letter v2, bản 12 trang, mã verifier, tài liệu nhận xét và baseline đã khóa. Bốn unit test qua, gồm **876** đối chiếu oracle Cartesian với queue-cohort độc lập trên fixtures nhỏ. Lượt test đầu có hai lỗi trong test, do gọi nhầm thứ tự tham số và kỳ vọng sai vì gói trễ vẫn chiếm chỗ. Log lỗi được giữ. Raw P1 được sinh sau khi test đã khớp.
- Sinh 672 cấu hình và chấm sáu split mỗi cấu hình. Bộ chấm độc lập dùng Cartesian enumeration từ peak và token bucket, rồi tính số trễ bằng phương trình cohort. Khớp count cực đại, tỷ lệ cực đại và nhãn thực trên **672/672** cấu hình, với **373.632** cặp trace-offset theo cấu hình. Duyệt sai là **0/132** ca noncompliant cho từng split chính và split hậu kiểm 68 byte.
- Lệnh thực tế tại thư mục P1 gồm **sha256sum -c inputs.sha256**, **python3 -m unittest -v test_p1**, **python3 p1.py**, **python3 analyze_p1.py**, **python3 diagnostic_68b.py** và **python3 plot_p1.py**. Bộ Python có Matplotlib dựng hình. Dữ liệu P1 nằm ở raw.jsonl, summary.json và diagnostic_68b.jsonl. Cấu hình nằm ở DESIGN.md và DIAGNOSTIC_68B.md.
