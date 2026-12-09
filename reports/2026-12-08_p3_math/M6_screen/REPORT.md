**Người thực hiện** Codex (job M6, theo brief do Claude soạn). Tác giả chưa đọc.

# M6 · Pilot E3 screening trong cửa sổ cutover

Đã chạy **4/4 cell pilot × 10 cặp seed**. Trong cửa sổ 200 ms sau cutover, I1 mất trung bình 4,3 frame với G3 gián đoạn 159 ms, 0,5 frame với G5 I/P 3 và 0 frame ở hai cell còn lại. Manifest production có 264 cell. Dự toán theo cell chậm nhất là **9.500 CPU-s, 5,50 phút trên 32 vCPU** với hiệu suất giả định 90%. Giữ 10 test seed/cell. [Raw pilot](pilot/) · [screen_summary.csv](screen_summary.csv) · [RUNPLAN.md](RUNPLAN.md)

## A. Thiết kế đã triển khai

[screen.py](screen.py) nhập mã M5 chỉ đọc. Mỗi cặp dùng một trace kênh, một seed, cùng tải nguồn trước can thiệp và từng packet competitor giống nhau về release, ingress, deadline và byte. Control tiếp tục replica A, tắt can thiệp cutover. G4 có thể giữ frame trước cutover theo cơ chế. G5 thay kích cỡ đúng một frame đầu của replica mới. G3 giữ frame hết hạn tại nguồn trong mẫu số. CBR best effort có thể được thêm theo tải của M5, nằm ngoài số frame XR được chấm.

Cửa sổ release đóng `[t_c − D, t_c + W]` bắt đầu theo PDB protected của cấu hình, với `W = 200 ms` và `W = 100 ms`. Cùng cửa sổ thời gian cho competitor, dùng deadline riêng của competitor để xác định đúng hạn. Trong M6, nguồn chạy qua biên phải của cửa sổ đủ để jitter âm không cắt mất frame, và mô phỏng tiếp tục đến qua deadline. PDB từ ingress gNB theo quy ước M5. Riêng edge pacing và gate, M5 neo PDB vào ingress chưa can thiệp của mỗi logical packet để cùng deadline với oracle dùng arrival sớm nhất. M6 chưa chấm thêm biến thể tái neo deadline sau pacing. G3 bỏ frame hết hạn trước ingress theo thời gian từ source release, trước khi PDB RAN bắt đầu. [PROBLEM_v2.md](../PROBLEM_v2.md) · [M5 traffic.py](../M5_v2/p3m/traffic.py) · [M5 e3_config.py](../M5_v2/runs/e3_config.py)

Ba cấu hình là UMi CG 40 MHz (PDB protected 15 ms), UMa VR 100 MHz (10 ms) và n78 SMEC 80 MHz (15 ms). Tất cả dùng 60 frame/s và HARQ off. Tải danh nghĩa 0,7 / 0,9 / 1,0 / 1,1, với 1 hoặc 4 competitor. Cờ `target_load_attainable` ghi nhận khi riêng tải XR đã vượt mức danh nghĩa theo mẫu capacity trước cutover. [M2 params.yaml](../M2_params/params.yaml) · [manifest.jsonl](manifest.jsonl)

| Generator | Giá trị screening | Nguồn và giả định của mô hình |
|---|---|---|
| G1 | Path A/B 6/3 và 10/0,5 ms (calculation: chênh 3 và 9,5 ms) | M2 `g1_delta_a_ms/b_ms`, độ nhạy được gán theo thang thời gian vận chuyển của TR 26.926 §6.4. |
| G2 | Overlap 5 và 20 ms, path chung 3 ms, 2 copy | M2 `g2_overlap_ms` và `g2_copies_per_logical_packet`. TS 23.501 §§5.6.4.3, 5.6.9.2.3 cho cơ chế tương tự, thời gian overlap là giả định. |
| G3 | Gián đoạn 7 và 159 ms, path 3 ms, catch-up 120 fps | M2 `g3_break_ms`, EdgeWarp §§6.3–6.4.2, Tables 4–5. Catch-up XR là giả định. |
| G4 | Hold 20 ms, tối đa 2 frame, drain 120 fps, path 3 ms | M2 `g4_*`, độ lớn là giả định tham chiếu SMEC Appendix A.2. |
| G5 | I/P 2 và 3, path 3 ms | M5 `g5_intra_ratio`, TR 38.838 §5.1.2.1 Table 5.1.2.1-1. Áp dụng ratio cho đúng một frame ở cutover là giả định. |
| G6 | Hold 5 và 20 ms, path A/B 6/3 ms | M5 `g6_hold_ms` từ M4 `hold_sweep`, TS 23.502 §4.2.3.2 cho cơ chế tương tự, thời gian hold là giả định. |

Đối chiếu chi tiết các giá trị với [M2 params.yaml](../M2_params/params.yaml) và [M5 mechanisms.py](../M5_v2/p3m/mechanisms.py).

| Mức | Policy và knob cố định |
|---|---|
| I0 | `EXP-rule-2@1` từ E2 train ở tải 1,2, EXP factor 10. `PF-default@1` dùng PF thuần của M5, β=2, EWMA α=0,01 mỗi slot NR. Hai policy dùng discardTimer 10 ms. |
| I0+C | `LEND-RR-fixed-priority-0@2` từ E2 train ở tải 1,2. Cho mượn từ `t_c−4 ms`, sàn 50% donor và reserve của M5. |
| I1 | `shed-1RBG@2` và `EDF-drop-530@2` từ E2 train tại tải 1,2. Margin shed tính theo một RBG của radio NR. Margin EDF-drop là 530 byte. |
| I2 | `PLAN-MPC-mean-delay2@1`, mean-rate forecast, horizon 8 ms, chu kỳ 4 ms, signaling delay 2 ms, sai số plan 0. |
| E | E2 LTE chưa có selection cho E. Dùng các can thiệp M5 cố định trên cùng `shed-1RBG@2`: pace 2× mean packet rate theo công thức M5 ở mọi generator, gate một lần tới `t_c + max(0, δ_A−δ_B)` khi path mới nhanh hơn, và dedup ở G2. Chấm để lấy can thiệp E tốt nhất trong panel này. |

Các policy dùng cùng knob ở mọi cell. Trong bảng tổng hợp, policy tốt nhất mỗi mức là policy có mean `control met − cutover met` thấp nhất. Ưu tiên competitor met cutover rồi protected met cutover khi bằng điểm. Đây là phép chọn mô tả trên panel cố định. Số met tuyệt đối của mỗi nhánh cho thấy loss thấp có thể đi cùng baseline control thấp. [E2_tuned.csv](../M5_v2/results/delivery/E2_tuned.csv) · [M5 panel.py](../M5_v2/runs/panel.py) · [M5 e3.py](../M5_v2/runs/e3.py)

## B. Chạy và kiểm tra

- `M5_v2/.venv/bin/python3 -B M6_screen/screen.py manifest` ghi 264 cell và 10 test seed/cell. Test xác nhận 8 shard phân hoạch toàn bộ manifest.
- `timeout 1190 M5_v2/.venv/bin/python3 -B M6_screen/screen.py pilot --workers 4 --seeds 10` hoàn tất 4/4 cell với HARQ off. Chạy lại cùng lệnh nhận 4/4 checkpoint. [pilot.log](logs/pilot.log) · [resume.log](logs/resume.log)
- `M5_v2/.venv/bin/python3 -B M6_screen/aggregate.py --raw M6_screen/pilot --out M6_screen` sinh 8 dòng cell–cửa sổ. Chạy lại với `--manifest` của bốn pilot cũng khớp. Khối lệnh VM qua `bash -n`. [aggregate.log](logs/aggregate.log) · [aggregate_manifest.log](logs/aggregate_manifest.log)
- `M5_v2/.venv/bin/python3 -B -m pytest -q -p no:cacheprovider M6_screen/test_screen.py` PASS 11/11, gồm diff input G1–G6, hai biên cửa sổ, recompute raw, LP fallback trong fixture và checkpoint atomic. Lượt test đầu chọn seed G2 có frame đúng tại biên loại trừ của overlap, nên thất bại ở kiểm cơ chế tạo copy. Test đã đổi sang seed có frame trong overlap. [tests.log](logs/tests.log) · [tests_initial.log](logs/tests_initial.log)
- `M5_v2/.venv/bin/python3 -B -m pytest -q -p no:cacheprovider M5_v2/tests` PASS 28/28. Các lệnh pilot và regression dùng `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1`. [m5_regression.log](logs/m5_regression.log)
- Đối soát độc lập từ raw khớp 1.360 trường kết quả chính và 240 trường trên các cặp cùng số competitor met. Reviewer chạy lại test M6 và đạt 11/11.

## C. Số đo pilot

Mỗi hàng dùng 10 cặp seed 49000–49009. Các phân số là số frame đúng hạn chia số frame trong cửa sổ **mỗi nhánh**. Headroom ghi bằng frame/ca và điểm phần trăm (pp).

| Cell | W (ms) | I1 protected control → cutover | I1 competitor control → cutover | I1 mất frame/ca | Oracle mất frame/ca | Headroom frame/ca; pp |
|---|---:|---:|---:|---:|---:|---:|
| UMi CG, G1 6/3 ms, tải 0,7 / 1 rival | 200 | 129/129 → 129/129 | 130/130 → 130/130 | 0,0 | 0,0 | 0,0; 0,00 |
| UMi CG, G1 6/3 ms | 100 | 69/69 → 69/69 | 69/69 → 69/69 | 0,0 | 0,0 | 0,0; 0,00 |
| n78 SMEC, G2 20 ms, tải 1,1 / 4 rival | 200 | 129/129 → 129/129 | 414/520 → 399/520 | 0,0 | 0,0 | 0,0; 0,00 |
| n78 SMEC, G2 20 ms | 100 | 69/69 → 69/69 | 222/279 → 210/279 | 0,0 | 0,0 | 0,0; 0,00 |
| UMa VR, G3 159 ms, tải 1,1 / 4 rival | 200 | 61/128 → 18/128 | 381/505 → 391/505 | 4,3 | 7,1 | −2,8; −21,88 |
| UMa VR, G3 159 ms | 100 | 33/68 → 4/68 | 199/264 → 200/264 | 2,9 | 4,6 | −1,7; −25,00 |
| UMa VR, G5 I/P 3, tải 1,1 / 4 rival | 200 | 61/128 → 56/128 | 381/505 → 381/505 | 0,5 | 0,5 | 0,0; 0,00 |
| UMa VR, G5 I/P 3 | 100 | 33/68 → 28/68 | 199/264 → 199/264 | 0,5 | 0,5 | 0,0; 0,00 |

Mỗi seed có 12–13 protected frame ở W=200 ms và 6–7 ở W=100 ms trong cả ba cấu hình pilot. Hai cell UMa VR mỗi cell có 8/10 seed đạt tải danh nghĩa. Hai cell còn lại có 10/10. [screen_summary.csv](screen_summary.csv)

Với W=200 ms, 43 frame I1 ở G3 chuyển từ đúng hạn sang miss tại nguồn. Trong G5, 3 frame mới miss ở RAN queue/scheduling và 2 frame miss ngay cả khi UE được cấp toàn bộ cell dưới capacity model nới lỏng. Nhóm thứ hai phản ánh channel lẫn lịch DL/TDD. CSV lưu nguyên nhân theo nhánh, frame mới miss và frame hồi phục cho từng mức. [screen_summary.md](screen_summary.md)

Frontier dùng số competitor met của từng seed và từng nhánh. Pilot có **207/479 điểm MILP tối ưu, 272/479 đạt trần offered với witness và 0/479 LP**. Oracle có PRB liên tục và quyền đổi thứ tự, do đó vẫn là cận trên cho từng nhánh của simulator FIFO/RBG. Khi có LP, báo khoảng cho sai phân bằng witness và cận trên của mỗi nhánh. Calculation của headroom là `I1 mất − oracle mất` theo frame/ca, và `100 × tổng headroom / tổng protected offered` theo pp.

Số cặp có cùng competitor met ở W=200 ms lần lượt là 10/10 (G1), 1/10 (G2), 7/10 (G3) và 10/10 (G5). Với W=100 ms, G3 có 9/10, các cell khác giữ nguyên số cặp. Trên tập con đồng số competitor của G3, headroom là −20/89 frame cửa sổ (−22,47 pp) ở W=200 và −17/61 (−27,87 pp) ở W=100. Giá trị âm cho biết chênh lệch giữa oracle và I1 vốn lớn hơn ở control, trong mô hình đã nới lỏng. Hai cell G1/G5 có kết quả 0 pp ở tất cả cặp với cùng competitor. G2 có 0 pp trên đúng một cặp cùng competitor. [screen_summary.csv](screen_summary.csv)

## D. Tệp và phạm vi kết luận

- Runner và scorer. [screen.py](screen.py) · [aggregate.py](aggregate.py) · [test_screen.py](test_screen.py)
- Cấu hình và chi phí. [manifest.jsonl](manifest.jsonl) · [projection.json](projection.json) · [RUNPLAN.md](RUNPLAN.md)
- Dữ liệu và log. [pilot](pilot/) · [screen_summary.csv](screen_summary.csv) · [screen_summary.md](screen_summary.md) · [logs](logs/)
- Pilot đầu với một E preset mỗi generator được lưu để đối soát. [pilot_initial](pilot_initial/)

Pilot xác nhận quy trình ghép cặp, chấm theo cửa sổ, chấm oracle và resume. Bốn cell định cỡ là dữ liệu khám phá. Full E3 screening, thời gian thực tế trên VM và quy tắc 10 pp cho toàn lưới vẫn chưa được kiểm chứng. RV-M5 đề nghị kiểm lại deadline chung của frame với clock ingress và tập UE lấy trung bình HOL trong EXP-rule trước full E3. Kết quả pilot phản ánh đúng mã M5 hiện tại. Độ phủ sàn competitor và cờ đạt tải nằm trong CSV để đối chiếu trước khi áp dụng ngưỡng. Không có biểu đồ trong deliverable M6. [RV-M5](../RV_M5/codex_last.md)
