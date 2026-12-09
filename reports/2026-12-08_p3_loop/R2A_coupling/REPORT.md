**Người thực hiện** Codex (job R2A, theo brief do Claude soạn). Tác giả chưa đọc.

# R2A · Readiness-coupled radio handover

Người phụ trách Doan Van Tai.

## Mục tiêu

Kiểm xem việc phối hợp thời điểm thực thi handover và commit edge theo deadline từng frame có giảm số frame XR trễ so với A3 và CHO tĩnh đã tune hay không. Lưới oracle kiểm trước tiềm năng của cặp quyết định `t_HO` và `t_commit`. Frame đúng hạn khi mọi PDU được giao tới hết slot `release+B_app−1`.

## Công trình gần nhất

Ngo et al. chọn thời điểm pre-migration, migration và handover để lồng hai gián đoạn vào nhau. EdgeWarp dự báo cell đích và đồng bộ hai bước với tín hiệu handover. TARMM quyết định radio dựa trên trạng thái mạng và deadline-critical workload. Pallas chọn mốc chuẩn bị state theo dự báo handover. Cơ chế dùng residual state và deadline từng frame để giữ thực thi radio handover chưa được xác nhận trong tập nguồn đã kiểm. Không kích hoạt KILL by prior theo tiêu chí hẹp ở R2A Step 0. [Đối chiếu từng mục](PRIOR.md)

## Mô hình và thay đổi code

UE đi trên tuyến hai cell UMi hoặc UMa với path loss TR 38.901, shadow tương quan không gian độc lập giữa site và fast fading như M10. Chuyển SINR mỗi slot sang CQI/MCS của M10 và giữ hai bộ lập lịch `EDF-drop-530`, một cho mỗi cell. Hai site có đối thủ riêng. Nhiễu giữa hai site phụ thuộc tải đối thủ ở mức airtime trung bình. Handover chuyển radio queue còn lại sang cell đích, giữ release và deadline từng PDU. Gián đoạn radio và break edge được áp dụng đồng thời khi lịch bị trùng. Pre-copy dùng vòng lặp của R1A và chi phí X áp dụng nếu edge gửi khác cell tại thời điểm gửi.

Cohort cố định từ 50 ms trước lần vào A3 đầu tiên đến hết chân trời thay đổi cộng W. Chân trời chứa chặn trên break và recovery trong pha radio được theo dõi. Shared control chính giữ UE ở cell A với cùng kênh hai site, tải và scheduler. Vì vậy giá trị loss là tác động ròng của handover và cutover, có thể âm khi B cấp radio tốt hơn. Đối chứng phụ giữ lịch radio của incumbent W200 và đặt edge luôn cục bộ, sẵn sàng tức thời. Cùng đối chứng phụ cho mọi arm và cả hai W. [Mã mobility](code/p3m/mobility.py) · [Mã đánh giá](code/p3m/coupling.py) · [Nguồn và giả định](PARAMS.md)

Upstream chấm mỗi frame bằng capacity solo trong cửa sổ arrival đến deadline. Nó sàng cơ hội ghép thời điểm, chưa mô phỏng contention. Slot sử dụng cơ chế M10 nguyên trạng và tính outcome của rival trên hai cell. Oracle vét lưới hai trục trên một quy tắc bắt đầu copy, tại anchor hoặc hint đúng đến sớm hơn. Lưới bổ sung điểm các arm đánh giá với copy start và thời điểm thực thi của chính arm đó, và chỉ nhận ứng viên không có RLF trong pha theo dõi. Cận solo trên từng kế hoạch cho phép loại kế hoạch slot không thể vượt nghiệm hiện có. Khi hết ngân sách chấm, ghi nghiệm tốt nhất đã thấy và cận trên riêng. Hiệu hai điểm solo upstream không phải cận trên cho hiệu giữa hai arm slot.

## Baseline và cách tune

B0 dùng A3 phản ứng và khởi động copy khi handover, commit khi hoàn thành snapshot đầu cùng residual dưới ngưỡng hoặc qua ba vòng. B1 dùng cùng luật với hint trước handover, hint sai mất byte đã gửi và quay về phản ứng. B2 giữ cơ chế B1 và dùng TTT dài hơn hoặc offset cao hơn. B3 chuẩn bị CHO, thực thi theo offset tĩnh với cùng loại hint. Mỗi nhóm có 12 cấu hình. Cùng điều kiện thời hạn hoàn tất nhiệm vụ tại 320 ms cho các baseline. Bản v2 gắn nhãn nếu thời hạn kích hoạt handover thay cho A3/CHO, và ưu tiên cấu hình hoàn tất không dùng fallback trong tất cả seed train khả thi khi có cấu hình như vậy. Chọn mạnh nhất theo số frame protected, sau đó xét RLF, rival, BE, byte copy và mốc handover để phá hòa. W100 và W200 chấm riêng. Dùng 10 seed train 18000–18009 và 10 seed held-out 28000–28009, ngoại trừ pilot ghi rõ 2+2. Không dùng seed xác nhận. [Lưới và logic baseline](code/p3m/coupling.py) · [Tuning và CSV](code/runs/r2a.py)

B3A dùng cùng thời điểm bắt đầu copy như phương pháp và giữ CHO tĩnh cùng commit R1A. B3S dùng cùng thời điểm copy, nhưng luôn commit tại handover tĩnh, đưa cơ chế đồng bộ kiểu Ngo và EdgeWarp vào so sánh. B3S có 12 tổ hợp từ bốn offset và ba TTT. Hai đối chứng này làm rõ quy cơ chế, giữ comparator chính của brief là B0–B3. Frontier slot dùng tối đa ba điểm train cho mỗi arm, ưu tiên protected, rival hoặc chi phí, khi hai điểm sau mất nhiều nhất một frame/cutover trên train so với điểm protected-first cùng arm.

## Kết quả theo vùng

Đã chạy đủ 864 cell của balanced design và cả hai W. Grid này bao phủ toàn bộ tổ hợp S, BW, tốc độ, X, lead và UMi/UMa. Các yếu tố phụ được phân tầng trên hai lượt quay, nên 864 cell là một tập con của lưới Cartesian. Nửa thứ nhất chạy 531,94 s và nửa còn lại 559,09 s, mỗi lượt hai worker. Dùng 8.640 cặp cell × seed cho mỗi W, trong đó 1.828 đạt tải. Có 144 cặp có solo capacity bằng 0, nằm trong 6.812 cặp bị loại. [Tổng hợp balanced](results/premise_v2_balanced/regions.csv) · [Kết quả theo cell](results/premise_v2_balanced/cells.csv)

| Miền W200 | Cell có cặp đạt tải / cell đã chạy | Cặp đạt tải / đã chạy | Loss cell | H trung bình, frame/cutover | H < 0,5 |
|---|---:|---:|---:|---:|---:|
| Toàn bộ balanced | 316/864 | 1.828/8.640 | 61/316 | 3,920 | 63/316 |
| Có neo nguồn R1A | 60/162 | 343/1.620 | 13/60 | 3,107 | 14/60 |
| Sensitivity mở rộng | 256/702 | 1.485/7.020 | 48/256 | 4,111 | 49/256 |
| UMi | 100/432 | 100/4.320 | 50/100 | 6,560 | 28/100 |
| UMa | 216/432 | 1.728/4.320 | 11/216 | 2,698 | 35/216 |

Không cặp nào trong 4.320 cặp bốn rival đạt tải. W100 có 62/316 loss cell, cùng tỷ lệ cell headroom thấp 63/316. Trung bình H theo W200 là 5,95 frame/cutover trên 109 cell 50 MB và 2,83–2,87 trên 207 cell 2,3 hoặc 10 MB. H trung bình là 5,50 ở 155 cell 1 Gb/s và 2,40 ở 161 cell 10 Gb/s. Tại tốc độ 3/30/60 km/h, H là 2,12/2,20/7,00 trên 99/102/115 cell. Tại X 2/5/10/20 ms, H là 2,88/3,51/3,79/5,50 trên 80/75/82/79 cell. Tại lead 50/100/200 ms, H là 4,01/3,68/4,07 trên 110/105/101 cell. Các lát cắt là mô tả của thiết kế balanced, với miền đạt tải khác nhau. [Bảng phân vùng](results/premise_v2_balanced/regions.csv)

Trong 61 loss cell W200, B2 hoàn tất điều kiện radio tĩnh trên mọi seed đạt tải ở 7 cell, với 5 cell gần OR trong ngưỡng và cùng số RLF. Trên 54 cell còn lại có ít nhất một lần hết cửa sổ 320 ms trước điều kiện A3. Nếu chấp nhận mốc ép như một hành động B2 thì 48/61 cell gần OR, gồm 39 cell đạt ngưỡng 0,5 frame và 9 cell chỉ đạt ngưỡng 20% của loss OR. Có 43/48 cell đạt theo cách tính đó dùng ít nhất một mốc ép. Toàn bộ 48 cell thuộc UMi và có đúng một seed khả thi, đều là seed 28000. Tại UMa, 0/11 loss cell gần OR ngay cả khi tính mốc ép, mỗi cell có 7–9 seed đạt tải. W100 cho 48/62 nếu tính mốc ép và 5/62 với A3 hoàn tất tự nhiên. Điều kiện theo A3 chưa chấm được ngoài 320 ms. Timer tĩnh được chọn từ 40/80/160/320 ms theo train. Trên 62 cell là hợp loss cells hai cửa sổ, có 146/620 cặp đạt tải. Timer gần OR ở 8/61 loss cell W200 ban đầu, gồm 8/50 UMi và 0/11 UMa. Sau khi tune lại incumbent với timer, có 56/62 loss cell tại W200 và timer gần OR ở 8/56. Timer tính RLF mà không dùng nhánh ép khi A3 không duy trì. Slot timer có 24/80 cặp đạt tải trong bốn cell. Cả ba loss cell UMi có thêm seed 38001 bên cạnh seed 28000 và OR exact ở 6/6 cặp này. Timer cách OR lần lượt 5,0, 6,0 và 9,5 frame/cutover, đều vượt ngưỡng gần OR. [Timer upstream](results/b2_timer_loss_up/cells.csv) · [Timer slot](results/b2_timer_slot/cells.csv) [Rà lại từng seed](REVIEW.md)

Slot premise có 23/40 cặp đạt tải trong 4/4 cell và chỉ 1 cell H dưới 0,5. Ở W200, 20/23 cặp có oracle exact theo lưới 8 ms và tập điểm các arm. H trung bình qua bốn cell nằm trong 1,277–2,339 frame/cutover, với ví dụ 0,286 và 2,571. W200 không có loss cell trong riêng panel này. Panel đối chứng radio upstream độc lập đo 18/66 loss cell với UE giữ A và 52/66 với lịch radio của incumbent cùng edge lý tưởng, trên 500/700 cặp đạt tải. [Slot premise](results/premise_v2_slot_first/cells.csv) · [Đối chứng radio](results/premise_v2_control_sensitivity/regions.csv)

Trên quét phương pháp 106 cell, có 602/1.060 cặp đạt tải ở 102 cell. Tại W200, variant được chọn trước từ train có gain với CI dương ở 46/102 cell và đạt cả 0,5 frame lẫn 20% trong 21/49 loss cell. Gain trung bình theo cell là 3,496 frame/cutover. Tỷ lệ này chỉ sàng điều kiện dung lượng solo, chưa chấm điều kiện cạnh tranh slot. Các thư mục pilot v1 được giữ lại làm chẩn đoán. [So sánh phương pháp upstream](results/methods_v2_upstream/frontier.csv) · [Nhật ký](TRIALS.md)

Các ca slot dưới đây dùng W200, và variant được chọn trên train. B1 là baseline mạnh nhất ở cả ba cell. B3S cũng được tune trên train. CI là bootstrap ghép cặp trên seed và n là số seed test đạt tải trên 10.

| Cell | Variant | Loss B1 → variant | Gain so B1, CI 95% | Gain so B3S, CI 95% | XR rival |
|---|---|---:|---:|---:|---:|
| 10 MB, 1 Gb/s, X10 ms, 3 km/h, n=7 | M_SAFE | −31,429 → −33,429 | 2,000 [0,857 đến 3,286] | 2,000 [0,857 đến 3,286] | −0,534 pp |
| 50 MB, 1 Gb/s, X10 ms, 30 km/h, n=8 | M_SAFE | 9,250 → 2,875 | 6,375 [3,500 đến 9,000] | 3,875 [−1,000 đến 8,125] | −1,309 pp |
| 50 MB, 1 Gb/s, X20 ms, 60 km/h, n=9 | M1 | 42,111 → 22,222 | 19,889 [19,000 đến 20,667] | −1,000 [−1,444 đến −0,556] | −0,911 pp |

Đơn vị loss và gain là frame/cutover. Cả ba cell giữ nguyên BE theo byte đã giao trong cohort và 0 RLF trong pha theo dõi. Tại 10 MB, dùng đối chứng radio-matched thì loss 5,00 → 3,00 và copy tăng 0,149 MB/cutover. Tại 50 MB/X10, loss radio-matched 36,00 → 29,625, còn copy 83,125 → 82,500 MB. Hai điểm reform M_SAFE và M_RATE trong cell này trội một điểm B2 trên frontier đã đo. Tại 50 MB/X20, 9/9 lần M1 chạy do cap hoặc safety, break trung bình 410 ms trong khi radio interruption 20 ms. B3S trội toàn bộ các điểm method đã thử với XR rival −0,354 pp và copy 50,833 MB, so với 60,146 MB của M1. [Frontier và CI](results/methods_slot_a/frontier.csv) · [Các điểm vận hành](results/methods_slot_a/operating_frontier.csv) · [Rà độc lập](REVIEW.md)

## Cơ chế và dự đoán phụ

1. Trong panel cơ chế W200, khi copy đầu hoàn tất trước HO của B1, M1 hơn 0,075 frame/cutover trên 120 cặp. Khi copy đầu còn dở và hint đúng, M1 thua 1,003 frame trên 332 cặp. Reform M_SAFE tương ứng hơn 0,075 và 6,060 frame/cutover. Dự đoán theo thời gian copy được hỗ trợ cho reform có nhánh hoãn commit, còn M1 nguyên bản chỉ hội tụ về gần B1 khi đã copy đủ sớm.
2. Trên cùng 108 cặp có đủ ba tốc độ và các cấu hình khác khớp, M1 so B1 có gain trung bình −0,574, −3,361 và −0,852 tại 3, 30 và 60 km/h. M_SAFE có 5,667, 2,056 và 5,306. Chân trời an toàn hoặc cap của M1 có trung bình 110,1, 41,5 và 52,4 ms. Chưa thấy quy luật giảm đơn điệu theo tốc độ.
3. Trong 602 cặp đạt tải của lượt upstream phương pháp, B0 và từng M1/M2/M_SAFE/M_RATE đều có 0 RLF trong pha theo dõi. Ca RLF artificial được hồi quy bằng test. Kết quả quan sát này không định lượng độ tăng RLF trong mạng thực.

Trong panel cơ chế, M1 commit cùng slot HO ở 500/500 cặp, break kết thúc trước hoặc đúng lúc radio resume ở 207/500. Với T_int=0, break ẩn hết trong 0/216 cặp. Với T_int=20 ms và các RLF recovery như mô hình, có 207/284. Như vậy đồng thời hai hành động loại X ở mốc phát edge trong mô hình, còn mức lồng gián đoạn phụ thuộc D và T_int. [Copy và từng dự đoán](results/methods_v2_upstream/mechanisms_controlled.csv) · [Đối chiếu tốc độ](results/methods_v2_upstream/speed_matched.csv)

## Nhãn theo mục 5

Chưa chấm nhãn khi các lượt đang chạy.

## Những gì chưa làm và bước tiếp theo

Giữ nguyên raw CSV và timing của các lượt đã tạo. Lưới Cartesian và full slot oracle vượt định mức laptop, các lệnh GCP nằm trong [RUNPLAN](RUNPLAN.md).

## Phần Claude tiếp nhận, lượt slot đầy đủ trên GCP và nhãn (09/12/2026)

**Người thực hiện** Claude, tiếp nhận sau khi workspace Codex hết credit lúc khoảng 23:59 ngày 08/12. Không đổi code, lưới, ngưỡng hay cách chấm của Codex. Tác giả chưa đọc.

**Đã chạy.** Manifest [claude_slot_methods_manifest_v2.jsonl](results/claude_slot_methods_manifest_v2.jsonl) gồm đủ 316 cell có cặp đạt tải của balanced design. Bản v2 chỉ đổi kiểu `qout` từ số thực sang số nguyên, bản v1 vẫn giữ. Lệnh `runs.r2a slot --methods --frontier --radio-reference --oracle-step 8 --oracle-max-extra 8`, 11 shard × 3 worker, trên VM n2-highcpu-32 từ 00:08 tới 00:30. Pipeline lần một thiếu biến `R1A_M10_INPUTS` nên 11/11 shard dừng ngay với KeyError 'regimes'. Log lần đó giữ ở `logs/claude_gcp_methods_sNN.log`, thư mục `results/claude_gcp_methods_sNN`. Lần hai có 12/12 test qua trên VM, 11/11 shard thoát mã 0. Checksum hai phía khớp, danh sách SHA-256 trước khi chấm ở `../gcp_r2/raw_before_scoring.sha256`. Chấm bằng `runs.r2a_score` và `runs.r2a_methods_score` của job với `--combine` vào [claude_gcp2_scored](results/claude_gcp2_scored/) và [claude_gcp2_methods_scored](results/claude_gcp2_methods_scored/). Phân tích thêm của Claude ở `claude_r2a_summary.md`, `claude_r2a_cells.csv` và `claude_headroom_capture.txt` trong thư mục thứ hai, script ở `../gcp_r2/analyze_r2a.py`.

**Tiền đề trên mô hình slot.** 316/316 cell có oracle, 1.591/1.828 cặp có oracle exact ở W100. Headroom H_joint trung bình 3,74 frame/cutover ở cả hai W. Phép thử KILL của Step 1 không kích hoạt.

**Phương pháp so với luật §5.**
| Cách đọc | Loss cell W100 | Giữ theo cột keep_witness | Giữ và thắng thêm B3S ít nhất 0,5 frame với CI dương |
|---|---|---|---|
| Đối chứng chính, UE ở lại cell A | 59 | 6 (10,2%) | 3 |
| Như trên, chỉ cell có ít nhất 5 seed test | 10 | 6 | 3 |
| Đối chứng radio-matched, edge luôn sẵn sàng | 135 | 14 (10,4%) | 8 |
| Như trên, chỉ cell có ít nhất 5 seed test | 87 | 14 (16,1%) | 8 |

W200 cho 53 loss cell với cùng 6 cell giữ. Không cách đọc nào đạt một phần ba. Gain trung bình trên 316 cell là 0,235 frame, 112/316 cell có gain âm.

**Gain nằm ở đâu.** Cả 10 loss cell UMa theo đối chứng chính đều là 50 MB, 1 Gb/s, 90 fps. M_SAFE hoặc M1 thắng incumbent 6,4 tới 19,9 frame với cận dưới CI dương, và thắng B3S 8,4 tới 23,1 frame với CI dương ở 7/10 cell. Ở 2 cell B3S ngang hoặc hơn phương pháp khoảng 1 frame. Bốn cell không đạt luật vì dịch vụ XR đối thủ giảm 1,42 tới 3,92 điểm phần trăm. Giữ handover lâu hơn làm UE ở lại cell A với MCS thấp nên chiếm thêm tài nguyên của đối thủ. Trên 216 cell UMa, phương pháp thu được 29% headroom oracle. Trong 42 cell UMa có H_joint ít nhất 2 frame (trung bình 9,72), gain trung bình 4,69 frame và đạt ít nhất 0,5 frame ở 34/42 cell. Với 42 cell radio-matched có gain ít nhất 0,5 frame, lý do trượt luật phân tán. 7 cell không trượt điều khoản nào. Các cell còn lại trượt vì copy tăng, đối thủ giảm quá 1 pp, r dưới 0,2 hoặc CI.

**UMi gần như không có thông tin.** Mỗi cell UMi chỉ có 1 hoặc 2 seed train đạt tải và đúng 1 seed test, nên knob gần như không được tune và CI suy biến. Gain trung bình ở UMi là −0,87 frame dù H_joint trung bình 6,32. 49/59 loss cell của đối chứng chính là các cell UMi này. Không có cặp bốn đối thủ nào đạt tải. Đây là hạn chế của định nghĩa tải hiện tại, tính theo capacity ở MCS của UE được bảo vệ trên cell A ngay trước anchor.

**Nhãn REFORM hẹp.** Hiệu ứng có thật và lớn ở vùng copy dài (50 MB qua 1 Gb/s, khoảng 400 ms) trên UMa, kể cả khi so với đồng bộ tĩnh kiểu Ngo. Vùng đó hiếm (10/216 cell UMa theo đối chứng chính), và có chi phí cho đối thủ. Bước reform đề xuất cho vòng 3 gồm ba việc. Thứ nhất, sửa định nghĩa tải để UMi và bốn đối thủ có đủ seed, áp chung cho mọi arm. Thứ hai, đưa chi phí airtime của đối thủ vào điều kiện giữ handover. Thứ ba, đo lại trên seed explore mới.

**Đính chính sau phản biện G2 (Claude, 09/12/2026).** Khoảng 1,42 tới 3,92 điểm phần trăm ở đoạn "Gain nằm ở đâu" là số W200. Ở W100 bốn cell đó mất 1,57 tới 4,33 điểm phần trăm. Ngoài ra hai trong sáu cell được giữ cũng có đối thủ giảm quá 1 điểm phần trăm (−3,65 và −1,42 ở W100), chỉ đạt nhờ điều khoản frontier. B3S commit edge ngay lúc handover nên chịu freeze dài ở 50 MB qua 1 Gb/s, vì vậy gain so với B3S phóng đại phần đóng góp riêng của cổng sẵn sàng. Gain so với incumbent không bị ảnh hưởng vì B0 tới B3 đã dùng `ready_commit`. Chi tiết ở `../G2_round2/CLAUDE_CHECK.md`, baseline giữ tĩnh công bằng được thêm trong `../R3A_rivalhold/CARD_B.md`.

**Đính chính thứ hai, luật chọn incumbent (Claude, 09/12/2026, khoảng 01:50, hậu kiểm).** `train_rank` xếp "natural" (không có `cap_fallback` trên mọi seed train) lên đầu khi chọn incumbent. B2 (TTT kéo dài) thường hết 320 ms chưa có A3 nên bị gắn `cap_fallback` và bị loại khỏi vị trí incumbent. M_SAFE và M1 handover ở cùng giới hạn đó nhưng lý do là `wait_cap`, vẫn tính là natural. Trên 10 loss cell UMa của lượt này, B2 hơn incumbent 13,18 frame, ngang M_SAFE (13,0), đối thủ giảm 2,83 pp so với 1,83 pp của M_SAFE (`results/claude_gcp2_methods_scored/frontier.csv`, cột `gain`, `cap_fallback`, `competitor_pp`). Phần lớn gain 6,4 tới 19,9 frame so với incumbent vì vậy là do luật chọn incumbent bất cân xứng, không phải do phương pháp. Lượt R3A-b trên seed mới cho cùng kết luận (`../R3A_rivalhold/REPORT.md`).
