# Audit SMEC uplink

Doan Van Tai · 08/12/2026 · Đối chiếu mã và PDF có hỗ trợ Codex, theo `briefs/R2_weakchannel.md`.

## Nguồn ghim

- `git clone --depth 1 https://github.com/smec-project/srsRAN_Project` → `5b94d2b8a09ea06c3d4255ad613cef41f95fba92`, thư mục `sources/srsRAN_Project/`. [Commit](https://github.com/smec-project/srsRAN_Project/tree/5b94d2b8a09ea06c3d4255ad613cef41f95fba92)
- `git clone --depth 1 https://github.com/smec-project/auto-evaluation` → `ef885cf7ff5bc6d81555131c03fb09b16f6eb1f4`, thư mục `auto-evaluation/`. [Commit](https://github.com/smec-project/auto-evaluation/tree/ef885cf7ff5bc6d81555131c03fb09b16f6eb1f4)
- PDF tại `/home/vantai/papers/r2/prior/nsdi26-zhang-xiao-SMEC.pdf`, bản trích `sources/smec-paper.txt`. Artifact công bố cho biết cấu hình chạy theo các file dưới đây. Không có SHA executable của gNB dùng cho từng run trong bài. [SMEC, Table 1, §4, §5.3, §7.1 và §8](https://www.usenix.org/system/files/nsdi26-zhang-xiao.pdf)

## Thứ tự và thời gian

| Hành vi | Bằng chứng mã nguồn |
|---|---|
| LC ordering | `smec_controller/src/priority_manager.py:284–303` chọn request cũ nhất của UE và đặt `current_bsr = 1`. Với budget còn lại \(b\) theo ms, priority là \(1/((b/1000)^2+10^{-8})\) khi \(b\ge 0\). Trong MAC, `lib/scheduler/policy/scheduler_time_pf.cpp:594–600, 634–642` nhận giá trị theo RNTI, dùng nó nếu dương. Đây là thứ tự UE theo request đầu hàng, phù hợp §4.2. |
| Đã quá hạn | `priority_manager.py:294–296` dùng \(10^8-b\) khi \(b<0\). Trễ hơn đứng trước giữa hai request quá hạn. `priority_manager.py:202–212` vẫn giữ budget âm. §4.2 mô tả maximum priority. |
| Pending SR và HARQ | `scheduler_time_pf.cpp:259–270` xử lý retransmission trước hàng newTx. Comparator `:734–747` xét `sr_ind_received` trước điểm priority, nên pending SR có thể đứng trước UE quá hạn không có SR. Khi cùng trạng thái SR, so điểm như thường. `:537–548` kiểm slot, HARQ process và pending bytes trước khi tính điểm. |
| BE | `priority_manager.py:274–282` trả 0 cho service có SLO lớn hơn 1.000 ms hoặc không có request. BSR về 0 xóa danh sách tại `:116–122`. MAC tính `rate_weight * pf_weight` tại `:603–640` cho UE không có deadline priority dương. `:414–437` cho thấy rate weight của non-GBR là 1. Không có tier LC cứng trong comparator, điểm số PF và điểm deadline có thể cạnh tranh bằng giá trị số. PF mặc định hệ số 2 tại `include/srsran/scheduler/config/scheduler_expert_config.h:40–45`, alpha 0,01 tại `scheduler_time_pf.h:64–67`, warm-start trung bình cộng rồi EMA tại `scheduler_time_pf.cpp:689–703`. Ca zero-history dùng điểm PF lớn nhất nếu rate dương tại `:608–616`. |
| Budget | §4.1–4.2, Eq. (1), tính SLO trừ thời gian từ lúc ước lượng request bắt đầu. `smec_controller/src/metrics_processor.py:230–295` khởi tạo bằng SLO. Nếu có sự kiện PRB cùng slot BSR thì trừ khoảng từ SR sớm nhất giữa hai BSR cộng 5 ms, hoặc khoảng từ mốc PRB khi thiếu SR. Nếu thiếu PRB cùng slot thì giữ SLO. `priority_manager.py:190–215, 244–257` trừ thời gian wall-clock sau đó. `controller.py:107–147` cập nhật theo interval mặc định 2 ms ở `config.py:31`. |
| Edge và chất lượng kênh | §5.3 mô tả early drop ở edge dưới tải, dựa vào budget tại edge. §8 ghi việc tính độ ưu tiên theo deadline không xét trạng thái kênh. Phần link adaptation và PF fallback vẫn tính UL MCS/rate tại `scheduler_time_pf.cpp:589–618`. |

[Mã controller](https://github.com/smec-project/srsRAN_Project/tree/5b94d2b8a09ea06c3d4255ad613cef41f95fba92/smec_controller/src) · [Mã scheduler](https://github.com/smec-project/srsRAN_Project/blob/5b94d2b8a09ea06c3d4255ad613cef41f95fba92/lib/scheduler/policy/scheduler_time_pf.cpp)

## Cấu hình

| Tham số | Bằng chứng |
|---|---|
| Chuỗi config | `auto-evaluation/src/smec_env_setup.py:60–75` chọn `gnb_rf_x310_tdd_n78_80mhz-63-samsung-smec.yml`, `qam256.yml`, `latency-control.yml`. |
| Bandwidth / SCS | n78, 80 MHz, 30 kHz ở YAML gốc `:27–39`. `lib/ran/band_helper.cpp:396–402` cho 217 PRB. Tính từ numerology, slot 0,5 ms. |
| TDD | TDD override trong YAML gốc `:40–45` và `latency-control.yml` đều comment. Mặc định `apps/units/flexible_o_du/o_du_high/du_high/du_high_config.h:369–386` là 10 slot, 6 DL đầy đủ, 1 special (8 symbol DL, 0 symbol UL), 3 UL đầy đủ. Chu kỳ 5 ms, PUSCH ở slot 7, 8, 9 theo chỉ số từ 0. |
| Anten và rank | `latency-control.yml:12–22` đặt 2 anten UL và 2 anten DL, min K2 4, SR period 5 ms. PDF §7.1 ghi 2×2 MIMO. `du_high_config.h:196–199` có PUSCH max rank cấu hình 4 trước ràng buộc anten/UE. Hai anten thu cho phép tối đa hai lớp theo cấu hình vật lý. Rank PUSCH thực tế theo UE và slot chưa được công bố. |
| MCS | `qam256.yml:3–10` bật qam256 cho PDSCH, PUSCH đặt max MCS 28, override qam256 UL comment. Default PUSCH qam64 ở `du_high_config.h:198–199`. |
| UE | `auto-evaluation/config/smec_all_tasks.json:2–8` và PDF §7.1 static: 12 UE gồm 2 SS, 2 AR, 2 VC, 6 file transfer. PDF ghi BE gửi lặp file 3 MB. Dynamic dùng 2 SS, 0–2 AR, 0–2 VC, 6 BE upload file 1 KB–10 MB. |
| App | Table 1 cho SLO và tải định tính. §7.1 cho SS 4K 60 fps, 20 Mbps, 100 ms; AR 1080p 30 fps, 8 Mbps, 100 ms; VC 320p 30 fps, 800 kbps, 150 ms. Kích thước frame trung bình là calculation bitrate/8/fps, lần lượt 41.666,67 B, 33.333,33 B, 3.333,33 B. Table 1 và §7.1 không cho trace kích thước từng frame. |

[Config gNB](https://github.com/smec-project/srsRAN_Project/tree/5b94d2b8a09ea06c3d4255ad613cef41f95fba92/configs) · [Config workload](https://github.com/smec-project/auto-evaluation/blob/ef885cf7ff5bc6d81555131c03fb09b16f6eb1f4/config/smec_all_tasks.json)
