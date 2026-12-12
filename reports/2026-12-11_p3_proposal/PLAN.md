# Vòng P3-PROP: 3 RQ và 3 bản thuyết minh (bắt đầu 11/12/2026 22:16)

**Yêu cầu của tác giả (11/12, sau báo cáo khảo sát):** "từ các vấn đề trên đưa ra cho tôi 3 RQ bạn thấy ổn và tiềm năng nhất và đáng để khai thác cho 1 bài long paper và đưa ra cho tôi 1 bản thuyết minh dài đầy đủ … 1 bản thuyết minh hoàn chỉnh gồm 3 bản cho 3 RQ, bạn có thể cho bất kì agent nào chạy tùy ý … nếu hết token thì bảo tôi đổi tài khoản".

**Bước trong quy trình bài hệ thống:** từ bước 1 (khảo sát, xong) sang bước 2 (chọn bài toán). Thuyết minh là bản AI soạn, ở trạng thái CHƯA XÁC NHẬN cho tới khi tác giả tự trả lời các câu hỏi kiểm tra trong phụ lục mỗi bản (quy tắc 16 của skill).

## Các pha
1. **Khóa góc nhìn Claude** ([CLAUDE_VIEW_RQ.md](CLAUDE_VIEW_RQ.md), sha256 f2df5290…) trước khi agent nào chạy.
2. **Ba agent độc lập đề xuất RQ** (brief trung tính [I_ideation.md](briefs/I_ideation.md), workspace riêng ở `~/papers/r2/p3prop/I_*`, cùng bộ đầu vào [inputs/](inputs/) gồm báo cáo khảo sát, bảng 211 công trình, bằng chứng cũ [PRIOR_EVIDENCE.md](inputs/PRIOR_EVIDENCE.md), các check hệ thống [SYSTEM_CHECKS.md](inputs/SYSTEM_CHECKS.md)):
   - I_codex (Codex, có mạng)
   - I_gemini (Gemini 4 Neon)
   - I_claude (Claude con, không thấy cuộc trò chuyện này)
3. **Claude gộp** thành 3 RQ: đối chiếu với góc nhìn đã khóa, chấm theo các check hệ thống, ghi lý do chọn và loại.
4. **Ba lane Codex làm hồ sơ cho từng RQ** (đọc toàn văn bài gần nhất, tìm bài mới 2025–2026, neo tham số, tính toán trên giấy cho lối thoát đơn giản, khả thi hệ thực nghiệm, baseline có code, thiết kế phép thử tiền đề có ngưỡng, danh sách tài liệu đã kiểm định danh).
5. **Viết 3 bản thuyết minh** theo mẫu NCKH SV UIT (A, B1–B4, phụ lục), văn phong 3C, tiếng Việt.
6. **Review độc lập** mỗi bản (Gemini phản biện nội dung, Codex kiểm số và tài liệu), Claude sửa và kiểm cuối.
7. **Xuất PDF** sang `C:\Papers\11_Thuyet_minh_3RQ_RAN_MEC\` và báo cáo giai đoạn.

## Quy tắc
- Tối đa 3 Codex cùng lúc. Codex hoặc Gemini hết lượt: dừng, báo tác giả đổi tài khoản; Claude không làm thay phần code và tra cứu của Codex.
- Không bịa số, trích dẫn hay kết quả. Mọi tài liệu có DOI, arXiv ID hoặc URL chính thức đã mở. Không viết "mới" hay "đầu tiên"; viết "chưa thấy trong các nguồn đã kiểm".
- Mỗi thuyết minh đặt phép thử tiền đề (lối thoát đơn giản có thất bại không) làm Nội dung I, có ngưỡng dừng viết trước.
- Không ghi MSSV, e-mail hay thông tin cá nhân vào file; ô đó để `[điền]`.

## Trạng thái 06:45 ngày 12/12
- Pha 1–3 xong. Ba RQ đã chọn ở [SELECTION.md](SELECTION.md).
- Pha 4 xong 06:29–06:36: ba hồ sơ ở `~/papers/r2/p3prop/D_*/out/DOSSIER.md` (C: 10 bài đọc toàn văn, 33 tài liệu; A: 10 bài, 42 tài liệu; B: 9 bài, 27 truy vấn, AoRA và Qian et al. chưa mở được toàn văn).
- Pha 5 đang chạy: ba Claude con viết ở `~/papers/r2/p3prop/W_*/out/THUYET_MINH.md`. Ghi chú của Claude cho writer A và B ở `W_*/CLAUDE_NOTE.md` (A: headroom giả định 3,36 điểm % dưới ngưỡng 5; B: L1 chỉ là proxy LDPC trên L4, phạm vi dự phòng, rủi ro tương quan).
- Pha 6 chuẩn bị xong: brief [R_gemini_critique.md](briefs/R_gemini_critique.md), [R_codex_check.md](briefs/R_codex_check.md), script `logs/launch_review.sh`.
- Pha 7: dựng PDF thử bằng pandoc + tectonic chạy được (`final/header.tex`).

## Điểm tiếp tục, 08:30 ngày 12/12 (tác giả tắt máy)
Quy tắc từ 08:17: Gemini viết phần chữ, Codex làm code và kiểm, Claude chỉ giao việc và kiểm cuối. Không dùng Claude con để viết.
- A (CoToken): bản đủ, B4 có 42 tài liệu (`W_A_CoToken/out/THUYET_MINH.md`, FIXLOG 23 mục). Review đang chạy lúc tắt máy: Codex (`W_A_CoToken/review/`), Gemini (`G_A_CoToken_ws/out/CRITIQUE.md`).
- C (IndexShare): bản đủ, B4 có 33 tài liệu (FIXLOG 48 mục). Review đang chạy: `W_C_IndexShare/review/`, `G_C_IndexShare_ws/out/CRITIQUE.md`.
- B (SameCell): đã ghép phần Gemini viết (`out/GEMINI_REST.orig_0827.md`). Codex đang dựng B4 và sửa theo `FINISH_NOTE.md` (log `logs/F_B_SameCell_run2.log`).
Khi mở máy lại:
1. Lane nào chưa có file kết quả (`review/CHECK.md` hoàn chỉnh, `CRITIQUE.md` khác rỗng, `W_B_SameCell/out/codex_finish_last.md` khác rỗng) thì chạy lại. Review: `bash logs/launch_review.sh <A_CoToken|C_IndexShare>` (đổi tên file cũ trước). Hoàn thiện B: lệnh ở `logs/pids.txt` dòng "F_B_SameCell run2", Codex đọc FINISH_NOTE.md và tiếp tục từ file đã có.
2. Sau khi B xong: `bash logs/launch_review.sh B_SameCell`. Phần do Gemini viết thì phản biện nội dung nên giao Codex, để người phản biện khác người viết.
3. Claude kiểm cuối, giao một lượt sửa, dựng PDF (`final/header.tex`), viết báo cáo giai đoạn.

## Dừng 08:50 ngày 12/12: Codex hết credit, Gemini (tài khoản 1) hết lượt
- Gemini acc1 hết lượt lúc 08:44 (hồi sau khoảng 25,5 giờ). Hai phản biện Gemini cho A và C chưa có kết quả. Đổi sang acc2 cần tác giả cho phép.
- Codex báo "workspace is out of credits" lúc 08:50. Đang dở:
  - Review Codex A và C: `W_*/review/CHECK.md` có phần tài liệu (A: 42/42 MATCH, C: 33/33 MATCH) và 15 phát biểu (mỗi bản 10 SUPPORTED, 4 STRETCHED, 1 CONTRADICTED). Phần kiểm số chưa xong.
  - Hoàn thiện B: đã có `out/build_refs.py`, `out/style_check.py`, chưa dựng B4 (còn 250 khóa `[@key]`), chưa có FIXLOG/NOTES. Lệnh chạy lại: dòng "F_B_SameCell run3" trong `logs/pids.txt`, log `logs/F_B_SameCell_run3.log`.
- Khi có credit: chạy lại 3 lane Codex trên (tiếp tục từ file dở), rồi review B, Claude kiểm cuối, sửa, PDF, báo cáo.
- Ghi chú: dòng đầu `W_A_CoToken/review/CHECK.md` do Codex ghi "Bản kiểm tra của Doan Van Tai", Claude đã sửa thành "do Codex thực hiện".

## Trạng thái 14:35, 12/12/2026: XONG
Ba bản thuyết minh đã qua hai vòng sửa (Gemini) và kiểm cuối (Codex). PDF ở `final/` và `C:\Papers\11_Thuyet_minh_3RQ_RAN_MEC\` (A 37 tr, B 47 tr, C 33 tr). Báo cáo giai đoạn: [REPORT.md](REPORT.md). Không còn agent nào chạy. Chờ tác giả chọn RQ chạy Gate 0.
