**Người thực hiện** Codex (job RV-M10, theo brief do Claude soạn). Tác giả chưa đọc.

**Kết luận: giữ raw của lượt chạy M10 và tổng hợp lại cờ từ `H_fixed`.** Kiểm tra deadline, ingress và cohort đều khớp trong phạm vi đã kiểm. Nếu cần đo hiệu quả chuyển cấu hình đúng tại \(t_c\), phải chạy replay giữ trạng thái. Raw production 592 cell chưa có trong workspace để đối soát.

| Kiểm tra | Cách kiểm | Kết quả |
|---|---|---|
| 1. Deadline theo nhánh | Tái tạo ingress của G1–G6 dưới cả hai clock với seed `28000`. Tính lại deadline từ ingress gốc hoặc release, rồi đối chiếu scheduler và đầu vào oracle. | **MATCH 1.920/1.920 lượt frame được chấm theo nhánh** trên 12 cặp. **72/72 lượt arm**, gồm arm gốc và các edge action áp dụng được, giữ deadline và đầu vào oracle của nhánh tương ứng. G3 giữ 9 frame không có ingress trong cohort, dùng deadline fallback theo brief. [Mã deadline](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_math/M10_v23/p3m/traffic.py:185) · [Đầu vào oracle](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_math/M10_v23/p3m/sim.py:199) |
| 2. Rò từ cutover sang control | So control ghép cặp với control `generator="none"` dựng riêng. Diff PDU, kích thước, ingress, bản sao, cohort và theo dõi tín hiệu thực tế của LEND/MPC. | **MATCH 12/12 cặp input.** G5 frame `9` là **99.169 → 297.507 B**. G2 overlap 20 ms có **1.349 → 1.416 PDU protected** trên trace, gồm 67 bản sao chỉ ở cutover. Trong 12 lượt control được theo dõi, có **0 slot bật lending và 0 slot nhận plan**. `pace-always` áp dụng theo thiết kế ở cả hai nhánh, với warm-up riêng. Tag G4 dùng cho chẩn đoán. [Kiểm tra input](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_math/M10_v23/screen/screen.py:199) · [Thực thi từng arm](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_math/M10_v23/screen/screen.py:264) |
| 3. Phụ thuộc theo chiều ngược lại | Truy vết đầu vào scheduler và oracle. Tính lại lựa chọn `c_cut` với và không có tie-break theo protected met của train control. | **MATCH với mô phỏng độc lập theo nhánh. MISMATCH nếu yêu cầu độc lập cả ở bước chọn cấu hình.** Tie-break đã quy định trong M9 dùng kết quả train control. Bỏ riêng tie-break này làm đổi **18/48 lựa chọn `c_cut`** của pilot. `c_ctrl`, sàn competitor và tag G4 cũng được dùng khi ghép kết quả để báo cáo. [Chọn cấu hình](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_math/M10_v23/screen/ownpoint.py:59) · [Ghép kết quả](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_math/M10_v23/screen/screen.py:455) |
| 4. `deadline_sanity` | Đếm lại protected met từ raw với cùng I1 `c_ctrl` ở hai nhánh. Chạy thêm G1 max-gap và G6 hold 5 ms dưới release clock, mỗi cell 1 train seed và 1 test seed. | **MATCH 8/8 dòng pilot**, với **0/4 cell tăng** ở mỗi W. Trong 4 dòng chạy thêm, bảng bắt đúng **3/3 mức tăng**. Tại W=200 ms, G1 tăng **0→7/13**, G6 tăng **0→1/13**, và cả hai giữ competitor **52→52/52**. Cả **8/8 frame** chỉ met ở cutover đều ingress sớm hơn trong hai ca đó. Phép thử xác nhận sự phù hợp với ingress sớm, còn kết luận nhân quả cần replay đối chứng. [CSV sanity](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_math/M10_v23/screen/pilot_m10/deadline_sanity.csv) · [Mã sanity](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_math/M10_v23/screen/own_summary.py:146) |
| 5. `H_fixed` theo mức và cửa sổ | Tính lại từ \(P,C\), oracle tại đúng \(C\), witness và mẫu số protected offered. Kiểm CSV và hàm xuất cờ. | **MATCH 48/48 dòng** `H_fixed` và cận RBG, gồm 4 cell × 2 W × 6 mức. Tính cờ thử từ `H_fixed` cho **0/4 cell**. **MISMATCH ở trường `screening_flag` hiện hành**, vì CSV và Markdown vẫn dùng `H_switch`. [CSV `H_fixed`](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_math/M10_v23/screen/pilot_m10/own_summary.csv) · [Hàm tính cờ](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_math/M10_v23/screen/own_summary.py:125) |
| 6. Lưới đầy đủ và tính toàn vẹn | Tạo lại manifest, kiểm cohort ở cả hai W cho toàn lưới bằng một seed với MCS cố định, và xác thực checkpoint pilot. | **MATCH 592/592 thiết kế**, **296 mỗi clock**, và **1.184/1.184 cặp cell–W** có cùng cohort. Deadline muộn nhất của từng cửa sổ cách `stop` ít nhất **19 slot** trong lượt kiểm này. **4/4** checkpoint pilot khớp fingerprint. Có **266 MILP**, **244 witness đạt trần offered**, **0 LP** trên 510 điểm oracle test. **NOT CHECKED** cho kết quả scheduler và oracle của production vì chưa có raw production tại chỗ. [Manifest](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_math/M10_v23/screen/production_manifest_6.jsonl) · [Raw pilot](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_math/M10_v23/screen/pilot_m10/raw/) |

### Vấn đề theo mức độ

1. **Cao · `re-aggregation enough`**. Tính lại cờ từ các cột `h_fixed_pp_*` và `h_fixed_rbg_pp_*` ở cả hai W. Giữ cờ này cho mục đích sàng lọc. Khi dùng cận để loại cell, căn cứ vào đầu trên của khoảng tương ứng. Stop rule của `PROBLEM_v2` còn yêu cầu đối sánh competitor trên toàn lượt. Trong pilot, **57/80** cặp I1 theo seed và cửa sổ đạt đúng cùng số competitor met. [Quy tắc đọc kết quả](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_math/PROBLEM_v2.md:41) · [CSV điểm theo seed](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_math/M10_v23/screen/pilot_m10/own_points.csv)
2. **Cao · `rerun needed` nếu báo cáo chuyển thật tại \(t_c\)**. `H_switch` hiện lấy một lượt chạy với `c_cut` từ \(t_0\), nên trạng thái hàng đợi tại \(t_c\) có thể khác lượt bắt đầu bằng `c_ctrl`. Đo chuyển thật cần replay prefix `c_ctrl` rồi đổi cấu hình trên trạng thái đó. `H_fixed` của lượt hiện tại vẫn dùng được cho screening. [Đường chạy policy](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_math/M10_v23/p3m/sim.py:174) · [Kiểm tra replay RV-M9](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_math/RV_M9/codex_last.md)
3. **Trung bình · `re-aggregation enough`**. Giữ nhãn sanity là **“phù hợp với ingress sớm hơn”**. Điều kiện hiện tại so ID của các frame được cứu với danh sách ingress sớm hơn. Nó kiểm được dấu hiệu vật lý, còn tác động riêng của ingress lên lịch phục vụ cần một lượt đối chứng. [Mã phân loại](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_math/M10_v23/screen/own_summary.py:146)
4. **Trung bình · `rerun needed` nếu mức E cần bao phủ stale-drop ở replica cũ**. Trong G4 long-hold release, **4/4 frame held/drained** đã quá deadline khi đến gNB và vẫn được đưa vào RAN dưới `E/stale`. Nhánh xử lý frame cũ chạy trước điều kiện stale, còn arm stale dưới arrival clock hiện là no-op. Nếu mở rộng hành động, chạy lại các arm E bị ảnh hưởng và cập nhật witness hoặc điểm oracle liên quan. [Nhánh frame cũ và stale-drop](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_math/M10_v23/p3m/traffic.py:142) · [Điều kiện bật arm](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_math/M10_v23/runs/e3.py:86)

### Đối chiếu theo frame

Seed `28000`, UMa VR, tải `1,1`, 4 đối thủ, HARQ off. Đơn vị là **slot 0,5 ms**, \(t_c=300\). Ingress dưới hai clock giống nhau. Mỗi ô `a/d` ghi ingress và deadline dưới **arrival clock**, theo thứ tự control → cutover nếu có hai cặp. Cột `d release` áp dụng cho cả hai nhánh. Dấu `=` lấy cặp chung ở cột G2/G5, dấu `—` chỉ frame không vào gNB.

| Frame | Release | d release | G1 max-gap | G2/G5 cả hai nhánh, G3/G4 control | G3 cutover 159 ms | G4 cutover long-hold | G6 hold 5 ms |
|---:|---:|---:|---|---|---|---|---|
| 5 | 180 | 199 | 200/219 | 186/205 | = | 306/325 | 192/211 |
| 6 | 218 | 237 | 238/257 | 224/243 | = | 323/342 | 230/249 |
| 7 | 246 | 265 | 266/285 | 252/271 | = | 340/359 | 258/277 |
| 8 | 288 | 307 | 308/327 | 294/313 | = | 356/375 | 300/319 |
| 9 | 314 | 333 | 334/353 → 315/334 | 320/339 | —/339 | = | 326/345 → 330/349 |
| 10 | 350 | 369 | 370/389 → 351/370 | 356/375 | —/375 | = | 362/381 → 356/375 |
| 11 | 384 | 403 | 404/423 → 385/404 | 390/409 | —/409 | = | 396/415 → 390/409 |
| 12 | 420 | 439 | 440/459 → 421/440 | 426/445 | —/445 | = | 432/451 → 426/445 |
| 13 | 448 | 467 | 468/487 → 449/468 | 454/473 | —/473 | = | 460/479 → 454/473 |
| 14 | 480 | 499 | 500/519 → 481/500 | 486/505 | —/505 | = | 492/511 → 486/505 |
| 15 | 520 | 539 | 540/559 → 521/540 | 526/545 | —/545 | = | 532/551 → 526/545 |
| 16 | 552 | 571 | 572/591 → 553/572 | 558/577 | —/577 | = | 564/583 → 558/577 |
| 17 | 583 | 602 | 603/622 → 584/603 | 589/608 | —/608 | = | 595/614 → 589/608 |
| 18 | 618 | 637 | 638/657 → 619/638 | 624/643 | = | = | 630/649 → 624/643 |
| 19 | 654 | 673 | 674/693 → 655/674 | 660/679 | = | = | 666/685 → 660/679 |
| 20 | 688 | 707 | 708/727 → 689/708 | 694/713 | = | = | 700/719 → 694/713 |

Bốn UE đối thủ cùng có frame `5–20`. Ingress dưới đây áp dụng cho mọi generator và cả hai nhánh ở seed này. Với mỗi giá trị \(a\), deadline arrival là \(a+29\) và deadline release là \(a+23\). Hai công thức đã được đối chiếu với deadline từng frame.

| UE | Ingress theo thứ tự frame `5–20` |
|---:|---|
| 1 | 199, 230, 271, 303, 334, 363, 397, 429, 463, 494, 526, 562, 601, 631, 662, 698 |
| 2 | 192, 226, 257, 290, 325, 357, 396, 427, 455, 486, 520, 556, 593, 626, 656, 693 |
| 3 | 199, 233, 272, 297, 339, 362, 393, 434, 467, 502, 537, 565, 599, 641, 665, 694 |
| 4 | 188, 216, 260, 296, 317, 360, 393, 418, 453, 488, 517, 563, 588, 617, 656, 693 |

### Lệnh và đầu ra

- `M10_v23/.venv/bin/python3 -B -m pytest -q -p no:cacheprovider --basetemp=/dev/shm/rv-m10-pytest-codex M10_v23/tests M10_v23/screen` — **74/74 PASS, 44,62 s**.
- `M10_v23/.venv/bin/python3 -B M10_v23/screen/screen.py manifest --seeds 6 | cmp - M10_v23/screen/production_manifest_6.jsonl` và `bash -n logs/vm_pipeline_m10.sh` — đều thoát mã **0**.
- Các script tái tạo trace, replay và tính lại CSV chạy qua stdin. Một lượt theo dõi policy được dừng với mã **130** vì phép dò PDU lặp tốn thời gian. Lượt thay thế dùng tập tra cứu và hoàn tất **24/24 lượt policy–nhánh**.
- Review thực hiện ở chế độ chỉ đọc. Không phát sinh source, log, CSV, JSON, biểu đồ, báo cáo hay cấu hình mới trong workspace. Dữ liệu dùng để đối soát nằm trong [pilot M10](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_math/M10_v23/screen/pilot_m10/) và [manifest production](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_math/M10_v23/screen/production_manifest_6.jsonl).