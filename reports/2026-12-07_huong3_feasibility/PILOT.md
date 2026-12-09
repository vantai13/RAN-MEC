# Phép thử khả thi hướng 3

Người phụ trách **Doan Van Tai**. Codex chốt thiết kế thăm dò ngày 07/12/2026 theo yêu cầu thực hiện, sau phản biện độc lập của agent SMR. Phạm vi kế thừa [kế hoạch hướng 3](../2026-12-07_huong3_plan/PLAN.md) và [khảo sát prior](../2026-12-07_huong3_prior_survey/REPORT.md). Khóa SHA-256 trước khi sinh các ca của pilot. Đây là screening synthetic để biết bài toán có đáng dựng testbed, chưa phải phép xác nhận đưa vào paper.

## Đối tượng và mô hình

- Một lớp gói downlink FIFO tại một nút thắt RAN, thời bước 1 ms. Hai replica MEC đã khởi chạy. Ca chuyển chỉ đổi nơi nhận phiên mới và làm thay đổi tiến trình tải tổng của lớp được bảo vệ. Mô hình bắt đầu tại biên vào hàng đợi nút thắt. Dùng 48 slot phát gói và 12 slot đuôi. SLO minh họa tối đa 5% gói trễ hạn 8 ms kể từ khi tới biên. Không tính gói cũ ở backlog vào mẫu số. Arrival diễn ra đầu slot, service xong cuối slot. Cận thời gian áp dụng cho FIFO lossless trong cửa sổ hữu hạn này.
- Mỗi ca có hồ sơ upper arrival và lower service **được lập trước khi sinh realization**. Service thực dịch nguyên slot cùng một offset toàn ca. Tính cận với từng offset trong dải công bố, dùng giá trị ở mép khi dịch vượt phạm vi. Arrival thực không vượt cận từng slot. Số gói tối thiểu được cung cấp riêng từ giới hạn sinh ca. Không chia số miss bảo thủ cho tổng upper arrivals.
- Mỗi codec dùng cùng mô hình và hồ sơ đầu vào. Theo từng offset, đánh giá FIFO với upper arrivals, lower service và backlog ban đầu. Tổng số miss tệ nhất chia cận dưới số gói thực là cận bảo thủ. Giữ nguyên thứ tự FIFO, xóa gói ảo và tăng năng lực phục vụ chỉ có thể làm từng gói thật hoàn tất sớm hơn, nếu quy ước thứ tự trong cùng slot được giữ. Bộ kiểm trả duyệt hoặc chưa đủ căn cứ.

## Đánh đổi thông tin

| Codec | Mô tả |
|---|---|
| `window` | Một bin toàn cửa sổ, mốc chẩn đoán. |
| `uniform` | Ba bin chia đều, cùng toán tử min/max và cùng header. |
| `phase` | Ba bin theo các mốc đã công bố là 12 và 28 ms. |
| `event` | Đối chứng biết mốc nhận cùng tham số với `phase`, kiểm parity. Hai codec trùng định nghĩa khi đều dùng bin theo sự kiện và cùng trường min/max. |
| `adaptive` | Mỗi miền tự chọn ba bin bằng quy hoạch động. Với arrival, tối thiểu tổng chênh giữa cận trên đã nén và hồ sơ cận trên ban đầu. Với service, tối thiểu tổng chênh giữa hồ sơ cận dưới ban đầu và cận dưới đã nén. Các miền có thể chọn mốc khác nhau và biết các mốc sự kiện chung. Hòa về hồ sơ thô thì ưu tiên nhiều mốc sự kiện hơn, rồi phá hòa từ điển theo mốc. Đây là đối chứng triển khai được, score L1 cục bộ khác score SLO qua miền. |
| `full` | Hồ sơ pointwise predictive chưa nén, tính cùng luật. Tham chiếu trần theo bao hàm cận. Phân biệt với nhãn thực từ hàng đợi gói của realization. |

Mỗi miền gửi `struct !4sBBIHHHHH` 20 byte gồm magic, version, mã miền, ID ca, độ dài hồ sơ, số slot đánh giá, deadline, J và cận dưới lượng gói hoặc backlog. Mỗi bin gửi mốc cuối và giá trị bằng `!HH` 4 byte. K = 3 dùng 64 byte cả hai miền, K = 1 dùng 48 byte. Full gửi 60 bin mỗi miền. Một lần trao đổi, bảng SLO và mốc điều khiển có trước và giống nhau. Hạch toán byte ở tầng ứng dụng của pilot.

## Panel nguyên mẫu

Bốn họ workload tổng hợp gồm biến động khớp mốc, burst ngắn bên trong pha, service thay đổi trễ so với mốc và tải gần đều. Kết hợp ba mức nhu cầu, ba mức service headroom, ba miền lệch clock, tám realization mỗi tổ hợp. Các tham số, seed và biên độ được đóng trong mã và cấu hình. Không chọn lại SLO hoặc bỏ ca quanh ngưỡng sau run. Panel gồm cả các ca dễ và các ca nghẽn. Dải là thông số cơ chế tổng hợp để khảo sát, chưa hiệu chuẩn theo một nhà mạng.

Kiểm analytic bằng ca 2 slot đổi thứ tự, backlog ban đầu, deadline chạm biên, service cuối cửa sổ và vị trí dịch. So công thức cận với bộ đếm gói FIFO riêng, kiểm encoder round-trip và kiểm upper/lower đã nén thật sự bao hồ sơ dự báo. Bất kỳ sai điều kiện cận, trùng/thiếu case ID, lệch parity event, số byte sai hoặc full mất duyệt khi codec hợp lệ duyệt đều khiến kết quả kỹ thuật không dùng được.

## Cách đọc đã chốt

Trên tất cả ca đạt SLO, báo tỷ lệ duyệt đúng, chênh ghép cặp và tỷ lệ chưa đủ căn cứ. Trên tất cả ca vi phạm, báo tỷ lệ duyệt nhầm. Báo số ca vi phạm trên toàn bộ số ca được duyệt và cả số byte. Dùng chung mẫu số giữa codec. Đếm từng ô phân tầng theo họ workload và lệch thời gian, không diễn giải 864 ca như sample độc lập của một population thật.

- Tín hiệu tổng hợp để xem xét bước tiếp là phase hơn adaptive ít nhất 5 điểm phần trăm duyệt đúng trên toàn panel, không có duyệt nhầm ở cả hai và các kiểm chứng kỹ thuật đạt. Ngưỡng 5 điểm phần trăm do Codex chọn trước run để sàng hiệu ứng, không phải yêu cầu đã được tác giả chốt cho paper.
- Parity với đối chứng event có cùng biểu diễn là hệ quả theo cấu trúc. Chênh với uniform chỉ đo giá trị chọn mốc trên panel này. Muốn phát biểu lợi thế so với đối chứng event cần thiết kế một giao diện có nội dung bổ sung và thí nghiệm mới. Không coi chênh 0 là lỗi cài đặt nếu từng thông điệp sau giải mã trùng.
- Khả thi vận hành vẫn cần xác minh nguồn cận vừa hợp lệ vừa có ích trên ít nhất hai nguồn/phần mềm thực độc lập theo `CANDIDATES.md`. Đánh giá synthetic không thay cho kiểm đó. Không tự chuyển bước testbed hoặc kết luận novelty.

Dự báo trước khi chạy của Codex là phase sẽ duyệt nhiều ca an toàn hơn uniform ở họ khớp mốc, adaptive có thể bù hoặc vượt phase khi có burst bên trong pha, và event bằng phase từng ca. Kết quả chính có thể bác phần dự báo lợi thế.

Lệnh chạy lần lượt là `python3 pilot.py selfcheck`, `python3 pilot.py generate`, `python3 pilot.py score`. Khóa thiết kế, config và source trước khi generate. Raw tạo mới độc quyền rồi khóa SHA-256 trước lần chấm. Một người khác chấm lại raw bằng FIFO từng gói. Không commit hoặc push theo handoff.
