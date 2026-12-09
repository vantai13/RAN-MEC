# Claude kiểm phản biện G2 của Gemini (09/12/2026, khoảng 01:05)

Người kiểm Claude, đối chiếu từng điểm với file. Gemini 4 Neon xhigh, 3.318 từ, PID 302124, đầu ra [gemini_out.md](gemini_out.md). Gemini báo đã kiểm 7 số của R2A, 6 số của R2B và 6 số của R2C khớp với CSV. Claude lấy mẫu kiểm lại các điểm làm thay đổi kết luận hoặc chỉ ra lỗi.

| Điểm của Gemini | Kiểm thế nào | Kết quả |
|---|---|---|
| Khoảng mất của đối thủ 1,42 tới 3,92 pp mà Claude ghi trong bảng W100 thật ra là số W200. Ở W100 là 1,57 tới 4,33 pp | Đọc `claude_r2a_cells.csv`, bốn cell trượt luật ở W100 có −1,57, −4,33, −2,07, −3,13 | ĐÚNG. Đã thêm đính chính vào R2A REPORT |
| Hai trong sáu cell UMa được giữ có đối thủ giảm quá 1 pp, chỉ đạt nhờ điều khoản frontier | Cùng file. Hai cell đó có −3,65 (W100) và −3,31 (W200), −1,42 và −1,31 | ĐÚNG. Nếu bắt buộc đối thủ ít nhất −1 pp thì còn 4/10 so với incumbent và 2/10 khi thêm B3S |
| B3S bất cân xứng. Nó commit ngay lúc handover (`commit = max(ho, start)`) và TTT tối đa 80 ms, nên chịu freeze khoảng 400 ms ở 50 MB qua 1 Gb/s | `code/p3m/readiness.py` dòng 59 tới 61 và lưới B3S `product((3,4,6,8),(0,40,80))` | ĐÚNG |
| Cả 7/10 cell UMa thắng B3S với CI dương đều chọn M_SAFE. Hai cell chọn M1 thua B3S | Cùng file, cột `selected` và `sync_ci_low` | ĐÚNG. M1 có −0,12 và −1,0 frame |
| Vì vậy phần lớn gain so với Ngo là do `ready_commit`, không phải do cổng sẵn sàng theo frame | Đọc `code/p3m/coupling.py` dòng 61 | MỘT PHẦN. Incumbent B0 tới B3 đã dùng `ready_commit`, nên gain 6,4 tới 19,9 frame so với incumbent không do lỗi này. Gemini không nêu điểm đó. Tuy vậy chưa có baseline giữ handover tĩnh với cùng thời điểm bắt đầu copy. Claude thêm baseline này trong R3A-b ([CARD_B.md](../R3A_rivalhold/CARD_B.md)) |
| R2C. B0 bị loại khỏi nhóm incumbent theo brief. Trong hai cell "đạt luật", B0 chỉ mất 0 và 0,2 frame, nên phương pháp chỉ hơn B0 0 và 0,1 frame | `R2C_codec/results/final_v3c_comparisons.csv`, các dòng so với B0 | ĐÚNG. KILL của R2C càng chắc |
| R2C. Nếu chỉ xét W200 thì 45/67 ô gần oracle, tức 67,2% và vượt 2/3, nên Step 1 đã KILL | `R2C_codec/REPORT.md` dòng 54 | ĐÚNG. Gộp hai W thành 134 ô làm tỷ lệ xuống 66,42% |
| R2C. Khoảng 1,6 tới 8,8 pp ghi trong câu W200 trộn số W100 (−8,77) với số W200 | `claude_final_v3c_summary.txt` dòng 107 và 135 | ĐÚNG. Ở W200 riêng là 1,61 tới 3,81 pp ở các dòng Claude xem. Gemini ghi 6,23 pp, Claude chưa kiểm số này |
| R2B. Oracle giới hạn đỉnh GPU-ms theo từng seed thay vì ngân sách trung bình, nên che lợi ích thích nghi khi cv lớn hơn 0 | Đọc brief R2B | Ghi nhận như góc chưa thử. Không đổi nhãn KILL trong phạm vi đã kiểm |
| R2A dự đoán theo tốc độ không đơn điệu | `R2A_coupling/REPORT.md` dòng 62 | ĐÚNG, REPORT đã ghi |

## Đề xuất vòng 3 của Gemini
- Hướng 1 của Gemini (giữ handover có ngân sách airtime, dừng sớm khi copy không kịp, thêm bất định thời gian chuyển) trùng phần lớn với R3A đã khóa trước khi đọc G2. Phần mới của Gemini là baseline giữ tĩnh công bằng (Claude đã thêm thành R3A-b) và bất định backhaul cv (chưa thêm).
- Hướng 2 (cutover biết codec có phạt RD cho IR luôn bật) là sửa R2C. Claude chưa làm vì cần đường cong bitrate theo chu kỳ refresh từ nguồn đọc được, và R2C đã KILL rõ với B0 trong nhóm incumbent.
- Gemini kết luận rằng trong mô hình một UE với backhaul tất định, rất có thể không còn đòn bẩy một thành phần. Claude coi đây là giả thuyết cần R3A-b kiểm. Nếu S_WAIT tĩnh bắt được gần hết gain của M_HOLD thì giả thuyết này đứng.
