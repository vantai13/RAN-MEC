# Danh sách sửa bản B (SameCell), Claude quyết định ngày 12/12/2026

Đọc trước `FIX_COMMON.md`. Hai nguồn góp ý:
- K = kiểm tra Codex: `review/CHECK.md` (mục "Cao", "Vừa", "Thấp", bảng 15 phát biểu) và các dòng khác MATCH/ROUNDED_OK/DERIVED_OK trong `review/numbers.csv`.
- G = phản biện Gemini: `review/CRITIQUE_gemini.md`, đánh số theo mục và ý (G2.1 là mục 2, ý 1).

Số dòng trong K và G trỏ vào `out/THUYET_MINH.md`. File `out/THUYET_MINH.keyed.md` có cùng số dòng cho tới B4.

## Nhận toàn bộ K
Sửa mọi phát hiện của K theo đề xuất của K, gồm: R15-019 là giao mã 1/108 với MIG cố định, phân biệt FIFO ở B0 với EDF ở các nhánh khác, điều kiện độc lập của khối trace và giới hạn bootstrap khi toàn số 0, tách hiệu số cho P4 (cùng tài nguyên) khỏi hiệu số cho RQ2 (nhánh GPU riêng dùng thêm tài nguyên), "đúng hạn" là ≤ deadline ở mọi nơi kèm quy ước khung trống, grant là đặc trưng để dự báo chi phí L1 (không biết trước chi phí), một bảng quyết định cho từng cổng P1–P5, miền khả thi và quy tắc khi vô nghiệm trong mã giả, EdgeSync (dùng khóa đúng trong `refs.csv` hoặc bỏ), các số MISMATCH, NO_SOURCE, ASSUMED_LABEL_MISSING và phát biểu STRETCHED/CONTRADICTED.

Về lịch Gate 0 (K Cao 5): giữ tháng 1–2 vì phải dựng và kiểm proxy LDPC trước khi đo. Ghi một câu ở B2.4 rằng thời gian này dài hơn mốc tuần 1–3 của dàn ý và vì sao. Cửa sổ đo GPU vẫn theo ngân sách hồ sơ §8.

## Thêm một điểm bắt buộc
Phụ lục B.2 chiếu L1 chiếm khoảng 6,21–8,87% SM của L4, dưới ngưỡng 10% của cổng P2. Nêu rõ ở B1.5 và B2.7: phép chiếu giả định này cho thấy Gate 0 có thể dừng ở tín hiệu GPU, trừ khi phép đo bộ nhớ và chặn cho thấy độ trễ thêm từ 0,05 ms trở lên. Không làm nhẹ đi.

## Quyết định cho G
| Mục | Quyết định | Ghi chú |
|---|---|---|
| G1.1 | Nhận | Bảo vệ slot dùng Green Contexts tạo sẵn. MPS tĩnh chỉ dùng cho B1. Theo hồ sơ §4, §6. |
| G1.2 | Nhận | Cập nhật theo Adaptive Swin (hồ sơ §3). Khoảng trống thu về chia GPU động kèm tải nội sinh. |
| G1.3 | Nhận | 0,1% là ngưỡng của đề tài. Beaver báo p99.9. |
| G1.4 | Nhận | Pendulum để ngỏ nhiễu nền, theo hồ sơ §3. |
| G1.5 | Nhận một phần | Chỉ giữ nguồn có trong `refs.csv`. Số khảo sát từ `inputs/` hợp lệ nhưng thân bài ghi "khảo sát của đề tài", không ghi đường dẫn file. Số ARMA chỉ giữ nếu có trong `dossier/` hoặc `inputs/`. |
| G1.6 | Nhận | Tách sàn của nhánh dự phòng khỏi UE nền vô tuyến. |
| G2.1 | Nhận | P4–P5 so với luật đơn giản mạnh nhất cùng tài nguyên: max(B1, B2, B3 xoay vòng, B7, B10). B4 (GPU riêng) báo riêng như cận dùng thêm tài nguyên. Giữ ngưỡng 0,03 của hồ sơ. Sửa mâu thuẫn định nghĩa B1. |
| G2.2 | Nhận | Cơ chế tải AI theo cảnh phải định nghĩa trước khi chạy (ví dụ tầng hai theo sự kiện như hồ sơ §8–§9). Cấu hình detector một tầng 30 fps được chạy và báo đúng kết quả, kể cả khi P3 không qua. Không tiêm tần suất suy luận nhân tạo để tạo tương quan. |
| G2.3 | Nhận | P3 có ba trạng thái theo FIX_COMMON. Dừng phát biểu tương quan theo luật hồ sơ §8. Giữ phát biểu khi điểm ước lượng ≥ 0,30 và cận dưới > 0. Còn lại là chưa kết luận, dừng và báo. Một hành động thống nhất ở B2.3 và B2.4: P3 không qua thì bỏ phát biểu tương quan và đưa về điểm quyết định của tác giả (nhánh dự phòng hoặc quay lại chọn bài toán). |
| G2.4 | Nhận | Khóa $N_{PRB}$ và tập ca đại diện trong `config.json` trước khi chạy, không tăng sau khi thấy kết quả. Tách jitter host trước khi chấm P2. Không tự chọn số PRB mới ngoài hồ sơ. |
| G3.1 | Nhận | Tách hai tín hiệu: grant phục vụ bảo vệ slot, ước lượng $\kappa_i(\mathrm{MCS}_i)$ phục vụ cấu hình GOP. |
| G3.2 | Nhận | Bỏ ràng buộc $p_t\ge p_{\min}$ khóa cứng ở Thuật toán 2. Tách tải L1 nền, quy đổi cửa sổ sang slot, định nghĩa `GPU_dư`, chặn chia 0, tham lam trên lưới hai chiều chỉ với camera đang được nhận. |
| G3.3 | Nhận | (R2) viết theo dự báo đầu GOP. $a_{i,g}=0$ dừng phát qua API ứng dụng camera. |
| G3.4 | Nhận | Nêu giới hạn tranh chấp DRAM với kernel ngắn. Thêm đối chứng ghép kênh thời gian (G4.1). |
| G3.5 | Nhận | Một bảng ký hiệu ở B1.4, bỏ trùng tên ($L_t$ với lớp L1, $\bar Q$ với $Q$, $W$ với $\widehat W$). |
| G4.1 | Nhận | Thêm AB5 ($\kappa_i=0$), luật tĩnh biết MCS, ghép kênh thời gian. Pendulum + bảo vệ slot đã có (B10), ghi rõ. |
| G4.2 | Nhận | Ước lượng $q_i(x)$ chỉ từ tập phát triển, có ablation với $q_i$ oracle. Tách B8 thành YinYangRAN-style và CloudRIC-style. Khóa số lượt tìm kiếm. |
| G4.3 | Nhận | Báo thêm $Q_{\min}$ ở cửa sổ tải đỉnh, timely mAP, quy ước khung trống, tỷ lệ trễ theo thời gian. |
| G5.1–G5.2 | Nhận một phần | VLM thành tùy chọn ngoài đường găng. Rút về 6–7 đối chứng lõi. Gate 0 dùng trace TRACTOR và bộ sinh grant trên CPU, OAI/srsRAN tùy chọn. Giải mã khung trước ngoại tuyến (hồ sơ §8). Giữ ngân sách GPU của hồ sơ, nếu vượt trần 24 giờ thì dừng và báo. Đĩa và VM CPU ghi "chưa tính". |
| G6.1 | Nhận | Mở rộng đoạn về Adaptive Swin và Deadline-Driven Hierarchical, thêm vào bảng B1.2 cùng JSAS-MTMGS. Đồng bộ mã hóa bảng. RAVAS ghi theo hồ sơ §3. |
| G6.2 | Nhận | B2.4 tuần 1 tháng 1: tác giả tải AoRA và Qian et al. qua thư viện trường trước khi chạy Gate 0. |
| G6.3 | Nhận | Thêm Keshtiarast et al. nếu có trong `refs.csv`. RA-MOSAIC vào danh sách cần kiểm thêm. |

## Không được làm
- Không đổi RQ, các ngưỡng số của hồ sơ §8, hay kết quả các phép tính đã kiểm.
- Không thêm số hay nguồn ngoài `dossier/` và `inputs/`.
