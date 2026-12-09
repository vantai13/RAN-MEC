# Lưới quyết định L_FIX

Codex, 09/12/2026, theo brief L_FIX. Tác giả phụ trách Doan Van Tai.

## Lưới quyết định

Giữ 7 profile, UMa và UMi, tốc độ 3/30/60 km/h, fps 60/90, budget từ release 10/15/20 ms và old-path penalty X 2/5/10 ms. Link nominal 1 Gb/s, lead danh định 100 ms, 1 rival mỗi site. Giữ 756 cell factorial. Trong đó 324 CarMap thuộc `sourced_profiles`, 108 EMP và 324 SimApp thuộc panel sensitivity của từng họ. Bảy profile và mốc nguồn có trong bảng. [EdgeWarp §6.4.1–6.4.2 Tables 4–5 và §6.5.2 Fig. 13](https://doi.org/10.1145/3769102.3770610).

| Profile | State MB | Dynamic trên state | Phân loại L_FIX |
|---|---:|---:|---|
| CarMap | 2,30 | 4,1% | Miền chính |
| CarMap | 4,30 | 47,1% | Miền chính |
| CarMap | 5,40 | 57,3% | Miền chính |
| EMP | 0,46 | 100% | EMP sensitivity |
| SimApp | 3,00 | 20% | SimApp sensitivity |
| SimApp | 3,00 | 60% | SimApp sensitivity |
| SimApp | 3,00 | 100% | SimApp sensitivity |

Thêm 7 cell link 10 Gb/s, 7 cell X 20 ms, 14 cell sweep lead và lớp hint, 1 cell radio stress có 4 rival mỗi site và interruption 50 ms. Tổng 785 cell gồm 324 cell CarMap miền chính, 21 cell CarMap sensitivity, 110 EMP sensitivity và 330 SimApp sensitivity. Các mức lead là 5/10/50/75/100/200/500 ms, giữ hai lớp cực trị miscellaneous 92,4% và train 97,7%. Lớp driving 92,9% vẫn dùng tại 30/60 km/h trong panel nominal. Dùng xác suất Fig. 9 ngoài lead 100 ms là giả định sensitivity. [EdgeWarp §6.3 Fig. 9 và §6.5.1 Fig. 12](https://doi.org/10.1145/3769102.3770610).

### Căn cứ cho sáu điểm đã cắt

Sweep cũ có 20 điểm. Cắt đúng 6 điểm driving tại lead 5/10/50/75/200/500 ms. Trong 10 seed train và 2 seed pilot của raw v1, biến ngẫu nhiên dùng chung để so với ngưỡng hint đạt lớn nhất 0,908217. Cả ba lớp vì vậy cùng có hint đúng ở 12/12 seed. Với cùng lead và mọi trục khác cố định, chỉ ngưỡng hint phụ thuộc lớp nên toàn bộ 112 cấu hình có cùng plan và cùng thứ hạng trên các seed đã xem. Đây là kết quả suy ra từ CRN, áp dụng ở cả sáu lead đã cắt. Hai cực trị vẫn giữ độ rộng xác suất đúng của sweep. Giữ lớp driving ở cấu hình nominal và chưa đo ảnh hưởng phân lớp trên 20 seed test. [Raw v1](../ladder_v1_pilot/pilot/replay/raw/) · [Hàm tạo hint](code/p3m/mobility.py).

Giữ link 10 Gb/s. Cặp CarMap 5,40 MB ở 1 và 10 Gb/s trong v1 đổi thứ tự W200 của các arm. Ở 1 Gb/s L3 và L1 cùng 142/173, dưới L2 152/173. Ở 10 Gb/s L3 và L2 cùng 146/161, trên L1 139/161. Gap copy-based oracle tương ứng của L1/L2/L3 là 24/14/24 trên 2 HO và 17/10/10 trên 2 HO. V2 cũng giữ đảo thứ tự này với gap 24/14/24 và 15/8/8 trên 2 HO. Giữ budget, fps và X vì raw v1 thiếu cặp kiểm soát riêng từng trục. Radio stress đổi nhiều yếu tố cùng lúc và giữ riêng để kiểm chi phí cùng hiệu năng ở cell nặng. [Tóm tắt v1](pilot/replay/summary_main.csv) · [Sensitivity v1](pilot/replay/summary_sensitivity.csv) · [Ledger v2](pilot_v2/episodes_v2.csv).

## Điều kiện chung và metric

UMa 500 m và UMi 200 m, NLOS, slot 0,5 ms. Tải đích 0,9. Cấu hình XR danh định UMa VR 45 Mb/s và UMi CG 30 Mb/s, rival 8 Mb/s mỗi luồng. Giữ bitrate khi đổi fps. Edge path 3 ms một chiều cộng X xuyên site, catch-up 120 fps. Interruption nominal 20 ms, A3 cap 320 ms, Qout proxy −6 dB, T310 và RLF recovery 100 ms. Nguồn cùng vị trí trích dẫn của template v1 gồm TR 38.901 Tables 7.2-1 và 7.4.1-1, TR 38.838 Tables 5.3.1-1 và 5.4.1-1, TS 38.331 §5.3.7 và §5.3.10. Các mức của harness là giả định. [Lưới gốc và nguồn](../ladder_v1_pilot/GRID.md).

Hai cửa sổ cùng bắt đầu anchor trừ 50 ms. W100 và W200 tăng 100 hoặc 200 ms từ biên chung bảo phủ radio và copy. Frame offered, release, deadline và radio chung cho mọi arm trong một cell và seed. Denominator có thể đổi giữa phiên bản nếu cold theo họ đổi biên cohort. Gap là số protected frame đến hạn kém hơn copy-based oracle chia cho số radio handover. Blocking từ HO tới state sẵn sàng, có thể gộp cả lúc còn phục vụ qua đường cũ. Service freeze đo riêng. Inter-edge MB ghi state, phần gửi sai/dở, payload xuyên site và FIFO còn tồn. Penalty old path và FIFO chuyển site theo mô hình v1. [Cohort](code/p3m/mobility.py) · [Các arm](ARMS.md) · [Metric](code/runs/ladder.py).
