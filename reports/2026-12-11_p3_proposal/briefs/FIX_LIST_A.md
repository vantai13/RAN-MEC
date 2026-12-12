# Danh sách sửa bản A (CoToken), Claude quyết định ngày 12/12/2026

Đọc trước `FIX_COMMON.md` (nguyên tắc chung). Hai nguồn góp ý:
- K = kiểm tra Codex: `review/CHECK.md` (mục "Cao", "Vừa", "Thấp", bảng 15 phát biểu) và các dòng khác MATCH/ROUNDED_OK/DERIVED_OK trong `review/numbers.csv`.
- G = phản biện Gemini: `review/CRITIQUE_gemini.md`, đánh số theo mục và gạch đầu dòng (G1.1 là mục 1, ý thứ nhất).

Số dòng trong K và G trỏ vào `out/THUYET_MINH.md`. File `out/THUYET_MINH.keyed.md` có cùng số dòng cho tới B4.

## Nhận toàn bộ K
Sửa mọi phát hiện của K theo đề xuất của K, gồm cả số MISMATCH, NO_SOURCE (ghi nguồn hoặc ghi "giả định thiết kế"), DERIVED_WRONG, ASSUMED_LABEL_MISSING và các phát biểu STRETCHED/CONTRADICTED.

## Quyết định cho G
| Mục | Quyết định | Ghi chú |
|---|---|---|
| G1.1 | Nhận | Thang theo yêu cầu, giới hạn video lớn đồng thời, đo chặn decode do vision encoder (hồ sơ §6). |
| G1.2 | Nhận | Gửi lũy tiến và tiền tố chỉ là giả thuyết sau Gate 0, chỉ dùng tiền tố đã đo (trùng K dòng 441). |
| G1.3 | Nhận | Ghi `max_num=1`, độ trung thực ảnh, nhãn "ước lượng giả định" cho byte và thời gian GPU. |
| G1.4 | Nhận | Đối chiếu từng ô Bảng 1 với hồ sơ §2, sửa ô lệch. |
| G1.5 | Nhận | Chỉ giữ nguồn có trong `refs.csv`. Bỏ đường dẫn file nội bộ khỏi thân bài (Phụ lục D giữ được). Kiểm "E2" của ARMA với hồ sơ §2. Nếu không có, bỏ. |
| G1.6 | Nhận | B3.3 thu hẹp về hỏi đáp ngắn, có điều kiện sau Gate 0. |
| G2.1 | Nhận một phần | Theo FIX_COMMON mục 3: ba trạng thái dừng / đi tiếp / chưa kết luận. Chưa kết luận trong ngân sách thì dừng và báo cáo. Đi tiếp cần ngưỡng điểm và cận dưới 95% của $J-B_{\max}$ lớn hơn 0. Quyết định dừng dùng nghiệm hậu kiểm khả thi, cận trên chỉ báo cáo. **Bác** ngưỡng mới "gap oracle ≤ 2 điểm %". |
| G2.2 | Nhận | Một định nghĩa gộp ô theo hồ sơ §8. Ô burst là độ nhạy. Ô chính khóa theo cấu hình cố định trong hồ sơ §8. |
| G2.3 | Nhận | Khôi phục B0 theo bậc tải và phá hòa SPT, Bdec kế thừa B0 (hồ sơ §7–§8). On-device và GPU pruning: đưa vào Gate 0 nếu hồ sơ §5/§8 có cách đo, nếu không thì nêu rõ lý do loại và giới hạn. |
| G2.4 | Nhận | Báo thêm "lật có lợi ròng". Biến thể giàu theo lớp khóa trên tập tinh chỉnh. Giữ nguyên ngưỡng 30%. |
| G3.1, G3.2, G3.3 | Nhận | Sửa Thuật toán 1 và mô hình (1)–(8) cho nhất quán: handshake và mã hóa trong $\delta$, upload dở, không đếm trùng $\hat\rho$, cập nhật $\lambda$, $\hat e$ cho M1, nhánh từ chối, $\mathcal{A}(t)$, batching thay cho ràng buộc tuần tự, tập hành động CoToken và H như nhau, một bộ thách thức T1–T4. |
| G3.4 | Nhận | Đổi tên biến thể giàu thành R, tách $\rho^{\mathrm{ref}}$ và $\hat\rho^{\mathrm{q}}$, định nghĩa $\mathcal{K}_r$, thống nhất đơn vị và tên tập (tập phát triển, tập xác nhận). |
| G4.1 | Nhận một phần | Thêm Pendulum-style, robot-fleet pacing (arXiv 2612.03963), RPS-Serve/EAServe-style, EQAVC-style và luật bảng hai chiều theo $(\hat\rho_{UL},\hat\rho_{GPU})$, chỉ với bài có trong `refs.csv`. Streaming inter-frame và cache edge: chỉ nêu nếu hồ sơ có, nếu không thì đưa vào danh sách cần kiểm thêm ở B2.7. |
| G4.2 | Nhận | Thêm B0+Prefix và Bdec+Prefix nếu tiền tố được giữ sau Gate 0. Chung $\hat p_{r,k}$ và chung ngân sách tinh chỉnh. |
| G4.3 | Nhận một phần | **Bác** sàn công bằng trong hàm mục tiêu (đổi RQ). Thay bằng chỉ số báo cáo kèm: lớp kém nhất, UE kém nhất, kiểm tra lách chỉ số. Thêm độ nhạy sinh 16–32 token, ghi "giả định". |
| G4.4 | Nhận | Bốn ablation: admission/biến thể/thứ tự prefill, thành phần KV trong $\lambda_{GPU}$, chu kỳ $\Delta$, sai số $\hat C_{u_r}$. |
| G5.1 | Nhận | Tầng srsRAN/OAI và M2 ra khỏi đường găng thành tùy chọn. Nguyên mẫu chính là M1 thật (client, CellReplay/tc, vLLM trên L4). Gate 0 kéo dài 4–5 tuần. Sửa A2, B2.4, Bảng 12 cho khớp. |
| G5.2 | Nhận một phần | Đĩa và VM CPU ghi "chưa tính" ở B2.5. Video-MME, Artic WebRTC, Kaggle T4 thành tùy chọn. **Bác** việc tự đặt giá mới. |
| G6.1 | Nhận | Ghi một lần ở B1.3 số truy vấn lỗi trong `SEARCH_LOG.md`. Bảy bài ứng viên chưa kiểm vào danh sách cần kiểm thêm ở B2.7, không trích. |
| G6.2 | Nhận | Một đoạn phân biệt trực tiếp với Pendulum và robot-fleet pacing, theo hồ sơ §2–§3. |
| G6.3 | Nhận | Bổ sung Bảng 1 và Phụ lục A bằng các bài có trong `refs.csv`. |

## Không được làm
- Không đổi RQ, các ngưỡng số của hồ sơ §8, hay kết quả phép tính 3,36 điểm %.
- Không thêm số hay nguồn ngoài `dossier/` và `inputs/`.
