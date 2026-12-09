# SYS1 · Task 1 · Ranh giới service và khả năng quan sát trong P6

Người phụ trách **Doan Van Tai**. Kiểm ngày 07/12/2026 từ gói tái lập v05, theo Task 1 §VII nhận xét của tác giả. Đối tượng là một bearer downlink RLC UM của UE đích trong ns-3.47, với source và destination replica UDP cùng gửi về UE. Cutover là đổi replica phát các lượt gửi mới từ tick 336 ms. Log có timestamp mô phỏng chung theo ns. Mốc đầu panel 320 ms khác mốc đổi replica 336 ms. Mốc lấy quyết định SYS1 phải được khai báo riêng khi thiết kế phép thử. [Thiết kế P6](../../2026-12-07_huong3_p6/DESIGN.md) · [C++ P6](../../2026-12-07_huong3_p6/queue_audit.cc)

## Trường dữ liệu và thời điểm quan sát

Các snapshot dùng sự kiện có thời gian nhỏ hơn mốc snapshot. Một sự kiện tại đúng mốc chỉ được đưa vào phép đo đến sau khi xử lý sự kiện đó. Cột trước quyết định mô tả dữ liệu sẵn có cho một bộ thu đã nhận được các sự kiện tương ứng. P6 không có hợp đồng truyền telemetry cho verifier hoặc delay cập nhật từ UE đến controller.

| Tín hiệu trong trace | Ngữ nghĩa và đơn vị trong P6 | Có trước quyết định | Quan sát sau quyết định |
|---|---|---|---|
| `ing` tại PDCP→RLC UM của eNB và `drop` | Log ingress lấy app sequence từ IPv4/UDP bên trong PDCP PDU 530 B và gắn byte tag trước khi gọi RLC. Đây là lượt đưa SDU vào SAP. Nếu RLC từ chối do TX buffer đầy, `drop` ghi lại toàn bộ SDU theo app ID. Dải chấm gồm mọi `ing` trong [320,368) ms, đích là `reassemble`. | Sự kiện ingress/drop đã xảy ra đọc được ở eNB. Input planning có thể cung cấp admission envelope riêng. | Arrival thực của slot tương lai, SDU được nhận hay bị drop, và cách arrival lệch theo hai đường đi. |
| TX buffer RLC UM và `bsr` | Số byte còn ở eNB gồm các SDU chưa chuyển và phần suffix còn lại. `bsr.bytes` là `txQueueSize`, bằng byte còn lại cộng 2 B ước lượng trên mỗi entry. `bsr.seq` mang HOL delay theo ms. RLC UM code đặt trường `retxQueueSize=0`. | Queue counter/BSR lịch sử tại eNB hoặc snapshot cục bộ đã được ghi. Muốn đổi byte thành số SDU còn chờ cần theo dõi ID và từng fragment. | Mức queue sau tắc nghẽn, drop và các slot kết thúc TX. |
| `piece`, `pdu`, `overhead` tại RLC→MAC của eNB | `piece` ghi số byte có app ID được đưa lên MAC trong từng lần tạo RLC PDU mới. `pdu.bytes` gồm payload cộng RLC header. `pdu.seq` và `overhead.seq` là sequence của RLC header. Trên `ing`, `piece`, `pdu`, `overhead`, `bsr`, trường `site` mang LCID. Trường này biểu thị replica chỉ ở `tx`. | Những submission đã xảy ra. Đủ dữ liệu để dựng số byte RLC còn lại ngay trước một mốc. | Fragment hoặc SDU khi đến cơ hội TX tương lai. Submission theo MAC SAP chỉ kết thúc phần unsent ở RLC, còn completion cần đối chiếu đầu UE. |
| `mac` từ trace eNB `DlScheduling` | `bytes = sizeTb1+sizeTb2` theo RNTI đích, ở thời điểm sự kiện scheduling. Tap P6 chỉ gửi sáu trường CSV, dù callback ns-3 còn có frame/subframe/MCS/carrier. Một TB có thể dùng để phát mới hoặc gửi lại. | Grant đã cấp có thể đọc ở eNB. Cấu hình scheduler và ngân sách tài nguyên đã cấu hình có thể biết từ trước. | TBS thực tế cho slot tương lai khi scheduler đã quan sát tải và trạng thái radio, cùng kết quả giải mã. |
| In-flight và packet outstanding | Full-submitted pending là SDU ingress đã chuyển đủ 530 B sang MAC, vẫn chưa reassemble tại đầu UE tính đến snapshot. SDU còn suffix có mặt trong TX buffer đồng thời có thể có fragment downstream. Tổng số SDU outstanding là hợp hai nhóm packet, mỗi SDU đếm một lần. | Dựng được từ các lịch sử ingress/drop, submission và completion đã nhận tới snapshot nếu đồng bộ được callback hai đầu. Log tập trung của mô phỏng cho phép audit tiền tố này. | Completion chưa xảy ra, dữ liệu còn truyền trên một HARQ process hay đang nằm trong buffer tái hợp, và latency phản hồi qua hệ thống thực. |
| HARQ và retransmission | RR/PF trong revision đang kiểm mặc định bật HARQ. Trong `DoSchedDlConfigInd`, NDI=1 yêu cầu PDU ở RLC. Khi nhánh gửi lại có TBS dương, MAC lấy packet burst đã lưu theo process/layer và gửi xuống PHY. ACK dọn buffer của process/layer trong `DoDlInfoListElementHarqFeedback`. | Cấu hình chính sách và mặc định enable biết trước. P6 không ghi HARQ process ID, NDI, redundancy version, ACK/NACK, attempt ID, CQI hoặc liên kết fragment→TB. Vì vậy trace P6 cũng thiếu state đã biết cục bộ ở eNB thời điểm đó. | Không thể suy ra khi nào có retransmission, retry bao nhiêu lần hoặc pha nào gây trễ cho từng SDU chỉ từ P6 CSV. Chênh giữa grant và completion có thể phản ánh segmentation, pipeline, tải và gửi lại. |
| `reassemble` và `rx` ở UE | Tap `ReceivePdcpPdu` sau RLC reassembly ghi app ID và 530 B ngay trước PDCP. `rx` ghi 500 B UDP, cùng app ID. Các timestamp trùng ở toàn bộ 5.664 gói được chấm trong regular panel. | Completion lịch sử tại UE hoặc timestamp đã chuyển tới observer. Bản thu offline không đo khả năng cung cấp ACK/completion cho verifier đúng thời gian. | Completion của packet tương lai, số trễ và phân lớp theo deadline. Replay cùng episode dùng các số này để kiểm pipeline sau run. |
| Available service và advertised commitment | P6 có grant, byte được RLC submit và số SDU hoàn tất. Không có native trace về số packet UE có thể hoàn tất ở mỗi slot khi thay đổi demand, hoặc lower bound đã cam kết ở ranh giới ingress→reassembly. | Mọi service floor dùng để quyết định phải đến từ một commitment có giả định rõ, hoặc hiệu chỉnh đã khóa trên dữ liệu trước lúc ra quyết định. | Cần đánh giá service tại cùng ranh giới và dưới cùng điều kiện đã cam kết. Completion cùng episode là dữ liệu chấm, không sẵn có để sinh floor của episode đó. |

Đối chiếu trực tiếp source ở revision `e2c9e30c6ebdfd534aa7e30f6324b5674d138b9f` gồm các hàm `LteRlcUm::DoTransmitPdcpPdu`, `DoNotifyTxOpportunity`, `DoReportBufferStatus`, `ReassembleAndDeliver`, `LteEnbMac::DoSchedDlConfigInd`, `DoDlInfoListElementHarqFeedback` và khai báo `HarqEnabled` của RR/PF. [RLC UM](</home/vantai/research/simulators/ns-3-dev/src/lte/model/lte-rlc-um.cc:94>) · [MAC eNB](</home/vantai/research/simulators/ns-3-dev/src/lte/model/lte-enb-mac.cc:1049>) · [HARQ feedback](</home/vantai/research/simulators/ns-3-dev/src/lte/model/lte-enb-mac.cc:1279>) · [RR](</home/vantai/research/simulators/ns-3-dev/src/lte/model/rr-ff-mac-scheduler.cc:84>) · [PF](</home/vantai/research/simulators/ns-3-dev/src/lte/model/pf-ff-mac-scheduler.cc:85>)

## Đối chiếu độc lập

Gói ZIP nguyên bản vượt kiểm integrity và **628/628** SHA-256 trong manifest. Chạy lại ba scorer nguyên bản trong bản giải nén tạm, theo thứ tự `audit.py`, `check_native.py`, `diagnose_mapping.py`. Các tệp `episodes.jsonl`, `summary.json` và `mapping_diagnostic.json` khớp từng byte với bản lưu. Scorer chính kiểm **104/104** hash trace CSV, **8/8** ca bypass và **275.520** phép so BSR. Scorer riêng tại Task 1 tính số gói bằng recurrence cohort, dựng snapshot từ tiền tố event và tìm lại các phản ví dụ dưới đây. Không sinh trace vô tuyến mới ở Task 1. [Log SHA](run01/archive_manifest.log) · [Scorer độc lập P6](run01/independent_check.json) · [Scorer SYS1](audit_boundary.py) · [Kết quả SYS1](run01/boundary_checks.json)

| Kết quả ở regular panel | Số đo |
|---|---:|
| Gói có fragment gửi lên MAC ở nhiều slot | 1.835/5.664 |
| Gói reassemble sau slot submission cuối | 5.664/5.664 |
| Lag submission cuối→reassembly nhỏ nhất / median / lớn nhất | 2,999999 / 2,999999 / 9,999999 ms |
| Ngay trước 320 ms, TX-buffer / full-submitted pending | 61 / 109 SDU |
| Ngay trước 336 ms, TX-buffer / full-submitted pending | 603 / 147 SDU |
| Trong 603 SDU chờ TX ở mốc 336 ms, có fragment đã submit | 26 SDU |
| Ca có ít nhất một SDU full-submitted pending ở từng mốc | 48/48 ở 320 ms và 48/48 ở 336 ms |
| Slot có TX chưa rỗng và TBS dương nhưng zero reassembly | 49/3.264 |
| Slot có reassembly và zero TBS cùng slot | 52/3.264 |
| Cặp regular/probe có grant profile khác | 24/48, RR 12/24 và PF 12/24 |

Ở ca 0, gói 116 đi vào RLC lúc 334,633632 ms, đưa 30 B sang MAC ở 335 ms và 500 B ở 336 ms, sau đó reassemble lúc 338,999999 ms. Snapshot trước chuyển hướng có packet này trong TX buffer cùng các byte đã submit, minh họa vì sao chỉ cộng byte/counter theo stage có thể đếm nhầm một SDU hai lần. Ở ca 1, slot 320 ms có TX buffer chưa rỗng và TBS 1.095 B song zero byte RLC→MAC mới và zero reassembly. Ở ca 0, slot 370 ms có một reassembly và zero TBS cùng slot. Hai ví dụ này không định danh một lượt HARQ cụ thể. [Ca 0](../../2026-12-07_huong3_p6/raw/00_regular.csv) · [Ca 1](../../2026-12-07_huong3_p6/raw/01_regular.csv)

| Deadline từ RLC ingress | Noncompliant thực | Duyệt sai TBS cùng slot | Duyệt sai TBS dịch 3 ms | Duyệt sai TBS trừ RLC header đã thấy và dịch 3 ms |
|---|---:|---:|---:|---:|
| 8 ms | 48 | 14 | 12 | 12 |
| 12 ms | 27 | 2 | 2 | 2 |
| 20 ms | 25 | 1 | 1 | 1 |

Ở ca 33 tại 12 ms, thực tế **23/71** gói trễ ở biên RLC ingress→UE reassembly. Cả ba cách đổi grant cho cận dự đoán **0/71** khi thay service bằng proxy trong mô hình FIFO biết arrival thực. Completion replay cùng episode khớp **144/144** số gói trễ, trên dữ liệu đầu ra đã thấy. Những phép thay lịch này là phản chứng chẩn đoán. Chúng không cung cấp một hợp đồng dự đoán có tỷ lệ duyệt sai đã hiệu chỉnh. [Ca 33](../../2026-12-07_huong3_p6/raw/33_regular.csv) · [Chấm lại mapping](run01/reproduced/mapping_diagnostic.json)

## Tái lập

```sh
bash reproduce_archive.sh /path/to/RAN_MEC_v05_reproduction.zip /path/to/new-output-directory
```

Script tạo thư mục đầu ra mới và một bản giải nén tạm. Các kết quả đóng băng giữ ngoài nơi script sinh output. [Lệnh và ảnh chụp tham chiếu](reproduce_archive.sh) · [Log tổng](reproduce.log) · [So khớp output](run01/reproduced_outputs.log)
