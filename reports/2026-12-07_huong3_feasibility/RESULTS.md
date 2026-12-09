# Kết quả phép thử khả thi hướng 3

Người phụ trách **Doan Van Tai**. Codex điều phối và thực hiện theo yêu cầu ngày 07/12/2026. [Thiết kế khóa trước khi chạy](PILOT.md) · [Bản thuyết minh](THUYET_MINH.md)

## Kết quả chính

Phép thử tổng hợp **chưa đạt ngưỡng sàng khả thi cho bộ mã hóa theo pha cố định**. Ở cùng 64 byte, chia mốc thích nghi duyệt thêm 34/728 ca an toàn, tương đương 4,67 điểm phần trăm. Không ca nào được duyệt riêng bởi phương pháp theo pha khi so ghép cặp với cách thích nghi. Cả hai duyệt sai 0/136 ca vi phạm trên panel. Chênh đo được theo quy ước `phase − adaptive` là −4,67 điểm phần trăm, trong khi tiêu chí khóa trước là ít nhất +5,00. Nhãn cơ học là `BELOW_SCREEN`.

Mô hình có một hàng đợi FIFO ở biên RAN, 1 ms mỗi slot, 48 slot phát gói và 12 slot đuôi. SLO minh họa cho phép tối đa 5% gói chiều xuống lỡ hạn 8 ms. Bộ kiểm dùng cùng điều kiện và cùng backlog cho mọi codec. Dữ liệu tổng hợp gồm 864 ca ở 4 họ workload, 3 mức tải, 3 mức dư phục vụ, 3 dải lệch mốc và 8 lượt sinh ca mỗi tổ hợp, seed gốc `12072026`. Ground truth mức gói phân loại 728 ca đạt SLO và 136 ca vi phạm.

| Cách biểu diễn | Byte/lần | Duyệt đúng trên 728 ca đạt SLO | Duyệt sai trên 136 ca vi phạm | Chưa đủ căn cứ trên 864 ca |
|---|---:|---:|---:|---:|
| Cả cửa sổ | 48 | 318 (43,68%) | 0 | 546 |
| Chia đều | 64 | 343 (47,12%) | 0 | 521 |
| Theo pha | 64 | 495 (68,00%) | 0 | 369 |
| Theo cùng mốc sự kiện | 64 | 495 (68,00%) | 0 | 369 |
| Chia thích nghi | 64 | 529 (72,66%) | 0 | 335 |
| Cận dự báo từng slot | 520 | 636 (87,36%) | 0 | 228 |

Tỷ lệ vi phạm trên số đã duyệt là 0 ở mọi codec của panel. Điều này phù hợp với cách sinh dữ liệu bên trong cận và phép tính bảo thủ. Nó chưa ước lượng rủi ro khi cận RAN thật bị vi phạm. Hai kiểu mã theo pha và theo cùng mốc sự kiện có thông điệp giống từng byte, nên parity ở 864/864 ca là hệ quả của thiết kế. Cận dự báo từng slot giữ lại 92 ca thực tế an toàn mà vẫn chưa đủ căn cứ. Phần mất duyệt đó xuất hiện ngay cả khi giữ toàn bộ hồ sơ dự báo. [Chỉ số và đếm ghép cặp](metrics.json)

## Vì sao chênh lệch xuất hiện

| Họ workload | Ca đạt SLO | Theo pha | Chia thích nghi | Ca tăng khi dùng thích nghi |
|---|---:|---:|---:|---:|
| Khớp mốc | 180 | 163 | 163 | 0 |
| Burst bên trong pha | 153 | 54 | 66 | 12 |
| Mức phục vụ đổi trễ | 190 | 145 | 165 | 20 |
| Gần đều | 205 | 133 | 135 | 2 |

Theo pha tăng 152/728 lượt duyệt đúng so với chia đều. Hiệu ứng xuất hiện vì mốc sự kiện mang thông tin hữu ích hơn các mốc chia đều trong panel. Cách thích nghi giữ đúng mức duyệt đó trong họ khớp mốc và đặt được điểm chia khác khi đường bao thay đổi bên trong pha hoặc lệch lịch. Phương pháp theo pha đứng sau cách thích nghi trong cả ba nhóm lệch mốc, chênh lần lượt −5,44, −4,47 và −4,12 điểm phần trăm tại độ bất định tối đa 0, 1 và 3 ms. Chênh theo độ lệch là mô tả từng nhóm ca, vì realization và mẫu số ca đạt SLO khác giữa các nhóm.

Chẩn đoán sau kết quả dùng lại các gói tin đã lưu. Giữ mốc theo pha ở một miền và dùng chia thích nghi tại miền còn lại, vẫn đúng 64 byte, cho 508 lượt duyệt khi chỉ đổi edge và 516 khi chỉ đổi RAN. Đổi cả hai cho 529 lượt. Đây là số ca trên đúng panel đã thấy và không chấm lại nhãn `BELOW_SCREEN`. Trong ca 266, tham chiếu ghi 0/297 gói trễ. Dùng mẫu số bảo thủ 268, cận theo pha có 15 gói trễ nên vượt 5%. Cận thích nghi trả 0. Các cận quá thô ở **cả hai biên** có thể làm lỡ một ca đạt SLO. [Chẩn đoán và ca nhân chứng](diagnostic.json)

Phép vét cạn kiểm cài đặt quy hoạch động xác nhận adaptive tối ưu phần arrival trên 48 slot được chấm và phần service trên 60 slot. Nếu cộng cả 12 slot đuôi vào hàm slack arrival, số duyệt đúng của adaptive giảm từ 529 xuống 472 trên raw đã thấy. Khi đó phase hơn 23 ca, tương đương 3,16 điểm phần trăm và vẫn dưới ngưỡng sàng đã đặt. Quy ước 48 slot ưu tiên các slot arrival thực sự đi vào chỉ số SLO. [Kiểm độc lập và độ nhạy hậu kiểm](independent_rescore.json)

## Kiểm chứng và quyết định

Đã chạy `python3 pilot.py selfcheck`, `python3 pilot.py generate`, `sha256sum -c raw.sha256`, `python3 pilot.py score` và `python3 -B diagnose.py`. Self-check đối chiếu sáu ca tính tay, hai dịch mốc biên, ba ca quy hoạch động, quy ước SLO, vòng mã hóa và 512 cặp FIFO. Cả 864 dòng đúng cấu hình, cùng cách đánh nhãn giữa hai cách tính FIFO trong runner, đúng byte và bao cận. Bản sinh raw mất 2,91 giây wall-clock, bản chấm mất 0,59 giây wall-clock, chạy local. File dữ liệu thô được băm trước chấm. [Khóa](lock.json) · [Hash raw](raw.sha256) · [Self-check](selfcheck.log) · [Log chấm](score.log) · [Lượt sinh](generate.time) · [Lượt chấm](score.time)

Agent SMR chấm raw độc lập bằng `python3 independent_rescore.py` rồi đối chiếu với `python3 independent_rescore.py --compare`. Bộ chấm giải mã thông điệp, giữ hàng đợi từng gói và vét cạn cách chọn mốc. 23.328 trường trên 864 ca khớp hoàn toàn với CSV. [Bộ chấm độc lập](independent_rescore.py) · [Biên bản đối chiếu](independent_rescore.json)

**Kết luận hướng nghiên cứu.** Có cơ sở triển khai và kiểm tra một bộ duyệt bảo thủ với thông tin biên đã định. Chia theo mốc cố định có giá trị so với chia đều, nhưng chưa đủ để mang phần đóng góp chính của paper. Một thay đổi đáng kiểm tiếp phải thêm thông tin biên mà đối chứng hiện tại còn bỏ, thí dụ cận burst tích lũy qua ranh giới pha cho các ca có thể cưỡng chế trần gửi. Trước khi mở testbed, cần chứng minh giả định này đo được và đối chứng được ở cùng chi phí. Rà soát local tìm thấy 0 nguồn đủ trường cho SLO gói của một cutover MEC có RAN. Vì vậy trạng thái khả thi trên hệ thực vẫn mở. [Rà dữ liệu](DATA_AUDIT.md)

## Tái lập và lưu trữ

Mã chạy và tham số nằm tại [pilot.py](pilot.py), [config.json](config.json) và [diagnose.py](diagnose.py). Raw đầy đủ gồm hồ sơ dự báo, realization, mã byte và metadata cho mọi ca tại [raw.jsonl](raw.jsonl). Kết quả từng ca và kết quả tổng tại [decisions.csv](decisions.csv), [metrics.json](metrics.json) và [diagnostic.json](diagnostic.json). Kết quả này là một lượt thăm dò tổng hợp đã khóa, chưa có số đo testbed hoặc khoảng tin cậy áp dụng cho mạng thực.
