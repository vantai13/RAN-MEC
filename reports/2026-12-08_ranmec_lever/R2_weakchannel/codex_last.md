**Chưa đủ dữ liệu để áp dụng KEEP / NEEDS-WORK / KILL.** Pilot danh định cho thấy P5 và P6 không tăng tỷ lệ đúng hạn so với baseline tốt nhất trong các ô có UE kênh yếu. Kiểm tra đầu vào cho full run đạt **0/40 kịch bản** vì thiếu đoạn trace độc lập đủ dài, nên chưa có CI bootstrap.

| Ô kênh yếu có dư địa oracle lớn nhất | Baseline tốt nhất | P5 | P6 | Oracle |
|---|---:|---:|---:|---:|
| EDAF, SS không stress | 21/24 | 21/24 | 21/24 | 22/24 (+4,17 điểm %) |
| RANalyzer, SS CPU-10 | 17/24 | 17/24 | 17/24 | 19/24 (+8,33 điểm %) |

Ở sensitivity RANalyzer −3 dB, P5 đạt **36/48**, so với P3 **33/48** và oracle **39/48**. Mức tăng của P5 là **+6,25 điểm phần trăm** trên hai seed. Offset cũng làm thay đổi các đoạn được xếp vào nhóm kênh yếu.

Tôi đã đối chiếu hai repo SMEC, trích trace từ hai testbed và triển khai replay P0–P6 cùng oracle. Đã chạy `./reproduce.sh`: **8/8 test PASS**, TBS khớp **256/256 vector MATLAB**, và **672/672** so sánh policy nằm trong upper bound tương ứng. Oracle là nghiệm chính xác của mô hình PRB nới lỏng. Pilot dùng P4 cửa sổ 50 ms do trace ngắn, chưa tune grid 1–2 giây và chưa đo chất lượng video sau downshift.

- [Báo cáo](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_ranmec_lever/R2_weakchannel/REPORT.md) · [Quy tắc SMEC](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_ranmec_lever/R2_weakchannel/SMEC_RULES.md) · [Nhật ký tìm trace](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_ranmec_lever/R2_weakchannel/SEARCH_LOG.md)
- [CSV pilot](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_ranmec_lever/R2_weakchannel/results/pilot_metrics.csv) · [Log kiểm chứng](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_ranmec_lever/R2_weakchannel/reproduce.log) · [Log preflight](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_ranmec_lever/R2_weakchannel/preflight.log)
- [Mã mô phỏng](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_ranmec_lever/R2_weakchannel/code/model.py) · [Cấu hình](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_ranmec_lever/R2_weakchannel/config.json) · [Script tái lập](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_ranmec_lever/R2_weakchannel/reproduce.sh)