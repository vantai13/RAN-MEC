# M1 · Mô hình slot RAN–MEC

**Người thực hiện** Codex (job M1, 08/12/2026, theo `briefs/M1_model.md` do Claude soạn). Tác giả chưa đọc. Dòng này do Claude sửa lúc 15:31 vì bản gốc ghi nhầm tác giả là người thực hiện.

E1/E2 có **0/14,720** lượt policy–episode vượt cận oracle. E2 có khoảng cách cell lớn nhất **4.21 điểm phần trăm** ở tải danh định **1.2**. I2 và I1 cùng cell met share tại 8/8 mức tải. Ở mức tải có gap cell lớn nhất, cận headroom protected tại sàn rival I1 là 5.69 điểm phần trăm. Kết quả áp dụng cho traffic LTE cũ và MCS cố định.

Ở E1 rate 5 gói/ms, rival ổn định, fixed 332 nâng protected từ 2427/5940 (40.86%) lên 5940/5940 (100.00%) với stock RR. Sau khi bật cả RBG cuối và xét buffer, RR đạt 5940/5940 (100.00%) và fixed 332 đạt 5940/5940 (100.00%). Rival đúng hạn 1960/1960 (100.00%) trong RR đã sửa.

## Cấu trúc và giả định áp dụng

| Tệp | Phần mô hình |
|---|---|
| p3m/radio.py, lte_tbs.py, nr.py | LTE FDD, NR TDD và sizing theo PRB thật. Bản TBS NR dùng lại nguyên văn từ R2. |
| p3m/config.py, channel.py, traffic.py | Bảng nguồn và fallback, fixed/trace/stochastic, old/XR/CBR/FTP/full-buffer, G0–G4 và pacing. |
| p3m/sim.py, policies.py | FIFO phân đoạn, RBG, drop, HARQ, controller feedback, các scheduler và PLAN-MPC. |
| p3m/oracle.py, metrics.py | HiGHS MILP/LP, cận trên cell, điểm theo lớp, compliance, padding, drop và Jain. |
| tests/, runs/ | V1–V5, kiểm cơ chế, runner, đối soát và sinh báo cáo. |

- **LTE.** Assumption wideband, một codeword, MCS 28 và HARQ tắt trong E1/E2. UDP 500 B được biểu diễn bằng RLC SDU 530 B. Clock dưới ms được quy về biên kế tiếp và deadline là release đã quy đổi cộng budget trừ một slot. G0 dùng chung một slot cho hai path. E1/E2 chấm theo arrival [320,369), chạy tới trước slot 416, cùng incumbent warm-up cho mọi arm, với stock trong E1 và RR đã sửa trong E2. V5 thêm cách chấm theo release v07. Queue hữu hạn theo native, gói drop là miss.
- **RBG và lending.** Stock RR chia nguyên RBG theo UE có data. Biến thể tail cấp nhóm lẻ cho protected theo patch khi phần lẻ còn dư. RR sửa chia theo nhóm tới khi đủ TBS cho queue. LEND giữ một nhóm đầy cho donor và TBS đủ cho queue cộng 16 B. LEND-fixed dùng queue guard như study.py. Cổng receiver dùng deadline và phản hồi từ đầu slot, expiry làm fallback. G0 V5 cô lập stock RR và lending, bỏ admission/gate spare riêng của native v07.
- **Thông tin.** I0 chỉ thấy queue bytes và rate hiện tại. I1 thêm deadline trong RLC. EDF sắp các đầu FIFO và dùng rate làm tie-break. EDF-drop so số byte còn lại với cell capacity hiện tại cộng cận capacity cực đại ở các slot tương lai theo mask công khai. SMEC dùng epsilon trong mẫu số theo mã gốc, chuyển UL request sang đầu FIFO DL, dùng remaining budget thật, giữ thứ tự gói vi phạm và PF cho BE. Mô hình bỏ SR, phép suy ra deadline UL và chu kỳ telemetry của SMEC. PF dùng fairness exponent 2, hằng số suy giảm 99.4992 ms ở LTE từ M2:scheduler.model_pf_fairness_exponent,model_pf_update_alpha. Controller LEND dùng tín hiệu ngoài thông tin I0 và xuất hiện trong frontier.
- **MPC và oracle.** MPC giữ MCS hiện tại và chỉ đọc arrival protected đã công bố sau cutover. MILP/LP lập kế hoạch byte. Chính sách chiếu mục tiêu byte thành nhóm PRB khả thi, vẫn phục vụ FIFO và điền cơ hội còn dư bằng EDF. Cận oracle có state warm-up chung, PRB liên tục, max TBS/PRB và quyền sắp lại gói, với tối đa một reward cho các bản sao. Khi dùng LP, lấy phần nguyên xuống cho số đếm. Cận protected tại sàn rival bằng cận cell trừ rival met ở sàn, giới hạn bởi số offered protected.
- **NR.** M2 cung cấp TDD, bảng CQI/MCS, hình học UMa/UMi, phân bố frame và jitter XR, cùng độ lớn có nhãn nguồn hoặc assumption. Tiến trình kênh là wideband, LOS/NLOS theo ca, shadowing tương quan và AR(1) khớp Doppler tại lag 1. G1 đổi path, G2 bicast và chấm một gói logical, G3 bỏ frame hết hạn ở edge và giữ miss trong cohort, G4 giữ frame đã sinh rồi xả. Pacing đổi giờ phát vào path, giữ deadline và lấy cùng cohort theo arrival chưa pace. E3 giữ XR profile, thêm CBR vào rival để tăng tải khi khả thi. Thông số thực dùng và nhãn assumption nằm trong benchmark.json.
- **Giản lược.** Slot loop bỏ thời gian DCI, header RLC biến thiên, PHY/HARQ chi tiết và sub-slot timing. HARQ tùy chọn dùng một TB pending mỗi UE, retry ưu tiên cùng số PRB khi đủ tải cho payload. Padding là grant trừ payload lên sóng. Jain tính theo byte nhận ở các UE. Compliance là tối đa 5% protected miss. Báo cáo E1/E2 không suy ra hiệu quả trong triển khai RF.

## Kiểm chứng V1–V5

| Mục | Số đo |
|---|---|
| V1 | PASS. I_TBS 26 cho 2,196 B ở 24 PRB và 2,385 B ở 26 PRB. Khớp 256/256 vector NR và chạy lại test NR gốc. |
| V2 | PASS. FIFO recursion và late count khớp 672/672 cấu hình P1, 8,736 bước, 572/15,120 gói trễ. |
| V3 | PASS. 0/36 lượt vượt cận, 0/33,473 sự kiện serve trước arrival, 16,776 slot qua kiểm capacity. |
| V4 | PASS với các batch khả thi theo TBS và có thứ tự deadline FIFO, 360/360 gói đúng hạn qua 30 ca. Dạng tổng quát trong v1 có hai phản ví dụ. Khi thứ tự deadline đảo, EDF FIFO 1/2, oracle 2/2. Với gói 4,588 B và TBS chính xác 4,587 B/slot, EDF 0/1, cận PRB tuyến tính 1/1. |
| V5 | PASS về dấu hiệu định tính. Stock dùng 1,038,800/2,152,080 B grant rival (48.27%), M3 4,121,280/8,553,492 B (48.18%). Khi lô inherited cuối có gói trễ, receiver mở ở expiry trong 4/4 ca. Lần mượn thực đầu trùng expiry trong 20/20 ca G0, M3 có 18/18. Fixed 332 và 340 đạt protected và rival ≥ receiver trong 20/20 và 20/20 ca. |

V5 đối chiếu M3_ns3ref/reference.json. Số M3 ở 120 m, rate 5, stable, prefill 2 có ba lượt mỗi kênh. Bảng dùng cửa sổ release native cho protected và báo khoảng min–max số miss mỗi ca. Native incumbent gồm spare, gate và admission. Native fixed 340, receiver, expiry dùng cap 4 RBG, model V5 dùng cap 3. MCS động, HARQ, jitter và clock native cũng khác. Trong các ca mượn thực được đối chiếu, lô inherited cuối trễ trong 4/20 ca G0 và 14/18 ca native. Phạm vi tái lập là dấu và thứ tự hiệu ứng, với sai khác định lượng còn lại.

| Arm model | G0 met/offered | G0 compliant | G0 trễ/ca | EPA trễ/ca | EVA trễ/ca |
|---|---:|---:|---:|---:|---:|
| stock | 1,767/5,280 | 0/20 | 171–180 / 264 | 184–188 / 264 | 185–188 / 264 |
| fixed332 | 5,280/5,280 | 20/20 | 0–0 / 264 | 7–7 / 264 | 7–7 / 264 |
| fixed340 | 5,002/5,280 | 8/20 | 9–20 / 264 | 7–7 / 264 | 7–7 / 264 |
| receiver | 1,911/5,280 | 0/20 | 157–179 / 264 | 88–97 / 264 | 94–97 / 264 |
| expiry | 1,911/5,280 | 0/20 | 157–179 / 264 | 88–97 / 264 | 94–97 / 264 |

## E1 · Hai artifact của stock RR

Mỗi hàng dùng 20 seed ghép cặp. tail=1 cấp RBG cuối và fit=1 xét buffer. Bảng dùng RR và fixed 332. CSV ghi cả các mốc lending, receiver, expiry, CI và frontier.

| Rate gói/ms | Rival | Cấp cuối, xét buffer | RR protected | RR rival | Fixed 332 protected | Fixed 332 rival | Oracle cell |
|---:|---|---|---:|---:|---:|---:|---:|
| 3 | stable | tail=0_fit=0 | 4020/4020 (100.00%) | 1960/1960 (100.00%) | 4020/4020 (100.00%) | 1960/1960 (100.00%) | 5980/5980 (100.00%) |
| 3 | stable | tail=0_fit=1 | 4020/4020 (100.00%) | 1960/1960 (100.00%) | 4020/4020 (100.00%) | 1960/1960 (100.00%) | 5980/5980 (100.00%) |
| 3 | stable | tail=1_fit=0 | 4020/4020 (100.00%) | 1960/1960 (100.00%) | 4020/4020 (100.00%) | 1960/1960 (100.00%) | 5980/5980 (100.00%) |
| 3 | stable | tail=1_fit=1 | 4020/4020 (100.00%) | 1960/1960 (100.00%) | 4020/4020 (100.00%) | 1960/1960 (100.00%) | 5980/5980 (100.00%) |
| 3 | burst | tail=0_fit=0 | 4020/4020 (100.00%) | 1662/5380 (30.89%) | 4020/4020 (100.00%) | 1662/5380 (30.89%) | 8400/9400 (89.36%) |
| 3 | burst | tail=0_fit=1 | 4020/4020 (100.00%) | 1869/5380 (34.74%) | 4020/4020 (100.00%) | 1869/5380 (34.74%) | 8400/9400 (89.36%) |
| 3 | burst | tail=1_fit=0 | 4020/4020 (100.00%) | 1663/5380 (30.91%) | 4020/4020 (100.00%) | 1663/5380 (30.91%) | 8400/9400 (89.36%) |
| 3 | burst | tail=1_fit=1 | 4020/4020 (100.00%) | 2047/5380 (38.05%) | 4020/4020 (100.00%) | 2047/5380 (38.05%) | 8400/9400 (89.36%) |
| 4 | stable | tail=0_fit=0 | 3620/4980 (72.69%) | 1960/1960 (100.00%) | 4980/4980 (100.00%) | 1960/1960 (100.00%) | 6940/6940 (100.00%) |
| 4 | stable | tail=0_fit=1 | 4980/4980 (100.00%) | 1960/1960 (100.00%) | 4980/4980 (100.00%) | 1960/1960 (100.00%) | 6940/6940 (100.00%) |
| 4 | stable | tail=1_fit=0 | 4980/4980 (100.00%) | 1960/1960 (100.00%) | 4980/4980 (100.00%) | 1960/1960 (100.00%) | 6940/6940 (100.00%) |
| 4 | stable | tail=1_fit=1 | 4980/4980 (100.00%) | 1960/1960 (100.00%) | 4980/4980 (100.00%) | 1960/1960 (100.00%) | 6940/6940 (100.00%) |
| 4 | burst | tail=0_fit=0 | 3620/4980 (72.69%) | 1662/5380 (30.89%) | 3702/4980 (74.34%) | 1662/5380 (30.89%) | 8960/10360 (86.49%) |
| 4 | burst | tail=0_fit=1 | 4980/4980 (100.00%) | 1662/5380 (30.89%) | 4980/4980 (100.00%) | 1662/5380 (30.89%) | 8960/10360 (86.49%) |
| 4 | burst | tail=1_fit=0 | 4980/4980 (100.00%) | 1662/5380 (30.89%) | 4980/4980 (100.00%) | 1662/5380 (30.89%) | 8960/10360 (86.49%) |
| 4 | burst | tail=1_fit=1 | 4980/4980 (100.00%) | 1786/5380 (33.20%) | 4980/4980 (100.00%) | 1786/5380 (33.20%) | 8960/10360 (86.49%) |
| 5 | stable | tail=0_fit=0 | 2427/5940 (40.86%) | 1960/1960 (100.00%) | 5940/5940 (100.00%) | 1960/1960 (100.00%) | 7900/7900 (100.00%) |
| 5 | stable | tail=0_fit=1 | 5940/5940 (100.00%) | 1960/1960 (100.00%) | 5940/5940 (100.00%) | 1960/1960 (100.00%) | 7900/7900 (100.00%) |
| 5 | stable | tail=1_fit=0 | 2900/5940 (48.82%) | 1960/1960 (100.00%) | 5940/5940 (100.00%) | 1960/1960 (100.00%) | 7900/7900 (100.00%) |
| 5 | stable | tail=1_fit=1 | 5940/5940 (100.00%) | 1960/1960 (100.00%) | 5940/5940 (100.00%) | 1960/1960 (100.00%) | 7900/7900 (100.00%) |
| 5 | burst | tail=0_fit=0 | 2427/5940 (40.86%) | 1662/5380 (30.89%) | 2431/5940 (40.93%) | 1662/5380 (30.89%) | 9518/11320 (84.08%) |
| 5 | burst | tail=0_fit=1 | 4435/5940 (74.66%) | 1662/5380 (30.89%) | 4435/5940 (74.66%) | 1662/5380 (30.89%) | 9518/11320 (84.08%) |
| 5 | burst | tail=1_fit=0 | 2900/5940 (48.82%) | 1662/5380 (30.89%) | 2907/5940 (48.94%) | 1662/5380 (30.89%) | 9518/11320 (84.08%) |
| 5 | burst | tail=1_fit=1 | 5750/5940 (96.80%) | 1762/5380 (32.75%) | 5750/5940 (96.80%) | 1762/5380 (32.75%) | 9518/11320 (84.08%) |

## E2 · Tải LTE và mức thông tin

Tải danh định là tổng rate CBR với tỷ lệ protected:rival 5:2 chia TBS solo 50 PRB, trước burst cộng thêm. Dùng 20 seed train 2000–2019 và 20 seed test 8000–8019 mỗi tải. Mỗi họ có knob thử ba cấu hình. Chọn trên train theo cell met share, sau đó theo rival, protected và tên policy khi đồng hạng. Từng mức thông tin có thể dùng lại policy chọn ở mức trước. Bảng dưới báo gói cell đúng hạn và chênh điểm phần trăm. Sàn rival I1 dùng số met trên test.

| Tải | I0 | I1 | I2 | Cận oracle / offered | I1−I0 | I2−I1 | Oracle−I2 | Cận protected tại sàn rival / protected I1 |
|---:|---|---|---|---:|---:|---:|---:|---:|
| 0.5 | 100.00% · RR | 100.00% · SMEC | 100.00% · SMEC | 5318/5318 (100.00%) | 0.00 | 0.00 | 0.00 | 100.00% / 100.00% |
| 0.6 | 100.00% · RR | 100.00% · SMEC | 100.00% · SMEC | 6151/6151 (100.00%) | 0.00 | 0.00 | 0.00 | 100.00% / 100.00% |
| 0.7 | 100.00% · RR | 100.00% · SMEC | 100.00% · SMEC | 6992/6992 (100.00%) | 0.00 | 0.00 | 0.00 | 100.00% / 100.00% |
| 0.8 | 100.00% · RR | 100.00% · SMEC | 100.00% · SMEC | 7823/7823 (100.00%) | 0.00 | 0.00 | 0.00 | 100.00% / 100.00% |
| 0.9 | 100.00% · RR | 100.00% · SMEC | 100.00% · SMEC | 8661/8661 (100.00%) | 0.00 | 0.00 | 0.00 | 100.00% / 100.00% |
| 1.0 | 100.00% · RR | 100.00% · SMEC | 100.00% · SMEC | 9498/9498 (100.00%) | 0.00 | 0.00 | 0.00 | 100.00% / 100.00% |
| 1.1 | 78.52% · MW | 100.00% · PLAN-MPC-no-plan-16-8 | 100.00% · PLAN-MPC-no-plan-16-8 | 10329/10329 (100.00%) | 21.48 | 0.00 | 0.00 | 100.00% / 100.00% |
| 1.2 | 67.91% · MW | 91.05% · EDF-drop-530 | 91.05% · EDF-drop-530 | 10640/11170 (95.26%) | 23.14 | 0.00 | 4.21 | 94.99% / 89.30% |

Mỗi ô dưới ghi met/offered, tỷ lệ và CI percentile 95% từ 2,000 bootstrap draws theo seed. Điểm là tổng met chia tổng offered. CI phản ánh seed workload. Độ lỏng oracle và sai số mô hình nằm ngoài CI. E2_tuned.csv có toàn bộ các lát tải và E2_summary.csv có cả những biến thể không được chốt.

| Tải | Policy chốt trên train | Protected | Rival | Cell |
|---:|---|---:|---:|---:|
| 0.5 | RR | 4106/4106 (100.00%) [100.00, 100.00] | 1212/1212 (100.00%) [100.00, 100.00] | 5318/5318 (100.00%) [100.00, 100.00] |
| 0.5 | MW | 4106/4106 (100.00%) [100.00, 100.00] | 1212/1212 (100.00%) [100.00, 100.00] | 5318/5318 (100.00%) [100.00, 100.00] |
| 0.5 | EDF | 4106/4106 (100.00%) [100.00, 100.00] | 1212/1212 (100.00%) [100.00, 100.00] | 5318/5318 (100.00%) [100.00, 100.00] |
| 0.5 | SMEC | 4106/4106 (100.00%) [100.00, 100.00] | 1212/1212 (100.00%) [100.00, 100.00] | 5318/5318 (100.00%) [100.00, 100.00] |
| 0.5 | PF-default | 4106/4106 (100.00%) [100.00, 100.00] | 1212/1212 (100.00%) [100.00, 100.00] | 5318/5318 (100.00%) [100.00, 100.00] |
| 0.5 | EDF-drop-530 | 4106/4106 (100.00%) [100.00, 100.00] | 1212/1212 (100.00%) [100.00, 100.00] | 5318/5318 (100.00%) [100.00, 100.00] |
| 0.5 | PLAN-MPC-8-4 | 4106/4106 (100.00%) [100.00, 100.00] | 1212/1212 (100.00%) [100.00, 100.00] | 5318/5318 (100.00%) [100.00, 100.00] |
| 0.5 | PLAN-MPC-no-plan-8-4 | 4106/4106 (100.00%) [100.00, 100.00] | 1212/1212 (100.00%) [100.00, 100.00] | 5318/5318 (100.00%) [100.00, 100.00] |
| 0.5 | LEND-RR-fixed--4 | 4106/4106 (100.00%) [100.00, 100.00] | 1212/1212 (100.00%) [100.00, 100.00] | 5318/5318 (100.00%) [100.00, 100.00] |
| 0.5 | LEND-RR-receiver-3 | 4106/4106 (100.00%) [100.00, 100.00] | 1212/1212 (100.00%) [100.00, 100.00] | 5318/5318 (100.00%) [100.00, 100.00] |
| 0.5 | LEND-RR-expiry-3 | 4106/4106 (100.00%) [100.00, 100.00] | 1212/1212 (100.00%) [100.00, 100.00] | 5318/5318 (100.00%) [100.00, 100.00] |
| 0.5 | LEND-PF-fixed--4 | 4106/4106 (100.00%) [100.00, 100.00] | 1212/1212 (100.00%) [100.00, 100.00] | 5318/5318 (100.00%) [100.00, 100.00] |
| 0.5 | LEND-PF-receiver-3 | 4106/4106 (100.00%) [100.00, 100.00] | 1212/1212 (100.00%) [100.00, 100.00] | 5318/5318 (100.00%) [100.00, 100.00] |
| 0.5 | LEND-PF-expiry-3 | 4106/4106 (100.00%) [100.00, 100.00] | 1212/1212 (100.00%) [100.00, 100.00] | 5318/5318 (100.00%) [100.00, 100.00] |
| 0.9 | RR | 6481/6481 (100.00%) [100.00, 100.00] | 2180/2180 (100.00%) [100.00, 100.00] | 8661/8661 (100.00%) [100.00, 100.00] |
| 0.9 | MW | 6481/6481 (100.00%) [100.00, 100.00] | 2180/2180 (100.00%) [100.00, 100.00] | 8661/8661 (100.00%) [100.00, 100.00] |
| 0.9 | EDF | 6481/6481 (100.00%) [100.00, 100.00] | 2180/2180 (100.00%) [100.00, 100.00] | 8661/8661 (100.00%) [100.00, 100.00] |
| 0.9 | SMEC | 6481/6481 (100.00%) [100.00, 100.00] | 2180/2180 (100.00%) [100.00, 100.00] | 8661/8661 (100.00%) [100.00, 100.00] |
| 0.9 | PF-default | 6481/6481 (100.00%) [100.00, 100.00] | 2180/2180 (100.00%) [100.00, 100.00] | 8661/8661 (100.00%) [100.00, 100.00] |
| 0.9 | EDF-drop-530 | 6481/6481 (100.00%) [100.00, 100.00] | 2180/2180 (100.00%) [100.00, 100.00] | 8661/8661 (100.00%) [100.00, 100.00] |
| 0.9 | PLAN-MPC-8-4 | 6481/6481 (100.00%) [100.00, 100.00] | 2180/2180 (100.00%) [100.00, 100.00] | 8661/8661 (100.00%) [100.00, 100.00] |
| 0.9 | PLAN-MPC-no-plan-8-4 | 6481/6481 (100.00%) [100.00, 100.00] | 2180/2180 (100.00%) [100.00, 100.00] | 8661/8661 (100.00%) [100.00, 100.00] |
| 0.9 | LEND-RR-fixed--4 | 6481/6481 (100.00%) [100.00, 100.00] | 2180/2180 (100.00%) [100.00, 100.00] | 8661/8661 (100.00%) [100.00, 100.00] |
| 0.9 | LEND-RR-receiver-3 | 6481/6481 (100.00%) [100.00, 100.00] | 2180/2180 (100.00%) [100.00, 100.00] | 8661/8661 (100.00%) [100.00, 100.00] |
| 0.9 | LEND-RR-expiry-3 | 6481/6481 (100.00%) [100.00, 100.00] | 2180/2180 (100.00%) [100.00, 100.00] | 8661/8661 (100.00%) [100.00, 100.00] |
| 0.9 | LEND-PF-fixed--4 | 6481/6481 (100.00%) [100.00, 100.00] | 2180/2180 (100.00%) [100.00, 100.00] | 8661/8661 (100.00%) [100.00, 100.00] |
| 0.9 | LEND-PF-receiver-3 | 6481/6481 (100.00%) [100.00, 100.00] | 2180/2180 (100.00%) [100.00, 100.00] | 8661/8661 (100.00%) [100.00, 100.00] |
| 0.9 | LEND-PF-expiry-3 | 6481/6481 (100.00%) [100.00, 100.00] | 2180/2180 (100.00%) [100.00, 100.00] | 8661/8661 (100.00%) [100.00, 100.00] |
| 1.2 | RR | 3347/8261 (40.52%) [40.10, 40.87] | 2909/2909 (100.00%) [100.00, 100.00] | 6256/11170 (56.01%) [55.70, 56.27] |
| 1.2 | MW | 7117/8261 (86.15%) [86.09, 86.20] | 468/2909 (16.09%) [15.16, 16.82] | 7585/11170 (67.91%) [67.65, 68.11] |
| 1.2 | EDF | 5112/8261 (61.88%) [61.30, 62.42] | 1865/2909 (64.11%) [63.38, 64.89] | 6977/11170 (62.46%) [62.16, 62.75] |
| 1.2 | SMEC | 5112/8261 (61.88%) [61.30, 62.42] | 1865/2909 (64.11%) [63.38, 64.89] | 6977/11170 (62.46%) [62.16, 62.75] |
| 1.2 | PF-default | 3347/8261 (40.52%) [40.10, 40.87] | 2909/2909 (100.00%) [100.00, 100.00] | 6256/11170 (56.01%) [55.70, 56.27] |
| 1.2 | EDF-drop-530 | 7377/8261 (89.30%) [89.18, 89.44] | 2793/2909 (96.01%) [95.50, 96.49] | 10170/11170 (91.05%) [90.99, 91.10] |
| 1.2 | PLAN-MPC-16-8 | 5895/8261 (71.36%) [68.84, 73.94] | 1506/2909 (51.77%) [48.64, 55.19] | 7401/11170 (66.26%) [65.01, 67.64] |
| 1.2 | PLAN-MPC-no-plan-12-4 | 5454/8261 (66.02%) [65.52, 66.57] | 1794/2909 (61.67%) [58.65, 64.79] | 7248/11170 (64.89%) [64.33, 65.49] |
| 1.2 | LEND-RR-fixed--4 | 3347/8261 (40.52%) [40.10, 40.87] | 2909/2909 (100.00%) [100.00, 100.00] | 6256/11170 (56.01%) [55.70, 56.27] |
| 1.2 | LEND-RR-receiver-3 | 3347/8261 (40.52%) [40.10, 40.87] | 2909/2909 (100.00%) [100.00, 100.00] | 6256/11170 (56.01%) [55.70, 56.27] |
| 1.2 | LEND-RR-expiry-3 | 3347/8261 (40.52%) [40.10, 40.87] | 2909/2909 (100.00%) [100.00, 100.00] | 6256/11170 (56.01%) [55.70, 56.27] |
| 1.2 | LEND-PF-fixed--4 | 3347/8261 (40.52%) [40.10, 40.87] | 2909/2909 (100.00%) [100.00, 100.00] | 6256/11170 (56.01%) [55.70, 56.27] |
| 1.2 | LEND-PF-receiver-3 | 3347/8261 (40.52%) [40.10, 40.87] | 2909/2909 (100.00%) [100.00, 100.00] | 6256/11170 (56.01%) [55.70, 56.27] |
| 1.2 | LEND-PF-expiry-3 | 3347/8261 (40.52%) [40.10, 40.87] | 2909/2909 (100.00%) [100.00, 100.00] | 6256/11170 (56.01%) [55.70, 56.27] |

E1 giải MILP tối ưu 20/120 ca, E2 40/320 ca. Các ca còn lại dùng cận LP. Hai lượt có 6,123,520 kiểm tra slot, thời gian 22.88 s và 138.19 s với 4 worker.

## Đối chứng thông báo release

Mỗi cặp giữ nguyên horizon, period và thuật toán. I1 đối chứng dùng cùng bộ giải với queue hiện tại và MCS giữ nguyên. Bảng báo khoảng thay đổi số gói đúng hạn của các cặp khi bật thông báo, trên cùng gói offered và cùng seed test. Cột cuối đếm cặp cho cell met tăng.

| Tải | Δ protected | Δ rival | Δ cell | Cặp cell tăng |
|---:|---:|---:|---:|---:|
| 0.5 | +0 đến +0 | +0 đến +0 | +0 đến +0 | 0/3 |
| 0.6 | +0 đến +0 | +0 đến +0 | +0 đến +0 | 0/3 |
| 0.7 | +0 đến +0 | +0 đến +0 | +0 đến +0 | 0/3 |
| 0.8 | +0 đến +0 | +0 đến +0 | +0 đến +0 | 0/3 |
| 0.9 | +0 đến +0 | +0 đến +0 | +0 đến +0 | 0/3 |
| 1.0 | +0 đến +0 | +0 đến +0 | +0 đến +0 | 0/3 |
| 1.1 | -2 đến +0 | -23 đến -4 | -23 đến -4 | 0/3 |
| 1.2 | +268 đến +435 | -254 đến -99 | +115 đến +214 | 3/3 |

## Benchmark và phạm vi kết luận

Một oracle LTE (MILP) có 3,588 cạnh gói–slot, 0.0761 CPU-s và cận 299 gói. Bốn pilot NR đo chi phí chạy đủ 34 arm mỗi ca, dùng một cấu hình cell NR chung để dự toán.

| Pilot | UE rival | Tải | Gói cell offered | Oracle | CPU-s |
|---|---:|---:|---:|---|---:|
| umi G1 | 1 | 0.5 | 2,996 | LP | 13.598 |
| umi G2 | 4 | 1.2 | 7,877 | LP | 39.111 |
| uma G3 | 4 | 1.2 | 7,877 | LP | 34.574 |
| uma G4 | 2 | 0.9 | 5,928 | LP | 7.232 |

Projection E3 có 5,120 ca. Từ min/max pilot, chi phí 37,029–200,247 CPU-s, point estimate 120,978 CPU-s. Ở bốn worker và hiệu suất 90% (assumption), point estimate 560.1 phút. Toàn bộ E3 chưa chạy. Ngưỡng headroom protected 10 điểm của các regime NR chưa được kiểm.

## Tái lập và tệp kết quả

Từ M1_model, chạy một lệnh sau với Python 3.14. Thời gian đo sẽ thay đổi theo máy. Dữ liệu P1, fixture NR R2 và bản M2/M3 được định danh bằng SHA-256 trong input_hashes.json. Đối soát từ JSONL kiểm lại met/offered, compliance, cận cell, cặp thông báo và sàn rival trên test. Lượt đọc độc lập kiểm lại thêm CI bootstrap và hai phản ví dụ V4.

~~~bash
bash regenerate.sh results/reproduction
~~~

- E1 [E1_episodes.jsonl](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_math/M1_model/results/final/E1_episodes.jsonl) · [E1_summary.csv](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_math/M1_model/results/final/E1_summary.csv) · [E1_frontier.csv](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_math/M1_model/results/final/E1_frontier.csv) · [E1.log](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_math/M1_model/results/final/E1.log).
- E2 [E2_episodes.jsonl](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_math/M1_model/results/final/E2_episodes.jsonl) · [E2_summary.csv](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_math/M1_model/results/final/E2_summary.csv) · [E2_tuned.csv](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_math/M1_model/results/final/E2_tuned.csv) · [E2_frontier.csv](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_math/M1_model/results/final/E2_frontier.csv) · [E2_headroom.json](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_math/M1_model/results/final/E2_headroom.json) · [E2_announcement.csv](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_math/M1_model/results/final/E2_announcement.csv) · [E2.log](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_math/M1_model/results/final/E2.log).
- Kiểm chứng [validation.json](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_math/M1_model/results/final/validation.json) · [rescore.json](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_math/M1_model/results/final/rescore.json) · [pytest.log](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_math/M1_model/results/final/pytest.log) · [nr_r2.log](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_math/M1_model/results/final/nr_r2.log) · [input_hashes.json](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_math/M1_model/results/final/input_hashes.json) · [configuration.json](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_math/M1_model/results/final/configuration.json).
- Benchmark [benchmark.json](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_math/M1_model/results/final/benchmark.json) · [benchmark.log](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_math/M1_model/results/final/benchmark.log).
- Cấu hình và nhật ký [p3m/config.py](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_math/M1_model/p3m/config.py) · [LOG.md](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_math/M1_model/LOG.md) · [RUNPLAN.md](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_math/M1_model/RUNPLAN.md).
