# Kiểm lối thoát đơn giản trên trace Domino

Người phụ trách Doan Van Tai. Codex phân tích ngày 10/12/2026 khi tiếp quản phần tổng hợp G0 của Claude theo ủy quyền. Đây là phân tích AI hậu kiểm trên dữ liệu đã xem.

## Bitrate cố định

Thử trên bốn phiên có căn OWD của T-Mobile FDD 15 MHz (0416, 0417, 0418, 0422). Mốc tham chiếu **2,9 Mbps DL** và **5,7 Mbps UL** lấy từ miền tốc độ gửi của cùng video tại các phiên ít bị giới hạn trong [báo cáo G0-P](../P_premise/REPORT.md). Đây là mốc sàng lọc cho video đã dùng, không phải SLO cho các ứng dụng khác.

Từ DCI, tính gần đúng theo từng giây `C = median(TBS/PRB của UE) × max(0, 79.000 − PRB của RNTI khác)`. Dùng các giây đầy đủ sau 30 giây khởi động, tất cả RNTI được ghi cho UE, tách hai chiều và giữ giá trị TBS/PRB gần nhất tối đa 5 giây. Tính phần giây có `C ≥ bitrate cố định` ở hệ số 1 và 0,5. Đối chiếu với phần giây mà trung vị target thực tế do GCC đưa ra đạt cùng mốc. Dùng riêng mẫu số có dữ liệu cho mỗi đại lượng.

| Chiều và mốc | GCC target thực tế đạt mốc | Proxy DCI nguyên | Proxy DCI ×0,5 | Giây thiếu proxy DCI / thiếu target |
|---|---:|---:|---:|---:|
| DL 2,9 Mbps | 1.404/2.874 (48,85%) | 2.887/2.887 (100%) | 2.862/2.887 (99,13%) | 16 / 29 trên 2.903 |
| UL 5,7 Mbps | 2.001/2.822 (70,91%) | 2.888/2.897 (99,69%) | 2.693/2.897 (92,96%) | 16 / 91 trên 2.913 |

Phép tính giữ ước lượng của tải quan sát. Nếu đổi bitrate, phân bổ grant, MCS, tải và hàng đợi có thể đổi. DCI không đo dung lượng đầu cuối, còn việc giữ MCS khi được cấp thêm PRB đặc biệt thiếu chắc chắn ở UL. Hệ số 0,5 là kiểm độ nhạy, không phải cận dưới. Các mẫu giây trong một phiên không phải quan sát độc lập. Do đó chưa xác nhận bitrate cố định giữ được QoE hoặc làm mất đuôi trễ. Kết quả cho thấy chưa có bằng chứng để loại lối thoát bitrate cố định, nhất là DL.

## Probe hồi nhanh trong libwebrtc

Tại mã upstream `71fc7122`, `SetEstimatedBitrate` lưu lần **một bước cập nhật** giảm dưới 0,66 lần estimate trước. `RequestProbe` sau tín hiệu hồi phục từ overuse chỉ xét khi trong ALR, vừa rời ALR hoặc bật field trial. Probe lịch sử dùng 0,85 lần estimate trước giảm, còn cần điều kiện trạng thái `kProbingComplete`, estimate hiện tại, thời gian từ lần giảm dưới 5 s và từ **lần probe** hơn 5 s. Trình điều khiển truyền **loss-based target rate** vào `SetEstimatedBitrate`. [probe_controller.cc](https://webrtc.googlesource.com/src/+/71fc712203056e81d11aed22acaa5729517bb125/modules/congestion_controller/goog_cc/probe_controller.cc) · [goog_cc_network_control.cc](https://webrtc.googlesource.com/src/+/71fc712203056e81d11aed22acaa5729517bb125/modules/congestion_controller/goog_cc/goog_cc_network_control.cc)

[Phép xấp xỉ cũ](../P_premise/code/escape_coverage.py) dùng min của **pushback** so với trung bình 5 s trước đợt, thời gian từ đợt trước và capacity trung bình trong đợt. Vì vậy **2.439,507/4.266,657 s (57,18%)** chỉ là thời lượng được gắn cờ theo proxy của Claude. Kiểm ghép đúng khóa `exp,direction,t0` thay cho `np.isclose` đổi một dòng capacity được lấy, không đổi cờ đủ dung lượng hay số giây. Trace này chưa cho biết field trial có bật ở sản phẩm/phiên đo, probe thực sự phát lúc nào, hay loại bỏ được bao nhiêu đuôi hồi. Mục §6.2 của Domino còn nêu hồi nhanh từ acknowledged bitrate estimator, một đường khác với probe trên. [Domino, PDF tr. 12](https://olivermichel.github.io/doc/domino-imc25.pdf#page=12)

## Tái lập và kiểm

```bash
python3 -I G0/decision_support/check_escape_envelope.py \
  /home/vantai/papers/r2/rediscovery/datasets/G0P_Domino_PDC \
  G0/P_premise/results/run1/sessions.csv \
  /tmp/escape_envelope_replay.csv
cmp G0/decision_support/escape_envelope.csv /tmp/escape_envelope_replay.csv
```

PASS trên một fixture kiểm RNTI, TBS/PRB, giây thiếu target và hệ số 0,5. Hai lần chạy trên trace khớp byte, SHA-256 `611fe791cb4b18a2967345b9cedaabe5aeda30e388d08631522dac1e0f7f2434`. Lần đo ghi 11,93 s wall, 10,27 s user CPU và 1,60 s system CPU. [Code](check_escape_envelope.py) · [CSV](escape_envelope.csv) · [Log thời gian](escape_envelope.log)

## Nhật ký nguồn riêng của phép kiểm

10/12/2026, lookup để phân biệt logic probe sẵn có với hồi bitrate quan sát của G0-P. Thư viện hiện có gồm Domino VoR và cache Gitiles ở `~/papers/r2/rediscovery/g0/E/`. Thử mở hai file Gitiles theo SHA và DOI Domino trên web, cả ba URL không trả nội dung ở đường mở trực tiếp. Tìm theo hai cụm `Domino 3730567.3764434 Princeton slow rate recovery` và `libwebrtc WebRTC-BweRapidRecoveryExperiment kBitrateDropThreshold SetEstimatedBitrate RequestProbe` để đối chiếu bản ACM, PDF tác giả và mã nguồn chính thức. Giữ một công trình (Domino) và hai file mã nguồn cho phép kiểm. Đọc AI-T Domino §6.2, PDF tr. 12, rồi tải hai file Gitiles theo SHA qua endpoint `?format=TEXT` và kiểm cả hai khớp byte với cache. Không xác minh trạng thái bật của file cấu hình Chrome/Meet theo triển khai. Dừng khi đủ căn cứ phân biệt proxy và logic native. Lane G0-E/L có nhật ký tìm riêng.

10/12/2026, lookup theo tên/ID Mustang 3672399, Vidaptive 10.4230/OASIcs.NINeS.2026.9, Pudica NSDI 2024 và Aether 3789240.3829143. Web Search không đặt thêm bộ lọc thời gian vì đây là bốn công trình đã biết. Giữ cả bốn để đối chiếu kết luận G0-L. Mustang kiểm bản ghi trường tác giả, ACM mở trực tiếp lỗi, chưa có mức đọc full text trong phép kiểm này. Vidaptive kiểm VoR của Dagstuhl PDF tr. 1 và §5.2, tr. 14. Pudica kiểm trang USENIX và PDF §4.3, tr. 8, §5.4, tr. 11. Aether DOI mở trực tiếp lỗi, đọc VoR đã lưu cục bộ PDF tr. 8–11, Hình 7 và 14. Các lượt này kiểm bốn công trình đã biết, không cộng vào số sàng lọc của G0-L. Dừng khi xác nhận ranh giới của từng kết quả dùng ở tổng hợp.
