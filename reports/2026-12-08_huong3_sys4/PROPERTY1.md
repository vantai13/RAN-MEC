# Kiểm toán Property 1 của v07

**Kết luận.** Property 1 đứng với ba điều kiện chính: sổ gói kế thừa đầy đủ, thông báo retirement hợp lệ hoặc hết hạn theo deadline gốc, và lịch sử có ảnh hưởng tới gói giống incumbent cho đến hành động đầu tiên làm hai phương án khác nhau. Phần kiểm toán trace EPA/EVA thấy 0 thay đổi phân loại đúng hạn hoặc trễ trong 173.568 đối chiếu gói. Các trường hợp lệch đồng hồ, thông báo cũ, danh sách thiếu và trùng thông báo được kiểm riêng bằng mô hình sự kiện hữu hạn.

## Phạm vi bảo đảm

Gọi \(I\) là tập gói nguồn **đã được admission** và phát trước khi đổi replica, kể cả gói còn đang đi từ nguồn đến RAN. Mỗi gói có deadline gốc \(d_i\) và được tính đúng hạn nếu reassembly xảy ra tại hoặc trước \(d_i\). Đích so sánh là giữ nguyên nhãn đúng hạn hoặc trễ của mỗi gói trong \(I\) so với incumbent. Một gói vốn trễ vẫn có thể hoàn tất vào một thời điểm khác. Chỉ số của gói mới, luồng cạnh tranh và cả cohort gồm gói bị từ chối admission nằm ngoài Property 1. [Phát biểu và chứng minh v07](/home/vantai/brainstorm_idea-h3-paper/long_system_v07/sections/system.tex:17)

Gọi \(v\) là hành động đầu tiên có thể làm khác lịch sử của gói kế thừa. Với mỗi \(d_i<v\), toàn bộ sự kiện quyết định nhãn đã xảy ra trong prefix chung. Với mỗi \(d_i\ge v\), nhánh expiry chưa được phép chạy. Nếu có retirement hợp lệ, tại thời điểm nhận thông báo, gói đó đã được reassembly trong prefix chung. Thật vậy, khi đồng hồ địa phương \(u\) có độ lệch không vượt \(\delta\), điều kiện \(u-\delta>d_i\) cho thời điểm thật lớn hơn \(d_i\), điều không thể xảy ra trước \(v\) đối với gói này. Hai nhánh bao phủ toàn bộ \(I\). Nếu completion và action cùng timestamp, cần giữ thứ tự sự kiện nhân quả. Điều kiện expiry phải là `>`, vì completion đúng tại deadline vẫn được tính đúng hạn.

## Đối chiếu từng điều kiện

| Điều kiện | Ý nghĩa và điểm có thể làm hỏng bảo đảm | Phạm vi đã kiểm trong v07 |
| --- | --- | --- |
| Deadline gốc và clock bound | Dùng cận dưới `u − δ` trên đồng hồ deadline tại nơi kiểm hết hạn. Nếu đồng hồ controller cũng lệch, fallback cần cận tương ứng của chính nó. | Simulator dùng chung một clock. Fallback dùng `sourcePackets.rbegin()->second < now`; phần tử cuối đúng là deadline lớn nhất vì ID phát tăng dần và toàn bộ deadline bằng thời gian phát cộng 12 ms. Deadline không đồng nhất đòi hỏi tính `max` thật. |
| Sổ gói đầy đủ | Bao gồm mọi gói đã admit và phát trước switch còn có thể kịp hạn. Cần sổ toàn bộ gói kế thừa để tính expiry cap. Nếu bỏ sót một ID vẫn còn hạn, receiver có thể xác nhận chính xác một danh sách sai. | `sourcePackets` lấy từ gói đã phát, request chụp các ID còn hạn, xử lý reassembly hoặc hết hạn từng ID. CSV lưu số ID và byte count, bản dựng lại dùng sự kiện `tx` và mã nguồn. |
| Thông báo đúng cutover và request | Xác nhận phải gắn nhân quả với cutover và đúng sổ gói đang được bảo vệ. Bản sao hợp lệ trong cùng epoch có thể xử lý idempotent bằng cách giữ lần chấp nhận đầu. Reply cũ hoặc từ request khác không chứng minh được gói hiện tại đã settled. Delay và loss có thể làm mất cơ hội loan nhưng expiry vẫn giữ hiệu lực. | Một closure tạo một request và tối đa một reply, với `sentAck` ngăn phát lặp. Mô phỏng gửi qua sự kiện và đặt `signalSeen`; chưa có bộ nhận thông báo nhiều epoch. UDP loopback riêng kiểm một reply đúng epoch và một lần mất reply. |
| Common prefix đến hành động khác đầu tiên | Phải giữ cùng admission, thời điểm phát, data path có ảnh hưởng tới gói cũ và hành động RAN đã áp dụng. Cùng input workload vẫn có thể tạo lịch sử khác nếu một đường đi gây chậm trước lúc loan. | So sánh prefix sự kiện đã ghi trước **yêu cầu** loan bật đầu tiên; nếu không có thì so hết trace quan sát. Mốc request có thể đến trước phân bổ RBG thực tế, vì vậy phép kiểm prefix này không được dùng để đếm grant. |

Nguồn triển khai: [Admission và deadline](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_huong3_ack_cutover/boost/native.cc:359), [snapshot và retirement](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_huong3_ack_cutover/boost/native.cc:769), [expiry và yêu cầu loan](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_huong3_ack_cutover/boost/native.cc:835), [UDP loopback](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_huong3_ack_cutover/udp_loop.py:20).

## Phản ví dụ khi bỏ một điều kiện

Đơn vị dưới đây là tick mô hình. Dấu `∅` biểu thị không có reassembly quan sát được.

| Điều kiện bị bỏ | Chuỗi sự kiện | Đúng hạn ở incumbent → arm |
| --- | --- | --- |
| Cận lệch đồng hồ | \(d=4\), thời điểm thật 2 nhưng receiver đọc 5, xác nhận hết hạn và bắt đầu loan lúc thật 3. Completion 4 → 5. | Có → Không |
| Đúng epoch/request | Reply cho epoch cũ đã settled được dùng ở epoch mới tại 2. Loan lúc 3 khi \(d=4\), completion 4 → `∅`. | Có → Không |
| Sổ đầy đủ | Hai gói có cùng \(d=4\), request chỉ biết gói đã hoàn tất tại 2. Loan tại 3, gói bị thiếu completion 4 → 5. | `(Có, Có)` → `(Có, Không)` |
| Prefix chung | Data path đã làm completion chuyển 3 → 5 khi deadline 3, dù loan đợi đến 4. | Có → Không |
| Expiry nghiêm ngặt | Cho loan tại \(v=d=4\) trước sự kiện reassembly cùng timestamp, khiến completion 4 → 5. | Có → Không |

## Kiểm tra đã chạy

```bash
cd /home/vantai/brainstorm_idea/r2/reports/2026-12-08_huong3_sys4
python3 property_audit.py --v07 ../2026-12-08_huong3_ack_cutover > property_audit.json
```

- **PASS, mô hình hữu hạn.** Hai gói, deadline 1–4, thời gian reassembly 0–5 hoặc vắng, hành động đầu 1–6, clock offset −1/0/+1. Có 44.128 cặp lịch sử và mốc hành động thỏa common prefix, 26.647 đường retirement hợp lệ (gồm 2.049 đường hành động trùng deadline), 5.774 trường hợp fallback hết hạn nghiêm ngặt và 0 vi phạm. Fallback phủ cả khi reply chậm hoặc mất.
- **PASS, trạng thái gate lý tưởng.** 15.360 bước với reply hợp lệ, bản sao, stale, sổ thiếu hoặc vắng; offset controller −1/0/+1. Có 0 vi phạm giữ lần chấp nhận đầu hoặc điều kiện fallback. Đây là kiểm tra các điều kiện logic của Property 1. Các lỗi thông báo này chưa được inject vào mô phỏng LTE.

| Đối chiếu từ CSV, đã kiểm SHA-256 theo manifest | EPA | EVA |
| --- | ---: | ---: |
| Baseline incumbent độc lập | 162 | 162 |
| Feedback trace kiểm prefix và đối chiếu request count/byte | 486 | 486 |
| Cặp ID–reply đủ điều kiện settled lúc phát reply | 23.910 | 23.946 |
| Yêu cầu bật loan đầu tiên vượt qua gate | 162 | 162 |
| Đối chiếu nhãn deadline gói kế thừa | 86.766 | 86.802 |
| Thay đổi phân loại ở bất kỳ chiều nào | 0 | 0 |

Bộ arm là `radio3_now` làm incumbent và `ack1000_g4_r16`, `ack4000_g4_r16`, `acklost_g4` làm feedback. Đếm gói là số đối chiếu lặp theo arm tại từng case, không phải số mẫu thống kê độc lập. Script phân tích lại kết quả LTE đã có và không tạo thêm trace mô phỏng. [Mã kiểm toán](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_huong3_sys4/property_audit.py) · [JSON kết quả](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_huong3_sys4/property_audit.json)
