# Lưới quyết định L_FIX4

Codex, 09/12/2026, theo brief L_FIX4. Tác giả phụ trách Doan Van Tai.

## Lưới quyết định

Giữ 7 profile, UMa và UMi, tốc độ 3/30/60 km/h, fps 60/90, budget từ release 10/15/20 ms và old-path penalty X 2/5/10 ms. Link nominal 1 Gb/s, lead danh định 100 ms, 1 rival mỗi site. Giữ 756 cell factorial. Trong đó 324 CarMap thuộc `sourced_profiles`, 108 EMP và 324 SimApp thuộc panel sensitivity của từng họ. Bảy profile và mốc nguồn có trong bảng. [EdgeWarp §6.4.1–6.4.2 Tables 4–5 và §6.5.2 Fig. 13](https://doi.org/10.1145/3769102.3770610).

| Profile | State MB | Dynamic trên state | Phân loại L_FIX4 |
|---|---:|---:|---|
| CarMap | 2,30 | 4,1% | Miền chính |
| CarMap | 4,30 | 47,1% | Miền chính |
| CarMap | 5,40 | 57,3% | Miền chính |
| EMP | 0,46 | 100% | EMP sensitivity |
| SimApp | 3,00 | 20% | SimApp sensitivity |
| SimApp | 3,00 | 60% | SimApp sensitivity |
| SimApp | 3,00 | 100% | SimApp sensitivity |

Thêm 7 cell link 10 Gb/s, 7 cell X 20 ms, 14 cell sweep lead và lớp hint, 1 cell radio stress có 4 rival mỗi site và interruption 50 ms. Tổng 785 cell gồm 324 cell CarMap miền chính, 21 cell CarMap sensitivity, 110 EMP sensitivity và 330 SimApp sensitivity. Các mức lead là 5/10/50/75/100/200/500 ms, giữ hai lớp cực trị miscellaneous 92,4% và train 97,7%. Lớp driving 92,9% vẫn dùng tại 30/60 km/h trong panel nominal. Dùng xác suất Fig. 9 ngoài lead 100 ms là giả định sensitivity. [EdgeWarp §6.3 Fig. 9 và §6.5.1 Fig. 12](https://doi.org/10.1145/3769102.3770610).

### Panel và guard

Giữ 785 cell của decision manifest FIX2. Duy trì hai lớp biên miscellaneous và train cho Fig. 12 sweep. Lớp driving có trọng số đúng nằm giữa hai lớp. Với một plan cố định, kỳ vọng ở lớp driving nội suy tuyến tính từ hai lớp. Sau khi tune, lựa chọn arm có thể đổi theo trọng số. Lý do FIX2 dùng draw luôn đúng chỉ còn giá trị lịch sử.
[Manifest và kiểm panel](code/runs/ladder.py) · [Guard](code/p3m/ladder.py)

Guard kiểm profile, môi trường, tốc độ, fps, deadline, link, old path, lớp hint và accuracy, lead, rivals, interruption và các tham số radio/workload chung. Cell không khớp panel bị từ chối. Sourced profiles chỉ cấp cho CarMap factorial đúng schema. EMP và SimApp factorial có nhãn manifest main nhưng luôn được tổng hợp theo vùng sensitivity đã kiểm.

## Điều kiện chung và metric

UMa 500 m và UMi 200 m, NLOS, slot 0,5 ms. Tải đích 0,9. Cấu hình XR danh định UMa VR 45 Mb/s và UMi CG 30 Mb/s, rival 8 Mb/s mỗi luồng. Giữ bitrate khi đổi fps. Edge path 3 ms một chiều cộng X xuyên site, catch-up 120 fps. Interruption nominal 20 ms, A3 cap 320 ms, Qout proxy −6 dB, T310 và RLF recovery 100 ms. Nguồn cùng vị trí trích dẫn của template v1 gồm TR 38.901 Tables 7.2-1 và 7.4.1-1, TR 38.838 Tables 5.3.1-1 và 5.4.1-1, TS 38.331 §5.3.7 và §5.3.10. Các mức của harness là giả định. [Lưới gốc và nguồn](../ladder_v1_pilot/GRID.md).

Hai cửa sổ cùng bắt đầu anchor trừ 50 ms. W100 và W200 tăng 100 hoặc 200 ms từ biên chung bảo phủ radio và copy. Frame offered, release, deadline và radio chung cho mọi arm trong một cell và seed. Denominator có thể đổi giữa phiên bản nếu cold theo họ đổi biên cohort. Gap là số protected frame đến hạn kém hơn oracle tương ứng chia cho số radio handover. Slot deadline được tính trong bộ chấm và mọi cận phục vụ. Blocking từ HO tới state sẵn sàng, có thể gộp cả lúc còn phục vụ qua đường cũ. Service freeze đo riêng. Inter-edge MB cộng state, input replay, payload mỗi lượt vượt site và FIFO còn tồn. Phần gửi sai nằm trong từng loại byte tương ứng. Với L5, archive và input replay có cột riêng. Mỗi slot dùng ngân sách vật lý 62.500 byte cho mỗi Gb/s, ưu tiên state gồm archive, FIFO input ReSync, FIFO handover RLC, rồi payload theo thời điểm vào hàng. Base path và serialization được giữ. Payload hướng tới site phục vụ lúc rời edge. Frame tới site cũ tại hoặc sau HO được nối hàng payload để chuyển tiếp qua cùng link, trả thêm serialization và X. Old site forward trong thủ tục Xn được mô hình hóa theo cơ chế user plane, với một ngân sách chung cho cả hai chiều. RLC FIFO được chèn sau khi batch truyền xong. [TS 38.300 §9.2.3.2.3](https://www.etsi.org/deliver/etsi_ts/138300_138399/138300/18.06.00_60/ts_138300v180600p.pdf#page=95) · [Link và thứ tự](code/p3m/ladder_link.py#L54) · [Metric](code/runs/ladder.py#L94).

## Lưới cấu hình mỗi arm

Nhịp đo A3 là 20 ms và TTT là 0/40/80/100/128/160/256/320 ms. Độ dài hiệu dụng tương ứng là 0/40/80/100/140/160/260/320 ms. Tám cặp chung cho L2, L3, L5 và REF là (3,0), (3,40), (4,40), (5,100), (3,80), (3,160), (3,256), (3,320). Ba offset 3/4/5 dB nhân tám TTT cho 24 lựa chọn của L0, L1, L1-ew và L4. Tám wait của REF-timer là 0/40/60/80/100/160/256/320 ms. Số lịch phân biệt theo toàn bộ vector train 10 seed × 2 nhánh được ghi theo cell và arm. [TS 38.331 §6.3.2 TimeToTrigger](https://www.etsi.org/deliver/etsi_ts/138300_138399/138331/18.01.00_60/ts_138331v180100p.pdf#page=1131) · [Lưới](code/p3m/ladder.py#L28) · [Độ phủ train](pilot_v5/train_coverage.csv).
