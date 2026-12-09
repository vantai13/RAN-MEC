# Phụ lục thẻ R3A-b, baseline giữ handover tĩnh công bằng (09/12/2026, viết trước khi thấy kết quả test của R3A)

Người viết Claude. Tác giả chưa đọc. Băm SHA-256 trong `../logs/r3a_card.sha256`. Thẻ gốc [CARD.md](CARD.md) giữ nguyên.

## Vì sao thêm
Phản biện G2 của Gemini (`../G2_round2/gemini_out.md` mục 2) chỉ ra rằng B3S commit edge ngay lúc handover (`commit = max(ho, start)`, `code/p3m/readiness.py` dòng 59 tới 61), không có fallback chờ copy. Ở 50 MB qua 1 Gb/s nó chịu freeze khoảng 400 ms. Claude kiểm lại và thấy đúng. Cả 7/10 cell UMa thắng B3S với CI dương đều chọn M_SAFE, còn 2 cell chọn M1 (commit gắn với handover) thua B3S 0,12 và 1,0 frame. Incumbent B0 tới B3 đã dùng `ready_commit` (`code/p3m/coupling.py` dòng 61), nên gain so với incumbent không bị lỗi này. Nhưng chưa có baseline nào giữ handover một khoảng tĩnh với cùng thời điểm bắt đầu copy như phương pháp. Thiếu baseline đó thì không tách được phần do giữ handover thích nghi với phần do chỉ giữ lâu hơn.

## Arm thêm (code ở `code_b/`, diff với `code/` chỉ ở `p3m/readiness.py`, `runs/r2a.py` và một dòng của `runs/r2a_methods_score.py`)
- S_WAIT giữ handover đúng `wait` ms sau anchor rồi handover, với wait thuộc {0, 40, 80, 120, 160, 240, 320}. Commit edge bằng `ready_commit` với residual {0,5, 2, 5} ms, copy bắt đầu như M_HOLD và M_RIV. Chọn knob bằng luật có ràng buộc đối thủ giống M_HOLD và M_RIV. Có 21 tổ hợp.
- B2A là lưới A3 và TTT của B2 (TTT tới 256 ms) với copy bắt đầu như phương pháp. Luật chọn giống S_WAIT. Có 12 tổ hợp.
- S_WAIT_P dùng lưới của S_WAIT với luật chọn ưu tiên frame bảo vệ như các arm vòng 2. Đây là phép kiểm độ nhạy.
- Incumbent, các arm cũ, seed (train 18000 tới 18009, test 38200 tới 38209), manifest 316 cell và oracle giữ nguyên. Pilot 2 cell trên seed 38100 và 38101 cho thấy 1.272/1.272 dòng của các arm cũ trùng khớp với code R3A.

## Dự đoán thêm (trước khi thấy kết quả)
- PB1. Trên loss cell của vùng copy dài ở W200 với ít nhất 5 seed, S_WAIT thu được phần lớn gain của M_HOLD. Cụ thể trung bình M_HOLD trừ S_WAIT dưới 1 frame. Claude đoán khả năng khoảng 55%, vì S/BW là hằng số của cell nên một thời gian giữ tĩnh tune trên train có thể học được nó.
- PB2. M_RIV thắng S_WAIT ít nhất 0,5 frame với CI dưới dương trên ít nhất 1/3 số loss cell đó. Claude đoán khả năng khoảng 30%.
- PB3. Ở vận tốc 60 km/h, hiệu M_HOLD trừ S_WAIT lớn hơn ở 3 km/h, vì quỹ đạo vô tuyến biến động mạnh hơn nên giữ tĩnh dễ gặp RLF hoặc giữ quá lâu.

## Luật đọc thêm
- Phương pháp chỉ được tính là có thành phần thích nghi nếu M_RIV (hoặc M_HOLD) thắng cả S_WAIT và B2A theo luật §5 rút gọn trên ít nhất 1/3 loss cell vùng copy dài ở W200. Luật rút gọn gồm G ít nhất 0,5, CI dưới dương, và đối thủ không giảm quá 1 pp so với baseline đó. Nếu không, đóng góp còn lại chỉ là "giữ handover một khoảng tĩnh với commit tách rời", tức một baseline. Khi đó hướng giữ handover thành REFORM hẹp cuối cùng theo `CLAUDE_VIEW_R3.md`.
