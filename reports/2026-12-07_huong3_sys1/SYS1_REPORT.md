---
title: "SYS1 · Kiểm tính khả thi của radio service contract"
subtitle: "SYS-RAN-MEC · Research memo v01"
author: "Doan Van Tai"
date: "07/12/2026"
---

## Kết luận

**NARROW theo tiêu chí khóa trước.** Trong LTE mô phỏng gần tĩnh, tắt lỗi PHY và HARQ, dành một carrier riêng cho lớp bảo vệ cho phép thử cận **hai SDU hoàn tất chuyển xuống MAC mỗi ms** với cận **3 ms** từ lần chuyển cuối đến UE reassembly. Tại deadline chính **12 ms**, certificate dùng các input có trước cutover duyệt **8/16** ca compliant và **0/8** ca noncompliant. Floor không hụt trong **1.354** cơ hội có TX backlog. Cửa sổ sau TX không vi phạm cận 3 ms trên **4.616** gói thuộc phạm vi chấm stage. Đây là evidence khả thi dưới cấu hình hẹp. Ns-3 hiện hành dùng RR, nên từ carrier riêng, run quan sát chưa suy ra scheduler lower bound hay tail bound cho mọi trạng thái.

Khi giữ carrier riêng nhưng đồng thời đổi khoảng cách, fading, lỗi PHY và HARQ ở arm stress, floor hụt **76/1.394** slot có backlog. Ở 12 ms, áp cùng quảng cáo ngoài miền kiểm tạo **1/13** ca duyệt sai. Việc giữ cùng 25 PRB giữa hai điều kiện không duy trì được ý nghĩa của contract tới mức gói hoàn thành. [Thiết kế khóa](SYS1_DESIGN.md) · [Kết quả native](experiment/summary.json)

## 1. SYS0 freeze và tái lập P6

Đóng hash PDF, gói Overleaf, gói tái lập và các summary v05. Kiểm manifest của bản ZIP **628/628** mục. Chạy lại ba chương trình đọc trace trong bản giải nén riêng. Các file `episodes.jsonl`, `summary.json` và `mapping_diagnostic.json` tái tạo khớp từng byte.

Kiểm độc lập P6 khớp **1.835/5.664** gói cần nhiều slot để chuyển xuống MAC. Ngay trước mốc đổi replica **336 ms**, đếm gộp trên 48 ca có **603** SDU còn byte ở RLC TX, trong đó 26 đã chuyển một phần, và **147** SDU đã chuyển hết nhưng chưa reassemble. Phép dùng TBS cùng slot làm service tái lập **14/48**, **2/27**, **1/25** duyệt sai tại 8/12/20 ms. Trace P6 ghi grant, fragment và reassembly. Các trường nhận diện HARQ process, NDI, RV, ACK/NACK và fragment→TB chưa có, nên dữ liệu cũ chưa phân nguyên nhân trễ theo từng retransmission.

Tại điểm ra quyết định có thể dùng kế hoạch arrival, cấu hình reservation, scheduler state công khai và backlog TX đo tại mốc. In-flight chính xác ở phía nhận cần ACK, guard hoặc một giới hạn đã lập hợp lệ. Kết quả reassembly và giao vận xảy ra sau mốc chỉ dùng để chấm. [Audit ranh giới và observability](boundary/OBSERVABILITY.md) · [Freeze v05](v05_frozen.sha256)

## 2. Chọn candidate và cấu hình native

So ba hướng gồm cam kết scheduler, dự đoán có hiệu chỉnh rủi ro, và mô hình nhiều stage. SYS1 thử **cam kết scheduler qua cách ly tài nguyên**, dùng hai điểm đo để tách hoàn tất TX và UE reassembly. Predictive contract vẫn cần service target đúng nghĩa và kiểm distribution shift. Composition nhiều stage tổng quát cần định nghĩa work và cận riêng theo stage. Đọc prior dùng để tránh đồng nhất probe, time-varying service curve và deadline certification, đồng thời tránh claim novelty. [So sánh và prior](abstractions/ABSTRACTIONS.md)

Chạy **72 ca, 176.583 sự kiện** trên ns-3.47, revision `e2c9e30c6ebdfd534aa7e30f6324b5674d138b9f`. Mỗi arm 24 ca khảo sát RR, ba tải 1/4/7 gói mỗi ms, hai kiểu tải nền, hai khoảng cách và hai lần lặp. Ở arm giữ riêng và đối chứng dùng chung, control chạy 60/120 m, tắt fading, lỗi PHY và HARQ. Arm stress giữ riêng carrier, chạy 1.060/1.120 m với EPA, PHY errors và HARQ bật. Một gói UDP 500 byte tương ứng PDCP SDU 530 byte ở RLC. Kế hoạch đổi replica ở 336 ms, cohort vào RLC trong [320,368) ms. Trace kiểm opportunity tới 388 ms và so hành vi theo deadline 8, 12, 20 ms với ngưỡng 5%. Tổng **15.264 gói** thuộc cohort trên ba arm. Arrival kế hoạch khớp dữ liệu quan sát ở **72/72 ca**.

Cận dùng giá trị quảng bá 2 SDU mỗi opportunity, qTX tại đầu kỳ, lịch release suy từ plan và thời gian đường nối trong simulator, cùng cận tail 3 ms đã chọn trước. Không dùng completion sau cutover để cấp hợp đồng. Với queue rỗng, kiểm floor được kiểm duyệt do thiếu work. Chỉ số shortfall so số SDU hoàn tất TX thực với min(2, backlog ở opportunity). Chi phí reservation là **một carrier 25 DL PRB dành riêng trong tổng 50 DL PRB**, so với đối chứng dùng chung 25 DL PRB. Trong control giữ riêng, **278/1.632** opportunity rỗng ở TX và cùng số opportunity không có grant cho UE bảo vệ. Phần rỗi này là tài nguyên giữ riêng cho lớp trong cấu hình thử. Chưa đo throughput hay chi phí cơ hội của competing UE khi giữ tổng phổ bằng nhau. [Cấu hình](experiment/config.json) · [Thiết kế chi tiết](experiment/DESIGN.md) · [Manifest raw](experiment/manifest.json)

## 3. Kết quả

| Arm · deadline | Compliant / 24 | Certificate duyệt đúng | Duyệt sai | Full-input TX hậu kiểm duyệt đúng |
|:--|--:|--:|--:|--:|
| Giữ riêng · 8 ms | 8 | 0/8 | 0/16 | 8/8 |
| Giữ riêng · 12 ms | 16 | 8/16 | 0/8 | 16/16 |
| Giữ riêng · 20 ms | 16 | 8/16 | 0/8 | 16/16 |
| Dùng chung · 8 ms | 0 | 0/0 | 0/24 | 0/0 |
| Dùng chung · 12 ms | 8 | 8/8 | 0/16 | 8/8 |
| Dùng chung · 20 ms | 8 | 8/8 | 0/16 | 8/8 |
| Stress · 8 ms | 5 | 0/5 | 0/19 | 5/5 |
| Stress · 12 ms | 11 | 7/11 | 1/13 | 11/11 |
| Stress · 20 ms | 16 | 8/16 | 0/8 | 16/16 |

Cột full-input TX là **tham chiếu chẩn đoán sau ca**, lập cận với arrivals và số SDU chuyển hết thực tế theo slot rồi áp dụng cùng phép trừ tail. Nó dùng departures của chính workload đã chạy. Ở stress, tail không được bảo đảm, nên cột này chỉ đo khả năng của phép replay hậu kiểm, không phải coverage của một hợp đồng hợp lệ. Với nhãn compliant bằng 0, 0/0 nghĩa là coverage không xác định.

Tại 12 ms, arm giữ riêng tạo **16** ca compliant so với **8** ở cùng các cấu hình tải dùng chung. Cả hai certificate với cùng quảng cáo 2 SDU/ms vẫn chỉ duyệt được **8** ca. Dành riêng carrier làm tăng số ca đạt deadline thực trên panel này. Lợi ích đó chưa chuyển sang số ca được phép thực hiện cutover khi giữ floor như nhau. Điểm này quan trọng hơn chỉ so tỷ lệ 50% với 100% coverage vì mẫu số khác nhau.

Ở các opportunity có ít nhất hai SDU chờ trong TX, grant của arm giữ riêng là 2.196 byte trên 1.032 cơ hội. Đối chứng shared có 1.095 byte trên 1.266 cơ hội. Arm stress có ít nhất 1.191 byte trên 1.115 cơ hội, đều vượt mức kiểm kích thước 1.080 byte. Stress vẫn có shortfall của service TX và vi phạm tail. Một điều kiện kiểm trên kích thước grant vì vậy chỉ kiểm một phần của hợp đồng.

Trong arm shared, **1.112** SDU đủ điều kiện chưa chuyển hết xuống MAC khi mô phỏng dừng, và **64** đã chuyển nhưng chưa reassemble. Đây là kiểm tổng thời gian chạy. Nó khác phép chấm tail, chỉ tính các SDU đã chuyển trong horizon có đủ thời gian quan sát. Trong phạm vi đó, arm shared có **0/2.872**, arm stress có **292/4.464** vi phạm tail. Arm giữ riêng có 3 gói in-flight ở đầu kỳ trong mỗi ca, qTX bằng 0 trong cả 24 ca. Arm stress có tổng qTX bằng 6 và in-flight bằng 75. Không nhập gói đã chuyển hết vào qTX của bước TX. Phần in-flight vẫn thuộc điều kiện bảo đảm tail.

Ở ca stress 3, tại 12 ms, cận từ contract quảng bá là **0**, nhưng **36/71** gói đến muộn. Có 14 opportunity không đạt floor. Thay service quảng bá bằng số SDU đã chuyển thực trong replay cho cận 7 gói cho bước TX, đủ để phép chẩn đoán abstain. Điều này định vị thất bại ở mapping service và thời gian pipeline. Vì nhiều điều kiện stress thay đổi cùng lúc, thí nghiệm chưa tách được riêng đóng góp của khoảng cách, fading, lỗi PHY và HARQ. [Kết quả theo ca](experiment/scored.jsonl) · [Audit độc lập](safety/native_independent.json)

## 4. Safety audit và phần còn mở

Đặt deadline TX theo số opportunities sau khi trừ một upper bound của thời gian từ lần chuyển cuối đến reassembly. Gói đi trong batch t được phục vụ từ opportunity kế tiếp. Với D là deadline UE và L là tail bound, nếu SDU chuyển hết trước cutoff TX đã trừ L, thì reassembly được bảo đảm không muộn hơn deadline UE. Điều kiện này cần FIFO ở bước TX, arrival và backlog bound tại cùng biên, quy tắc timestamp bảo thủ và tail hợp lệ theo từng gói. Nhà mạng vẫn phải có cách lập các cận trước quyết định. Độ trễ median hay max trên một sample không tự cho upper bound.

Vét cạn **25.272** ca số nguyên dưới các premise, có **12.115** ca compliant và **13.157** ca noncompliant. Certificate duyệt 7.098 và duyệt sai 0. Ba fixture nhỏ lần lượt bỏ điều kiện tail, credit service trước ingress và bỏ in-flight ở completion boundary. Mỗi fixture tạo một lượt duyệt sai với cận bằng 0. Auditor native đọc CSV trực tiếp và tính lại **216 quyết định và nhãn**, kiểm **4.896** opportunities và đối chiếu qTX, in-flight, arrival plan với scorer chính. Các kết quả khớp. [Kiểm cầu nối FIFO](safety/safety.json) · [So chấm độc lập](safety/compare_scored.log)

**Nút thắt sau SYS1** là chứng minh các opportunity thật sự được scheduler bảo đảm trong miền đã công bố và lập được upper bound của đoạn từ MAC tới reassembly khi có lỗi, reordering và HARQ. Reserve PHY scheduler chỉ là điều kiện đầu vào. Một bước tiếp theo có thể xem xét sau khi tác giả duyệt là đặc tả cận ở biên TX riêng và giá trị hoặc mức rủi ro của tail dưới một phạm vi radio hẹp có thể kiểm. SYS1 kết thúc ở đây theo giới hạn phạm vi. Bản thảo v05 đã khóa.

## 5. Lệnh và nơi lưu

- `bash boundary/reproduce_archive.sh ARCHIVE.zip NEW_OUTPUT_DIRECTORY` tái lập kiểm ZIP và scorer P6 trong thư mục sạch. Thư mục `boundary/run01` chứa log và checksum.
- `bash experiment/build.sh`, `python3 -B experiment/run.py` và `python3 -B experiment/score.py` chạy mô phỏng native và chấm. Raw độc quyền ghi mới trong một thư mục chạy sạch. C++23 build liên kết với ns-3.47 đã có. Thời gian chạy local sinh trace 4,71 s. Các kiểm chính dùng `raw.sha256` và manifest.
- `python3 -B safety/check_safety.py`, `python3 -B safety/audit_native.py` và `python3 -B safety/compare_scored.py` chạy các đối chiếu riêng. Log audit đầu tiên gộp số gói chưa chuyển hết với tail violation. Sau đó script tách rõ hai loại và đọc lại cùng raw, không chạy lại ns-3, không đổi quyết định.
