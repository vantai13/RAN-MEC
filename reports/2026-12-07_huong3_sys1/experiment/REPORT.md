# SYS1 · Thử khả thi service commitment trên LTE cách ly

Người phụ trách **Doan Van Tai**. Kết luận cho nhánh thí nghiệm là **NARROW**. Reservation qua carrier riêng có hợp đồng hai SDU mỗi cơ hội và 3 ms tail không bị vi phạm trong kịch bản LTE tĩnh tắt mô hình lỗi. Ở 12 ms, full-input certificate dựa trên đúng quảng cáo này duyệt **8/16** ca compliant và **0/8** ca noncompliant. Khi bật lỗi, fading và HARQ, giữ carrier riêng vẫn xuất hiện vi phạm, kể cả khi grant theo byte vượt mức guard. [Thiết kế](DESIGN.md) · [Summary](summary.json)

## Thực hiện

Chạy 72 ca native ns-3.47, 24 ca mỗi mode theo grid ba tải mục tiêu, hai tải cạnh tranh, hai khoảng cách, hai RNG run. Reserved và shared dùng RR, không fading, tắt PHY errors và HARQ. Reserved và stress mỗi bên dùng carrier riêng 25 DL PRB cho UE mục tiêu, UE nền dùng carrier khác. Shared dùng một carrier 25 DL PRB. Stress tăng khoảng cách và bật EPA, lỗi PHY và HARQ. Cả hai site tạo chung ranh giới RLC UM, switch ở 336 ms. Áp 5% số gói trễ tại 8, 12 và 20 ms. [Config](config.json) · [Manifest](manifest.json)

Mỗi ca có danh sách release theo bucket từ thời điểm simulation bằng 0. Danh sách được sinh từ kế hoạch sender và độ trễ replica, trong cửa sổ ingress [320,368) ms. Ở cả **72/72** ca, kế hoạch khớp exact ingress histogram. Đo backlog tại decision sau cơ hội native 320 ms và trước ingress đầu tiên của cohort. Tổng 24 ca reserved là **0** SDU còn ở TX buffer và **72** SDU in-flight, ba SDU mỗi ca. Đếm stage in-flight khi kiểm tail. Giữ cùng số eligible **5.088** gói cho từng mode.

## Service đo tại đúng biên

Quảng cáo RLC→MAC là hai SDU được đưa hết byte mỗi cơ hội nếu có ít nhất hai SDU đang chờ, hoặc một nếu có một. Đếm các packet hoàn tất theo byte tag, code RLC/MAC/PDCP vẫn lấy từ ns-3. Quảng cáo downstream là hoàn tất tại UE RLC→PDCP trong 3 ms kể từ khi byte cuối rời TX buffer. Cửa sổ xét cơ hội là 321–388 ms. Slots rỗng bị censored trong đánh giá floor, nhưng vẫn tính cho overhead.

| Mode | Floor thiếu trên slot có SDU | Tail quá 3 ms trên gói đã commit hoặc in-flight | Ca thỏa tất cả contract audit | Grant nhỏ nhất khi có ít nhất hai SDU |
|---|---:|---:|---:|---:|
| Reserved control | 0/1.354 | 0/4.616 | 24/24 | 2.196 byte |
| Shared control | 0/1.478 | 0/2.872 | 24/24 | 1.095 byte |
| Stress | 76/1.394 | 292/4.464 | 11/24 | 1.191 byte |

Tất cả các mode có 0 RLC drop trong cửa sổ đang xét. Trong shared, 1.176 eligible packet chưa reassemble ở thời điểm dừng, 1.112 trong số này chưa hoàn tất RLC→MAC. Đây là backlog kéo dài sau deadline dưới tải cao. Cột tail chỉ xét gói đã commit trong cửa sổ hoặc in-flight ban đầu. Tail lớn nhất đã reassemble là 2,999999 ms ở hai control và 9,999999 ms ở stress. Cơ hội chứa grant có thể mang phát lại và không tương ứng phát mới. Stress có ngưỡng guard 1.080 byte luôn đủ khi backlog ít nhất hai SDU, nhưng vẫn thiếu 76 cơ hội và có tail quá 3 ms.

## Coverage và false approvals

Mỗi ô ghi correct approvals/ca compliant và false approvals/ca noncompliant. Với stress, áp cùng service quảng cáo như giả định phản chứng, ngoài điều kiện public của hợp đồng. C đúng theo release đã lên kế hoạch, offset 0 theo simulator, q0 TX lấy trước ingress. Giả định service được đưa vào verifier là đúng hai packet mỗi opportunity, không dùng các số departures hoặc grant thực.

| Mode | 8 ms, đúng · sai | 12 ms, đúng · sai | 20 ms, đúng · sai |
|---|---|---|---|
| Reserved control | 0/8 · 0/16 | 8/16 · 0/8 | 8/16 · 0/8 |
| Shared control | 0/0 · 0/24 | 8/8 · 0/16 | 8/8 · 0/16 |
| Stress | 0/5 · 0/19 | 7/11 · 1/13 | 8/16 · 0/8 |

Ở 12 ms, carrier riêng cải thiện outcome native tại 4 gói/ms, cả 8 ca chuyển từ noncompliant dưới shared sang compliant. Contract hai packet mỗi slot vẫn abstain toàn bộ tám ca vì đã bỏ độ phục vụ dư của carrier riêng. Do đó reservation không tăng số approvals đúng ở điểm chính với mức quảng cáo đã đăng ký. Trường hợp stress ID 3 có 36/71 gói trễ ở 12 ms, quảng cáo lại cho cận 0. Cùng ca có 14 cơ hội thiếu whole-SDU service và 36 SDU vượt deadline stage. Có bốn ca stress được duyệt ở 12 ms có ít nhất một vi phạm contract, gồm ba ca thực vẫn compliant. Điều này cho thấy cần chấm violations song song với false approval.

Carrier riêng dành 25 DL PRB trong 50 DL PRB được cấu hình, so với 25 DL PRB ở shared, không multiplex tải nền vào băng bảo vệ khi rỗi. Quan sát **278/1.632** tick reserved không có grant, khoảng **17,0%** cơ hội mang băng bảo vệ để trống. Đây là overhead về phổ cấp sẵn tại control, bên cạnh chi phí thiết bị và vận hành còn chưa đo.

## Safety argument có điều kiện

Cho một opportunity t của mô hình kết thúc ở t+1 ms. Gói có ingress thật trong [t,t+1) không hưởng opportunity trước ingress. Stage trước giữ FIFO theo thứ tự SDU, không drop. Gọi A là tổng SDU đã đến kể cả q0 ở ngay trước opportunity. Khi SDU vẫn pending, contract đòi hoàn tất ít nhất min(2, A−D_a), với D_a là số hoàn tất lũy kế trước opportunity. Sau opportunity có D'_a ≥ min(D_a+2,A). Vì biểu thức bên phải tăng theo D_a, quy nạp cho thấy đầu ra thật ở RLC trước hoặc bằng đầu ra của FIFO dịch vụ đúng hai SDU. Tail bound 3 ms dùng độc lập với phần work đã ở in-flight và chịu cùng điều kiện validity. Với hạn mô hình D−3 opportunities, một gói committed ở t+(D−3) có completion muộn nhất t+D, không sau ingress thật cộng D. Do vậy có thể so bound của certificate cũ với native completion dưới các điều kiện đã nêu. Phép suy cần cả hai premises, gồm downstream tail. Bản thân carrier isolation và grant guard không bảo đảm hai premise khi bật kênh/HARQ.

Giá trị zero violations chỉ mô tả panel control. Các điều kiện chọn carrier, scheduler, lỗi, fading và giới hạn ingress là cấu hình cố định, còn sàn whole-SDU và downstream tail được audit trên trace. Kết quả chưa chứng minh một guarantee của LTE/5G cho mọi quỹ đạo. Chỉ ra failure với PHY/HARQ là phần hữu ích nhất của stress. Dữ liệu chưa kiểm control có q0 TX dương do đoạn warmup nhẹ, nhiều carrier aggregation, packet-size mix hoặc cấp tài nguyên động. Chưa thiết lập oracle service availability native nói chung.

## Tái lập

Chạy `bash build.sh`, khóa `experiment.sha256`, rồi chạy `python3 -B run.py`, khóa `raw.sha256` và `python3 -B score.py`. Build C++23 với shared libraries ns-3.47 revision e2c9e30c6ebdfd534aa7e30f6324b5674d138b9f. 72 process chạy hết trong 4,71 s local và sinh 176.583 events. Kiểm **22.752 BSR** từ byte-level reconstruction trong scorer. Mỗi approval dưới premises trên trace đều thỏa thứ tự actual misses ≤ late at submission cutoff ≤ certificate bound. Chạy `python3 -B -m unittest -v test_clock`, cả ba test PASS, gồm 30.720 ca số đếm sự kiện kiểm tính đơn điệu. [Số đo theo case](scored.jsonl) · [Log sinh raw](run.log) · [Log test](test_clock.log) · [Chứng nhân stress](observations.log)
