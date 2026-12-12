Đã hoàn tất kiểm độc lập X1 trong [R6/REVIEW.md](/home/vantai/brainstorm_idea/r2/reports/2026-12-11_p3_e2/R6/REVIEW.md). **11/11 manifest X1 hợp lệ, đủ 1.520/1.520 khóa chạy duy nhất**, gồm 1.424 trên GCP và 96 chạy bù trên laptop. Chấm lại 149.242 trường dữ liệu và đối chiếu 535 giá trị hoặc dấu trong báo cáo X1, ghi nhận **0 sai khác**.

| Kết quả | Đối chiếu R6 |
|---|---|
| **M1** | Bật H làm quality regret tăng từ **21,138 lên 28,877 frame/s** ở AR110 và từ **17,187 lên 25,914 frame/s** ở S0331. Trên lưới AR, số ô có regret dương giảm từ 56/110 xuống 28/110. |
| **M2** | Mất đảo chiều khi bật riêng H hoặc S. Ở 64 s, chênh lệch 4−8 Mbps tại S0599/S0959 lần lượt là **−2,83/−5,46 pp** dưới V0, **+0,61/+0,69 pp** dưới H và **+21,47/+21,15 pp** dưới S. |
| **M3** | Gate dự báo **100% miss**. Dưới H+S, tỷ lệ miss tại S0583 là **2,04%** ở 4 s và **2,30%** ở 16 s. |
| **M5** | Miss ở A030060 giảm từ **37,83% xuống 2,11%** khi bật H, chênh **−35,72 pp** với CI 95% [−36,19, −35,22]. UL loss giảm từ **14.034 xuống 2 trên 38.400 frame**. |
| **Site regret** | Cực đại trên 145 ô là **0,161** dưới V0, **0,130** dưới H và **0,285 frame/s** dưới H+S. |

**PASS** cho replay V0 80/80 vector, replay S0599 160/160 vector mỗi biến thể H và S, hai test special slot và hai cap HARQ. Với cap 4 retry, R6 đo **52 TB mất trên 5 triệu**, trong khoảng dự báo 99,9% [28, 75]. R6 chạy `sha256sum -c`, `diff -u`, `bash -x replay.sh` và các script Python `-I -B` để kiểm độ phủ, chấm raw và đối chiếu báo cáo.

**Thời gian đo được.** R6 laptop **47,19 CPU-s / 91,28 s wall**. Theo manifest X1, laptop dùng **303,57 CPU-s / 224,39 s wall** và GCP dùng **38.804,32 CPU-s / 1.309,39 s wall**.

Hai lượt kiểm độ phủ của R6 gặp `AssertionError: /home/vantai/papers/r2/p3e2/X1/out_x1_03/checkpoints/AR102_64_base_H.npz` do trường thời gian được cập nhật sau khi ghi checkpoint, rồi `KeyError: 'seeds is not a file in the archive'` do checkpoint D3b cũ thiếu mảng seed. Cả hai đã được xử lý và chạy lại đến PASS. Lỗi quota trước đó và lỗi `BrokenProcessPool` của X1 được ghi nguyên văn trong báo cáo.

Kết luận áp dụng cho các phiên mô phỏng và thước đo X1. R6 xác nhận các giới hạn còn lại của engine, trong đó có việc dùng chung MCS UL/DL và dùng profile GPU của AR cho gaming/XR. Phép đo tiếp theo có giá trị nhất là một cặp trace 64 s ở 4/8 Mbps gần ρ_GPU = 1, đồng bộ timestamp UL, GPU và UE để kiểm cơ chế M2 trên hệ thống thật.

[Mã R6](/home/vantai/papers/r2/p3e2/R6) · [Log](/home/vantai/papers/r2/p3e2/R6/logs) · [CSV và replay](/home/vantai/papers/r2/p3e2/R6/results) · [Cấu hình X1](/home/vantai/papers/r2/p3e2/X1/inputs/plan_v2.csv) · [SHA-256 dữ liệu R6](/home/vantai/papers/r2/p3e2/R6/SHA256SUMS)