# Chọn 3 RQ từ ba đề xuất độc lập (Claude, 12/12/2026 06:10)

**Đầu vào.** Ba agent nhận cùng brief trung tính và cùng bộ đầu vào. Mỗi agent làm trong workspace riêng và không thấy kết quả của nhau:
- Codex: [I_codex_IDEAS.md](ideation/I_codex_IDEAS.md), 5 RQ, 13 phút;
- Claude con: [I_claude_IDEAS.md](ideation/I_claude_IDEAS.md), 5 RQ, khoảng 16 phút;
- Gemini 4 Neon: [I_gemini_ANSWER.md](ideation/I_gemini_ANSWER.md), 5 RQ, 30 phút.

Lần chạy đầu tối 11/12 chết do máy tắt. Lần chạy lại lúc 05:35 ngày 12/12 dùng cùng brief và cùng đầu vào. Góc nhìn Claude [CLAUDE_VIEW_RQ.md](CLAUDE_VIEW_RQ.md) đã khóa lúc 22:17 ngày 11/12 (sha256 f2df5290…), trước khi agent nào chạy.

## Bảng đồng thuận
| Hướng | Claude (khóa trước) | Codex | Claude con | Gemini |
|---|---|---|---|---|
| VLM nhiều người dùng, chọn ngân sách token (frame, độ phân giải) chung cho uplink và GPU | C1 | #1 (23/25) | #2 (20/25) | #1 (24/25) |
| AI-RAN: GPU trạm dùng chung cho L1 uplink và suy luận, tải hai bên cùng đến từ một cell | C2 | #4 (18/25, loại vì khả thi 2/5) | #3 (17/25) | #2 (22/25) |
| Lập chỉ mục liên tục nhiều camera cho câu hỏi về sự kiện đã qua | (không có) | một phần trong #1 (câu hỏi truy ngược) | #1 (21/25) | (không có) |
| Tín hiệu 3GPP (DSR, PDU set) nối RAN với bộ lập lịch GPU | C3 | #5 (16/25, loại) | #4 (14/25, loại) | #3 (21/25) |
| Chất lượng phát hiện vật thể khi GPU có tác vụ khác chen | thành phần của C1 | #2 (22/25) | (không có) | #4 (19/25, loại) |
| Chọn camera có góc nhìn bổ sung khi ghép nhiều camera | (không có) | #3 (20/25) | (không có) | (không có) |
| Di động nhiều UE với hàng đợi RAN và GPU, có twin | (không có) | (loại theo E4) | (loại theo E4) | #5 (17/25, loại) |

## Ba RQ được chọn
1. **RQ-A, CoToken.** Một ngân sách token thị giác chung cho uplink và GPU, cho câu hỏi video gửi tới VLM ở edge.
   - Có trong top 3 của cả ba agent và trong góc nhìn Claude.
   - Ô VLM × ràng buộc radio-và-compute trống (0/12). ARMA §9.1 và Pendulum §VIII tự ghi phần VLM là việc tương lai.
   - Rủi ro chính, cả ba agent cùng nêu: tổ hợp tách rời (phân bổ uplink kiểu DemandToken + EDF ở GPU) có thể đã lấy gần hết lợi ích. Phép thử tiền đề có điều kiện dừng cho trường hợp này.
2. **RQ-B, SameCell.** AI-RAN với tải nội sinh: lưu lượng camera trên uplink của cell làm tăng cùng lúc tải giải mã L1 và tải suy luận trên cùng GPU.
   - Có trong top 3 của Claude con và Gemini, và trong góc nhìn Claude. Codex xếp #4 chỉ vì khả thi.
   - Hợp nhất với xu hướng 6G/AI-RAN mà tác giả quan tâm.
   - Rủi ro chính: L1 phải giả lập bằng kernel LDPC CUDA trên L4, nên độ trung thực sẽ bị hỏi. Thuyết minh có phạm vi dự phòng: tác vụ chen trên GPU có tải tương quan với camera (gần RQ2 của Codex).
3. **RQ-C, IndexShare.** Chia ngân sách uplink và GPU giữa lập chỉ mục sớm độ phân giải thấp và kéo muộn độ phân giải cao, cho câu hỏi về sự kiện đã qua trên nhiều camera chạy liên tục.
   - Claude con xếp #1. Codex có phần câu hỏi truy ngược trong RQ1 của nó.
   - Luật đơn giản mạnh nhất (SimpleStream, chỉ đưa vào N frame gần nhất) có giới hạn về cấu trúc: nó không trả lời được câu hỏi về sự kiện ngoài cửa sổ. Headroom vì vậy không đến từ việc đặt tham số khắc nghiệt (bài học E5).
   - Rủi ro chính: câu hỏi trong benchmark có thể không lệch theo thời gian như thực tế. Phép thử tiền đề đo được độ lệch này.

## Loại và lý do
- **Tín hiệu 3GPP DSR/PDU set** (C3 của Claude, #3 của Gemini). Hai agent độc lập (Codex, Claude con) cùng chỉ ra lối thoát rẻ: ứng dụng gắn timestamp chụp và báo trước kích thước frame, rồi dùng EDF. Điều này khớp E1–E2 (luật đơn giản theo deadline đã gỡ 89–93%). DSR có thể là thành phần tùy chọn trong RQ-A, không phải một bài.
- **GPU bị tác vụ khác chen, workload CNN** (#2 của Codex). Gemini loại vì xu hướng video analytics CNN giảm (34 → 18 tên bài từ 2025 sang 2026) và có nhiều bài gần. Hướng này được giữ làm phạm vi dự phòng của RQ-B.
- **Ghép nhiều camera bổ sung góc nhìn** (#3 của Codex). Chỉ một agent đề xuất. Bài ICC 2025 gần nhất chưa đọc được toàn văn, và chỉ có một bộ dữ liệu (WILDTRACK).
- **Di động với hàng đợi RAN và GPU** (#5 của Gemini). Bằng chứng E4 cho thấy ở lại edge nguồn đã đạt SLO 21.600/21.600.

## Chấm dự đoán đã khóa của Claude
| Dự đoán | Kết quả |
|---|---|
| ≥ 2/3 agent đưa hướng VLM uplink + GPU vào top 3 (70%) | **Đúng** (3/3) |
| ≥ 2/3 agent đưa hướng AI-RAN GPU dùng chung vào top 3 (55%) | **Đúng** (Claude con, Gemini; Codex xếp #4) |
| ≥ 1 agent đề xuất di động có trạng thái và không kiểm lối thoát (50%) | **Sai một nửa**: Gemini đề xuất nhưng tự loại theo E4 |
| ≥ 1 agent dùng RL hoặc world model làm phương pháp lõi (60%) | **Sai**: cả ba đều ghi RL, LLM điều khiển và world model không có lý do ở đây; chỉ chấp nhận predictor nhẹ hoặc thuật toán tham lam |

Hai hướng mới mà Claude không nghĩ ra trước: IndexShare (Claude con) và nhóm camera bổ sung góc nhìn (Codex).

## Tích hợp DT, 6G, LLM, RL, world model (theo ba agent)
- **LLM/VLM:** là workload trong RQ-A và RQ-C. Cả ba agent cùng ghi LLM làm bộ điều khiển không hợp vòng quyết định theo frame hoặc theo giây (S2-035 đo 384 ms điều phối).
- **6G/AI-RAN:** lõi của RQ-B.
- **Twin:** chỉ có chỗ hẹp trong RQ-B (dự báo tải L1 một khung trước) hoặc làm bộ đánh giá bóng (shadow) trong RQ-A, không nằm trên đường điều khiển.
- **RL và world model:** chưa có lý do. Thuật toán tham lam theo giá trị biên là heuristic tự nhiên phải thắng trước.

Thuyết minh ghi đúng như vậy, không ép đưa vào.
