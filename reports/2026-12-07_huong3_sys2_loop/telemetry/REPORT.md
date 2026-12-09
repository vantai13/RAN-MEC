# Kết quả guard MCS trước cutover

Người phụ trách **Doan Van Tai**, 07/12/2026. Exploratory trên trace đã mở của SYS2 RR Reserved50, gồm 240 calibration, 240 nominal và 96 shift. Giữ deadline 12 ms, SLO ≤5% gói trễ và tiêu chí contract sai trên issued ≤5%. Chỉ đọc DCI trước 320 ms. [Thiết kế](DESIGN.md) · [Kết quả](results.json)

## Kết quả

Kiểm 828 guard trên mỗi cặp (2,3) và (3,3). Không guard nào đạt đồng thời ít nhất 24 ca issued và tỷ lệ sai contract ≤5% ở calibration. Không guard nào đạt ngay cả mức 8% khi giữ support tối thiểu. Quy tắc fail-closed abstain cả 240 ca nominal và 96 ca shift cho cả hai cặp. Giữ nguyên mọi dữ liệu bất lợi, ngưỡng chỉ được chọn trên calibration.

| Ca tại 12 ms | Gate | Sai contract | Duyệt đúng nhãn và contract hợp lệ | Duyệt sai với contract hợp lệ |
|---|---:|---:|---:|---:|
| SYS1 cố định, nominal | 240 issued | 35/240 | 53/129 | 0 |
| Cặp (3,3) cố định, nominal | 240 issued | 35/240 | 76/129 | 0 |
| Hai cặp có guard MCS, nominal | 0 issued | mẫu số 0 | 0/129 | 0 |
| SYS1 cố định, shift | 96 issued | 79/96 | 4/43 | 0 |
| Cặp (3,3) cố định, shift | 96 issued | 79/96 | 4/43 | 0 |
| Hai cặp có guard MCS, shift | 0 issued | mẫu số 0 | 0/43 | 0 |

Duyệt sai của cặp (3,3) không guard là 2 ca nominal và 3 ca shift, tất cả có premise sai. Hypothesis một summary MCS đơn giản đủ xác định miền radio hữu ích chưa có support với menu đã thử. [Kết quả](results.json)

## Vì sao guard chưa tách được

Diagnostic calibration sau phép thử tìm rule có invalid thấp nhất trong menu với support ≥24. Cùng rule cho hai contract là min MCS trên 80 ms ≥27 kết hợp planned load ≤4 gói/ms. Rule giữ 134 ca, với 16/134 ca sai contract, tương đương 11,94%. Cận 5% chỉ chấp nhận sáu ca sai trên mẫu số này. Trong 40 ms trước cutover, min MCS đạt đúng trần 28 ở 185/198 ca có contract (3,3) hợp lệ và 36/42 ca không hợp lệ. Nới cửa sổ lên 80 ms vẫn có 175/198 ca hợp lệ và 30/42 ca không hợp lệ cùng trần. Các cửa sổ observed xác nhận saturation ở cả hai nhóm. [Diagnostic](diagnostic.json)

Action dci_new có MCS do scheduler chọn và tổng TBS, ghi theo role protected từ callback SchedDlConfigInd. DCI chỉ phát lại không đi vào feature. Sự kiện trước 320 ms và TBS lớn chưa chứng minh 320–388 ms không thiếu các cơ hội whole-SDU. MCS bão hòa cũng làm nhiều radio states điều kiện khác nhau có cùng giá trị trao đổi. Điều này chỉ đánh giá các summary cụ thể đã thử. [Instrumentation gốc](/home/vantai/brainstorm_idea/r2/reports/2026-12-07_huong3_sys2/native/native.cc:217)

Ns-3.47 có hook UE PHY ReportCurrentCellRsrpSinr với RSRP, linear average SINR và carrier ID. Stock hook phát từ UE. Khi đưa sang RAN cần kênh báo và độ trễ xác định. Trong code LTE eNB, DL CQI được nhận trước khi chuyển tới scheduler trong subframe indication. CQI và MCS đều hữu hạn, còn continuous SINR của UE chỉ có thể đọc như một observability ceiling khi chưa có telemetry transport. [Stock UE trace](/home/vantai/research/simulators/ns-3-dev/src/lte/model/lte-ue-phy.cc:586) · [eNB buffering](/home/vantai/research/simulators/ns-3-dev/src/lte/model/lte-enb-mac.cc:466)

## Kiểm AUC theo đề xuất của Claude

Ở cửa sổ 40 ms, AUC của mean MCS với quy ước score cao dự báo contract hợp lệ là 0,52549 cho SYS1 và 0,53926 cho cặp (3,3) trên calibration. Nominal là 0,53052 cho cả hai, với 5.611/7.175 cặp valid–invalid bằng nhau. Ở 80 ms, nominal lên 0,55645. Shift ở 40 ms có AUC 0,71147 trên 17 ca valid và 79 ca invalid. Các giá trị dùng nửa điểm cho ties và tính bằng Fraction trước khi đổi sang thập phân. Cả 576 ca đều có đủ ≥4 DCI mới trong mọi cửa sổ. AUC shift chỉ mô tả panel đã mở. [AUC và số cặp](auc_mcs.json)

## Tái lập

Chạy sha256sum -c inputs.sha256, sau đó python3 -B guard_mcs.py, python3 -B diagnose_mcs.py và python3 -B auc_mcs.py. Reader SYS2 xác minh hash từng raw CSV và phase của arrivals trước khi chấm. 576 trace được đọc trên local. Không có candidate qua gate để mở seed mới ở nhánh DCI hiện tại. [Scorer](guard_mcs.py) · [Diagnostic scorer](diagnose_mcs.py) · [AUC scorer](auc_mcs.py)
