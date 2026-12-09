# R1A | Kiểm đọc độc lập

Doan Van Tai phụ trách. Codex ghi biên bản đối chiếu ngày 08/12/2026 từ lượt đọc độc lập của agent `r1a_review`, theo brief R1A.

## Kiểm mô hình và các lượt pilot

- Duyệt độc lập toàn bộ 401 mốc trên mỗi ca upstream pilot có T=200 ms, bốn ca và hai W, seed 28000. Kết quả khớp OR ở cả tám cặp ca × W. Cận TBS peak bao phủ các combo MCS/PRB/TDD symbol trong các radio pilot. Screen gốc có 0/21.600 nhóm seed × W vượt OR của nhóm tài nguyên tương ứng. Envelope overlap kiểm tập lựa chọn đã thử, còn OR thuần chạy lưới thời điểm đầy đủ.
- Control dùng cùng path danh định ở hai engine. Loss âm ở 200 MB/25 Gb/s xuất hiện dưới tải thực 2,2905 so với đích 1,1. Replay phát hiện hai dòng B0 và B2 cùng kết quả, control 1/24 và cutover 2/24, rival 96/96 trong cả hai arm. [Replay](results/pilot_signed_loss.json)
- Agent nhận ra OR có thể làm L giảm qua đổi cohort dù mọi frame vẫn miss. Bổ sung cột fixed trigger và full-trigger trong mã chạy mới. Agent phát hiện B2 thiếu đích 200 ms. Đã thêm mốc và chạy lại 360 cell liên quan. [Nhật ký](TRIALS.md)

## Kiểm kết quả upstream và slot core

- Chấm lại 1.080 raw CSV upstream, trong đó 360 lấy bản bổ sung, và 9 raw CSV slot core. Ghép đúng 10 train và 10 test seed ở mỗi cell. Dùng NumPy bootstrap 2.000 lần độc lập với scorer. Không tìm thấy lệch trong các trường loss, gain, CI, trigger, competitor, compute và quyết định ngưỡng.
- Rank lại toàn bộ grid trên train. Kết quả khớp 17.424 lựa chọn arm và 8.712 comparator chính ở hai panel. Mọi cell đạt ngưỡng cũng thoả kiểm tra overlap theo từng seed trong các lượt này.
- Upstream W100 có 3/13 loss cell ở miền neo nguồn qua ngưỡng, 2/3 còn CI dương ở cohort trigger. W200 có 4/14 và 3/4 còn CI dương ở cohort trigger. Slot core W100 có một cell qua ngưỡng trong một loss cell thuộc bảy cell neo nguồn. W200 có 0 loss cell trong cả bảy. Mỗi W có 0/2 loss cell sensitivity đạt. [Upstream](results/upstream_scored/regions.csv) · [Slot core](results/slot_core_scored/regions.csv)
- Ở slot core 2,3 MB/90 fps/W100 với X=5, B1 trung bình 0,5 và M1 0 frame loss, CI gain [0,2, 0,8]. Rival 80/89 với cả hai. Gain bằng 0 trên cả hai cửa sổ cố định từ trigger. Seed 28001 có B1 7/10 met, control tương ứng 8/10. M1 7/9 met, control tương ứng 7/9. Cả hai cùng mất 2 frame trong cửa sổ từ trigger.
- B3 thắng mọi M theo loss trung bình ở 79/2.160 cell × W upstream. Trong 16/79, CI của M tốt nhất nằm dưới 0 khi trừ vào B3. B3 luôn dùng thêm overlap so với M tốt nhất ở 79 cell × W, với 13,3–39,0 ms/cutover. Có một so sánh strongest B3 với M4 vượt ngân sách theo seed dù đạt budget trung bình. B3 dùng 9,5 ms và M4 dùng 8 ms tại 2/10 seed. So sánh đó không qua ngưỡng. [CSV B3](results/upstream_scored/b3_wins.csv)
- Agent chạy lại test S1 ba break và EdgeWarp Table 4. Cả 4/4 pass. Phép fit EdgeWarp dùng hai điểm ở dòng CarMap mặc định. Kiểm ngoài dòng này trong lượt local cho sai số 16,75–46,82 ms. [Hiệu chuẩn](results/calibration_edgewarp.csv)

## Kiểm slot focus cuối

- Tính từ 15 tệp raw cho 1/3 loss cell neo nguồn đạt ở W100 và 0/2 ở W200. Miền sensitivity đạt 0/4 ở mỗi W. [Bảng gộp](results/slot_combined/regions.csv)
- Ở ca M4 10 MB, loss trên cohort đầy đủ là B1 10,2, M4 9,0 và B2 8,9 frame/cutover. CI gain M4 so B1 là [0,5 đến 1,9], còn so B2 là [−1,0 đến 0,8]. B1/B2 dùng 0 ms overlap và M4 8 ms. So với M3 cùng wait và break, gain M4 là 0,5 với CI [0,2 đến 0,8]. [Raw focus](results/slot_focus/10_0.041_1_5_120_15_0.9_1_mobility_5_50_burst_50.csv)
- Cùng ca đó, XR rival W200 từ commit đạt 213/240 ở cả B1 và M4. BE giảm khoảng 2,0% trên bốn seed có traffic BE. Cohort đầy đủ chấm protected. Sổ rival và BE lưu theo cutover hoặc cửa sổ W kể từ trigger như các cột tương ứng. [Cặp focus](results/slot_focus_scored/contrasts.csv)
