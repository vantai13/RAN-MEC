# Lưới quyết định L_FIX3

Codex, 09/12/2026, theo brief L_FIX3. Tác giả phụ trách Doan Van Tai.

## Lưới quyết định

Giữ 7 profile, UMa và UMi, tốc độ 3/30/60 km/h, fps 60/90, budget từ release 10/15/20 ms và old-path penalty X 2/5/10 ms. Link nominal 1 Gb/s, lead danh định 100 ms, 1 rival mỗi site. Giữ 756 cell factorial. Trong đó 324 CarMap thuộc `sourced_profiles`, 108 EMP và 324 SimApp thuộc panel sensitivity của từng họ. Bảy profile và mốc nguồn có trong bảng. [EdgeWarp §6.4.1–6.4.2 Tables 4–5 và §6.5.2 Fig. 13](https://doi.org/10.1145/3769102.3770610).

| Profile | State MB | Dynamic trên state | Phân loại L_FIX3 |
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

Hai cửa sổ cùng bắt đầu anchor trừ 50 ms. W100 và W200 tăng 100 hoặc 200 ms từ biên chung bảo phủ radio và copy. Frame offered, release, deadline và radio chung cho mọi arm trong một cell và seed. Denominator có thể đổi giữa phiên bản nếu cold theo họ đổi biên cohort. Gap là số protected frame đến hạn kém hơn copy-based oracle chia cho số radio handover. Blocking từ HO tới state sẵn sàng, có thể gộp cả lúc còn phục vụ qua đường cũ. Service freeze đo riêng. Inter-edge MB ghi state, phần gửi sai/dở, payload xuyên site và FIFO còn tồn. Mỗi slot dùng một ngân sách vật lý 62.500 byte mỗi Gb/s. State có ưu tiên và giữ goodput hiệu dụng của đường copy đã fit. Byte dư phục vụ RLC FIFO chuyển tại HO rồi payload remote theo thứ tự phát. FIFO và payload trả serialization. X giữ vai trò penalty tĩnh trên đường remote. So site của edge theo release với site radio theo thời điểm đến danh định sau base path để tính cả payload phát trước HO nhưng đến sau HO. Cả ba thành phần cùng dùng một queue cho hai chiều theo giả định của harness. FIFO được chèn tại đích sau khi toàn bộ batch truyền xong. Scope không gồm traffic inter-edge ngoài state, FIFO và payload được ghi. [Cohort](code/p3m/mobility.py) · [Các arm](ARMS.md) · [Metric](code/runs/ladder.py).
