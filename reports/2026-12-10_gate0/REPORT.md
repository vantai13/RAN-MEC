# Báo cáo giai đoạn P3-G0, cổng 0 cho hướng A và sàng lọc hướng C (10/12/2026)

- **Người làm.** Claude điều phối theo ủy quyền của tác giả ("tôi giao mọi quyền cho bạn"). Codex làm ba lane tra cứu (P1, P2, C) và một lane kiểm độc lập. Gemini 4 Neon high làm phản biện độc lập với brief trung tính.
- **Thời gian thực.** Khoảng 09:45 tới 10:30.
- **Compute.** Laptop, không dùng GCP. Không chạy mô phỏng.
- **Nhãn hướng đi: TỆ cho hướng A và C.** A không qua cổng 0, C không đáng mở. Phần tốt của giai đoạn là hai hướng được đóng bằng phép tính tay và nguồn trong khoảng một giờ, không tốn tuần mô phỏng.

## 1. Mục tiêu giai đoạn
Chạy cổng 0 của skill mới cho hướng A (handover theo nhóm, nhiều người dùng tranh link giữa site và GPU đích). Ba câu cần trả lời là lối thoát có đủ không, tỉ lệ tải trên dung lượng, và tần suất sự kiện. Nếu A đóng thì viết pattern note và sàng lọc hướng dự phòng C.

## 2. Đã làm gì
1. Gộp skill sửa vào `~/research-skills` (commit `abf1118`, `2b9a2f6`), làm mới bản sao cho hai workspace Gemini.
2. `PROBLEM_CARD.md`, bản nháp theo ủy quyền, ghi UNCONFIRMED. Ba câu tự kiểm để trống cho tác giả.
3. `CLAUDE_FORECAST.md` ghi và hash trước khi đọc kết quả tra cứu (8bc42cc5).
4. Ba lane tra cứu Codex:
   - P1: 38 dòng tham số, 15 PDF;
   - P2: 37 dòng, 14 PDF;
   - C: 39 dòng tham số và 16 bài trước, 22 PDF.

   PDF nằm ở `~/papers/r2/gate0/`.
5. Gemini phản biện độc lập trong `G_gemini/`.
6. `GATE0.md` do Claude tính tay. Claude kiểm lại ba số trên PDF. Codex kiểm độc lập ở `CHECK/CHECK_GATE0.md`, sau đó Claude sửa năm chỗ.
7. Các file còn lại: `C_SCREEN.md`, `PATTERN_NOTE.md`.

## 3. Kết quả chính
Các con số dưới đây là đọc trên nguồn đã công bố, không phải thực nghiệm của ta.
- **Đường vòng.** Hai site cùng đô thị có RTT DCI 0,396–1,167 ms. Ngân sách còn lại của nhận thức xe ở P99 là 9 ms (iDriving), của AR là 19–63 ms.
- **RTT 5G cơ sở.** P95 là 20,9 ms khi không có tải nền và 37,6 ms khi có. Với XR, game và CarMap trên 5G, ngân sách đã vỡ trước khi có handover.
- **Tỉ lệ tải trên dung lượng.** Ở 10–25 Gb/s, tỉ lệ nằm trong 0,02–0,26 với các nhóm có cơ sở và 0,96 với nhóm 40 người không có nguồn. Ở 1 Gb/s, chỉ cần 3 người với state 5,4 MB là tỉ lệ vượt 1.
- **Nhóm cùng chuyển trong 100 ms** chưa tìm thấy trong các nguồn đã kiểm. Một dataset 1 ms có tồn tại nhưng đóng.
- **Hướng C.**
  - Tác hại theo từng handover chưa được đo. Cận tính tay là 0,5–4% bitrate.
  - Tín hiệu báo handover đã có ở Android, iOS, RNIS và 3GPP ANBR.
  - Dynamic Pacing (2025) đã làm cơ chế này cho vệ tinh.
- **Dự đoán khóa trước** là A đóng ở cổng 0 với xác suất khoảng 65%, và dự đoán đúng hướng. F2 (đường vòng 1–5 ms) không so trực tiếp được với số DCI.

## 4. Vấn đề gặp phải và cách xử lý
| Vấn đề | Nguyên nhân | Đã sửa thế nào | Kết quả sau sửa |
|---|---|---|---|
| GATE0 viết "lối thoát đủ trên toàn vùng có nguồn" | Claude coi số đại diện là số đo trong mạng thương mại | Hạ thành đọc trên số đại diện, thêm đính chính và điều kiện mở lại | Quyết định dừng giữ nguyên, ghi đúng là sàng lọc |
| Điều kiện "nhóm từ 5 người" sai | Claude không tính trường hợp 1 Gb/s với state 5,4 MB | Sửa thành 3 người ở 1 Gb/s, khoảng 24 người ở 10 Gb/s | Đã sửa trong mục 5 của GATE0 |
| Cộng hai P95 | Lấy từ hai phép thử khác nhau | Ghi là minh họa | Đã sửa |
| `~/.codex/config.toml` đang để `service_tier = "priority"` | Có lẽ đổi ngoài phiên này | Mỗi job tự truyền `default`, không sửa file | Không tốn tier nhanh |

## 5. Cải thiện đã thử
Không thử phương pháp nào, vì cổng 0 không cho phép. Hướng A có thể sống trong một góc gồm site không có đường nối ngang, link còn rảnh nhỏ, nhóm đủ lớn, state khó tái tạo và GPU đích gần đầy. Góc này chỉ được mở lại khi có trace thương mại (`GATE0.md`, mục cuối).

## 6. Đánh giá
- Nhãn là TỆ cho A và C. Dự đoán đúng.
- Kết quả vẫn khớp câu hỏi lõi, vì cổng 0 hỏi đúng câu "bài toán có tồn tại không" mà các vòng trước bỏ qua.
- Theo pattern note, mọi ứng viên lấy handover làm trung tâm (A, B, C, D) đều mang cùng nguyên nhân là sự kiện ngắn và hiếm, không có tài nguyên bị tranh.

## 7. Bài học cho lần sau
- Cổng 0 tính tay đóng một hướng trong một giờ. Các hướng trước tốn nhiều ngày mô phỏng mới đóng. Từ nay chạy cổng 0 trước mọi mô phỏng.
- Phép tính tay cũng cần kiểm độc lập. Codex bắt được hai lỗi diễn giải và một lỗi điều kiện (3 người, không phải 5).
- Brief trung tính cho Gemini vẫn ra cùng kết luận với Claude. Đây là dấu hiệu tốt nhưng không phải bằng chứng độc lập về số, vì số của Gemini chưa có nguồn.

## 8. Việc tiếp theo (tác giả quyết định)
1. Đọc `PATTERN_NOTE.md` và chọn một trong các hướng:
   - (a) tìm bài toán mới trong vùng RAN–MEC, bắt đầu từ một thất bại kéo dài đã đo (AR ở cell bận của SMEC, đuôi FPS WebRTC khi lái xe của QCON) và hỏi phần nào còn hỏng sau các hệ thống NSDI 2026 đó;
   - (b) bàn với thầy về việc khép Paper 3 hoặc đổi vùng;
   - (c) xin trace thương mại để mở lại A theo điều kiện mở lại.
2. Nếu tiếp tục A dù cổng 0 đóng, tác giả cần tự viết lại phiếu bài toán theo luật 16 và chỉ ra nguồn cho nhóm cùng chuyển.
3. VM không bật. Không có thí nghiệm nào đang chạy.

## 9. Đọc lại nhanh
Cổng 0 đóng hướng A, sàng lọc đóng hướng C. Mở `GATE0.md`, `C_SCREEN.md`, `PATTERN_NOTE.md` theo thứ tự đó. Nguồn ở `P1_app/`, `P2_deploy/`, `C_screen/`, kiểm độc lập ở `CHECK/`. Không có lệnh tái lập vì không có mô phỏng.

## 10. Câu hỏi cho tác giả
1. Bạn có thể giải thích bằng lời của mình vì sao "ở lại site nguồn rồi chuyển dần" làm tranh chấp trên link biến mất không? (`PROBLEM_CARD.md` §4)
2. Nếu tiếp tục vùng RAN–MEC, thất bại kéo dài nào bạn muốn bắt đầu? (`PROBLEM_CARD.md` §2)
3. Loại bài nào bạn thực sự muốn viết (chính sách, cơ chế, phân tích)? (`PROBLEM_CARD.md` §7)
