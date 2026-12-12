**D3c đã hoàn tất 147/147 ô khả thi.** Bảng hợp nhất có đúng 288 ID. Trong đó, 141 ID được giữ với lý do bất khả thi vì tải GPU đích thấp hơn mức tối thiểu của cấu hình D3 đã khóa. Cả **588 arm** đạt tiêu chí CI 95% cho tỷ lệ miss, với khoảng cách từ ước lượng đến mỗi biên tối đa 1 điểm phần trăm.

### Kết quả chính

- **AR, quality regret lớn nhất 21,14 frame/s** (CI 95% 20,86–21,40). Ở tải UL 1,10, M-common chọn 8 Mbps vì dự báo 92,80 ms dưới hạn 100 ms. R-slot ghi nhận **1,94 frame đúng hạn/s** ở 8 Mbps và **23,08 frame/s** ở 4 Mbps, qua 160 phiên 64 s mỗi arm. Regret đã xuất hiện ở tải 0,90. Site regret lớn nhất là **0,161 frame/s** (0,147–0,176).
- **Tải thấp vẫn có sai số lớn.** Ở tải radio/GPU 0,30/0,60, M-common dự báo 0% miss còn R-slot ghi nhận **37,83%** (37,32–38,34%) trên 38.400 frame. Mất UL chiếm 14.034 trong 14.526 miss. Độ lớn này còn phụ thuộc luật HARQ của simulator.
- **Gaming có cả hai regret bằng 0 ở 35/35 ô khả thi.** Các ô này đều có tải GPU near từ 1,08 trở lên. Độ phủ gaming dưới mức đó vẫn thiếu.
- **XR có 47.145/1.474.560 frame đạt PDB 10 ms** tại site far, tier 45 Mbps của X0003. Mẫu số là frame đã đến gNB. Kết quả này đo đoạn gNB→UE. [3GPP TR 38.838, §5.1.1.3 và Bảng 5.3.1-1](https://www.3gpp.org/ftp/Specs/archive/38_series/38.838/38838-h00.zip)

### Chạy và kiểm chứng

| Máy | CPU-s sweep + build | Wall sweep |
|---|---:|---:|
| Laptop | 1.454,64 | 4 phút 28 giây |
| Kaggle CPU | 2.129,79 | 9 phút 28 giây |
| GCP | 1.755,76 | 2 phút 38 giây |
| Colab C5 | 422,65 | 1 phút 14 giây |

Tổng các bước có timing là **5.816,74 CPU-s**, dưới trần 60.000. Từ lúc bắt đầu shard đầu đến khi shard cuối kết thúc là **22 phút 07 giây**. Đã chạy `python3 -IB driver.py unittest -v tests.test_cov tests.test_d3`, `merge_cov` và `sha256sum -c`. Kết quả **7/7 test PASS**, **6/6 lượt đối chiếu liên máy khớp thống kê từng session**, và tất cả checksum khớp. Phiên Colab đã đóng. [Manifest](/home/vantai/papers/r2/p3disc/D3c/results/manifest.csv) · [Log test](/home/vantai/papers/r2/p3disc/D3c/logs/tests_cov.log)

Các lỗi đã khắc phục gồm Kaggle `Connection to api.kaggle.com timed out. (connect timeout=None)` và `/usr/bin/time: No such file or directory`, GCP `No module named 'numpy'` và `$1: unbound variable`, cùng hai lỗi kết nối Colab. Báo cáo lưu thông báo đầy đủ và cách xử lý. Các kết quả xác nhận hành vi trong R-slot. Độ lớn trên hệ thống thật vẫn cần replay ghép cặp AR 4/8 Mbps với clock UL, HARQ và GPU đồng bộ.

**Tệp bàn giao** · [Báo cáo](/home/vantai/brainstorm_idea/r2/reports/2026-12-11_p3_discovery/D3c/REPORT.md) · [PHENOMENA.csv](/home/vantai/brainstorm_idea/r2/reports/2026-12-11_p3_discovery/D3c/PHENOMENA.csv) · [Lưới và CI](/home/vantai/papers/r2/p3disc/D3c/results/grid_cov.csv) · [Bản đồ PDF](/home/vantai/papers/r2/p3disc/D3c/results/regime_maps.pdf) · [Cấu hình](/home/vantai/papers/r2/p3disc/D3c/results/design_cov.csv) · [Mã hợp nhất](/home/vantai/papers/r2/p3disc/D3c/merge_cov.py) · [SHA-256 báo cáo](/home/vantai/brainstorm_idea/r2/reports/2026-12-11_p3_discovery/D3c/SHA256SUMS) · [SHA-256 mã và dữ liệu thô](/home/vantai/papers/r2/p3disc/D3c/SHA256SUMS)