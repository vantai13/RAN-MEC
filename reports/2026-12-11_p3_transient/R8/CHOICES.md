# R8 · Quy tắc review trước khi chạy lại

Người phụ trách **Doan Van Tai**. Review theo `briefs/R8_review_T1.md`, ngày 11/12/2026. Codex thực hiện kiểm tra kỹ thuật. T1 đã công bố kết quả trước vòng review này.

- Giữ nguyên split, offset, nearest rank, Spearman hạng trung bình kể cả +∞ và gate của T1. Tính FIFO từ các mảng input đã parse cho đủ 18 phiên, với packet vào trước grant cùng thời điểm, mỗi grant là cơ hội dùng một lần. Không dùng mảng dự đoán của T1 để hiệu chuẩn hoặc chấm. So với số chính xác trong CSV, không chỉ số làm tròn trong báo cáo.
- Tính cửa sổ 1 s nửa mở, từ mốc đầu phần giao send/radio, kể cả cửa sổ cuối của T1. Kiểm mọi held-out từ input đã parse. Tái lập riêng từ raw DCI/PUSCH và tap trích RTP độc lập với replay cho 0508, 0509, Amarisoft 0501. Kiểm thêm 0421, cả các RNTI. Giữ mọi dòng theo rule T1 trong kết quả chính và báo nhạy cảm theo định dạng, RNTI, duplicate, K2 và dịch đồng hồ. Không chỉnh FIFO.
- Phép mô tả 0421 dùng giao với span radio liên tục của RNTI 24167 từ mốc PUSCH đầu tiên sau rotation, reset FIFO rỗng, giữ offset Amarisoft 5,0625 ms. Kết quả post hoc, not a gate result.
- Dùng PDF CellReplay trực tiếp. Đọc riêng median RTT live T-Mobile (CDF = 0,5) và TCT live Verizon tại 200 packet (sai số đọc theo độ phân giải đồ thị). So cả mô tả paper và artifact theo commit T1 đã lưu. Chỉ import thư viện chuẩn hoặc numerical dependency, tối đa bốn worker, máy hiện tại, không bước nào dài 20 phút.
- CI giữ cấp phiên, percentile bootstrap 10.000 mẫu seed 20261211. Với kết quả từng phiên hoặc phép thử ngữ nghĩa, báo đúng phạm vi quan sát và mẫu số.
