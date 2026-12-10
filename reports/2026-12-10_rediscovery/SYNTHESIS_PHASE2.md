**Người soạn** Claude, 10/12/2026, theo ủy quyền của tác giả. Tổng hợp ba agent độc lập ở giai đoạn 2 (bản sao và hash trong `phase2/`). Tác giả chưa đọc.

# Tổng hợp giai đoạn 2. Hiện tượng còn chưa được giải

## 1. Đầu vào và độc lập
- Codex và agent Claude đọc ba hồ sơ L1 (SMEC), L2 (QCON), L3 (khảo sát 109 bài, giữ 27) cùng PDF gốc. Gemini Neon xhigh chỉ đọc năm bài gốc, không thấy hồ sơ nào. Ba agent ở ba workspace riêng, không thấy đầu ra của nhau.
- Quan điểm Claude khóa trước ở `CLAUDE_VIEW.md` (8938c9b1) và phụ lục `CLAUDE_VIEW_ADDENDUM.md` (2bd5a021), cả hai viết trước khi đọc đầu ra agent.
- Lane kiểm V1 đối chiếu 10 con số chính với PDF, 7 khớp, 3 khớp một phần (chi tiết đã hiệu chỉnh), 0 sai (`V1_check/CHECK_NUMBERS.md`).

## 2. Các hiện tượng đã gộp trùng
| ID | Hiện tượng | Agent đề xuất | Quan điểm khóa trước |
|---|---|---|---|
| H-AMP | Sự cố vô tuyến ngắn (HARQ, RLC, RRC, chờ grant, tải chéo) làm bộ điều khiển tắc nghẽn của video tương tác hạ bitrate và FPS, rồi hồi rất chậm. Hậu quả dài gấp 3 tới hơn 10 lần sự kiện | Codex #2, Gemini #1, Claude #1 | Không có trong bản khóa. Claude ghi nhận Domino sau khóa, trước khi đọc agent. Phụ lục #5 (đuôi uplink lúc ít tải) liên quan một phần |
| H-HO | Handover trên thiết bị một modem làm app mất 0,5–4 s, lặp 1,4–4 lần mỗi phút khi lái | Gemini #2, Claude #2, Codex #3 gần | Không. Nằm trong họ handover đã đóng theo pattern note |
| H-JB | Jitter buffer video trên 5G nằm ở 150–400 ms nên trễ miệng tai vượt 150 ms gần cả cuộc gọi, co lại chậm | Claude #3 | Không |
| H-ULBUSY | AR trượt liên tiếp ở cell bận do uplink | Codex #1 | Gần ứng viên 3 (kênh yếu) |
| H-GPU | Compute biến thiên theo nội dung trên GPU edge dùng chung tạo đuôi theo chùm | Gemini #3 | Gần ứng viên 4 |
| (khóa) | RAN ảo hóa và suy luận chung GPU, DRX hay ngủ cell | Không agent nào | Ứng viên 1, 2. L3 không tìm thấy số đo QoE cô lập cho cả hai |

## 3. Chấm theo tiêu chí cố định
Thang 0, 1, 2. Tiêu chí lấy từ `PLAN.md` và pattern note.
| Tiêu chí | H-AMP | H-HO | H-JB | H-ULBUSY | H-GPU |
|---|---|---|---|---|---|
| Tác hại người dùng đã đo trên mạng thật | 2 (QCON Hình 1, 4. Domino §6.2. Teleop5G §6. RemoteUAV §4.2.1) | 2 | 1 (phân bố buffer, chưa có QoE hội thoại) | 2 (SMEC log) | 1 (stress tổng hợp) |
| Hậu quả dài hơn sự kiện hoặc lặp thường | 2 (hồi hơn 30 s, khoảng 5 sự kiện mỗi phút) | 1 (0,5–4 s mỗi lần) | 2 (cả phiên) | 1 (chỉ một log cell bận) | 1 |
| SMEC, QCON không gỡ dưới ràng buộc triển khai | 2 (SMEC không xét CC. QCON cần NSA và LTE dư) | 1 (họ handover có nhiều bài) | 1 | 0 (đúng bài toán SMEC) | 1 (SMEC §8 tự nêu) |
| Lối thoát rẻ thất bại theo tính tay | 1 (bitrate tĩnh đủ ở cell rộng, hỏng ở cell hẹp) | 1 (hai modem đủ nếu có) | 1 | 1 | 0 (mua thêm GPU) |
| Kiểm được trong một ngày bằng dữ liệu công khai | 2 (Domino, Lithuania, IMC22) | 2 (IMC22, Wheels) | 2 (Domino) | 0 (cần đo mới) | 1 (cần GPU) |
| Số agent độc lập hội tụ | 2 (3/3) | 1 (2/3) | 0 (1/3) | 0 | 0 |
| **Tổng** | **11** | **8** | **7** | **4** | **4** |

## 4. Quyết định
- **H-AMP đi tiếp vào cổng 0 và phép kiểm tiền đề trên dữ liệu.** Lý do là tác hại kéo dài hơn sự kiện, nên gỡ được nguyên nhân 1 trong pattern note. Hiện tượng lặp vài lần mỗi phút, có dữ liệu công khai để kiểm, và ba agent độc lập cùng xếp đầu.
- H-JB giữ làm dự phòng, vì cùng họ "vòng điều khiển ở đầu cuối không hợp với động lực RAN 5G" và dùng cùng dataset Domino.
- H-HO không mở lại vì thuộc họ handover đã đóng, trừ khi H-AMP và H-JB đều trượt.
- Các ứng viên khóa trước về GPU dùng chung với vRAN và DRX bị loại ở vòng này, vì chưa có số đo QoE nào trong 109 bài đã sàng. Lý do là thiếu bằng chứng, không phải đã bác bỏ.

## 5. Rủi ro đã thấy trước cho H-AMP
1. **Vùng đông bài.** PAVE (trễ không do tắc nghẽn ở RAN qua RIC), L4Span (ECN tại RAN), OCC (thông tin PHY), Pudica (CC cho cloud gaming, triển khai ở Tencent theo kết quả tìm kiếm), Zhuge, PBE-CC, ACE. Field trial `WebRTC-BweRapidRecoveryExperiment` trong libwebrtc cho thấy Google cũng đang xử lý đúng chỗ này. Cần kiểm trước xem phần nào còn trống.
2. **Rate thấp có thể đúng.** Sau sự cố, dung lượng có thể thật sự thấp. Phép kiểm phải so target với dung lượng khả dụng sau sự cố, không chỉ với mức trước sự cố.
3. **Đặc thù GCC.** Zoom, FaceTime, cloud gaming dùng CC khác. Cần ít nhất một nguồn ngoài GCC.
4. **Vùng nghiên cứu.** Hiện tượng nằm giữa RAN và ứng dụng tương tác, cùng vùng với QCON. Edge tham gia khi server video hoặc game đặt ở edge. Nếu bài toán trôi sang thuần điều khiển tắc nghẽn đầu cuối thì phải hỏi tác giả trước.
