Đã kiểm tra độc lập 10 dòng D2. `sha256sum -c` đạt **362/362**, 0 lỗi. `python3 -I recompute.py` chạy trên laptop trong **31,26 s**, exit 0. [Báo cáo](REVIEW.md) · [Script](recompute.py) · [Log](recompute.log)

- Cùng nhóm WebRTC/GCP/video, OWD DL FDD/TDD là **39,83/12,39 ms**, chênh **27,45 ms** (CI 95% 15,20–38,34, 5 phiên mỗi cell). FPS **27,52/28,02** khớp. Hiệu FPS chưa làm tròn cho **−0,49 FPS** ở hai chữ số, còn REPORT ghi −0,50.
- GCC dài >30 s khớp **44/283 DL, 49/474 UL** ở FDD và **0/130 DL, 4/444 UL** ở TDD. Tỷ lệ chưa giải thích khớp **11,18%/24,10%**.
- PRB Q4−Q1 khớp **−0,44 ms** (CI 95% −3,27 đến +1,94). ACF khớp **10 ms, 26,5 s, 47 s**. G0 khớp **58 đợt/4 phiên** và **7 đợt/1 phiên**.
- Ba hướng OWD âm nằm ngoài các phép tính chính. `CHOICES.md` có quy tắc đợt và cửa sổ RAN, nhưng thiếu mốc đếm **>30 s**. Chênh lệch giữa hai cell có thể đưa vào tổng hợp dưới dạng quan sát, với nguyên nhân còn chưa phân giải.