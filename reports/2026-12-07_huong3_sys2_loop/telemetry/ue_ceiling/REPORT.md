# Trần quan sát RSRP trước cutover

Người phụ trách **Doan Van Tai**, 07/12/2026. Thử exploratory theo phản biện Claude cho SYS2. Giữ nguyên LTE, packet plan, seed và dữ liệu outcome. Instrumentation thụ động ghi thêm RSRP và linear average SINR từ callback ReportCurrentCellRsrpSinr của UE. So nguyên byte stdout của 240 calibration, 240 nominal cũ với hash gốc. Cả **480/480** trùng. Mỗi ca có 80 mẫu từ 230,214285 đến 309,214285 ms, khoảng cách đúng 1 ms. Cửa sổ rule có 20 mẫu và mẫu cuối có tuổi 10,785715 ms tại quyết định. Thời gian native local 17,036 s cho calibration và 17,170 s cho nominal. [Patch](native.patch) · [Capture calibration](capture.log) · [Capture nominal](heldout_capture.log)

## Tìm rule và áp lên transfer

Guard cố định dùng min RSRP trên [290,310] ms ≥−88 dBm. Rule chỉ dùng data từ UE và không nhận khoảng cách hay tốc độ plan. Cặp được issue là (3 SDU/opportunity, 3 ms), deadline 12 ms, SLO ≤5%. Đối chứng SYS1 giữ cặp (2,3) trên đúng tập issued. Ngưỡng được chọn trên calibration, giữ nguyên ở nominal. Nominal đã lộ nhãn qua SYS2 nên đọc như exploratory transfer. [Khóa rule](TRANSFER.md)

| Ca ở 12 ms | Issued | Vi phạm contract / issued | Đúng nhãn và đúng premise / ca compliant | Duyệt sai / mọi ca noncompliant |
|---|---:|---:|---:|---:|
| RSRP + 3/3, calibration | 143/240 | 7/143 (4,90%) | 38/117 (32,48%) | 0/123 |
| RSRP + SYS1, calibration | 143/240 | 7/143 (4,90%) | 27/117 (23,08%) | 0/123 |
| RSRP + 3/3, nominal | 141/240 | 10/141 (7,09%) | 48/129 (37,21%) | 1/111 |
| RSRP + SYS1, nominal | 141/240 | 10/141 (7,09%) | 33/129 (25,58%) | 0/111 |

Calibration có 73 issued compliant và 70 issued noncompliant. Nominal có 79 issued compliant và 62 issued noncompliant. Xuất hiện một false approval ở nominal sau khi cả sàn và tail đều vi phạm. Không ca nào vi phạm điều kiện đúng premise. Coverage đúng premise của 3/3 nominal có CI 95% exact hai phía [28,86%, 46,16%]. Invalid conditional trên issued có CI [3,45%, 12,66%]. False conditional trên approval là 1/52, CI [0,049%, 10,26%]. Ước lượng điểm 7,09% vượt mốc 5% đã đặt, nên rule không qua gate transfer. CI vẫn chứa 5%, do đó dùng kết quả như failure của tiêu chí thực nghiệm đã khóa, chưa kết luận population invalid rate vượt 5%. [Điểm cal](results.json) · [Điểm nominal](heldout_results.json)

## Signal quan sát và nguyên nhân

Trong calibration của cặp (3,3), AUC min RSRP 20 ms là 0,77399, so với 0,53926 cho mean MCS 40 ms và 0,52633 cho low offered rate. Paired bootstrap 4.000 episode resamples cho chênh AUC [0,1574, 0,3054] so MCS và [0,1395, 0,3543] so rate. 1.000 lần tráo nhãn theo episode cho AUC trung bình 0,50065, 0,49917 và 0,50027. Các khoảng mô tả tín hiệu trên calibration đã chọn rule, chưa hiệu chỉnh selection. Nominal cùng rule đạt AUC 0,73143, không ties. RSRP tách được validity tốt hơn DCI MCS bão hòa trong simulator, nhưng khả năng phân hạng không đủ đảm bảo ngưỡng invalid. [AUC controls](comparison.json)

Nominal có 10 ca issued vi phạm tail. Chín trong số 10 ca cũng thiếu sàn. Các mức khoảng cách lab 120, 360 và 650 m có lần lượt 1, 6 và 3 ca trong nhóm này. Ca false approval có RSRP tối thiểu −84,87 dBm, cao hơn ngưỡng hơn 3 dB, và có 3 cơ hội thiếu floor, 27 gói vượt tail 3 ms. Vi phạm xảy ra cả khi prefix RSRP mạnh. Không có tuning ngưỡng hoặc mở seed mới để cứu kết quả. [Witness](old_transfer_diagnostic.json)

## Phạm vi và tái lập

Đây là phép thử trần quan sát có telemetry UE sidecar, với độ tuổi ít nhất 10 ms. Việc RAN thu được đúng luồng RSRP nhanh và ổn định chưa được xác nhận. Nhánh dừng tại một guard rõ ràng theo review, không suy rằng mọi telemetry UE/RAN đều thất bại. Cùng giai đoạn, chưa cần dùng GCP hoặc xây protocol.

Artifact đầu vào xác minh bằng sha256sum. Build bằng bash build.sh. Capture cal bằng python3 -B capture.py --output raw --workers 6. Đọc score_ue.py và comparison.py để tái lập calibration. Transfer dùng capture_compare.py trên split heldout cũ, rồi score_transfer.py và diagnose_transfer.py. Có thể thực thi scorer từ manifest sidecar đã lưu để tránh bất kỳ native run mới nào. [Cal inputs](capture_source.sha256) · [Transfer inputs](transfer_source.sha256) · [Bootstrap inputs](comparison_source.sha256)
