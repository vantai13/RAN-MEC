# M5 · Mô hình v2 và pilot trước E3

**Người thực hiện** Codex (job M5, do Claude giao). Tác giả chưa đọc. Claude sửa dòng này lúc 16:08. Triển khai, chạy và kiểm chứng có hỗ trợ Codex theo [brief M5](../briefs/M5_v2.md), ngày 08/12/2026.

## A. Triển khai

Oracle ε-constraint tối đa protected met count tại mỗi sàn competitor, dùng byte còn lại ở t0, deadline trước t1 và logical ID của bản sao. Oracle tổng cell được giữ để đối chiếu v1. Mỗi seed có control cùng kênh, tải nguồn và competitor, tiếp tục replica A và tắt tín hiệu cutover.

I0 gồm RR, PF, MW, M-LWDF và EXP-rule, với timer PDCP. I0+C thêm LEND lịch sử và priority giữ sàn donor. I1 thêm shedding theo PRB cost, EDF và SMEC cập nhật HOL sau grant. I2 dùng PLAN-MPC held/mean, trễ báo hiệu và sai số plan, có đối chứng cùng thuật toán với plan tắt. E thử pacing, gate theo chênh path, dedup và bỏ frame stale với scheduler chọn trên train. Các mức dùng trọng số protected 0,5/1/2.

XR chấm theo toàn bộ logical packet bắt buộc của frame. E3 lưu kết quả packet, utilization và nguyên nhân frame trễ. Hai clock tính từ release hoặc ingress. Ở edge pacing, clock so oracle neo vào ingress chưa pace để giữ deadline. Sensitivity actual_ingress_clock chấm cùng lịch giao theo PDB tính từ ingress thực của từng logical packet và ghi số frame vượt t1. BE CBR tạo tải tại competitor và đứng ngoài mẫu số frame.

Độ lớn G1–G4 và ba cấu hình NR từ M2. G5 dùng I/P của TR 38.838 và các mốc VR2-5 do M4 tính. G6 dùng lưới hold giả định của M4 và drain đường cũ. HARQ-on có một TB pending/UE, K1 mô hình, ACK ở slot UL, thời gian xử lý, retry ưu tiên cùng số PRB và giới hạn retry. Cận HARQ-on giữ slot delivery khả dĩ trên cùng failure trace, nới ràng buộc tài nguyên của các lần phát trước. [FIXES.md](FIXES.md) · [configuration.json](results/delivery/configuration.json)

## B. Chạy và kiểm tra

- Pytest PASS 28/28. Test NR R2 PASS 3/3, khớp 256/256 vector. [pytest_complete.log](results/delivery/pytest_complete.log) · [nr_r2.log](results/delivery/nr_r2.log)
- V1 kiểm 2.196/2.385 B với 24/26 PRB. V2 khớp 672/672 cấu hình FIFO P1, 8.736 bước. V3 có 0/36 lượt vượt cận và 0/33.188 sự kiện serve trước arrival. V4 đạt 360/360 gói trong miền một UE, TBS solo chính xác và deadline không giảm. V5 rival dùng 1.038.800/2.152.080 (48,27%) byte grant so với 4.121.280/8.553.492 (48,18%) của M3. [validation.json](results/delivery/validation.json)
- E1 hoàn tất 120/120 kịch bản trong 110,56 s, 3 worker, 0/7.680 lượt vượt cận. [E1.log](results/delivery/E1.log)
- E2 hoàn tất 320/320 kịch bản trong 845,81 s, 6 worker, 0/144.000 lượt vượt cận. [E2.log](results/delivery/E2.log)
- E2 đã ghi đủ raw trong khoảng 797 s theo timestamp tệp. Sinh bảng lần đầu dừng do trùng trường family. Khôi phục từ nguyên JSONL trong 48,81 s, kiểm đủ tổ hợp trước khi chấm. [E2_resume.log](results/delivery/E2_resume.log)
- Lượt E2 trước sửa gặp HiGHS status 16 trong MPC. Test ép status này kiểm fallback LP có nhãn. Rà soát độc lập M5 tái hiện điểm sai về sàn competitor, slot outage và khả năng phục vụ segment. Các trường hợp đó và G2 dedup có regression test. Đếm raw bằng script riêng khớp bảng met/offered. Kiểm độc lập E1 khớp 3.840/3.840 hàng cutover v1/v2 trên 24 trường đo chung. [FIXES.md](FIXES.md) · [rescore.json](results/delivery/rescore.json)

## C. E1/E2 so với v1

E1 dùng 20 seed 8000–8019 mỗi cấu hình, LTE 50 PRB, MCS 28, HARQ off. Ngoặc vuông là CI bootstrap 95% theo seed từ 2.000 lượt. CSV chứa cả ca burst và bốn tổ hợp artifact.

| Arm, 5 gói/ms, stable | Protected v1 | Protected v2 | Rival v2 |
|---|---:|---:|---:|
| RR, tail=0_fit=0 | 2.427/5.940 (40,86%) [40,35–41,31%] | 2.427/5.940 (40,86%) [40,35–41,31%] | 1.960/1.960 (100,00%) [100,00–100,00%] |
| LEND-fixed-332, tail=0_fit=0 | 5.940/5.940 (100,00%) [100,00–100,00%] | 5.940/5.940 (100,00%) [100,00–100,00%] | 1.960/1.960 (100,00%) [100,00–100,00%] |
| RR, tail=1_fit=1 | 5.940/5.940 (100,00%) [100,00–100,00%] | 5.940/5.940 (100,00%) [100,00–100,00%] | 1.960/1.960 (100,00%) [100,00–100,00%] |
| LEND-fixed-332, tail=1_fit=1 | 5.940/5.940 (100,00%) [100,00–100,00%] | 5.940/5.940 (100,00%) [100,00–100,00%] | 1.960/1.960 (100,00%) [100,00–100,00%] |

Đếm met/offered theo lớp khớp v1 ở 192/192 hàng E1.

E2 dùng 20 train seed 2000–2019 và 20 test seed 8000–8019 mỗi tải. Bảng báo packet cell met/offered của các policy chọn trên train theo cell. Cận tổng dùng MILP, witness kín cận hoặc LP có nhãn.

| Tải | I0 v1 → v2 | I1 v1 → v2 | I2 v1 → v2 | Oracle tổng v1 → v2 |
|---:|---:|---:|---:|---:|
| 0,5 | 5.318/5.318 (100,00%) → 5.318/5.318 (100,00%) | 5.318/5.318 (100,00%) → 5.318/5.318 (100,00%) | 5.318/5.318 (100,00%) → 5.318/5.318 (100,00%) | 5.318/5.318 (100,00%) → 5.318/5.318 (100,00%) |
| 0,6 | 6.151/6.151 (100,00%) → 6.151/6.151 (100,00%) | 6.151/6.151 (100,00%) → 6.151/6.151 (100,00%) | 6.151/6.151 (100,00%) → 6.151/6.151 (100,00%) | 6.151/6.151 (100,00%) → 6.151/6.151 (100,00%) |
| 0,7 | 6.992/6.992 (100,00%) → 6.992/6.992 (100,00%) | 6.992/6.992 (100,00%) → 6.992/6.992 (100,00%) | 6.992/6.992 (100,00%) → 6.992/6.992 (100,00%) | 6.992/6.992 (100,00%) → 6.992/6.992 (100,00%) |
| 0,8 | 7.823/7.823 (100,00%) → 7.823/7.823 (100,00%) | 7.823/7.823 (100,00%) → 7.823/7.823 (100,00%) | 7.823/7.823 (100,00%) → 7.823/7.823 (100,00%) | 7.823/7.823 (100,00%) → 7.823/7.823 (100,00%) |
| 0,9 | 8.661/8.661 (100,00%) → 8.661/8.661 (100,00%) | 8.661/8.661 (100,00%) → 8.661/8.661 (100,00%) | 8.661/8.661 (100,00%) → 8.661/8.661 (100,00%) | 8.661/8.661 (100,00%) → 8.661/8.661 (100,00%) |
| 1,0 | 9.498/9.498 (100,00%) → 9.498/9.498 (100,00%) | 9.498/9.498 (100,00%) → 9.498/9.498 (100,00%) | 9.498/9.498 (100,00%) → 9.498/9.498 (100,00%) | 9.498/9.498 (100,00%) → 9.498/9.498 (100,00%) |
| 1,1 | 8.110/10.329 (78,52%) → 10.268/10.329 (99,41%) | 10.329/10.329 (100,00%) → 10.329/10.329 (100,00%) | 10.329/10.329 (100,00%) → 10.329/10.329 (100,00%) | 10.329/10.329 (100,00%) → 10.329/10.329 (100,00%) |
| 1,2 | 7.585/11.170 (67,91%) → 9.973/11.170 (89,28%) | 10.170/11.170 (91,05%) → 10.434/11.170 (93,41%) | 10.170/11.170 (91,05%) → 10.434/11.170 (93,41%) | 10.640/11.170 (95,26%) → 10.640/11.170 (95,26%) |

| Tải 1,2, test v2 | Policy chọn trên train | Protected | Competitor |
|---|---|---:|---:|
| I0 | EXP-rule-2@1 | 7.174/8.261 (86,84%) [86,74–86,94%] | 2.799/2.909 (96,22%) [95,67–96,80%] |
| I1 | shed-3@2 | 8.261/8.261 (100,00%) [100,00–100,00%] | 2.173/2.909 (74,70%) [74,54–74,85%] |
| I2 | shed-3@2 | 8.261/8.261 (100,00%) [100,00–100,00%] | 2.173/2.909 (74,70%) [74,54–74,85%] |

Ở tải 1,2 với I1 và competitor đúng hạn 100%, có 20/20 cặp đạt cùng share. Chênh gap của oracle mô hình là 1,29 điểm phần trăm. Khoảng cho sai phân với lịch RBG là [-1,49, 4,53] điểm.

LEND luật lịch sử chuyển RBG trong 0/17.280 lượt cutover. Biến thể sàn 50% chuyển trong 13.800/17.280 lượt, tổng 520.840 RBG. Số grant thay đổi là kiểm chứng cơ chế. Lợi ích tại cùng competitor share cần đọc ở frontier. [E2_matched.json](results/delivery/E2_matched.json) · [E2_headroom.json](results/delivery/E2_headroom.json)

## D. Pilot E3 và dữ liệu

Pilot hoàn tất 4/4 cell, dùng train seed 38000 và test seed 39000. Mỗi seed có cutover/control. Số met/offered dưới đây là best I1 chọn trên pilot train tại sàn 0, đo trên một test seed.

| Pilot | CPU-s | Protected cutover / control | Competitor cutover / control |
|---|---:|---|---|
| [n78_smec_tdd_cg_g2_g4 G2](results/delivery/e3_pilot/n78_smec_tdd_cg_g2_g4_G2_3d8d1a00a72c5422.json), release, HARQ off | 175,38 | 10/10 (100,00%) / 10/10 (100,00%) | 22/38 (57,89%) / 22/38 (57,89%) |
| [urban_macro_vr_g3 G5](results/delivery/e3_pilot/urban_macro_vr_g3_G5_f46ba36f99cfa86f.json), arrival, HARQ off | 309,79 | 9/10 (90,00%) / 10/10 (100,00%) | 7/38 (18,42%) / 7/38 (18,42%) |
| [urban_macro_vr_g3 G6](results/delivery/e3_pilot/urban_macro_vr_g3_G6_da26fdfeadc4900c.json), arrival, HARQ on | 283,68 | 7/10 (70,00%) / 7/10 (70,00%) | 10/38 (26,32%) / 10/38 (26,32%) |
| [urban_micro_cg_g1 G1](results/delivery/e3_pilot/urban_micro_cg_g1_G1_e9b6290948be992f.json), release, HARQ off | 68,43 | 10/10 (100,00%) / 10/10 (100,00%) | 0/9 (0,00%) / 0/9 (0,00%) |

Pilot có 4.380 lượt policy–episode, 0 lượt vượt cận ở đúng competitor count. Một seed test/cell dùng kiểm đường chạy và thời gian. Chạy lại pilot nhận 4/4 checkpoint. Manifest kiểm tám shard có hợp đúng toàn bộ cell và giao rỗng. [E3_resume.log](results/delivery/E3_resume.log)

Manifest có 12.132 cell. Dự toán 44.847.472 CPU-s, khoảng 432,6 giờ trên 32 vCPU ở hiệu suất giả định 90%. [RUNPLAN.md](RUNPLAN.md) · [E3_projection.json](results/delivery/E3_projection.json)

- Source chính. [sim.py](p3m/sim.py) · [oracle.py](p3m/oracle.py) · [e3.py](runs/e3.py) · [e3_config.py](runs/e3_config.py)
- Raw và CSV. [E1_episodes.jsonl](results/delivery/E1_episodes.jsonl) · [E1_summary.csv](results/delivery/E1_summary.csv) · [E1_frontier.csv](results/delivery/E1_frontier.csv) · [E2_episodes.jsonl](results/delivery/E2_episodes.jsonl) · [E2_summary.csv](results/delivery/E2_summary.csv) · [E2_frontier.csv](results/delivery/E2_frontier.csv)
- Cấu hình và đối soát. [configuration.json](results/delivery/configuration.json) · [rescore.json](results/delivery/rescore.json)

## E. Kết luận

E1 kiểm lại hiệu ứng artifact trong LTE fixed-MCS. E2 đo scheduler theo mức thông tin trên traffic LTE cũ. Headroom matched dạng điểm yêu cầu các test pair đạt cùng competitor share và oracle mô hình giải bằng MILP hoặc có witness kín cận. Khoảng lịch RBG vẫn có thể rộng vì cận PRB liên tục, quyền sắp lại và HARQ được nới. Full E3 và ngưỡng 10 điểm phần trăm chưa được kiểm chứng.

Các lệnh đã dùng từ thư mục M5.

```bash
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 .venv/bin/python3 -m pytest -q -p no:cacheprovider
.venv/bin/python3 ../../2026-12-08_ranmec_lever/R2_weakchannel/code/test_nr.py
timeout 1190 .venv/bin/python3 -m runs.experiments E1 --workers 3 --folder results/delivery
timeout 1190 .venv/bin/python3 -m runs.experiments E2 --workers 6 --folder results/delivery
timeout 1190 .venv/bin/python3 -m runs.e3 pilot --workers 4 --out results/delivery/e3_pilot
.venv/bin/python3 -m runs.experiments E2 --workers 6 --folder results/delivery --summarize-existing --simulation-elapsed 797
.venv/bin/python3 -m runs.report --folder results/delivery
```

Một lệnh tái lập tests, E1/E2, pilot và báo cáo.

```bash
bash regenerate.sh results/regenerated
```
