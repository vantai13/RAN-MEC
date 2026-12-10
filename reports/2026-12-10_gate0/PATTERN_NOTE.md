**Người soạn** Claude, 10/12/2026, theo ủy quyền của tác giả. Bản nháp viết trước cổng 0 của hướng A, cập nhật sau khi cổng 0 và sàng lọc C xong.

# Pattern note trước khi đổi hướng (Paper 3, RAN–MEC)

## Các hướng đã dừng và con số đã dừng chúng
| Hướng | Con số |
|---|---|
| Cho mượn RBG lúc cutover (v07) | Cận 0,67 frame mỗi cutover. Phần lợi lớn đến từ 2 PRB mà bộ lập lịch RR của ns-3 bỏ phí |
| Báo cho bộ nhận (v07) | Khoản mượn sớm hơn hạn cố định 3 ms, quyết định giống hệt |
| Chọn replica ở edge (log SMEC) | +5,59 điểm phần trăm, dưới ngưỡng 10 |
| Thời điểm commit của stop-and-copy (R1A) | Lợi 0 trên cohort cố định, dấu đảo +1,35 → −0,79 |
| Thẻ ngân sách còn lại từ edge tới gNB (R1B) | −0,031 frame sau khi tune |
| Kiểm what-if trước commit (R1C) | H dưới 0,5 ở 115/144 cell |
| Chạy kép có rào epoch (R2B) | Oracle lợi dưới 0,5 frame ở 9/9 cell |
| Cutover biết codec (R2C) | Luật refresh luôn bật chỉ mất 0,94 frame, phương pháp −4,84 |
| Cổng sẵn sàng từng frame (R2A) | Thua B3S, lợi thật do luật chọn incumbent bất cân xứng |
| Giữ handover thích nghi (R3A) | Thua luật giữ tĩnh S_WAIT −0,37, thắng 0/25 |
| Bộ chọn theo từng handover (hướng B) | Cận trên hơn EdgeWarp tối đa +4,9%, bộ chọn lấy lại 0 trên 60/60 handover |
| Handover theo nhóm (hướng A) | Cổng 0: ở lại site nguồn đủ vì đường vòng cùng đô thị 0,4–1,2 ms nhỏ hơn ngân sách còn lại. Tỉ lệ tải trên dung lượng dưới 1 ở link 10–25 Gb/s. Không có nguồn cho nhóm cùng chuyển (`GATE0.md`) |
| Báo handover cho bên gửi video (hướng C) | Sàng lọc: tác hại mỗi handover chưa được đo, cận tay 0,5–4% bitrate. Tín hiệu đã có ở Android, iOS, RNIS. Dynamic Pacing đã làm cơ chế này cho vệ tinh (`C_SCREEN.md`) |

## Điểm chung
1. **Sự kiện ngắn và hiếm.** Mọi hướng tối ưu quanh một handover, kéo dài vài chục tới vài trăm ms và xảy ra mỗi vài chục giây. Phần frame có thể cứu bị chặn bởi chính độ dài khoảng ngắt.
2. **Không có tài nguyên bị tranh.** Một người dùng, link không nghẽn, hint chính xác, chuyển state vừa trong khoảng báo trước. Một luật tĩnh đã tune nằm sát oracle.
3. **Bắt đầu từ cơ chế của bài trước, không từ một thất bại đã đo.** Ta lấy khung handover cộng edge của EdgeWarp, MOSE, ReSync rồi tìm một quyết định để tối ưu. Ngân sách và đồng hồ deadline được giả định, và chính giả định quyết định vấn đề có tồn tại hay không.

## Hướng mới phải gỡ được nguyên nhân chung
- Tác hại phải kéo dài hơn khoảng ngắt, hoặc lặp lại thường xuyên, thì mới có phần đủ lớn để cứu.
- Phải có một thất bại đo được trên hệ thống thật hoặc trace, trước mọi mô hình.
- Lối thoát rẻ nhất phải được tính tay và thất bại trong vùng có nguồn.
- Kiểm trong một ngày: một phép đo hoặc một nguồn đo sẵn cho thấy tác hại kéo dài bao lâu sau mỗi sự kiện, so với lối thoát.

## Áp vào các ứng viên còn lại trong vùng
- Hướng C không gỡ được nguyên nhân 1. Tác hại vẫn bị chặn bởi khoảng ngắt và thời gian hồi phục của GCC, và cả hai điều kiện để C đáng làm đều trượt.
- Hướng B (dành trước radio và GPU ở đích) và D (mang ngữ cảnh deadline qua handover) vẫn xoay quanh khoảnh khắc handover, nên giữ nguyên nguyên nhân 1. B còn trùng admission của Zipper và lập lịch chung của ARMA (`SYNTHESIS.md` §5).
- Kết luận của Claude là mọi ứng viên lấy handover làm trung tâm đều mang nguyên nhân chung. Một hướng mới trong vùng RAN–MEC phải bắt đầu từ một thất bại kéo dài đã đo được. Hai thất bại như vậy đã có trong thư viện: AR trễ deadline 98,3% frame ở cell bận (SMEC), và WebRTC khi lái xe có P01 FPS bằng 1 (QCON). Cả hai đã có hệ thống NSDI 2026 giải. Câu hỏi mở là phần nào còn hỏng sau SMEC và QCON. Việc này cần tác giả duyệt trước khi bắt đầu.
