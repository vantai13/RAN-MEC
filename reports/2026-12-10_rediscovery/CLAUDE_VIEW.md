**Người soạn** Claude, 10/12/2026, viết trước khi đọc bất kỳ đầu ra nào của agent trong thư mục này. Hash ở `CLAUDE_VIEW.sha256`.

# Quan điểm khóa trước của Claude về hiện tượng còn mở quanh SMEC và QCON

Đã biết từ trước (08/12): chọn replica edge bị loại (+5,59 điểm), chọn scheduler theo loại workload bị loại (SMEC đã bằng oracle 6/6), admission theo kênh yếu (SMEC §8) bị chặn vì thiếu dữ liệu (preflight 0/40, pilot +0,00).

Ứng viên Claude đoán có khả năng nhất, theo thứ tự:
1. **RAN và suy luận AI dùng chung một GPU hoặc CPU ở site (AI-RAN).** Xử lý L1 của vRAN có hạn chót cứng theo slot, suy luận của ứng dụng edge có SLO theo frame. Tranh chấp kéo dài liên tục, không phải sự kiện hiếm. Rủi ro: Concordia và các bài chia CPU cho vRAN đã có, cần xem bản GPU.
2. **Tính năng tiết kiệm năng lượng (DRX của UE, cell DTX/DRX của mạng, tắt cell) làm trễ frame của ứng dụng tương tác.** Lặp lại theo mỗi chu kỳ nghỉ, nên kéo dài. Rủi ro: 3GPP Rel-18 XR đã có cải tiến DRX theo chu kỳ XR.
3. **Admission hoặc hạ chất lượng từng request cho UE kênh yếu** (SMEC tự nêu là vấn đề mở). Rủi ro: dữ liệu kênh uplink thật thiếu, như lần trước.
4. **Thông tin thời gian xử lý mà edge gửi cho RAN mất giá trị khi GPU dao động** (ví dụ của người nhận xét). Rủi ro: SMEC đã cập nhật theo từng request, có thể không còn chỗ.

Dự đoán: xác suất có ít nhất một hiện tượng qua cổng 0 trong vòng đầu khoảng 45%. Xác suất ứng viên 1 qua cổng 0 khoảng 30%.
