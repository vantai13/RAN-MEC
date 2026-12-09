---
title: "P4 · Kiểm dư địa của phân đoạn theo deadline"
subtitle: "Paper 3 · Research memo v01"
author: "Doan Van Tai"
date: "07/12/2026"
---

## Kết luận

**STOP theo quy tắc đã khóa cho panel và codec hiện tại.** Vét cạn vị trí phân đoạn tại 64 byte, split 3/3, giữ nguyên **450/540** lượt duyệt đúng. Mức tăng cao nhất trong tám split là **10/540 ca, tương đương 1,85 điểm phần trăm**, tại 68 byte, split 3/4. Mức này thấp hơn mốc 2 điểm phần trăm của NARROW. Toàn bộ ca tăng do thay vị trí đoạn ở Edge. Joint oracle không bổ sung thêm ca ngoài hợp của hai oracle một miền trong bất kỳ split nào. Đây là giới hạn cho hai panel tổng hợp và lớp mã hóa đã kiểm, với audit vét cạn chỉ trên panel P1.

Tập nguyên nhân trong v04 được giữ nguyên: một record có thể hữu ích đến mức đổi quyết định khi dịch burst. P4 cho thấy thay vị trí cut có thể hạ cận nhiều gói và vẫn để cận trên ngưỡng duyệt. Điều này giải thích vì sao finding về cơ chế đủ để kiểm thêm nhưng tạo ít cơ hội xây thuật toán trên panel này.

## 1. Thiết kế và kết quả ghép cặp

Kết quả dưới đây dùng 672 ca P1 đã mở, gồm 540 ca compliant và 132 ca noncompliant. Các cột trong cùng một hàng dùng chung case ID, byte, split, deadline, backlog, count floor và tập clock offset. Edge giữ nguyên một record token bucket. Vị trí cắt được chọn trên planning profiles. Edge-only và RAN-only giữ nguyên message DP ở biên còn lại. Joint dùng cả hai profile và đo trần cơ hội của loại mã đang xét.

| Byte | Edge/RAN | DP | Edge-only | RAN-only | Joint | Full-input | Tăng joint |
|---:|:---:|---:|---:|---:|---:|---:|---:|
| 56 | 2/2 | 0 | 0 | 0 | 0 | 520 | 0 |
| 60 | 3/2 | 31 | 38 | 31 | 38 | 520 | 7 |
| 60 | 2/3 | 336 | 336 | 336 | 336 | 520 | 0 |
| 64 | 4/2 | 40 | 40 | 40 | 40 | 520 | 0 |
| 64 | 3/3 | 450 | 450 | 450 | 450 | 520 | 0 |
| 64 | 2/4 | 476 | 476 | 476 | 476 | 520 | 0 |
| 68 | 4/3 | 476 | 476 | 476 | 476 | 520 | 0 |
| 68 | 3/4 | 506 | 516 | 506 | 516 | 520 | 10 |

Số trong bảng là lượt duyệt đúng trên 540 ca. Mỗi phương pháp tại mỗi split có **0/132** lượt duyệt sai. Ở 3/2, DP và joint cùng duyệt 31 ca, chỉ joint duyệt 7 ca, cả hai abstain 502 ca. Ở 3/4, hai số đầu là 506 và 10, còn lại 24. Không có ca chỉ DP duyệt trong cả tám split. Best fixed DP và joint đạt cùng 336 ca ở 60 byte, cùng 476 ở 64 byte. Ở 68 byte, giữ chính split 3/4 cho phép thu hồi 10 trong 14 lượt còn cách full-input.

## 2. Vì sao kết quả chưa đủ để tiếp tục thuật toán

- **64 byte, 3/3.** Joint hạ cận ở 17/672 ca. Trong chín ca compliant có cận giảm, năm ca đã duyệt với cận một gói và xuống không gói. Bốn ca đi từ bốn xuống ba gói, vẫn cao hơn ngưỡng một gói. Tại chính điểm này, nâng hợp lệ từng slot RAN thêm một gói hạ được cận ở 377/1.344 lần perturbation. Những sửa từng slot là phép chẩn đoán về độ nhạy và chưa chịu ràng buộc phân đoạn. Oracle cố định số đoạn mới đo cơ hội có thể mã hóa.
- **64 byte, best fixed 2/4.** Sau record bucket, Edge có một đoạn peak nên không có vị trí cắt để đổi. RAN có bốn đoạn, đủ tái tạo cả bốn runs của profile service P1. Đó là lý do joint không vượt DP trong lớp codec này.
- **60 và 68 byte.** Bảy ca tăng ở 3/2 đều có deadline 4 ms, burst từ −2 đến 0 ms. Mười ca tăng ở 3/4 đều có clock radius một slot, deadline 2 hoặc 4 ms và burst từ −2 đến 0 ms. Phép hậu kiểm cho oracle chọn giữa mọi nghiệm đồng hạng về tổng slack của DP cứu được **0/17** lượt tăng này. Vì vậy, riêng việc đổi tie-break của DP không giải thích các lượt tăng. Tất cả kết quả được đọc trên panel khám phá.

Ở ca 99, 68 byte và split 3/4, dịch cut Edge từ slot 3 sang slot 2 giảm cận **2 → 1** gói với cùng RAN floor và cùng ngưỡng duyệt một gói. Tại offset −1, cohort t=2 dùng cửa sổ service [2,4). Workload cap giảm từ 5 xuống 4 gói vì peak tại hai slot trước burst thấp hơn. Cận của cohort giảm từ hai xuống một gói. Cận cùng mức một gói lúc này có thể đến từ cả ba offset. Phân hoạch [0,10) vẫn là một nghiệm tối ưu. Lịch thực có 0/22 gói trễ. Trường hợp này cho thấy vị trí cut thay đổi busy interval và cận quyết định dù tổng slack biểu diễn lớn hơn.

Một điều kiện đủ cho **cận giữ nguyên** có thể suy trực tiếp từ công thức verifier. Giữ arrival contract và chỉ nâng service floor. Chọn một offset đang đạt cận lớn nhất. Nếu, với mỗi cohort có cận trễ dương ở offset đó, vẫn tồn tại một busy start có phần việc còn lại đến deadline ít nhất bằng cận cohort cũ, thì cận mọi cohort tại offset đó giữ nguyên. Tính đơn điệu và cận dưới do busy start còn hiệu lực cho hai chiều bất đẳng thức. Chi phí của mọi partition tại offset này cùng giữ nguyên, nên cận qua mọi offset giữ nguyên. Điều kiện xét từng cohort và toàn bộ tập busy starts, vì offset, busy start hoặc partition đang chi phối có thể đổi khi floor được siết.

![Bản đồ số ca được cứu trên số ca compliant theo deadline và thời điểm burst.](segmentation_regimes.png){width=100%}

## 3. Byte budget và bão hòa

Quét 48, 52, 56, 60, 64, 68, 72, 80, 96, 128, 256, 512 byte và full-input. Điểm 48 byte chưa chứa đủ hai header, một bucket, một peak segment và một service segment của hybrid. Các điểm khả thi dùng quy tắc chia gần đều cố định. 64 byte 2/4 của benchmark cũ giữ một marker riêng. Đường chấm là full-input, cùng nhãn và deadline.

![Coverage theo ngân sách của hai panel.](budget_coverage.png){width=100%}

| Budget cap | P1 · số ca duyệt / 540 | Larger FIFO · 8 ms / 550 |
|---:|---:|---:|
| 64, chia đều | 450 | 281 |
| 64, cố định 2/4 | 476 | 322 |
| 72, chia đều | 520 | 328 |
| 96, chia đều | 520 | 377 |
| 128, chia đều | 520 | 409 |
| 256, chia đều | 520 | 476 |
| 512, giới hạn số đoạn bởi số slot | 520 | 488 |
| Full-input | 520 | 488 |

P1 đạt mức full-input ở 72 byte. Panel lớn ở deadline 8 ms đạt **476/488** lượt duyệt của full-input tại 256 byte. Tại cap 512 byte, message từng slot thực dùng 476 byte và đạt 488/550. Tỷ lệ này mô tả khả năng đổi byte lấy coverage của benchmark, với phân bổ cố định trong thiết kế. Bằng chứng hiện có chưa xác lập một ràng buộc vận hành buộc hệ thống chỉ gửi 60–96 byte.

## 4. Mẫu số và giới hạn của kết luận

Trên **1.800 contract tổng hợp**, exact worst fraction duyệt 1.090, exact worst count chia Nmin duyệt 1.089, và full-input certificate duyệt 1.089. Có 1.500 contract mà dải N khả thi cắt ít nhất một bậc nguyên số gói trễ cho phép. Trường hợp duy nhất mất duyệt do mẫu số có Nmin=10, dải khả thi 10–56, worst count một gói, worst fraction **1/36 = 2,78%**, còn chia count cho Nmin được **1/10 = 10%**. Fixture kiểm chứng riêng (40,20) cho worst fraction đúng 5% và worst count/Nmin 10%, với Nmin=20. Fixture có đáp án biết trước và nằm ngoài 1.800 contract.

Grid đặt tải và service theo dải xác định để kiểm tính chất của certificate. Tỷ lệ một ca trên 1.800 chỉ mô tả grid tổng hợp này. Trong grid này, việc vượt nhiều bậc mẫu số tạo cơ hội xuất hiện sai lệch, nhưng điều kiện quyết định còn phụ thuộc những volume nào thực sự tạo miss. Kết quả hiện tại hỗ trợ ưu tiên bước P5 về block service, sau đó P6 về đo đúng queue boundary, theo thứ tự của tài liệu nhận xét. Kiểm trên profile độc lập vẫn cần nếu sử dụng kết quả phân đoạn hẹp làm claim.

## 5. Kiểm chứng và tái lập

- Hash kiểm bản v04, tài liệu nhận xét, code và raw của P1 cùng holdout lớn. P1 replay khớp **672/672** dòng và wire cũ. Kiểm independent exact oracle trên toàn panel P1 và tái lập **1.344** refinement 68 byte.
- Không gian xét gồm **3.889.536** cách đặt cut tính cộng trên case và split. Sau khi gộp cut có cùng hai profile giải mã, còn **1.467.984** cặp được chấm. Bộ kiểm độc lập tái tính **26.880** cận từ chứng nhân, vét cạn lại **29.657** cặp trên 14 ca chọn trước theo ID, kiểm 49 histogram exact theo N, 3.600 packet witnesses và 235 điểm frontier. Bảy unit test đạt. Preflight đầu gặp lỗi Numba chuyển ndarray sang list, sau đó chuyển thao tác ra khỏi hàm biên dịch và chạy lại test trước khi sinh raw.
- Dùng Python từ môi trường `safe_te/.venv`, có NumPy, Numba và Matplotlib. Tại thư mục P4 chạy `python -m unittest -v test_p4`, `python run_p4.py replay`, `python run_p4.py segmentation`, `python run_p4.py frontier` và `python denominator.py`. Đóng hash ba raw file rồi chạy `python audit_p4.py`, `python score_p4.py` và `python explain_p4.py`. Để chạy lại, dùng một thư mục mới cùng cấp với P1 và benchmark vì các script ghi file theo chế độ tạo mới. Thời gian wall-clock local cho segmentation 4,98 s, frontier 11,48 s, denominator 2,60 s, audit 12,95 s.

[Dữ liệu tổng hợp](summary.json) · [Paired CSV](paired.csv) · [Regime CSV](regime_slices.csv) · [Byte frontier CSV](budget_coverage.csv) · [Đối chiếu độc lập](audit.json) · [Khóa đầu vào](input.sha256) · [Hash raw](raw.sha256)
