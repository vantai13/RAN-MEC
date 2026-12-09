**Người soạn** Claude, 09/12/2026 18:05, theo yêu cầu tác giả "ghi hướng dự đoán và push lên". Tác giả chưa duyệt. Trạng thái là đề xuất, chưa khóa, chưa chạy gì.

# Hướng A và các dự đoán trước khi làm

## Mục tiêu
Tác giả chọn mức venue thư và tạp chí IEEE (Networking Letters, Communications Letters, TMC, TNSM). Không nhắm hội nghị hàng đầu. Hướng A do cả ba agent độc lập xếp hạng 1 (xem `SYNTHESIS.md` §5).

## Bài toán trong một câu
Khi nhiều người dùng XR cùng chuyển sang vùng phủ của một site edge khác gần như cùng lúc (cùng xe buýt, đoàn tàu, hoặc cùng rời một sự kiện), state và tải GPU dồn sang site đích. Người mới tới và người đang được phục vụ ở đó cùng trễ frame, còn ở lại site cũ thì chịu phạt đường vòng. Đo bằng số frame đúng deadline của mọi người dùng (người di trú và người tại chỗ) và P99 độ trễ frame quanh đợt handover.

## Nguồn khó
- Tranh chấp trên hai tài nguyên chung là link giữa hai site và GPU ở site đích.
- Mục tiêu xung đột giữa người mới tới và người tại chỗ, và giữa số byte di trú và phạt đường vòng.
- Thông tin nằm ở hai bên. Phía RAN biết handover qua hint, phía edge biết tải và state. Phải nêu rõ mô hình sở hữu.
- Thang thời gian gồm 100 ms báo trước, hàng chục ms cho mỗi lượt chuyển nhân với số người, và hàng đợi GPU theo từng frame 11–17 ms.

## Hệ thống thực nghiệm (mức IEEE)
1. Mô hình mức sự kiện nhiều người dùng. Radio lấy mẫu độ trễ và khoảng ngắt từ mô hình slot hiện có (TR 38.901). GPU dùng thời gian phục vụ đo thật. Link chung có giới hạn băng thông. Mô hình phải tái lập số pilot một người dùng trong một sai số nêu trước.
2. Phía edge chạy thật trên GCP. Hai VM làm hai site, có suy luận thật trên GPU, chuyển state thật, link shape bằng `tc`, và client giả lập phát lại trace radio. Lý do là MOSE (TNSM 2025) và ReSync (TMC 2026) đều đánh giá bằng testbed nhỏ di trú container thật.
3. Không dùng srsRAN, OAI, USRP hay điện thoại.

## Baseline
B0 không di trú. B1 follow-me stop-and-copy. B2 EdgeWarp từng người, tune theo số người. B3 MOSE và ReSync từng người, tune. B4 chọn site ít tải nhất cộng chuyển kiểu EdgeWarp. **B5 luật ngưỡng tải đích tĩnh cộng EdgeWarp, đã tune.** B6 tổ hợp ngây thơ gồm B2 cộng lập lịch GPU theo deadline kiểu SMEC ở mỗi site. B7 oracle nhìn trước với cận trên có chứng nhận. Ablation bỏ thông tin tải, bỏ lập lịch link, bỏ hint. Mọi phương pháp mới phải thắng B5, không phải B1.

## Metric
Frame đúng deadline (người di trú, người tại chỗ, tất cả). P99 độ trễ frame. Số frame trễ mỗi người mỗi handover và độ công bằng giữa người dùng. Byte giữa hai site, mức dùng GPU, số lượt di trú. Thời gian ra quyết định so với 100 ms báo trước.

## Các bước và điều kiện dừng (đề xuất, chờ duyệt)
| Bước | Việc | Dừng hướng A khi |
|---|---|---|
| 1, ngày 1–2 | Codex tra bài di trú dịch vụ nhiều người dùng khi handover, 2023–2026, Claude kiểm. Đọc kỹ MOSE và ReSync. Tìm nguồn cho kịch bản handover theo nhóm | Có bài đã làm đúng bài toán (nhiều người dùng, deadline frame, hint handover, link chung và GPU đích). Hoặc không biện minh được handover theo nhóm đủ lớn |
| 2, ngày 3 | Đo GPU P50/P99 theo số luồng đồng thời và thời gian chuyển 0,46–5,4 MB thật giữa hai VM GCP | Không dừng. Bước này chỉ để hiệu chỉnh |
| 3, ngày 4–8 | Mô hình mức sự kiện, chạy B0–B7, vẽ bản đồ khoảng cách từ luật tĩnh tốt nhất đến cận trên theo số người, tải đích, kích thước state và tốc độ link | Cận trên hơn luật tĩnh tốt nhất dưới 10% tương đối ở mọi vùng tải không quá nhẹ và không quá nặng |
| 4 | Chỉ khi qua bước 3 mới thiết kế phương pháp, mỗi thành phần trả lời một thách thức đã đo | |

Nếu A dừng ở bước nào thì chuyển sang hướng C (báo handover cho bên gửi WebRTC để nó không hiểu khoảng ngắt là nghẽn), qua cùng các cổng.

## Dự đoán của Claude
Đây là ước lượng chủ quan ghi trước để sau này đối chiếu đúng sai. Chúng không phải kết quả hay tiêu chí kiểm.
1. **Tra tài liệu.** Sẽ có nhiều bài gần (di trú dịch vụ nhiều người dùng khi di động, ghép handover với di trú), nhưng ít bài khớp cùng lúc cả deadline frame XR, hint handover, link chung và GPU đích, và cận trên. Xác suất A qua bước 1 khoảng 60%.
2. **Đo GPU.** P99 có điểm gãy rõ theo số luồng. Trên một GPU cỡ T4 hoặc L4 với mô hình phát hiện nhỏ ở 30 fps, P99 vượt 100 ms ở khoảng 4 tới 20 luồng đồng thời. Độ tin thấp.
3. **Chuyển state giữa hai VM cùng zone.** Nếu không giới hạn băng thông thì 5,4 MB chuyển xong dưới 50 ms, khi đó không có tranh chấp. Muốn có tranh chấp phải shape link về khoảng 1 Gb/s, mức MOSE dùng trong testbed. Việc chọn mức link này phải có nguồn, không chọn để có kết quả đẹp.
4. **Bản đồ khoảng trống.** Khoảng cách vượt 10% chỉ xuất hiện trong một dải tải trung bình, khi tổng state của những người handover cùng lúc vượt khả năng của link trong 100 ms báo trước, hoặc khi GPU đích gần điểm gãy. Ở tải nhẹ và tải rất nặng, luật tĩnh sẽ sát oracle. Xác suất A qua bước 3 khoảng 40%.
5. **Nếu A trượt**, nguyên nhân dễ gặp nhất là luật ngưỡng tải đích tĩnh (B5) đã đủ, giống lịch sử bước 3 của bài toán cũ. Nguyên nhân thứ hai là handover theo nhóm đủ lớn không biện minh được bằng nguồn.
6. **Xác suất chung** để A thành bài toán hoàn chỉnh (qua bước 1 và bước 3) khoảng 25%. Vì vậy hướng C cần sẵn sàng làm dự phòng.

## Không làm
- Không chạy gì tới khi tác giả duyệt bước 1 và bước 2 (bước 2 cần VM có GPU).
- Không mở thư mục `aborted_decision_v4_main_carmap` và phần `decision_v5_*` dở dang trên đĩa VM1.
- Không nhận novelty. Kết quả tra chỉ ghi "chưa xác nhận trong các nguồn đã kiểm".
