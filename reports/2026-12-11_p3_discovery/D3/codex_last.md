Đã hoàn thành D3 cho **Doan Van Tai**. Sweep gồm **1.024 regime Sobol và 81 ô lưới**, với 638.800 regime-session. Có 977/1.105 regime đạt mục tiêu CI 95% dưới ±1 điểm phần trăm ở cả bốn arm. 128 regime chạm cap được giữ trong kết quả.

| Trường hợp | M-common chọn | R-slot đo được | Chênh lệch trên holdout |
|---|---|---|---|
| AR S0331 | 8 Mbps, dự báo mean 84,76 ms với deadline 100 ms | 0 frame đúng hạn/s ở 8 Mbps, **17,23** ở 4 Mbps | **17,43 frame/s** [17,11; 17,74] |
| Gaming S0798 | Site xa, vì mean dừng của site gần là +∞ | 0 frame đúng hạn/s ở site xa, **5,29** ở site gần | **5,10 frame/s** [3,61; 6,98] |

Ở S0331, tắt lỗi HARQ vẫn để mức 8 Mbps trượt **19.192/19.200 frame**. Ở S0798, tắt lỗi HARQ lại làm miss tại site gần tăng từ **89,96% lên 93,99%**, đồng thời thời gian chờ GPU trung bình tăng từ **202,26 lên 257,05 ms**. Đây là kết quả kiểm độ nhạy của mô phỏng. Cả **342 regime XR** và **81 ô lưới gaming** có regret bằng 0 trong vùng bão hòa deadline. Lưới chỉ phủ tải GPU từ 1,079 trở lên.

**Kiểm chứng.** Đã chạy `unittest`, pilot 10 regime nặng nhất, sweep GCP 24 worker, holdout 18 regime, probe HARQ và kiểm SHA-256. **4/4 test đạt**, 18.000 UE-slot khớp grant và served bytes, và 1.106/1.106 tệp sweep khớp giữa VM và local. Các lỗi khởi chạy và xuất audit đã được sửa, log lỗi vẫn được lưu. Sweep dùng **22.093,09 CPU-s**, chạy **15 phút 30,47 giây**, với peak RSS **136,4 MiB mỗi process**. Tổng các bước VM có đo là **22.102,20 CPU-s**.

**Kết luận.** Sai số miss và regret chọn site có hành vi khác nhau trong mô phỏng. Phép đo tiếp theo có giá trị nhất là phát lại cặp AR 4/8 Mbps trên cùng UE và cell n78, đồng bộ frame ID với SR/BSR, PUSCH, HARQ và GPU để phân biệt mất frame do retry với trễ do chờ UL.

[Báo cáo](/home/vantai/brainstorm_idea/r2/reports/2026-12-11_p3_discovery/D3/REPORT.md) · [Cấu hình](/home/vantai/brainstorm_idea/r2/reports/2026-12-11_p3_discovery/D3/CHOICES.md) · [PHENOMENA.csv](/home/vantai/brainstorm_idea/r2/reports/2026-12-11_p3_discovery/D3/PHENOMENA.csv) · [Số liệu theo arm](/home/vantai/papers/r2/p3disc/D3/results/arms.csv) · [Mã chạy](/home/vantai/papers/r2/p3disc/D3/run.py) · [Log GCP](/home/vantai/papers/r2/p3disc/D3/logs/gcp/sweep.vm.log) · [SHA-256](/home/vantai/papers/r2/p3disc/D3/SHA256SUMS)