# Phụ lục CHOICES, ghi trước khi tính (10/12/2026, 14:45)

Hai điểm CHOICES.md chưa nói rõ. Ghi ở đây trước khi chạy, CHOICES.md giữ nguyên byte.

1. **"Trở lại" cần một lần xuống trước.** Sau t0, tìm lần đầu target xuống dưới 90% mức tham chiếu trong vòng 2 s. Nếu có thì T_app tính tới lần đầu target trở lại ít nhất 90% sau lần xuống đó. Nếu không xuống thì T_app bằng 0 và đợt được ghi là "không giảm". Đợt không giảm vẫn nằm trong trung vị chính theo luật. Trung vị chỉ trên các đợt có giảm được báo kèm.
2. **Gộp hai hướng.** Luật khóa nói theo cell, nên trung vị chính của mỗi cell gộp cả kênh lên và kênh xuống. Từng hướng báo riêng.
3. **Phiên không có join-pkts.** Hướng được gán theo quy ước peer 1 là server và peer 2 là UE, chỉ khi cả 10 phiên có join-pkts đều theo quy ước này. Nếu không thì các phiên đó bị loại khỏi S1.
