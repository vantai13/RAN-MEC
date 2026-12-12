# Danh sách sửa bản C (IndexShare), Claude quyết định ngày 12/12/2026

Đọc trước `FIX_COMMON.md`. Hai nguồn góp ý:
- K = kiểm tra Codex: `review/CHECK.md` (mục "Cao", "Trung bình", "Thấp", bảng 15 phát biểu) và các dòng khác MATCH/ROUNDED_OK/DERIVED_OK trong `review/numbers.csv`.
- G = phản biện Gemini: `review/CRITIQUE_gemini.md`, đánh số theo mục và ý (G2.1 là mục 2, ý 1).

Số dòng trong K và G trỏ vào `out/THUYET_MINH.md`. File `out/THUYET_MINH.keyed.md` có cùng số dòng cho tới B4.

## Nhận toàn bộ K
Sửa mọi phát hiện của K theo đề xuất của K: nhất quán thời điểm quyết định trong (7), chuẩn hóa đơn vị sang Mbit, cấp sàn theo số nguyên, tách FCFS và EDF, đếm 13 nhánh trong dự toán (dùng số Codex tính lại: 198 GPU-giờ, dự phòng 22 giờ, khoảng 11,11%), 48 nhãn "giả định" hoặc "ước lượng", 8 tham số thiếu căn cứ (ghi là tham số do đề tài đặt và lý do), định nghĩa ký hiệu, một tên cho mỗi khái niệm, các phát biểu STRETCHED/CONTRADICTED. Rút phần trùng giữa B1.2 và Phụ lục A, giữa B1.5 và Phụ lục B, không bỏ nội dung riêng.

## Quyết định cho G
| Mục | Quyết định | Ghi chú |
|---|---|---|
| G1.1 | Nhận | Báo song song mức ảnh tĩnh và mức video ghép cặp, chú thích Aperture, kéo 8 ảnh ở 8 Mbit/s, đều theo hồ sơ §4–§5. |
| G1.2 | Nhận | Lập luận "headroom không đến từ tham số khắc nghiệt" chỉ áp cho nhánh không có lịch sử. Khoảng dư so với chỉ mục rẻ và Aperture vẫn dựa giả định, ghi rõ. |
| G1.3 | Nhận một phần | Sửa mô tả Yet et al. theo hồ sơ §1 và `refs.csv`. Phủ định chỉ ở mức "chưa thấy trong các mục đã kiểm". Thêm cơ chế leo thang của Aperture vào bảng. Số khảo sát lấy từ `inputs/` là hợp lệ, giữ nguyên. |
| G1.4 | Nhận | Thêm cảnh báo của hồ sơ §1: mức 100 ms không suy ra trễ hạn 1 s. |
| G2.1 | Nhận | Gate 0 Bước 2 có nhánh chỉ mục cục bộ kiểu Aperture/Venus và chỉ mục rẻ chạy CPU, nếu hồ sơ §5/§8 có cách đo. Quyết định dừng xét riêng từng chế độ trên ô đã khóa, không cứu bằng góc tham số cực đoan. |
| G2.2 | Nhận một phần | G1 so luật có lịch sử mạnh nhất trên $R^{\mathrm{qk}}$ và trên tập câu cần lịch sử, tại ô khóa trong hồ sơ §8. **Bác** ngưỡng mới 8 điểm %. Giữ ngưỡng của hồ sơ. |
| G2.3 | Nhận | G3 dùng trace yếu CellReplay của hồ sơ làm trace thay thế đã khai báo, định nghĩa trạng thái chưa kết luận. Báo riêng câu có mốc thời gian rõ. Giữ ngưỡng. |
| G2.4 | Bác | Mốc 16 camera dưới 70% GPU là số mới. Ghi vào câu hỏi cho tác giả nếu cần. |
| G3.1 | Nhận | Sửa (7) và Thuật toán 1 cho miền số nguyên, xóa nhánh chết `(1-h[n])`, kiểm $G,U\ge 0$, định nghĩa và phân bổ `r_keo` theo goodput còn lại. $\Delta$ là tham số thiết kế, ghi "giả định thiết kế", chọn trên tập phát triển. |
| G3.2 | Nhận | Nối (1)–(9) với thiết kế: $o_q, z_q$, quan hệ giữa $x$, $\hat y_q$, $M^{\mathrm{idx}}_t$. Hệ lưu chú thích và vector, không lưu KV thô. Tách giá trị của con trỏ và của chú thích trong (9). Vector CLIP tính ở camera thì gửi thẳng vector. |
| G3.3 | Nhận | Thuật toán 2 dùng chi phí theo số ảnh thực kéo. Ghi cấu hình chunked prefill và batch của vLLM, đo $\theta$ ở Gate 0. |
| G3.4 | Nhận | Bảng ký hiệu, quy về Mbit, định nghĩa `rho_max`, `delta`, `W`, `k_max`, `h[n]`. |
| G4.1 | Nhận một phần | Thêm Aperture+StreamAhead và chỉ mục rẻ chạy CPU. Bộ tối ưu nhân quả và kéo clip H.264/GOP chỉ thêm nếu hồ sơ có, nếu không thì vào danh sách cần kiểm thêm ở B2.7. |
| G4.2 | Nhận một phần | Báo $R^{\mathrm{qk}}$ trên tập cần lịch sử và tỷ lệ hoàn tất trong 1 s. Chế độ A ghi rõ là chế độ ít tranh chấp, mức lợi dự kiến nhỏ. **Bác** đổi số camera của chế độ A. |
| G4.3 | Nhận | Khớp $\pi,\phi,\Delta A_\ell$ trên tập phát triển với cùng ngân sách cho mọi nhánh. Bảng tái hiện theo hồ sơ §7. |
| G4.4 | Nhận | Bốn ablation: bỏ $f_{\min}$, hạ cấp so với bỏ, `r_keo` động so với tĩnh, giới hạn $\theta$. |
| G5.1 | Nhận một phần | Ghi giờ GPU cho tinh chỉnh từ số lượt đã có trong bài, kiểm T4 ở tuần 1. Nếu tổng vượt trần thì cắt nhánh, không tự đặt trần mới. |
| G5.2 | Nhận một phần | Đĩa ghi "chưa tính". Chỉ tải tập con cần cho Gate 0. Tiền xử lý ngoại tuyến để giảm tải CPU. Chỉ dùng giá có trong hồ sơ. |
| G5.3 | Nhận | srsRAN, StreamingBench, MEVA thành tùy chọn. Rút về 6–7 đối chứng lõi, có Aperture+StreamAhead. Hệ không đạt TTFT (ví dụ AVA) giữ làm tham chiếu chất lượng ngoại tuyến nếu hồ sơ cho thấy thời gian trả lời dài. |
| G6.1 | Nhận | Khóa phạm vi: camera IP không có NPU và kính công suất thấp. Thiết bị có NPU chạy được Aperture thì Aperture là đối chứng chính. |
| G6.2 | Nhận một phần | Đưa Venus, UniOVA, Storing Less vào bảng B1.2 và Phụ lục A. CrossView chỉ nhắc nếu hồ sơ §6 có. TrafficLens, GOPAgen, AdaAlloc vào danh sách cần kiểm thêm, không trích. |
| G6.3 | Nhận | Ghi mức gần của StreamAhead theo hồ sơ §2.10. Đóng góp nằm ở phối hợp uplink và khác biệt giữa camera. |

## Không được làm
- Không đổi RQ, các ngưỡng số của hồ sơ §8, hay kết quả các phép tính đã kiểm.
- Không thêm số hay nguồn ngoài `dossier/` và `inputs/`.
