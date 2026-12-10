# Báo cáo giai đoạn: tìm lại bài toán RAN–MEC lấy người dùng làm trung tâm (10/12/2026)

- **Người làm.** Claude điều phối theo ủy quyền của tác giả. Codex làm L1–L3, V1, các lane cổng 0, audit và lane H-JB. Gemini làm một trong ba lane tìm hiện tượng độc lập.
- **Ngoài kế hoạch.** Claude tự làm G0-P khi Codex hết lượt. Từ 19:20 luật mới là Codex hết lượt thì dừng.
- **Compute.** Chạy trên laptop, không GCP, không mô phỏng.
- **Nhãn hướng đi.**
  - **TỆ cho H-AMP và H-JB.** Không hiện tượng nào qua cổng 0.
  - **TỐT cho quy trình.** Hai hiện tượng được đóng bằng dữ liệu thật trong một buổi chiều, không tốn tuần mô phỏng.

## 1. Mục tiêu
Tìm một thất bại kéo dài, đã đo, mà SMEC và QCON để lại. Lần ngược từ QoS của người dùng về nguyên nhân, rồi chạy cổng 0 trước mọi thiết kế.

## 2. Đã làm gì
1. Pha 1 (Codex): hồ sơ SMEC, hồ sơ QCON, khảo sát 46 nguồn và kiểm số (V1).
2. Pha 2: ba agent độc lập tìm hiện tượng (`SYNTHESIS_PHASE2.md`). Ba trên ba xếp H-AMP đầu, H-JB làm dự phòng.
3. Cổng 0 cho H-AMP:
   - G0-P: Claude phân tích dữ liệu Domino, Codex audit;
   - G0-L và G0-E do Codex làm;
   - tổng hợp ở `G0/REPORT.md`.
4. Cổng 0 cho H-JB: Codex làm một lane, kết quả ở `G0_JB/REPORT.md`. Luật bỏ khóa trước ở `G0_JB/CLAUDE_FORECAST_JB.md` (sha 7d21f326).

## 3. Kết quả
| Hiện tượng | Luật bỏ trên dữ liệu | Cổng 0 | Lý do chính |
|---|---|---|---|
| H-AMP: GCC hồi chậm sau sự cố vô tuyến ngắn | Không bỏ. Cell 15 MHz có trung vị tỉ số 24,97, shadow 71% (49% nếu cắt nửa dung lượng) | HOLD, không qua | Bitrate cố định ở mức video cần vừa với dung lượng proxy 99% số giây kênh xuống và 93% kênh lên. libwebrtc đã có probe sau khi rơi. Công trình gần: Domino, Mustang, Pudica, Vidaptive, Aether |
| H-JB: jitter buffer video phía nhận cao trên 5G | Không bỏ. Trung vị JB 369 và 412 ms, E2E > 150 ms trong 97% số giây | Không qua | JB cao như nhau ở cell 100 MHz gần trống (jitter khung P95 khoảng 6 ms ở kênh xuống) và ở hai cell riêng. Buffer cao vì sàn của phía nhận (sàn sync hoặc sàn ứng dụng, chưa xác nhận), không vì vô tuyến. Công trình gần: JitBright, GBR-CC |

**Chấm dự báo khóa trước của Claude.**
- H-AMP qua cổng 0: 35%, thực tế không qua.
- Lối thoát rẻ đủ: 35%, thực tế có vẻ đủ ở cell đã đo.
- H-JB qua luật bỏ: 45%, thực tế qua.
- H-JB qua cổng 0: 15%, thực tế không qua.

## 4. Vấn đề và cách xử lý
| Vấn đề | Nguyên nhân | Xử lý | Kết quả |
|---|---|---|---|
| Codex hết lượt hai lần (14:06, 19:13) | Quota tài khoản | Lần đầu Claude làm thay. Lần sau dừng, tác giả đổi tài khoản | Luật mới: Codex hết lượt thì dừng, Claude không làm thay (bộ nhớ) |
| Claude hết giới hạn 5 giờ | Tự viết khoảng 8 script và đọc nhiều bảng lớn | Giao lại cho Codex | Ghi vào bộ nhớ |
| Ba lỗi trong báo cáo G0-P của Claude | Đếm trạng thái GCC trước khi dữ liệu 15 MHz tải xong. Đếm cả đợt ngoài miền OWD. Không nêu sàn 1 s chặn mẫu số | Codex audit bắt được | Đính chính ở cuối `G0/P_premise/REPORT.md` |
| Codex gọi `claude -p` để kiểm chéo | Brief không cấm | Một lần timeout, một lần lỗi chưa đăng nhập. Chưa rõ lần timeout có tốn quota không | Từ nay brief ghi rõ không gọi Claude CLI |

## 5. Pattern note, bổ sung cho `../2026-12-10_gate0/PATTERN_NOTE.md`
Vòng này đã gỡ được nguyên nhân 3 của pattern note cũ: bắt đầu từ thất bại đã đo, không từ cơ chế của bài trước. Cả hai hiện tượng đều có thật trên dữ liệu. Nhưng chúng trượt vì hai nguyên nhân mới.
1. **Thất bại nằm ở đầu cuối, không ở RAN–MEC.** Cả hai là hành vi của bộ điều khiển trong WebRTC: GCC thận trọng và sàn của jitter buffer. Lối thoát nằm ngay ở đầu cuối (bitrate cố định, probe, API buffer), và nhóm công trình gần là nhóm điều khiển tắc nghẽn và phát lại đầu cuối, đã rất đông.
2. **Dữ liệu công khai chỉ có một UE, một địa điểm, ít phiên.** Hiện tượng chỉ rõ ở một cell 15 MHz trong bốn phiên. Phần còn lại cần phép đo có đối chứng (GCC mặc định, GCC bật probe, bitrate cố định trên cùng cell), mà dữ liệu đã lưu không làm được.

**Hướng tiếp phải gỡ thêm hai nguyên nhân này.** Tác hại phải nằm ở tài nguyên RAN hoặc edge mà đầu cuối không tự sửa được. Phải có nguồn đo nhiều người dùng hoặc nhiều cell, hoặc tác giả chấp nhận tự đo.

## 6. Bài học
- Luật bỏ trên dữ liệu chỉ là bước một. H-JB qua luật bỏ rất dễ nhưng chết ở câu "vì sao". Phải so với cell đối chứng ngay trong luật, ví dụ yêu cầu hiện tượng mạnh hơn rõ ở cell xấu so với cell tốt.
- Audit độc lập của Codex bắt lỗi thật trong phân tích của Claude. Giữ bước này cho mọi phân tích.
- Brief phải ghi rõ các lệnh bị cấm, ví dụ Claude CLI.

## 7. Việc tiếp theo (tác giả quyết định)
Theo luật dừng của `PLAN.md`, hai vòng liên tiếp không có hiện tượng qua cổng 0 (vòng hướng A và C, rồi vòng H-AMP và H-JB). Vì vậy Claude dừng tìm và không tự mở vòng mới. Các lựa chọn:
1. **Tự đo.** Dựng phép đo có đối chứng trên một cell thật hoặc testbed srsRAN/OAI, đo đúng câu H-AMP còn mở. Tốn công nhưng tạo dữ liệu riêng.
2. **Hỏi thầy.** Bàn một bài toán thầy có sẵn, hoặc một nguồn trace thương mại nhiều người dùng.
3. **Đổi vùng.** Đây là quyết định của tác giả. Claude không tự rời vùng RAN–MEC.
4. **Hai bài cần tải qua trường nếu muốn mở lại H-AMP:** Mustang (10.1145/3672399) và PAVE (10.1109/INFOCOM59046.2026.11571323).

## 8. Đọc lại nhanh
Mở theo thứ tự: `SYNTHESIS_PHASE2.md`, `G0/REPORT.md`, `G0/P_premise/audit/REPORT.md`, `G0_JB/REPORT.md`, rồi mục 5 của file này. Dữ liệu Domino nằm ngoài Git ở `~/papers/r2/rediscovery/datasets/G0P_Domino_PDC/`. Không có VM nào bật.
