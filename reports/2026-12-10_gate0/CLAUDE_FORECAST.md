**Người soạn** Claude, 10/12/2026, trước khi đọc bất kỳ kết quả tra cứu nào của Codex hay Gemini. File được hash ngay sau khi ghi (`CLAUDE_FORECAST.sha256`). Đây là ước lượng chủ quan, không phải tiêu chí kiểm.

# Dự đoán cho cổng 0 của hướng A

| # | Đại lượng | Dự đoán | Độ tin |
|---|---|---|---|
| F1 | RTT mạng cơ sở UE tới edge trong 5G thương mại hoặc testbed (có UPF cục bộ) | 8–20 ms | Trung bình |
| F2 | Độ trễ đường vòng thêm vào khi ở lại site nguồn, hai site cùng đô thị | 1–5 ms RTT. Giữa hai thành phố 5–15 ms | Trung bình |
| F3 | Tốc độ link giữa các site edge hoặc từ site lên mạng metro | 10–100 Gb/s. Mức 1 Gb/s chỉ thấy trong testbed học thuật | Trung bình |
| F4 | State động của ứng dụng tương tác | Khoảng 3 MB (EdgeWarp), vài chục MB cho dịch vụ có keyed state | Cao cho 3 MB |
| F5 | Số người dùng ứng dụng loại này cùng chuyển site trong 100 ms | Xe trên đường cao tốc 1–5 (xe cách nhau 1–2 s theo chiều dọc). Tàu có relay di động: cả toa cùng chuyển, nhưng số người chạy ứng dụng tương tác nặng chưa có nguồn | Thấp |
| F6 | Tỉ lệ K·S/(C·lead) trên vùng có nguồn | Dưới 1 ở hầu hết vùng. Trên 1 chỉ khi C = 1 Gb/s và K ≥ 5, hoặc S ≥ 10 MB | Trung bình |
| F7 | Lối thoát ở lại cho CarMap (ngân sách mạng 20 ms) | Đủ khi hai site cùng đô thị. Có thể không đủ khi RTT cơ sở đã gần 20 ms, hoặc khi đường vòng đi qua lõi ở xa | Thấp |
| F8 | Lối thoát ở lại cho AR 100 ms | Đủ trên toàn vùng | Cao |

**Kết luận dự đoán.** Cổng 0 đóng hướng A với xác suất khoảng 65%. Nếu A sống thì chỉ trong một góc hẹp: nhiều người cùng chuyển (tàu hoặc sự kiện), link 1 Gb/s, ngân sách mạng từ 20 ms trở xuống, và RTT cơ sở đã chiếm gần hết ngân sách. Góc này cần nguồn cho từng tham số mới được đọc là có thật.
