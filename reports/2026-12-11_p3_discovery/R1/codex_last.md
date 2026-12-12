Đã hoàn tất R1, đối chiếu đủ 17 dòng D1 và kiểm 10/31 dòng G1 theo seed `20261211`.  
`sha256sum -c` đạt **76/76**, 0 sai. `python3 -I -B recompute.py` chạy hai lần cho kết quả giống nhau.  
**Dallas-Busy:** 8.861/9.012 frame vượt 100 ms, chuỗi dài nhất 737 frame. Ở 200 ms là 8.534/9.012 và 563 frame. **Seoul:** 46,21% so với 47% công bố.  
**Wheels:** 120,31× chỉ xuất hiện ở offset +100 ms, với 0/5 ca đủ điều kiện ở clock gốc. **Remote:** 30 HO ghép, median báo hiệu 0,2525 ms, cadence RTT 200 ms. Hai tỷ số chưa đủ làm bằng chứng khuếch đại vật lý.  
**Vilnius:** −30,65 điểm VMAF gộp, đổi thành +2,13 khi GPS speed >0. **Nanjing:** +0,67 pp, CI 95% [−2,87; +3,49] pp. **Steam:** 0/189 bước cắt bitrate ≥30%, 16/192 giây có drop.  
**G1:** 6 VERIFIED, 2 WRONG NUMBER, 1 WRONG LOCATOR và 1 NOT FOUND.  
Kết luận gộp và giới hạn từng dòng nằm trong [REVIEW.md](/home/vantai/brainstorm_idea/r2/reports/2026-12-11_p3_discovery/R1/REVIEW.md) · [Mã tái tính](/home/vantai/brainstorm_idea/r2/reports/2026-12-11_p3_discovery/R1/recompute.py) · [Log](/home/vantai/brainstorm_idea/r2/reports/2026-12-11_p3_discovery/R1/recompute.log).