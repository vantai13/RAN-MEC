**Người soạn** Claude, 10/12/2026, viết và hash trước khi chạy ba lane cổng 0 cho H-AMP. Không lane nào đã chạy lúc viết.

# Dự đoán khóa trước cho cổng 0 của H-AMP

## Luật bỏ (viết trước, lấy từ đề xuất của agent Claude và chỉnh)
Trên dataset Domino, với mỗi lần GCC báo overuse hoặc target giảm ít nhất 20% trong 1 s:
- T_net là thời điểm trễ một chiều của gói về dưới trung vị 10 s trước sự cố cộng 20 ms, tính từ lúc bắt đầu sự cố.
- T_app là thời điểm target bitrate về 90% mức trung bình 5 s trước sự cố, tính từ cùng mốc.
- "Bóng hồi" là các khoảng target dưới 90% mức trước sự cố trong khi dung lượng khả dụng ước lượng vượt target ít nhất 1,5 lần.

**Bỏ H-AMP nếu** trung vị T_app/T_net dưới 2, **hoặc** phần thời gian phiên nằm trong bóng hồi dưới 5%, ở cả hai cell T-Mobile thương mại.
Nếu không ước lượng được dung lượng khả dụng từ dữ liệu, báo NOT_EVALUABLE cho vế thứ hai và chỉ dùng vế thứ nhất, kèm ghi rõ giới hạn.

## Dự đoán
| Mục | Xác suất của Claude |
|---|---|
| Lấy được log app và DCI cùng phiên của Domino trong một ngày | 55% |
| Trung vị T_app/T_net ≥ 2 ở ít nhất một cell T-Mobile | 70% |
| Bóng hồi ≥ 5% thời gian phiên ở ít nhất một cell T-Mobile | 50% |
| Tái lập được phát biểu "pha tăng hơn 30 s, hồi nhanh chỉ 1% bất thường" của Domino §6.2 trong sai số hợp lý | 45% |
| Có một bài trước đã xử lý đúng phần hồi chậm sau sự cố, chỉ dùng thông tin đầu cuối, đánh giá trên 5G thương mại | 45% |
| Lối thoát rẻ (bitrate tĩnh, bật probe hồi nhanh có sẵn trong libwebrtc, tune tham số GCC) đủ trên vùng có nguồn | 35% |
| H-AMP qua cổng 0 cả ba câu | 35% |
