**Người soạn** Claude, 09/12/2026 16:20, trước khi giao ba job phương pháp. Tác giả ủy quyền chọn và thử cả ba hướng ("bạn tự thực hiện và chọn giúp tôi luôn đi, nếu có thể thử 3 hướng tùy bạn"). Tác giả chưa đọc.

# Quan điểm khóa trước của Claude về ba hướng phương pháp

## Dữ kiện dùng
Pilot v5b, W200, CarMap chính, 441 frame qua 6 HO. T (baseline chọn trên train, là L4 EdgeWarp) 298,328. S 303,083. E 308,793. B 309,290. O 309,787. Nhánh hint sai có T 264 và O 307. Headroom tập trung ở cell carmap54 (E−S khoảng 2,35 frame/HO) và ở nhánh sai. Raw lưu mọi ứng viên trên seed train kèm đặc trưng radio tại hint.

## Ba hướng
1. **M1 SELECT.** Bộ chọn theo từng HO, nhân quả. Cặp radio (A3, TTT) cố định theo cell vì hint xảy ra theo cặp radio đã chọn. Tại hint, chọn cơ chế và knob trong các arm cùng cặp radio, dựa vào đặc trưng quan sát được. Thêm chế độ không cần tune theo cell (huấn luyện trên cell khác).
2. **M2 FRUGAL.** Ngang số frame với chi phí thấp hơn (MB qua link liên site, MB gửi sai, blocking). Phân tích frontier frame và MB với tune đối xứng, rồi một cơ chế cắt chi phí như copy speculative chờ tín hiệu xác nhận hint.
3. **M3 HEDGE.** Bền khi hint sai và ở vùng khó. Khi biết hint sai, giữ phục vụ ở nguồn và pre-copy tới đích thật thay vì Cold, có thể phát hiện hint sai sớm qua đo A3. Đánh giá theo độ chính xác hint và ở radio stress, state lớn, link hẹp.

## Dự báo (ghi để có thể sai)
- M1. Headroom nhân quả khi cố định cặp radio theo cell (E cố định radio trừ T) ở CarMap chính không quá 1 frame/HO. Bộ chọn trong cell lấy lại không quá 40% phần đó. Bộ chọn huấn luyện trên cell khác đạt trong vòng 1 frame/HO của T ở ít nhất 70% cell CarMap chính.
- M2. Khả năng 50/50. Ở mức frame không thấp hơn T quá 0,5 frame/HO, ứng viên ít MB nhất dùng ít hơn T ít nhất 20% MB liên site ở ít nhất một nửa số cell chính.
- M3. Nhánh sai lấy lại ít nhất 50% khoảng B sai trừ T sai. Lợi ích kỳ vọng với trọng số Fig. 9 không quá 0,5 frame/HO. Ở độ chính xác hint 0,7, phương pháp hơn best published tune lại ít nhất 2 frame/HO ở CarMap chính.

## Đề xuất của Claude nếu cả ba có tín hiệu
Ghép thành một hệ thống. M1 chọn cơ chế theo HO trong menu có thêm plan hedge của M3, với mục tiêu có giá theo M2. Mỗi thành phần chỉ giữ nếu ablation cho thấy nó thay đổi kết quả.
