# Báo cáo giai đoạn: 3 RQ và 3 bản thuyết minh (Paper 3, RAN–MEC), 11–12/12/2026

Người soạn: Claude. Mọi bản thuyết minh là bản AI soạn, CHƯA XÁC NHẬN cho tới khi tác giả tự trả lời ba câu hỏi ở Phụ lục C của từng bản.

## Kết quả
| RQ | Tên hệ thống (tạm) | PDF | Trang | Tài liệu B4 | Bài gần nhất (định vị GẦN) |
|---|---|---|---:|---:|---|
| A | CoToken: ngân sách token thị giác chung cho uplink và GPU, nhiều người dùng hỏi VLM về video ở edge | [TM_RQ-A_CoToken_v2.pdf](final/TM_RQ-A_CoToken_v2.pdf) | 37 | 42 | DemandToken, robot-fleet pacing (arXiv 2612.03963), Pendulum, RPS-Serve, EAServe |
| B | SameCell: GPU trạm AI-RAN dùng chung cho L1 uplink và suy luận camera của cùng cell | [TM_RQ-B_SameCell_v2.pdf](final/TM_RQ-B_SameCell_v2.pdf) | 47 | 76 | Beaver, Eunoia, ScaleRAN, YinYangRAN, Adaptive Swin, AoRA (chưa đọc toàn văn) |
| C | IndexShare: chia uplink và GPU giữa lập chỉ mục sớm và kéo muộn cho câu hỏi về sự kiện đã qua trên nhiều camera | [TM_RQ-C_IndexShare_v2.pdf](final/TM_RQ-C_IndexShare_v2.pdf) | 33 | 33 | Aperture + StreamAhead, DIVA, AVA, Focus, Boggart |

Bản Windows: `C:\Papers\11_Thuyet_minh_3RQ_RAN_MEC\`. Lý do chọn ba RQ: [SELECTION.md](SELECTION.md).

## Quy trình và ai làm gì
1. Claude khóa góc nhìn trước ([CLAUDE_VIEW_RQ.md](CLAUDE_VIEW_RQ.md)). Ba agent độc lập (Codex, Claude con, Gemini) mỗi bên đề xuất 5 RQ. Claude gộp lại thành 3 RQ.
2. Codex làm ba hồ sơ bằng chứng (9–10 bài đọc toàn văn mỗi hồ sơ, phép tính trên giấy, thiết kế Gate 0 có ngưỡng).
3. Viết: Claude con viết phần lớn A và C, nửa đầu B. Gemini viết nửa sau B. Codex dựng B4 bằng script từ `refs.csv`.
4. Review độc lập: Gemini phản biện nội dung, Codex kiểm từng số (A 1.316, B 1.367, C 1.098 lượt) và từng tài liệu (khớp 100% với hồ sơ).
5. Claude quyết định nhận hay bác từng góp ý ([FIX_COMMON.md](briefs/FIX_COMMON.md), FIX_LIST_A/B/C, FIX_LIST_R2_A/B/C trong `briefs/`). Gemini sửa hai vòng. Codex kiểm sau mỗi vòng (diff, nhật ký, số, văn phong). Claude kiểm Gate 0 của A và dựng PDF.

## Vấn đề và cách xử lý
- Máy tắt đêm 11/12 làm chết ba lane đề xuất. Đã chạy lại lúc 05:35.
- Ba Claude con viết thuyết minh làm hết giới hạn 5 giờ lúc khoảng 07:45. Tác giả yêu cầu Gemini viết, Codex code và kiểm, Claude chỉ giao việc và kiểm (đã lưu vào bộ nhớ).
- Máy ngủ lúc 08:30 làm treo ba phiên Codex. Đã dừng và chạy lại từ file dở.
- Gemini tài khoản 1 hết lượt lúc 08:44. Tác giả cho dùng tài khoản 2 và cho đổi linh hoạt (đã lưu vào bộ nhớ).
- Codex hết credit lúc 08:50. Đã dừng theo quy tắc, chạy lại khi tác giả báo có credit (09:15).
- Codex ghi "Bản kiểm tra của Doan Van Tai" ở đầu một file kiểm. Claude đã sửa thành "do Codex thực hiện".

## Tình trạng bằng chứng
Cả ba RQ mới ở mức tài liệu và phép tính trên giấy. Chưa có phép đo nào. Gate 0 chưa chạy ở RQ nào.
- A: phép tính trên giấy (giả định) cho dư địa 3,36 điểm % so với luật tĩnh, dưới ngưỡng 5 điểm của cổng dừng. Đây là dấu hiệu RQ có thể dừng ở Gate 0.
- B: phép chiếu trên giấy cho L1 chiếm 6,21–8,87% SM của L4, dưới ngưỡng 10% của cổng P2. Với detector một tầng 30 fps, tăng bitrate không tăng tải suy luận, nên tương quan có thể gần 0. L1 chỉ là proxy LDPC trên L4. Hai bài gần nhất (AoRA, Qian et al.) chưa đọc được toàn văn.
- C: SimpleStream không trả lời được câu hỏi về quá khứ theo cấu trúc, nên lối thoát đơn giản nhất có giới hạn thật. Rủi ro: camera có NPU chạy Aperture ngay trên thiết bị thì tranh chấp GPU edge biến mất. Phạm vi đã khóa vào camera không có NPU.
- Định vị cả ba: GẦN. Giao điểm chính xác chưa thấy trong các nguồn đã kiểm (tính đến 12/12/2026). Tìm kiếm có nhiều truy vấn lỗi, ghi trong mỗi bản.

## Còn mở (ghi trong `review/FINAL.md` của từng bản)
- A: một trường hợp hàng đợi trong Thuật toán 1 chưa đặc tả rõ.
- B: nhánh L1 không tải và ước lượng số khối hiệu dụng chưa đặc tả hết. B4 có 76 tài liệu, nhiều hơn khung 30–50 của dàn ý. Một ô bảng ở Phụ lục D tràn lề (hình thức).
- C: cách diễn đạt RQ3 và RQ1 có làm rõ thêm đối chứng (ghi trong nhật ký, câu hỏi gốc không đổi).
- Độ dài: 33–47 trang A4, vượt mốc 22–30 trang của dàn ý. Các agent sửa không tự cắt vì brief yêu cầu sửa cục bộ.

## Bài học
- Việc viết dài phải giao Gemini hoặc Codex ngay từ đầu. Claude con dùng chung hạn mức với phiên chính.
- Tách ba vai làm việc tốt: Claude quyết định nhận hay bác, Gemini sửa chữ, Codex kiểm bằng diff và nhật ký. Codex bắt được chỗ sửa không có trong nhật ký và chỗ thêm số không nguồn.
- Cả ba bản đều có cùng một lỗ hổng trước review: cổng dừng có kẽ hở (ô burst cứu kết quả, cận lỏng, không có trạng thái "chưa kết luận"). Mẫu ba trạng thái dừng / đi tiếp / chưa kết luận nên đưa vào skill.

## Bước tiếp theo
1. Tác giả chọn một RQ để chạy Gate 0 trước. Chi phí theo hồ sơ: A khoảng 6,5 GPU-giờ L4 (5,55 USD), B 8 GPU-giờ (5,65 USD, trần 16,96 USD), C khoảng 6 GPU-giờ (4,24 USD).
2. Nếu chọn B: tác giả tải AoRA (10.1145/3718958.3750517) và Qian et al. (10.1016/j.comcom.2026.108607) qua thư viện trường trước khi chạy.
3. Trước khi chạy, tác giả xác nhận các ngưỡng dừng và ô khóa (mỗi bản ghi ở Nội dung I và Phụ lục C).

## Đọc sau
- Phần Nội dung I (Gate 0) của từng bản.
- Phụ lục B (phép tính trên giấy) và Phụ lục C (ba câu hỏi kiểm tra) của từng bản.

## Câu hỏi cho tác giả
1. Trong ba RQ, RQ nào có lối thoát đơn giản yếu nhất về cấu trúc, và vì sao điều đó quan trọng cho Gate 0?
2. Phép tính trên giấy của RQ-A cho dư địa 3,36 điểm %. Nếu Gate 0 đo được đúng mức này thì đề tài làm gì tiếp theo?
3. Bạn muốn giữ bản dài như hiện tại hay rút mỗi bản về khoảng 25 trang để nộp?
