# SYS2 · Kết quả cải tiến cận submit tích lũy

Người phụ trách **Doan Van Tai**, 07/12/2026. Đã kiểm hai cách cho phép gián đoạn theo slot với cùng mô phỏng, 12 ms và 5% packet-miss SLO. Không tìm thấy contract prospective có coverage dương trên các trace SYS2 đã mở. Guard DCI theo prefix cũng không đổi kết quả. Nhánh này đủ bằng chứng để dừng tìm tham số trong họ đã thử, tiếp tục nghiên cứu bằng một cơ chế có thể kiểm soát các cụm tail.

## Chứng minh dùng lại FIFO

Gọi R(t) là số SDU đã được reference FIFO nộp đến hết right edge t. Reference bắt đầu từ qTX đúng và nhận cùng lịch arrival bucket đã biết trước. Stage 1 thật nộp S(t) SDU. Điều kiện của contract là S(t) ≥ max(0,R(t)−B) hoặc S(t) ≥ R(max(0,t−H)) tại từng cutoff cần xét. B là mức thiếu hụt tích lũy cho phép, H là độ trễ của tiến độ so với reference. Đây là cận số đếm tại cutoff và có thể giữ ngay cả khi một opportunity riêng lẻ không hoàn tất SDU. Gói cũ còn ở TX được tính vào rank, còn gói đã submit trước t0 thuộc qIF và giữ riêng. Một gói xếp hạng r được nộp đủ nếu lower S(t) ≥ r, theo FIFO. Khi lưu lượng ngoài cohort xuất hiện sau cohort, các gói mới không thể chen trước vào các rank đã định.

Gói thuộc bucket bắt đầu b có cutoff t = b + 12−L ms và hạn thực bắt đầu từ ingress a ≥ b. Nếu submit x ≤ t và tail y−x ≤ L thì y ≤ b+12 ≤ a+12. Cho phép tối đa J SDU eligible submit đúng cutoff nhưng tail quá L. Số gói có thể trễ không quá số rank chưa được cận chứng nhận cộng J. Relevant cutoff và tập chịu tail theo L cố định từ lúc thiết kế. Để chấm, giữ raw cùng kiểm clock, FIFO, drop và arrival, coi censored là premise không được xác nhận. Rate reference dùng cho tham chiếu, không mang nghĩa allocator phải giữ số grant. [Design](DESIGN.md) · [Scorer và test](run.py)

## Họ B hoặc H trên toàn panel

Từ 240 calibration ở law nominal, rank 229. Quét 60 cấu hình cố định theo rate tham chiếu 2/3 SDU, L theo lưới và J tối đa 5%. 26/60 cho score hữu hạn. Tất cả có **0/129 correct approval và 0/111 false approval** trên panel nominal đã mở, cùng **0/43 correct và 0/53 false** ở shift. Mẫu số false bằng số episode thực không đạt SLO. Không chọn lại candidate trên nominal.

| Contract | Calibration finite | Tham số rank 229 | Nominal invalid/issued | Nominal đúng có premise/129 |
|---|---:|---:|---:|---:|
| B, k3/L3, 0 tail vượt | 216/240 | Abstain | 0/0 | 0 |
| H, k3/L3, tail budget 5% | 221/240 | Abstain | 0/0 | 0 |
| H, k3/L8, tail budget 5% | 229/240 | 7 ms | 10/240 | 0 |
| H, k3/L10, 0 tail vượt | 240/240 | 4 ms | 4/240 | 0 |
| B, k3/L10, 0 tail vượt | 240/240 | 7 SDU | 9/240 | 0 |
| SYS1, k2/L3 | — | Bằng preset | 35/240 | 53 |
| Static, k3/L3 | — | Bằng preset | 35/240 | 76 |

SYS1 nominal duyệt 57 ca đúng nhãn và 4 ca trong số đó có premise sai. Cặp tĩnh k3/L3 duyệt 83 đúng nhãn, trong đó 76 có premise đúng, và sai 2/111 ca. Với cận tích lũy, tail ngắn để lại thời gian submit nhưng không đủ calibration hỗ trợ. Tail 10/11 ms đủ hỗ trợ calibration nhưng chỉ để lại 2/1 ms trước deadline. Đây là bằng chứng về giới hạn của họ B/H đã thử. [Số liệu](result.json)

Nếu dùng B/H/tail thực đo để chọn per-case với hindsight, các candidate B/H có thể duyệt 78/129 ca nominal compliant, tăng hai ca từ đối chứng hindsight lattice 76/129 và không mất ca nào. Ở shift, tăng từ 4/43 lên 7/43. Trong hai nominal gains, ID 103 hưởng lợi từ lag 1 ms thay cho sàn tuyệt đối. ID 10 chỉ vào được với tail budget 5%. Full retrospective native replay trong SYS2 vẫn cao hơn ở 121/129, vì biết chính xác lịch submit và tail. Hợp đồng dự báo hiện tại không khai thác được phần dư đó. [Đối chiếu ID](witness.json)

## Guard DCI trước mốc quyết định

19 guard đã cố định trên p10/median MCS và p10 TBS của new-data DCI protected ở [280,320) ms. Không dùng distance trong quyết định. Kết hợp với 60 cặp cận thành **1.140** ca candidate. Tất cả episode đều có đủ 20 DCI timestamps trong cửa sổ. Guard khắt khe nhất còn giữ 227/240 episode calibration, gồm 63/73 tại 650 m. Trong cal, mọi cặp A∧B sau hiệu chỉnh vẫn có correct approvals bằng 0. Vì không cặp nào qua điều kiện ≥24 issued, invalid/issued ≤5% và ≥25% correct coverage trên cal, không chọn cặp thay thế từ nominal. Static (2,3) và (3,3) dùng cùng menu guard cũng không đạt. [Guard design](GUARDED_DESIGN.md) · [Danh sách kết quả đầy đủ](guarded.json)

Điểm này loại p10/median của DCI tải mới trong cửa sổ đã thử như một guard có ích cho họ tích lũy. Các tín hiệu đó chủ yếu phản ánh grant phát mới; với nhiều ca MCS gần trần, chúng ít thấy trước HARQ feedback và cụm tail sẽ xuất hiện sau 320 ms. Một nhánh khác cần đặt dự báo về trạng thái HARQ quan sát trước quyết định hoặc một cơ chế chủ động giữ tài nguyên cho retry trong phạm vi dịch vụ. Các phương án đó cần một phép phân biệt riêng, thay vì điều chỉnh thêm B/H hoặc ngưỡng MCS trong cùng dữ liệu.

## Tái lập

```bash
sha256sum -c EXPLORE.sha256
sha256sum -c GUARDED.sha256
python3 -B run.py
python3 -B witness.py
python3 -B guarded.py
```

39.366 timeline nhỏ khớp hai bất đẳng thức rank và tính tối thiểu của B/H. Mọi ca native có premise xác minh đều qua assert về bound trên số trễ thật. Thí nghiệm dùng lại raw được kiểm SHA-256 theo manifest, không phát sinh simulation mới hay seed mới. Tất cả kết quả là exploration.
