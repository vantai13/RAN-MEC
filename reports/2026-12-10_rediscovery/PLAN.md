**Người soạn** Claude, 10/12/2026, theo ủy quyền của tác giả ("tôi treo máy và giao mọi quyền cho bạn đến khi bạn tìm ra một bài toán thực sự, RQ thực sự, rồi thực hiện G0"). Codex chạy tier priority theo yêu cầu, tối đa 3 job cùng lúc.

# Kế hoạch tìm lại bài toán cho Paper 3 (vùng RAN–MEC)

## Nguyên tắc
- Lấy chất lượng dịch vụ người dùng làm trung tâm, rồi truy ngược nguyên nhân. Không chọn trước handover, migration hay digital twin.
- Học từ hệ thống đã thành công (SMEC, QCON) trước, rồi mới tìm phần còn hỏng.
- Agent phân tích sâu một hệ thống và giải thích nguyên nhân, không liệt kê hàng chục gap.
- Mỗi giai đoạn có điều kiện kết thúc. Dừng khi giả thuyết không được hỗ trợ.
- Không nhận novelty, không ghi việc AI làm là của tác giả. Phiếu bài toán ghi UNCONFIRMED.

## Giai đoạn và điều kiện đi tiếp
| Giai đoạn | Việc | Ai | Điều kiện đi tiếp |
|---|---|---|---|
| 1. Hiểu hệ thống | Hồ sơ SMEC và QCON theo sáu bài học (kiến trúc và luồng dữ liệu, đo đạc và động lực, nguyên nhân gốc, thiết kế, thực nghiệm, vấn đề còn lại), khả năng tái lập trên testbed ảo. Khảo sát thất bại phía người dùng đã đo trong mạng thật 2023–2026, bảng tiêu chí cố định | Codex L1 (SMEC), L2 (QCON), L3 (khảo sát) | Hai hồ sơ có locator, bảng khảo sát có bằng chứng từng ô |
| 2. Hiện tượng chưa giải | Ba agent độc lập (Codex, Gemini Neon, Claude subagent) đề xuất tối đa ba hiện tượng mỗi agent từ cùng đầu vào, brief trung tính. Claude khóa quan điểm riêng trước | 3 agent + Claude | Ít nhất một hiện tượng có bằng chứng đo hoặc cách đo trong một ngày, kéo dài hoặc lặp thường xuyên, chưa bị SMEC hoặc QCON gỡ |
| 3. Cổng 0 | Tính tay lối thoát, tỉ lệ tải, tần suất, tham số có nguồn, kiểm độc lập | Claude, Codex tra và kiểm | Lối thoát không đủ trong vùng có nguồn |
| 4. Thực nghiệm khám phá | Xác nhận hiện tượng và nguyên nhân trên dữ liệu đã có hoặc testbed nhỏ (GCP nếu cần) | Codex chạy, agent khác rà, Claude kiểm | Tác hại đo được ở đuôi, tầng gây ra được chỉ rõ |
| 5. Bài toán và RQ | Phiếu bài toán, RQ một câu, claim và điều làm nó sai, công nghệ ứng viên chỉ khi trả lời nguyên nhân đã đo, báo cáo giai đoạn | Claude | Dừng và báo tác giả |

## Luật dừng
- Nếu hai vòng ứng viên liên tiếp không có hiện tượng nào qua cổng 0, dừng, viết pattern note và báo tác giả, không lặp tiếp.
- Nếu Codex hết credit, Claude làm thay phần tính và đọc, ghi rõ trong báo cáo, và báo tác giả ở tin cuối.

## Không làm
- Không đề xuất thuật toán trước giai đoạn 5. Không chạy mô phỏng lớn để tìm vùng phương pháp thắng.
- Không push GitHub (tác giả chỉ cho push khi nêu tên repo).
