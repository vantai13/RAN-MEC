# Thẻ nhẹ R3A, giữ handover có ngân sách airtime cho đối thủ (09/12/2026, viết trước khi chạy)

Người viết Claude, làm thay Codex vì Codex hết credit. Tác giả chưa đọc. Đây là bước khám phá có seed mới, chưa phải bước xác nhận cho bài báo. Băm SHA-256 trong `../logs/r3a_card.sha256`.

## Đã thấy trước khi chạy
- Toàn bộ kết quả R2A trên seed test 28000–28009 (mọi arm cũ, oracle, phân tích của Claude).
- Seed train 18000–18009 dùng để hiệu chỉnh ngân sách airtime (`calib/airtime_calib.py`). Trung vị của C(t) là khoảng 49, 102 và 196 slot ở 50, 100 và 200 ms sau anchor (UMa, 50 MB, 1 Gb/s).
- Pilot 2 cell UMa 50 MB, 1 Gb/s với seed test 38100–38101 (`pilot/run1`). Vì vậy lượt chạy chính dùng seed 38200–38209, chưa ai nhìn.

## Thiết kế
- Code `code/` là bản chép R2A, thêm hai arm (diff so với R2A ở `calib/*_original.py`).
  - M_HOLD giữ luật commit của M_SAFE, cap mở tới 320 ms, chọn knob trên train có ràng buộc đối thủ. Ràng buộc là tổng rival frame trên train không thấp hơn của incumbent quá 1% rival offered. Nếu không knob nào đạt thì lấy knob nhiều rival frame nhất.
  - M_RIV là M_HOLD cộng điểm dừng theo airtime. Dừng giữ khi tổng tích lũy của max(0, p/capA − p/capB) vượt ngân sách. Capacity làm trơn nhân quả 16 slot, ngân sách {48, 96, 192} slot.
  - Lưới chung của hai arm là guard {(1.5, 10), (3, 12)}, cap {100, 200, 320}, debt 2. M_HOLD có 6 tổ hợp, M_RIV có 18.
  - Arm cũ, incumbent, B3S, cách chọn tuned method trên bốn method cũ, control và oracle giữ nguyên. Oracle nay xét cả plan của hai arm mới.
- Thang ablation gồm ba bước. M_SAFE (vòng 2) sang M_HOLD đo tác dụng của cap dài cộng chọn knob có ràng buộc. M_HOLD sang M_RIV đo tác dụng của điểm dừng airtime.
- Cell là 316 cell của manifest R2A (`claude_slot_methods_manifest_v2.jsonl`). Train 18000–18009, test 38200–38209, oracle step 8, max extra 8, frontier, radio reference.
- Vùng copy dài là S/BW ít nhất 80 ms, gồm 50 MB qua 1 Gb/s (400 ms) và 10 MB qua 1 Gb/s (80 ms).
- Đọc chính ở W200, cell có ít nhất 5 seed test đạt tải. W100 và cell ít seed báo riêng.

## Dự đoán (trước khi chạy, để có thể sai)
- P1, lặp lại R2A trên seed mới. Ở loss cell UMa 50 MB, 1 Gb/s, tuned method vòng 2 lại thắng incumbent ít nhất 0.5 frame với CI dưới dương ở ít nhất một nửa số cell đó. Gain so với B3S dương ở ít nhất một nửa.
- P2, đối thủ. Trên loss cell của vùng copy dài, M_RIV giữ competitor_pp ít nhất −1 ở ít nhất 2/3 số cell, nhiều cell hơn M_SAFE.
- P3, luật §5. M_RIV đạt keep_witness ở ít nhất 1/3 loss cell của vùng copy dài. Claude đoán khả năng khoảng 35%, vì điều kiện không copy thêm có thể chặn.
- P4, ablation. Trung bình trên loss cell vùng copy dài, competitor_pp của M_RIV cao hơn M_HOLD ít nhất 0.5 pp, gain chênh không quá 1 frame. Claude đoán khả năng khoảng 40%, vì ràng buộc lúc chọn knob có thể đã làm phần lớn việc.
- P5, cơ chế. Gain của M_RIV so với incumbent ở 50 MB, 1 Gb/s lớn hơn ở 10 MB, 1 Gb/s, và ở cross 20 ms lớn hơn ở cross 2 ms.

## Luật đọc
- Theo điều kiện dừng trong `CLAUDE_VIEW_R3.md`, hướng giữ handover thành REFORM hẹp cuối cùng nếu xảy ra một trong hai điều sau. Thứ nhất, M_RIV không đạt luật §5 (keep_witness dưới 1/3 loss cell vùng copy dài ở W200). Thứ hai, M_RIV không giữ được đối thủ trong 1 pp (trung bình competitor_pp dưới −1 trên các loss cell đó). Khi đó Claude báo tác giả và chờ tác giả chọn.
- Nếu M_RIV đạt nhưng M_HOLD cũng đạt với chênh lệch nhỏ, điểm dừng airtime không được tính là thành phần riêng, theo luật TNSM.
- Phân tích nguyên nhân và cải tiến sau khi chạy là bước mới, có nhãn hậu kiểm, không sửa kết quả lượt này.
