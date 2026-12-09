Đã hoàn thành M3. Bộ tái tạo xử lý **7.452 arm-episode từ 9 panel ns-3 đã lưu**. Tất cả SHA-256 khớp manifest và các chỉ số chấm lại khớp `scored.jsonl`. Phân tích dùng trace đã lưu, không chạy lại ns-3. [Báo cáo M3](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_math/M3_ns3ref/REPORT.md)

### Kết quả chính

- **TBS của UE cạnh tranh.** Profile ổn định trong `truth_epa` nhận tương đương **4.121.280 B trên 8.553.492 B TBS cấp mới**, tức **48,18%**. Phần bù **51,82%** là ước lượng từ RX. Trace thiếu số byte UE cạnh tranh thực sự đưa xuống MAC theo TTI.
- **Mốc cho mượn ở rate 5.** Cả **18/18** ca truth có chuyển RBG thực ở arm receiver 1 ms bắt đầu tại **TTI 348 ms**. Gói kế thừa admitted cuối trễ ở **14/18** ca. ACK đã đến và deadline cuối đã qua khi kiểm tra gate ở cả 18 ca, nên trace chỉ xác nhận được mốc hành động chung.
- **Độ trùng giữa các arm.** Hai panel truth có **0/324** ca trùng toàn bộ CSV và **261/324** ca trùng chuỗi sự kiện dữ liệu theo bộ lọc audit. Con số **216/324** của audit là phần trùng khi gate đóng. Trong 63 ca có dữ liệu khác biệt, EPA có **32/162** ca trên 14 tọa độ và EVA có **31/162** ca trên 13 tọa độ.

### Đánh đổi trên dev

Mỗi arm có **11.664 gói bảo vệ** và **54 episode**. Mỗi ô ghi tỷ lệ gói đúng hạn và số episode đạt SLA.

| Panel | Incumbent | `fixed332` | Receiver 1 ms |
|---|---:|---:|---:|
| EPA | 67,77% · 28/54 | 71,72% · 32/54 | 68,34% · 30/54 |
| EVA | 66,14% · 26/54 | 70,56% · 28/54 | 67,05% · 26/54 |

Trong lưới dev, ba gói kế thừa đổi từ đúng hạn sang trễ đều thuộc một ca EVA ở `fixed344`. Không ghi nhận gói cạnh tranh đổi theo chiều này. [Bảng đầy đủ](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_math/M3_ns3ref/tradeoff.csv) · [Hình EPA](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_math/M3_ns3ref/dev_epa/tradeoff.png) · [Hình EVA](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_math/M3_ns3ref/dev_eva/tradeoff.png)

### Tái lập và bàn giao

Lệnh `M3_ns3ref/.venv/bin/python3 -B M3_ns3ref/build_reference.py` **PASS**. Lần vẽ đầu thiếu Matplotlib trong venv. Sau khi cài dependency, bộ tái tạo chạy hết. Kiểm tra đầu ra khớp **3.576.960 dòng TTI**, **2.840 dòng queue** và **56 dòng trade-off**. [Log tái tạo](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_math/M3_ns3ref/regeneration.log) · [Log kiểm tra](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_math/M3_ns3ref/verification.log)

File bàn giao cho M1 gồm [tham số native kèm file và dòng nguồn](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_math/M3_ns3ref/old_params.md), [reference.json](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_math/M3_ns3ref/reference.json), [CSV theo TTI](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_math/M3_ns3ref/tti) và [CSV quỹ đạo hàng đợi](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_math/M3_ns3ref/queue_trajectories.csv). Các số này là mốc đối chiếu hồi cứu. V5 của mô hình toán vẫn cần được kiểm trên mô hình M1.