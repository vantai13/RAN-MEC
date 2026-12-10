# Dự báo và luật bỏ của Claude cho H-JB, khóa trước khi Codex tính (10/12/2026, 19:10)

**Hiện tượng H-JB.** Trên 5G thương mại, jitter buffer video của WebRTC ở phía nhận nằm ở mức cao (150–400 ms). Trễ đầu cuối cảm nhận vì vậy vượt 150 ms trong phần lớn cuộc gọi, và buffer co lại chậm sau khi jitter đã giảm.

**Đại lượng trên Domino** (in-rtp của phía nhận, luồng video):
- Trễ buffer theo mẫu: JB = Δ`jitter_buffer_delay` / Δ`jitter_buffer_emitted_count`, đơn vị ms.
- Trễ miệng tai xấp xỉ: E2E = OWD trung vị theo giây + JB + Δ`total_processing_delay`/Δ`frames_decoded`.

**Luật bỏ.** H-JB bị bỏ nếu ở **cả hai** cell T-Mobile:
- trung vị JB theo phiên dưới 80 ms, **hoặc**
- phần thời gian E2E vượt 150 ms dưới 10%.

Nếu không ghép được OWD thì vế thứ hai dùng JB + 30 ms và ghi rõ.

**Dự báo của Claude:**

| Sự kiện | Xác suất |
|---|---|
| H-JB qua luật bỏ | 45% |
| H-JB qua cả cổng 0, tức lối thoát rẻ không đủ và chưa có công trình gần đã giải | 15% |

**Lý do dự báo cổng 0 thấp.** WebRTC đã có API `jitterBufferTarget` (playoutDelayHint) cho ứng dụng. Buffer cao có thể đúng vì jitter thật cao. Mustang đã chỉnh WebRTC theo jitter trên cellular.
