# Dàn ý chung cho một bản thuyết minh (mẫu NCKH SV UIT, bài long paper hệ thống)

Viết tiếng Việt theo quy tắc 3C (đúng, rõ, nhất quán), câu ngắn, nói ai làm gì. Mỗi bản dài khoảng 9.000–13.000 từ (khoảng 22–30 trang PDF), không tính tài liệu tham khảo. Thuật ngữ chuẩn giữ tiếng Anh trong ngoặc ở lần đầu: uplink, GPU, VLM, deadline, baseline, oracle, testbed. Một khái niệm một tên; tên hệ thống đề xuất dùng một tên duy nhất trong toàn bản.

Văn phong:
- Không dùng gạch ngang làm dấu câu, không dùng ";", hạn chế ":" giữa câu.
- Không dùng "chứ không phải", "không phải là".
- Không mở đoạn bằng tiêu đề in đậm.
- Không viết "mới", "đầu tiên", "độc đáo". Viết "chưa thấy trong các nguồn đã kiểm".
- Mọi con số có nguồn: bài (mục, trang), chuẩn (điều khoản), hoặc file kết quả của nhóm. Số ước lượng ghi "ước lượng" và cách tính.
- Mọi tài liệu trích có trong B4 với DOI, arXiv ID hoặc URL chính thức.

## Đầu file
- Tiêu đề "THUYẾT MINH ĐỀ TÀI NGHIÊN CỨU KHOA HỌC SINH VIÊN".
- Một dòng nguồn gốc: "Bản AI soạn (Claude, 11–12/12/2026) từ khảo sát 2026-12-11_p3_survey và hồ sơ D_<RQ>. CHƯA XÁC NHẬN: tác giả chưa duyệt và chưa trả lời câu hỏi kiểm tra ở Phụ lục C."

## A. THÔNG TIN CHUNG
- **A1. Tên đề tài:** tiếng Việt in hoa và tiếng Anh in hoa, kiểu tên phương pháp (ví dụ "X: …"). Ghi "(tên tạm, chờ tác giả)".
- **A2. Thời gian thực hiện:** 9 tháng (01/2027–09/2027), đề xuất.
- **A3. Kinh phí:** [điền]. Kèm dự toán tính toán (GPU giờ × giá) ở B2.5.
- **A4. Chủ nhiệm và cán bộ hướng dẫn:**
  - Chủ nhiệm: Đoàn Văn Tài, Khoa Mạng máy tính và Truyền thông, Trường Đại học Công nghệ Thông tin, ĐHQG-HCM.
  - Cán bộ hướng dẫn: TS. Huỳnh Văn Đặng.
  - Liên hệ: [điền].
- **A5. Thành viên:** [điền].

## B. MÔ TẢ NGHIÊN CỨU

### B1. Giới thiệu
- **B1.1. Bối cảnh** (khoảng 800–1.200 từ). Ứng dụng, yêu cầu số có nguồn, xu hướng 2024–2026 có số đếm từ khảo sát, vì sao vấn đề quan trọng lúc này. Mục tiêu và thách thức trước giải pháp.
- **B1.2. Tổng quan tình hình nghiên cứu** (khoảng 1.500–2.200 từ). Chia theo nhánh. Mỗi nhánh nói họ quyết định gì, giả định gì, đánh giá ra sao, số chính có locator. Kết thúc bằng bảng so sánh các công trình gần nhất × tiêu chí của RQ (đánh dấu có/không/một phần).
- **B1.3. Khoảng trống và phạm vi phát biểu** (khoảng 600–900 từ). Số đếm từ bảng khảo sát (mẫu số 108 bài lõi), câu "ngoài phạm vi" trích từ bài gần nhất, kết quả tìm bài mới. Nêu giả định của bài gần nhất mà đề tài bỏ đi. Định vị: GẦN / CHƯA THẤY trong nguồn đã kiểm.
- **B1.4. Câu hỏi nghiên cứu.** Một RQ chính và 2–3 RQ con đo được, mỗi câu nêu đại lượng đo, đối chứng và điều kiện. Định nghĩa ký hiệu trước khi dùng.
- **B1.5. Kết quả sơ bộ và quá trình hình thành hướng** (khoảng 500–800 từ). Khảo sát 211 công trình, bằng chứng cũ của nhóm (luật đơn giản gỡ phần lớn frame trễ khi chỉ đếm deadline: vì vậy RQ này nhắm nguồn khó khác), tính toán trên giấy của hồ sơ. Ghi rõ đây là tính toán, chưa phải phép đo.

### B2. Mục tiêu, nội dung và kế hoạch thực hiện
- **B2.1. Mục tiêu** (3–4 mục tiêu đo được).
- **B2.2. Đối tượng và phạm vi.** Mô hình hệ thống: người dùng, tài nguyên, quyết định, thang thời gian, ai sở hữu gì, cái gì không được sửa (firmware UE, scheduler của vendor), giao diện chuẩn mang tín hiệu (BSR, DSR, PDU set, E2/KPM). Có công thức bài toán (biến quyết định, mục tiêu, ràng buộc), mỗi ký hiệu được giải thích ngay sau công thức.
- **B2.3. Nội dung và phương pháp nghiên cứu.** Mỗi nội dung có mục tiêu, phương pháp, đầu vào, đầu ra, tiêu chí hoàn thành.
  - **Nội dung I. Phép đo tiền đề và cổng dừng.** Đo hiện tượng và headroom so với luật đơn giản tốt nhất đã tinh chỉnh, trong mô hình rẻ nhất có nguồn khó. Có thang độ khó (mỗi bậc thêm một nguồn khó, kèm heuristic tự nhiên của bậc đó). Ngưỡng dừng viết trước (mặc định khoảng 10% tương đối hoặc ngưỡng có ý nghĩa thực tế, nêu căn cứ). Nêu rõ: nếu không qua thì báo kết quả và quay lại bước chọn bài toán, không đổi tham số cho khắc nghiệt hơn.
  - **Nội dung II. Insight then chốt và mô hình.** Tín hiệu hoặc cấu trúc mà hệ thống khai thác, cách đo trước khi dùng, khi nào nó hỏng.
  - **Nội dung III. Thiết kế hệ thống đề xuất.** 2–4 thành phần, mỗi thành phần trả lời một thách thức. Có bảng: thành phần, thách thức, thang thời gian, đầu vào, nơi chạy, phương án dự phòng khi ước lượng sai, cách bảo vệ luồng khác. Có thuật toán dạng mã giả cho thành phần chính. Phần dùng học máy, RL, LLM, twin hoặc world model chỉ đưa vào khi có lý do và có phương án đơn giản hơn để so.
  - **Nội dung IV. Hệ thực nghiệm.** Các tầng: mô hình sự kiện đã hiệu chỉnh, phía edge thật (GPU thật trên GCP hoặc Kaggle), stack RAN phần mềm (srsRAN hoặc OAI với ZMQ) nếu cần, trace công khai. Mỗi tầng hỗ trợ loại phát biểu nào. Cấu hình phần cứng có trích tài liệu chính thức.
  - **Nội dung V. Đánh giá.** Thang baseline (mặc định sản xuất, luật đơn giản tinh chỉnh cùng ngân sách, hệ thống đã công bố được chuyển thể và ghi rõ chuyển thể, ghép ngây thơ, lối thoát, oracle và cận), chỉ số chính và phụ, ít nhất hai chế độ, ablation mỗi thành phần, độ nhạy, overhead, chi phí cho người dùng khác. Giao thức: tách dữ liệu phát triển và xác nhận, khóa thẻ dự đoán trước lượt xác nhận, chấm lại độc lập.
- **B2.4. Kế hoạch tiến độ và cổng dừng.** Bảng theo tháng: việc, sản phẩm, điều kiện đi tiếp. Gate 0 (tuần 1–3) là Nội dung I.
- **B2.5. Tài nguyên tính toán và dự toán.** GPU giờ, giá GCP đã tra (ghi nguồn), Kaggle/Colab miễn phí, máy cá nhân.
- **B2.6. Kiến thức cần chuẩn bị và phân công.** Tác giả quyết phạm vi và duyệt. Claude, Codex, Gemini làm gì (theo vai trò hiện hành).
- **B2.7. Rủi ro và phương án.** Bảng rủi ro, dấu hiệu sớm, phương án.

### B3. Kết quả dự kiến
- **B3.1. Đóng góp khoa học dự kiến** (3–4 đóng góp, mỗi đóng góp gắn với RQ con và điều kiện: "nếu qua Gate 0 …").
- **B3.2. Sản phẩm dự kiến:** mã nguồn, bộ dữ liệu hoặc trace, bài long paper. Venue mục tiêu và venue dự phòng, kèm lý do (cách các bài gần nhất được đánh giá ở venue đó).
- **B3.3. Khả năng ứng dụng.**

### B4. Tài liệu tham khảo
IEEE style, đánh số theo thứ tự trích. Mỗi mục có DOI, arXiv ID hoặc URL. Khoảng 30–50 mục.

## Phụ lục
- **A. Bảng so sánh chi tiết** các công trình gần nhất.
- **B. Tính toán trên giấy** (lối thoát, tỷ số dung lượng, slack) với số và nguồn.
- **C. Ba câu hỏi kiểm tra cho tác giả.** Tác giả trả lời bằng lời của mình trước khi bản này được xem là đã xác nhận.
- **D. Nguồn gốc:** ai soạn, ai kiểm, brief, ngày.
