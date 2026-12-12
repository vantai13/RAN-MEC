Đã hoàn tất [review R5](/home/vantai/brainstorm_idea/r2/reports/2026-12-11_p3_discovery/R5/REVIEW.md).

- SHA-256 và kiểm độc lập xác nhận **288 ID, 147 ô khả thi, 6/6 đối chiếu liên máy**. Gaming vẫn chỉ phủ vùng GPU near quá tải.
- Tại ρ_UL = 1,10, quality regret lần lượt là **21,14 → 23,92 → 1,70 frame/s** với HARQ gốc, ba retry và retry đến thành công. Chọn sai tier vẫn xuất hiện trong R-slot, còn độ lớn phụ thuộc cấu hình HARQ.
- Ở tải thấp, miss 8 Mbps lần lượt là **37,83% → 35,91% → 96,87%**. Regret đã dương tại ρ_UL = 0,30, nên 0,90 chỉ là điểm đầu lát cắt mịn.
- XR khớp **47.145/1.474.560 frame** đạt PDB 10 ms trên đoạn gNB→UE.
- Lượt đầu tạo tiến trình phụ do `forkserver`. Lượt kiểm lại với đúng bốn tiến trình hoàn tất trong **216,73 giây**, khớp từng byte. [CSV độ nhạy](/home/vantai/brainstorm_idea/r2/reports/2026-12-11_p3_discovery/R5/sim/results/harq.csv) · [Log chạy](/home/vantai/brainstorm_idea/r2/reports/2026-12-11_p3_discovery/R5/logs/harq.log)