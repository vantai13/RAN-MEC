# Kiểm toán độc lập Paper 3 · "Deadline Protection During RAN–MEC Cutovers" (v07)

Người phụ trách: Doan Van Tai. Người kiểm: Claude (agent kiểm toán độc lập), 08/12/2026.
Phạm vi: bản v07 tại `/home/vantai/brainstorm_idea-h3-paper/long_system_v07/` cùng các báo cáo, mã, dữ liệu raw của các vòng 07–08/12. Không sửa file gốc nào. Không chạy ns-3. Mọi script kiểm của tôi nằm trong thư mục này và chỉ đọc raw CSV/JSON, không import scorer của dự án.

Script và đầu ra trong thư mục này

| Script | Việc làm | Đầu ra |
|---|---|---|
| `rescore_receiver.py` | Chấm lại Bảng I (receiver) và các câu trong §VII từ raw CSV | `rescore_receiver.json`, `rescore_mac_confirm.json` |
| `competitor_and_gate.py` | Tải UE cạnh tranh theo profile, số PRB thật sự cho mượn, kiểm các ca đóng gate có trùng byte hay không | `competitor_and_gate.json` |
| `competitor_padding.py` | Tỷ lệ TBS cấp cho UE cạnh tranh thực sự được dùng | `competitor_padding.txt` |
| `capacity_knife_edge.py` | Tải offered so với dung lượng theo bảng TBS lấy từ mã nguồn ns-3 | `capacity_knife_edge.txt` |
| `gains_by_coordinate.py` | Các ca đổi nhãn nằm ở tọa độ nào, slack của incumbent | `gains_by_coordinate.txt` |
| `replicate_check.py` | Ba "run index độc lập" mỗi tọa độ khác nhau bao nhiêu | (in ra màn hình, trích trong báo cáo) |
| `harq_by_arm.py` | HARQ retx và cỡ TB theo arm ở các ca có cho mượn | `harq_by_arm.txt` |
| `prefix_check.py` | Trace dữ liệu trước lần mượn đầu có trùng incumbent không | `prefix_check.txt` |
| `p1_oracle_check.py` | Cài lại độc lập certificate, oracle vét cạn và FIFO thực cho panel P1 | `p1_oracle_check.json` |
| `random_props.py` | Tìm phản ví dụ ngẫu nhiên cho Prop. 1, Prop. 2, công thức workload, công thức cohort, block lift | `random_props.txt` |

Lưu ý minh bạch. Trước khi viết các mục A–D, tôi đã vô tình thấy một dòng tóm tắt của báo cáo deep_read trong `INDEX.md` (dòng cuối bảng, nói về "2 PRB scheduler ns-3 bỏ phí cộng bỏ gói, benchmark sát ngưỡng dung lượng"). Tôi không mở `deep_read/REPORT.md` hay thư mục `ranmec_lever` khác cho đến khi viết xong A–D và F. Phát hiện về 2 PRB tôi kiểm lại độc lập từ mã nguồn scheduler và raw trace.

---

## (A) Kết luận tổng quát

**Mức đánh giá: TỆ cho claim hiệu quả, ỔN cho phần toán.** Toán trong bài đúng như được phát biểu. Tôi cài lại certificate và oracle độc lập, khớp 672/672 cận và 672/672 worst count của panel P1, và 6.000 lần thử ngẫu nhiên không tìm ra phản ví dụ cho Prop. 1, Prop. 2, công thức workload, công thức cohort hay block lift. Mọi con số tôi lần ra được đều khớp với raw. Vấn đề nằm ở chỗ khác. Cơ chế chính của bài (chờ receiver báo xong gói cũ rồi mới cho mượn RBG) không làm tăng số ca đạt deadline so với incumbent (EPA 86 so với 87, EVA 73 so với 72), và bị một mốc cố định đơn giản (332 hoặc 340 ms) vượt trên mọi chỉ số ở panel EPA. Các thay đổi nhị phân về compliance gần như hoàn toàn đến từ hai đặc điểm của scheduler RR trong ns-3 (2 PRB của RBG cuối không bao giờ được cấp, và chia RBG đều bất kể buffer) cộng với điểm vận hành nằm sát vách dung lượng. Hai phần ba số ca trong "324 cặp" là trace trùng byte ở mọi arm. Phần lý thuyết certificate không được dùng ở hệ thống LTE.

Đếm mức độ: **4 critical, 14 major, 9 minor.**

Ba điều quan trọng nhất

1. Receiver rule không thêm ca đạt nào so với incumbent và kém hơn mốc 332/340 ms. Ở EPA, mốc 340 ms có 0 đảo nhãn gói cũ, 0 đảo nhãn UE cạnh tranh, 0 đảo nhãn gói mới, 92 ca đạt so với 86 của receiver rule. Abstract không nói điều này.
2. Về cấu trúc, phản hồi receiver chỉ đến sớm khi gói cũ đúng hạn, tức là khi hàng đợi nhẹ và cho mượn không cần thiết. Ở mọi ca rate 5 (ca duy nhất cho mượn có tác dụng), gói cũ trễ nên chỉ "settled" khi hết deadline, lần mượn đầu luôn ở 348 ms, trùng với fixed expiry.
3. "Lợi ích" trên stock và tác dụng của việc mượn RBG đến từ artifact ns-3. Stock RR dùng 48/50 PRB do chia nguyên `50/3`. UE cạnh tranh ở profile ổn định chỉ dùng 48,2% TBS được cấp, phần còn lại là padding mà "loan" lấy lại. Ở profile burst, loan chuyển 0 PRB.

---

## (B) Bảng phát hiện

Đường dẫn tương đối tính từ `long_system_v07/`. `ack/` là `/home/vantai/brainstorm_idea/r2/reports/2026-12-08_huong3_ack_cutover/`.

### Critical

| ID | Vị trí | Phát hiện | Bằng chứng | Đề xuất sửa |
|---|---|---|---|---|
| C1 | `sections/abstract.tex:1`, `introduction.tex:16-18`, `discussion.tex:3` | Cơ chế đề xuất không có lợi ích về compliance và bị baseline đơn giản vượt. Receiver 1 ms đạt 86/162 EPA và 73/162 EVA, incumbent 87 và 72, tổng bằng nhau 159/324. Fixed 332 ms đạt 92 và 80, fixed 340 ms đạt 92 và 78. Ở EPA, fixed 332 và 340 có 0 đảo nhãn gói cũ, 0 UE cạnh tranh và 0 gói sau switch, đồng thời ít hơn receiver 868 và 809 miss, tức là trội Pareto trên mọi cột của Bảng I. Tiêu chí lợi ích khóa trước trong `ack/CONFIRM.md` (net dương và sign test p<.05 so với expiry) thất bại với 0 thắng, 0 thua, p=1. Abstract chỉ nêu "no reversals" và "identical decisions with fixed expiry". | `rescore_receiver.json` (khớp Bảng I từng ô). `ack/truth_epa.json` có `gain_supported_over_expiry: false`, `active_gain_vs_radio: -0.0185`. | Nói thẳng trong abstract và kết luận rằng receiver rule không cải thiện compliance so với incumbent và kém mốc cố định 332/340. Đổi luận điểm chính sang đánh đổi giữa bảo vệ gói cũ và lợi ích (xem D1). |
| C2 | `receiver_findings.tex:5`, abstract ("median loan request advances by 3 ms"), `system.tex:18-28` | Phản hồi receiver chỉ đến sớm khi gói cũ mới nhất đúng hạn. Khi có backlog thì gói cũ cuối cùng (đứng cuối FIFO) trễ, chỉ settled khi hết deadline, nên thời điểm mượn trùng expiry. Trên dữ liệu, cả 9/9 ca rate 5 có cho mượn hiệu quả (gate mở, UE cạnh tranh ổn định) ở mỗi kênh đều có lần mượn đầu 348 ms. Mức sớm 3 ms ở trung vị đến hoàn toàn từ ca rate 3/4, nơi mọi arm đã nằm ở sàn "chỉ 7 gói bị từ chối là miss". So với expiry, các lần mượn sớm của receiver không cứu thêm ca nào. Ca EVA được cứu so với incumbent (id 77, 28→7) cũng được expiry cứu, còn ca EPA id 75 hỏng ở cả receiver (19 miss) lẫn expiry (23 miss) so với incumbent (10 miss). | Bảng số miss theo tọa độ trong mục D1 (lấy từ `ack/truth_*/scored.jsonl`, tổng đã được `rescore_receiver.py` tái lập). | Phát biểu thành mệnh đề. Với FIFO, cổng receiver trùng expiry bất cứ khi nào gói cũ mới nhất trễ. Báo cáo điều này như kết quả âm chính, thay cho câu "3 ms sớm hơn". |
| C3 | Abstract ("Across 324 paired LTE episodes"), `retirement_results.tex:4`, `receiver_findings.tex:3` | Mẫu số bị thổi phồng. Gate chỉ mở khi prefill=2. 108/162 ca mỗi kênh (216/324) có sự kiện dữ liệu trùng byte ở cả 7 arm, nên không thể có đảo nhãn. Trong 54 ca gate mở, 27 ca có UE cạnh tranh burst và loan chuyển đúng 0 PRB cho UE bảo vệ. Chỉ 27 ca mỗi kênh (9 tọa độ × 3 lặp) nhận can thiệp thật. Ba lần lặp lại tương quan mạnh, nhãn compliance của incumbent trùng ở cả 3 lặp trong 40/54 tọa độ EPA và 46/54 tọa độ EVA. | `competitor_and_gate.json` (gate đóng 108/108 trùng dữ liệu, `ack1000_extra_protected_prb` = 0 ở bg1). Đầu ra `replicate_check.py`. | Báo cáo cỡ mẫu hiệu dụng (27 ca/kênh, 9 tọa độ), tách bảng theo tầng. Bỏ câu "324 episodes ... no reversals" hoặc ghi rõ phần trùng byte. |
| C4 | `system.tex:13-15`, `native_results.tex:11-13`, `retirement_results.tex:6` | Lợi ích so với stock và tác dụng của loan đến từ artifact ns-3, cộng điểm vận hành sát vách. (a) Stock `RrFfMacScheduler` tính `rbgNum = m_dlBandwidth / rbgSize` = 16 với 50 PRB, nên 2 PRB không bao giờ được cấp. "Radio baseline" giao 2 PRB này cho UE bảo vệ, +8,6% dung lượng (TBS 2196→2385 B ở MCS 28). (b) Stock RR chia RBG đều cho mọi UE có dữ liệu, không xét buffer. UE cạnh tranh ổn định (2 gói/ms) chỉ dùng 48,2% TBS được cấp, loan "fit" chỉ lấy lại phần padding này. (c) Tải rate 4 bằng 96,5% dung lượng 24 PRB, rate 5 bằng 121%. Ở rate 4, 2 PRB làm tốc độ xả sau burst tăng từ 76 lên 265 B/ms (×3,5). Ở rate 5, incumbent luôn hỏng (0/54 ca đạt ở cả hai kênh). Các panel cũ cho thấy tương tác kiểu vách: stock 92/180, chỉ spare 97/180, chỉ Burst7 bằng stock (81/81 ở panel recovery), cả hai 140/180. | So sánh mã: ns-3 gốc `src/lte/model/rr-ff-mac-scheduler.cc` dòng 437 với bản vá `ack/native/rr-ff-mac-scheduler.cc` dòng 453–455, logic chia đều ở mã gốc dòng 896–905. `competitor_padding.txt`, `capacity_knife_edge.txt`. `2026-12-07_huong3_cutover_sched/shared/truth_results.json`, `2026-12-07_huong3_system_recovery/native/truth_results.json`. | Thêm baseline cấp cả RBG cuối và một scheduler có xét buffer (ví dụ TBFQ/PSS có sẵn trong ns-3). Quét tải quanh dung lượng. Đưa stock vào Bảng I. Nói rõ trong bài rằng 2 PRB và padding là hành vi của ns-3, eNB thật không bỏ phí. |

### Major

| ID | Vị trí | Phát hiện | Bằng chứng | Đề xuất sửa |
|---|---|---|---|---|
| M1 | `receiver_findings.tex:1`, `native_results.tex:13`, Bảng I | Chỉ đếm đảo nhãn một chiều (đúng hạn → trễ), không đếm chiều ngược. Fixed 332 cứu 107 (EPA) và 167 (EVA) gói cũ, làm trễ 0 và 4. Fixed 340 cứu 80 và 67, làm trễ 0 và 7. Panel closed_loop: mốc 332 EVA cứu 62, làm trễ 17 (bài chỉ nêu 17). Biến thể spare cứu 48, làm trễ 8 (bài chỉ nêu 8). Tiền đề trong abstract "lending ... delaying inherited packets" có thật nhưng nhỏ, tác động ròng lên gói cũ là dương rõ rệt. | `rescore_receiver.json` (`inherited_recovery`). `2026-12-08_huong3_closed_loop/late_eva_summary.json`. `cutover_sched/shared/truth_results.json` (`old_recovered` 48). | Báo cáo cả hai chiều và số ròng. Vẽ đường đánh đổi theo mốc bắt đầu mượn. |
| M2 | Abstract, `receiver_findings.tex:3` | Có lớp đảo nhãn thứ ba mà abstract bỏ qua, đó là gói của chính luồng bảo vệ phát sau switch. Receiver 1 ms làm 12 gói như vậy trễ ở EPA, receiver 4 ms, mất reply và expiry làm 16 gói trễ. Đây đúng là lớp gói mà việc mượn nhằm giúp. Một ca EPA mất compliance vì vậy. Thân bài có nhắc ca này, abstract thì không. | `rescore_receiver.json` (`post_switch_cohort_reversal`). | Đưa vào abstract, thêm cột đảo nhãn gói sau switch vào Bảng I. |
| M3 | Abstract, `receiver_findings.tex:3`, `CLAIMS.md` | "Zero competing reversals" gần như đúng theo cấu trúc. Profile burst: UE cạnh tranh trễ 74% số gói ở mọi arm (17.342/23.328 EPA) và loan chuyển 0 PRB. Profile ổn định: UE cạnh tranh có 0 gói trễ ở incumbent và chỉ dùng 48% TBS được cấp. Không có ca nào UE cạnh tranh ở gần ngưỡng của chính nó. | `competitor_and_gate.json`, `competitor_padding.txt`. | Báo tải và độ trễ UE cạnh tranh theo profile. Thêm profile UE cạnh tranh gần đầy (70–95% phần được chia). |
| M4 | `system.tex:20-28`, `mac_comparison.tex:4` | Property 1 đúng nhưng là hệ quả nhân quả hiển nhiên (sự kiện xảy ra trước lần can thiệp đầu thì không đổi). Giả thiết "data path trùng tới lần mượn đầu" chỉ đúng trong mô phỏng vì request/reply không chiếm tài nguyên vô tuyến. Request 280–496 B ở thực tế phải đi xuống UE qua chính downlink đó. Fixed expiry cho cùng bảo đảm với 0 byte tín hiệu. Quy tắc phía phát (MAC drain 0 ms) cho ít miss hơn (6.740 so với 6.888) với 0 đảo nhãn quan sát được. | Chứng minh `system.tex:24-26`. `rescore_mac_confirm.json`. `prefix_check.txt` (trùng prefix 54/54 mỗi arm, nhờ kênh điều khiển ngoài băng). | Gọi là quan sát hoặc bổ đề, mô hình hóa chi phí tín hiệu trên downlink, so sánh công bằng với expiry và MAC drain trong abstract. |
| M5 | `introduction.tex:17`, `discussion.tex:3`, `system.tex:31` | Phần certificate tách rời khỏi hệ thống. Controller LTE không tính certificate ở bất kỳ ca nào. Chính bài (`queue_radio.tex:23`) cho thấy coi grant MAC là service floor gây duyệt sai ở cả ba deadline (14/48, 2/27, 1/25). Câu "Our results connect a finite-window deadline certificate to a cutover controller" vượt quá bằng chứng. Phần lý thuyết là network calculus chuẩn (backlog bound qua busy period, sub-additive closure, phân hoạch DP) áp vào cửa sổ hữu hạn, mức mới hạn chế. | `system.tex:31`, `queue_radio.tex:8-23`. `2026-12-07_huong3_p6/summary.json`. | Hoặc tách thành hai bài, hoặc cho controller dùng certificate với một service floor kiểm được (ví dụ slice có cam kết PRB tối thiểu) và đo duyệt sai/độ phủ trên LTE. |
| M6 | `queue_radio.tex:4`, `settings.tex:14-16`, `controlled.tex:8` | Ba testbed vô tuyến khác nhau mà bài không nói. Phép đo hàng đợi native (P6) và hiệu chỉnh reserve (ran_validation) dùng cell 25 PRB, rate 1/3 gói/ms, deadline tính từ RLC ingress. Phần hệ thống dùng 50 PRB chia sẻ, rate 3–5 gói/ms, deadline từ app. Người đọc sẽ hiểu là cùng một cell. | `2026-12-07_huong3_p6/queue_audit.cc:266`, `2026-12-07_huong3_ran_validation/lte_cutover.cc:113`, `ack/native/native.cc` (bandwidth=50 qua `experiment.py`). | Ghi cấu hình từng testbed, tốt nhất là đo lại trong cùng cell 50 PRB. |
| M7 | `method.tex:117`, Bảng `tab:codecs`, `appendices.tex:45` | Bài hứa "The evaluation compares adaptive peak locations against an informed multiple-bucket baseline at the same byte cost" nhưng không có so sánh này. Kết quả có từ vòng long_paper là bất lợi: hybrid 322/550, multi-bucket 309/550 (+2,36 điểm, dưới ngưỡng 5 điểm khóa trước), chỉ đỉnh thích nghi 38/550, trần chia byte thích nghi 322 bằng cố định. "Segment totals" và "Hybrid with totals" trong bảng codec không được đánh giá. Phụ lục C dẫn 11.673 lịch, 1.944 nhãn, 144 cận, các số này kiểm panel 648 ca đã bị bỏ, không kiểm P1/P5 được báo cáo. | `2026-12-07_huong3_long_paper/REPORT.md` (bảng kết quả), `audit.json` (`truth_labels_checked: 1944`), `selfcheck.log`. | Đưa lại so sánh với multi-bucket hoặc bỏ lời hứa và bảng codec thừa. Sửa phụ lục cho đúng nguồn kiểm. |
| M8 | `controlled.tex:8` | Không nêu kết luận của phép chuyển miền. EVA vượt reserve 11/60 = 18,3% so với mục tiêu 10% (P(X≥11 \| p=0,1) = 0,034). Bài chỉ viết "assesses whether that description can be retained". Reserve 8 ms chỉ giữ 33% payload. | `2026-12-07_huong3_ran_validation/REPORT.md` bảng cận payload. Tính tail nhị thức trong mục C. | Nêu rõ calibration không chuyển được sang EVA ở mức rủi ro danh nghĩa. |
| M9 | `native_results.tex:3`, `retirement_results.tex:4` | Trục khoảng cách gần như không có tác dụng. `native.cc` không đặt pathloss model nên dùng Friis mặc định. UE bảo vệ dùng MCS 28 ở 100% DCI tại 120 m, 99,8% tại 360 m, 84,8% tại 650 m (EPA). TBS trung vị 2.196 B ở cả ba khoảng cách. Đa dạng kênh thực chất chỉ là EPA so với EVA. | `ack/native/native.cc` (không có `PathlossModel`), ns-3 `lte-helper.cc:130-135`. Thống kê MCS từ `ack/truth_epa`. | Dùng mô hình suy hao thực tế (3GPP UMa/UMi), có UE biên ô, báo phân bố MCS. |
| M10 | `retirement_results.tex:6`, `native_results.tex:5` | Kết quả hai đỉnh và sàn từ chối. Mọi ca gate mở đều từ chối đúng 7 gói (378 = 54×7), dùng 7 trong 8–13 miss cho phép. Ở incumbent, các ca gate mở chỉ có hai kiểu, hoặc "chỉ 7 gói từ chối là miss" (slack 1–3 gói), hoặc hỏng nặng (rate 5 trễ 184–188/264, khoảng 71%). Compliance nhị phân 5% vì vậy đo chuyện dung lượng có vượt tải hay không, ít liên quan điều khiển deadline. | `rescore_receiver.json` (`declined`), `gains_by_coordinate.txt` (slack theo rate). | Quét tải liên tục, báo thêm chỉ số liên tục (miss của gói sau switch, phân vị trễ), báo riêng tác dụng của chính sách từ chối. |
| M11 | Tiêu đề, `introduction.tex:3-5`, `native_results.tex:8` | Thành phần MEC chỉ mang tính danh nghĩa. Hai replica gửi vào cùng bearer qua đường 0,4 và 0,9 ms, không có hàng đợi compute. Mốc đổi replica không ảnh hưởng (54/54 ca cùng nhãn, oracle không thêm ca). Backlog "kế thừa" được bơm nhân tạo (32 gói ở 319 ms, đúng điều kiện mở gate). Bỏ việc đổi replica thì bài toán vô tuyến không đổi. SYS5 thêm compute dị thể cũng ra 0 thay đổi nhãn. | `ack/native/native.cc` đoạn tạo traffic (prefill 2 thêm 32 gói ở t=319). `2026-12-08_huong3_closed_loop/REPORT.md`, `2026-12-08_huong3_sys5/SYS5_REPORT.md`. | Hoặc bỏ khung "RAN–MEC cutover", hoặc dựng kịch bản backlog sinh ra tự nhiên từ cutover (compute queue, đường khác bearer). |
| M12 | `system.tex:15`, `native_results.tex:13` | Incumbent được tinh chỉnh quanh một vách lỗi của mô hình PHY ns-3, và bản vá scheduler đổi hành vi HARQ. Độ trễ bật spare 3 ms chọn từ một ca witness mà TB 2.385 B (26 PRB, MCS 28) có TBLER 0,27 còn TB 2.196 B (24 PRB) có TBLER 0. Bản vá còn hoãn HARQ retx khi RBG cũ bận (thay vì dời sang RBG khác như stock) mỗi khi chế độ bảo vệ bật. Đảo nhãn từng gói vì vậy trộn tác dụng nhân quả với đặc tính error model khi không có OLLA và với lệch chuỗi số ngẫu nhiên. | `2026-12-07_huong3_system_recovery/CAUSE.md`. `ack/native/rr-ff-mac-scheduler.cc:693-697`. Ví dụ EPA id 75, arm receiver dùng TB 3.542 B và có 1 HARQ retx, incumbent dùng 2.385 B và 0 retx sau 336 ms. | Ghi rõ trong bài, thử MCS backoff hay OLLA, ước lượng mức nhiễu của chỉ số đảo nhãn bằng các cặp arm gần tương đương. |
| M13 | `introduction.tex:7-12`, `ref.bib` | Tổng quan quá mỏng cho bài journal (14 tài liệu). Thiếu lập lịch có deadline trong LTE/NR (EDF, M-LWDF), chuyển giao giữ gói và data forwarding, migration dịch vụ MEC, scheduler work-conserving và slicing có cam kết PRB, URLLC preemption. | `ref.bib` 14 mục. | Bổ sung theo protocol literature của repo. |
| M14 | `p1_results.tex`, `extension_results.tex:3-10` | Panel tổng hợp được thiết kế sao cho kết quả gần như định trước. Ở P1, cận của RAN thắng 658/672 vì floor 2 đoạn không biểu diễn được dip cộng recovery 4 mức. Contract luôn hợp lệ theo cấu tạo nên 0 duyệt sai là hệ quả trực tiếp của Prop. 1. Ở panel thứ hai, giả thuyết đảo duyệt được ghi verdict `NOT_OBSERVED`, bài viết thành "sensitive to the tested profile shapes". | `2026-12-07_huong3_p1/summary.json` (`winner RAN 658`), `2026-12-07_huong3_p7_generalization/summary.json` (`verdict: NOT_OBSERVED`). | Trình bày P1 như ví dụ minh họa, nêu verdict âm của panel thứ hai đúng tên gọi. |

### Minor

| ID | Vị trí | Phát hiện | Bằng chứng | Đề xuất sửa |
|---|---|---|---|---|
| m1 | `receiver_findings.tex:5` | "The request precedes the last planned burst release in 11 EPA and eight EVA" thực ra đo lần mượn đầu, không phải request. Request luôn gửi ở 336 ms. Chữ "request" dùng cho cả retirement request lẫn lệnh mượn. | `ack/phase_diagnostics.py` (so `first_loan` với slot burst cuối). | Đổi thành "first loan", tách thuật ngữ. |
| m2 | `native_results.tex:13` | "An initial radio variant that lends before the source has drained creates eight inherited deadline reversals" mô tả sai. Biến thể đó chỉ bật 2 PRB nhàn rỗi từ 210 ms, không mượn của UE cạnh tranh, và cứu 48 gói cũ. | `cutover_sched/shared/truth_results.json`, `system_recovery/CAUSE.md`. | Sửa mô tả, nêu cả 48 gói được cứu. |
| m3 | Hình `fig:receiver_timing` | Trục "Episodes requesting a loan" gồm 27/54 ca mà loan chuyển 0 PRB. | `competitor_and_gate.json`. | Vẽ thời điểm PRB thực sự chuyển, tách theo profile. |
| m4 | `p1_results.tex:18`, `extension_settings.tex:11` | "Full-input certificate" ở P1 dùng cận kế hoạch, "full-input reference" ở panel block dùng capacity thực và offset thật sau ca. Hai tên gần giống nhau cho hai đại lượng khác hẳn. | Hai câu trích. | Đổi tên một trong hai. |
| m5 | `method.tex:82` | "when the encoding relaxes the arrival envelope or lowers the service floor" nên ghi "và/hoặc, các đầu vào khác giữ nguyên". | Đọc chứng minh Prop. 2. | Sửa câu chữ. |
| m6 | `discussion.tex:3` | "The competitor queue estimate is useful for deciding whether to lend" không có bằng chứng trong bài. So sánh lịch mượn mù chỉ có ở báo cáo closed_loop. | `2026-12-08_huong3_closed_loop/REPORT.md` mục đối chứng blind. | Đưa ablation vào bài hoặc bỏ câu. |
| m7 | `retirement_results.tex:4` | Trace fading EVA 60 km/h nhưng UE đứng yên (`ConstantPositionMobilityModel`). | `ack/native/native.cc`. | Ghi rõ là giả định. |
| m8 | `extension_results.tex:17-19`, Bảng `tab:block_risk` | Đếm duyệt trên mọi ca compliant, kể cả ca vi phạm contract (duyệt may mắn). Nếu yêu cầu contract hợp lệ thì slot 64 B/8 ms còn 186 (không phải 212), cap 96 B còn 184 (không phải 210). Tỷ lệ vi phạm thực tế chênh nhau từ 0/600 tới 58/600 nên so độ phủ không ở cùng mức rủi ro. | `2026-12-07_huong3_p5/coverage.csv` cột `joint_valid_approve`. | Báo cả hai, hoặc so ở cùng tỷ lệ vi phạm thực. |
| m9 | `native_results.tex:13` | "the spare group and bounded refusals improve compliance over stock on two paired panels" không có số và không nói nguồn lợi ích là 2 PRB bị ns-3 bỏ phí. | Xem C4. | Đưa số và giải thích. |

### Kiểm toán phần toán (mục 1 của yêu cầu)

| Phát biểu | Kết luận | Cách kiểm |
|---|---|---|
| Đệ quy hàng đợi và dạng mở (eq. queue, eq. workloadexact) | Đúng | Quy nạp tay, và `random_props.py` so dạng đóng với mô phỏng trên mọi trace khả thi của 6.000 instance, 0 sai lệch |
| Số gói trễ đúng của cohort (eq. exactcohort) | Đúng | Kiểm ba trường hợp tay, `random_props.py` 0 sai lệch |
| Cận backlog Q_j và cohort cap z_j (eq. backlog, eq. cohort) | Đúng, giả thiết đủ (FIFO, work-conserving, s_i là capacity, một offset cố định) | Cài lại độc lập trong `p1_oracle_check.py`, khớp 672/672 cận của dự án |
| Prop. 1 (admission bound) | Đúng như phát biểu | 0 phản ví dụ trong 6.000 instance ngẫu nhiên với service ngẫu nhiên ≥ floor, mọi q0 ≤ q_max, mọi offset |
| Ví dụ partition (method.tex:45), ví dụ clock (method.tex:62), ví dụ bucket (method.tex:117) | Đúng | Tính tay, ghi trong ghi chú làm việc |
| Prop. 2 (monotonicity), gồm cả bước closure | Đúng | Chứng minh từng hạng, `random_props.py` 0 vi phạm |
| Exact robust reference, bậc M ≤ M* ≤ U_full ≤ U_enc | Đúng với điều kiện encoding nới cận và cùng clock/backlog | Tính lại trên P1, khoảng cách trung bình 0,193 và 0 khớp |
| Block lift (eq. block_lift) và tính sắc của nó | Đúng, kể cả phát biểu sắc cho từng khoảng riêng | So với cực tiểu vét cạn trên mọi lịch capacity khả thi, 0 sai lệch |
| Closure (eq. closure) và tính tối đại sub-additive | Đúng | Lập luận chuẩn của network calculus |
| Phụ lục B (xác suất) | Đúng, tầm thường | Đọc |
| Property 1 | Đúng nhưng là hệ quả nhân quả hiển nhiên. Giả thiết chỉ được thỏa trong mô phỏng vì kênh điều khiển không chiếm tài nguyên. Phát biểu "inherited packets" không gồm gói mới sau switch | Đọc chứng minh, `prefix_check.txt` |

Không có mệnh đề toán sai. Điểm yếu toán học là mức mới (đa phần là network calculus đã biết trên cửa sổ hữu hạn) và Property 1 tầm thường.

---

## (C) Bảng lần số liệu

MATCH nghĩa là tôi tính lại được từ raw/JSON bằng script của mình hoặc tìm thấy đúng số ở file nguồn kèm cách tính. TRACE nghĩa là tìm thấy ở summary của dự án nhưng không tính lại từ raw.

| # | Số trong bản thảo | Vị trí | Nguồn | Cách kiểm | Trạng thái |
|---|---|---|---|---|---|
| 1 | 324 cặp episode | abstract | `ack/truth_*/manifest.json` | 162+162 run, 7 arm | MATCH (nhưng 216 trùng byte, xem C3) |
| 2 | Trung vị mượn sớm 3 ms (345 so với 348) | abstract, `receiver_findings.tex:5` | raw `loan` site=1 | `rescore_receiver.py` | MATCH |
| 3 | Bảng I, 56 ô (87/11253/0/0 … 73/11259/0/0) | `ledger/receiver_rows.tex` | raw CSV | `rescore_receiver.py` tính lại từng ô | MATCH 56/56 |
| 4 | Ca EPA mất compliance, 10→19 trên 216, 12 gói sau switch trễ, 3 hồi phục | `receiver_findings.tex:3` | raw id 75 | `rescore_receiver.py` | MATCH |
| 5 | Ca EVA 28→7 trên 216 | `receiver_findings.tex:3` | raw id 77 | `rescore_receiver.py` | MATCH |
| 6 | Receiver ít hơn expiry 4 (EPA) và 5 (EVA) miss | `receiver_findings.tex:3` | Bảng I | hiệu số | MATCH |
| 7 | Trung vị 345/347/348 ms ở cả hai kênh | `receiver_findings.tex:5` | raw | `rescore_receiver.py` | MATCH |
| 8 | 11 EPA và 8 EVA trước slot burst cuối | `receiver_findings.tex:5` | raw `plan` + `loan` | `rescore_receiver.py` | MATCH (đo lần mượn đầu, xem m1) |
| 9 | Request 280–496 B, reply 16 B | `receiver_findings.tex:5` | raw `request` | `rescore_receiver.py` trên 54 ca gate mở | MATCH |
| 10 | 54 ca gate mở mỗi kênh | `receiver_findings.tex:5` | raw `gate` | `rescore_receiver.py` | MATCH |
| 11 | MAC so sánh, 108 ca EVA, 53 so với 56, miss 6.888/6.740/6.865, 0 đảo nhãn | `mac_comparison.tex:4` | `ack/mac_confirm/` | `rescore_receiver.py` | MATCH |
| 12 | 540/540, 520, 520, 520 | Bảng `tab:p1_oracle` | `p1/raw.jsonl` | `p1_oracle_check.py`, cài lại certificate, oracle vét cạn, FIFO | MATCH |
| 13 | Khoảng cách trung bình 0,193 và 0 | `p1_results.tex:5` | `p1/raw.jsonl` | `p1_oracle_check.py` | MATCH |
| 14 | 450/540 và 0,407 | `p1_results.tex:5`, bảng | `p1/summary.json` (`decision_funnel`, `count_decomposition`) | đọc summary | TRACE |
| 15 | 0/658/14 và 25/188/459 | Bảng `tab:p1_marginal` | `p1/summary.json`, `p1/diagnostic_68b.json` | đọc summary | TRACE |
| 16 | 336/540, 31/540, 476/488, 506/516, 44 và 336/496 | `p1_results.tex:37-57` | `p1/summary.json`, `diagnostic_68b.json` | đọc summary | TRACE |
| 17 | 14,43% và 5,56%, 32/96 nhóm, 8 nhóm | `p1_results.tex:27` | `p1/summary.json` (`alignment`) | đọc summary | TRACE |
| 18 | 25/576, 384, 1.342/2.452, 1.742, 1.329/13/413, 1.580, 0,53 pp | `extension_results.tex:4` | `p7_generalization/summary.json` | đọc summary, 13/2452 = 0,530% | TRACE |
| 19 | Bảng `tab:block_risk` 16 ô, 70,6%, 94,5%, 95,8%, 474/490, 110 | `extension_results.tex:17-32` | `p5/coverage.csv` | đối chiếu từng ô | TRACE (khớp, xem m8 về mẫu số) |
| 20 | 5.664 gói, 1.835, 61, 109, Bảng `tab:native_mac` | `queue_radio.tex:6-23` | `p6/summary.json`, `p6/mapping_diagnostic.json` | đối chiếu, 12 = 7 RR + 5 PF | TRACE |
| 21 | 3,0 ms, 24/48, 1.800 nhãn, 6.337 slot | `queue_radio.tex:6,25` | `p6/REPORT.md` | đọc | TRACE |
| 22 | 33,0%, 7/96, 11/60 | `controlled.tex:8` | `ran_validation/REPORT.md` | đọc bảng | TRACE (cell 25 PRB, xem M6) |
| 23 | 31/54 và giảm 4 miss | `native_results.tex:8` | `closed_loop/dev_comparison.json` | `tools/check_legacy.py` có assert, tôi đọc REPORT | TRACE |
| 24 | 18 ca nặng, 15 ca | `native_results.tex:11` | `cutover_sched/native/dev_results.json` | đọc REPORT | TRACE |
| 25 | 8 gói cũ trên panel 180 ca | `native_results.tex:13` | `cutover_sched/shared/truth_results.json` | đọc JSON, `old_new_late` 8 | MATCH số, sai mô tả (m2) |
| 26 | 49→56/108, 17 gói cũ | `native_results.tex:13` | `closed_loop/late_eva_summary.json` | đọc JSON | MATCH số, thiếu 62 gói được cứu (M1) |
| 27 | 11.673 lịch, 1.944 nhãn, 144 cận | `appendices.tex:45` | `long_paper/selfcheck.log`, `audit.json` | grep | MATCH số, SAI nguồn (kiểm panel không có trong bài, M7) |
| 28 | 64 B để lại 6 record, 56/60/68 B | `method.tex:91`, `settings.tex:9` | tính | 40 + 4k | MATCH |
| 29 | Hash đầu vào bảng ledger | `ledger/receiver.json` | `sha256sum` hai file truth | so hash | MATCH |
| 30 | Rank calibration ⌈(n+1)(1−α)⌉ = 88 với n=96 | `settings.tex:16` | tính | ⌈97×0,9⌉ | MATCH |

Không có MISMATCH. Không có số CANNOT TRACE trong 30 số đã chọn.

Phép tính phụ (`capacity_knife_edge.txt`, bảng TBS lấy từ mã ns-3)

| Đại lượng | Giá trị |
|---|---|
| TBS MCS 28, 24 PRB (stock, 2 UE) | 2.196 B/ms |
| TBS MCS 28, 26 PRB (spare) | 2.385 B/ms |
| TBS MCS 28, 38 PRB (spare + 4 RBG mượn) | 3.542 B/ms |
| Tải rate 3/4/5 (530 B/gói) | 1.590 / 2.120 / 2.650 B/ms |
| Tải/dung lượng 24 PRB | 0,724 / 0,965 / 1,207 |
| Tải/dung lượng 26 PRB | 0,667 / 0,889 / 1,111 |
| Tốc độ xả sau burst ở rate 4 | +76 B/ms (24 PRB), +265 B/ms (26 PRB) |
| Sign test fixed 332 so incumbent | EPA 5–0 p=0,031, EVA 8–0 p=0,0039. Theo tọa độ (3 và 5 tọa độ) p=0,125 và 0,031 |

---

## (D) Cơ hội bị bỏ sót và điều reviewer sẽ đánh trước

### D1. Đường đánh đổi "bảo vệ gói cũ so với lợi ích" đã nằm sẵn trong dữ liệu

Số miss của các ca có cho mượn thật (prefill 2, UE cạnh tranh ổn định), theo arm incumbent / 332 / 340 / receiver 1 ms / expiry, lấy từ `ack/truth_*/scored.jsonl` (tổng khớp với `rescore_receiver.py`)

| Tọa độ (m, rate) | EPA, 3 lặp | EVA, 3 lặp | Lần mượn đầu của receiver |
|---|---|---|---|
| Rate 3 và 4 | 16/18 ca toàn 7 hoặc 8 ở mọi arm. Ngoại lệ (360 m, rate 4, lặp 0) 10/7/7/19/23 và (650 m, rate 3, lặp 1) 68/34/44/53/53 | 120 m và 360 m gần như toàn 7 (ngoại lệ 360 m rate 4 lặp 2, 28/7/7/7/7). 650 m hỏng ở incumbent (18–210 miss), 332 cứu nhiều nhất | 341–346 ms ở 120/360 m, 345–348 ms ở 650 m |
| 120 m, rate 5 | 188/7/7/97/97, 184/7/7/88/88, 186/7/7/95/95 | 188/7/7/97/97, 185/7/7/94/94, 186/7/7/95/95 | 348 ms |
| 360 m, rate 5 | 186/21/14/119/119, 186/108/109/186/186, 184/7/7/88/88 | 188/7/7/97/97, 188/7/7/97/97, 191/32/33/120/120 | 348 ms |
| 650 m, rate 5 | 209/151/179/209/209, 188/7/7/113/113, 188/45/44/174/174 | 264/167/264/264/264, 234/8/36/157/157, 264/253/264/264/264 | 348 ms |

Đọc bảng. (a) Ở rate 5, mượn từ 332–340 ms đưa ca từ khoảng 71% gói trễ xuống còn đúng 7 gói bị từ chối, tức là cứu toàn bộ ca. Mượn từ 348 ms chỉ giảm một nửa và ca vẫn hỏng. (b) Mọi lợi ích nhị phân của 332/340 nằm ở các ô này (EPA 5 ca trên 3 tọa độ, EVA 8 ca trên 5 tọa độ). (c) Receiver rule không mượn sớm được ở đúng những ô cần mượn.

Kết quả đáng giá có thể viết được. Ở EPA, mốc 340 ms trội Pareto receiver rule (92 so với 86 ca, ít hơn 809 miss, 0 đảo nhãn mọi loại). Ở EVA, bảo vệ 7 gói cũ (mốc 340 so với expiry) tốn 5 ca đạt và 739 miss của chính luồng đó, trong khi mốc 340 còn cứu 67 gói cũ. Panel dev đã có 5 mốc cố định 332/336/340/344/348 ms (`ack/study.py`, arm `fixed{t}`, thư mục `ack/dev_epa`, `ack/dev_eva`), đủ để vẽ đường đánh đổi mà không cần chạy thêm. Điều kiện cần là xác nhận lợi ích này còn khi baseline có scheduler xét buffer (xem C4). Nhiều khả năng nó mất đi, vì UE cạnh tranh ổn định không dùng phần padding.

### D2. Mệnh đề âm sạch về cổng receiver

Với FIFO trong một bearer, gói cũ mới nhất xếp cuối. Nếu nó trễ thì thời điểm settled của cả danh sách bằng deadline của nó, nên cổng receiver trùng expiry. Dữ liệu xác nhận ở 18/18 ô rate 5 có cho mượn. Đây là kết quả gọn, có thể phát biểu và chứng minh trong vài dòng, giải thích vì sao 20 vòng tinh chỉnh RTT, ideal telemetry, mất reply đều ra cùng nhãn. Nó chuyển bài từ "cơ chế không có lợi" thành "giới hạn cơ bản của cổng an toàn dựa trên settlement".

### D3. Đo native có giá trị riêng

Phép đo P6 cho thấy ở đầu cửa sổ có 109 gói đã rời TX buffer nhưng chưa reassemble, trung vị MAC→reassembly 3 ms, và grant MAC dùng làm service gây duyệt sai ở mọi deadline (`p6/summary.json`). Đây là bằng chứng thật rằng cận chỉ dựa trên hàng đợi phía phát bỏ sót công việc đang bay. Có thể thành một phần chính nếu đo lại trong cell 50 PRB.

### D4. Quy tắc phía phát tốt hơn mà không cần tín hiệu

SYS4 sensitivity (`2026-12-08_huong3_sys4/SYS4_REPORT.md`) có MAC drain 0 ms đạt 144/324 so với 137 của receiver và 134 của expiry, 0 đảo nhãn quan sát. v07 chỉ đưa panel 108 ca nơi ba quy tắc hòa nhau. Lưu ý SYS4 tái dùng 36 run ID nên chỉ mô tả, cần panel mới để khẳng định.

### D5. Mức nhiễu của chỉ số đảo nhãn từng gói

Ở ca id 75, arm receiver dùng TB 3.542 B và có một HARQ retx, incumbent dùng 2.385 B và không retx. Tổng HARQ retx giữa các arm không khác nhiều (`harq_by_arm.txt`). Ước lượng phần đảo nhãn do lệch chuỗi ngẫu nhiên (ví dụ so receiver 1 ms với 4 ms, chỉ lệch 2 ms) sẽ cho biết 4–17 gói "bị hại" có ý nghĩa hay không.

### Reviewer IEEE mạnh sẽ đánh trước

1. Cơ chế đề xuất không có lợi ích, bị mốc cố định vượt (C1, C2).
2. Baseline yếu do artifact ns-3, không có scheduler xét buffer, stock không có trong bảng chính (C4).
3. Điểm vận hành sát vách dung lượng, workload tất định, backlog bơm tay, rate 5 vượt dung lượng (C4, M10, M11).
4. Cỡ mẫu hiệu dụng nhỏ và các lần lặp tương quan (C3).
5. Lý thuyết không dùng trong hệ thống, lý thuyết là network calculus đã biết (M5).
6. Property 1 tầm thường, tín hiệu điều khiển không tốn tài nguyên (M4).
7. Kênh không thực tế (Friis, MCS 28 gần như mọi nơi), một cell, hai UE, LTE thay vì NR (M9).
8. Báo cáo chọn lọc (gói được cứu, so sánh multi-bucket, verdict chuyển miền) (M1, M7, M8).

---

## (E) So với báo cáo đọc sâu của reviewer khác

Đọc `2026-12-08_huong3_deep_read/REPORT.md` sau khi đã viết xong A–D và F.

### Đồng ý

| Điểm của deep_read | Ý kiến của tôi |
|---|---|
| Nhãn TỆ cho claim hiệu quả. Receiver rule không thêm ca so với fixed expiry, MAC drain bằng hoặc hơn (mục 1, 4) | Đồng ý. Tôi tái lập đủ 56 ô Bảng I và panel MAC từ raw, khớp từng số (C1, M4). |
| Mức tăng lớn từ RBG cuối 2 PRB mà RR của ns-3 bỏ phí, cộng ngân sách bỏ 7 gói, tương tác kiểu vách (mục 3.4) | Đồng ý. Tôi kiểm trực tiếp mã scheduler gốc và bản vá, và số 92/97/140, 81/81/124 trong JSON (C4). |
| Benchmark sát dung lượng, tải 0,97 và 0,89 ở rate 4, rate 5 vượt dung lượng (mục 3.5) | Đồng ý, số khớp với `capacity_knife_edge.txt`. Tôi thêm hệ quả định lượng là tốc độ xả sau burst tăng ×3,5 nhờ 2 PRB. |
| Đổi mốc route không có đòn bẩy vì hai đường chỉ chênh 0,5 ms vào cùng bearer (mục 3.3) | Đồng ý (M11). |
| Lý thuyết và hệ thống không nối với nhau (mục 3.2) | Đồng ý (M5). |
| Property 1 đúng | Đồng ý là đúng. Tôi bổ sung rằng nó là hệ quả nhân quả hiển nhiên và giả thiết chỉ thỏa vì kênh điều khiển không tốn tài nguyên (M4). |
| Certificate full-input trùng tham chiếu exact 520/540 | Đồng ý, và tôi kiểm độc lập bằng cài đặt riêng (672/672 cận và worst count khớp, 0 phản ví dụ trong 6.000 thử ngẫu nhiên). Deep_read chỉ dẫn số từ báo cáo. |
| Không cứu v07 thành bài hiệu quả. Rủi ro novelty nếu cứu thành bài lý thuyết | Đồng ý. Phần certificate phần lớn là network calculus đã biết trên cửa sổ hữu hạn (M5). |

### Không đồng ý hoặc cần sửa

| Điểm của deep_read | Vấn đề | Bằng chứng |
|---|---|---|
| "Mượn RBG lại là trò chơi tổng bằng không với UE cạnh tranh" (mục 3.3) | Trong mô phỏng này mượn RBG không phải tổng bằng không. RR của ns-3 chia RBG đều bất kể buffer, UE cạnh tranh ổn định chỉ dùng 48,2% TBS được cấp. Loan "fit" lấy lại padding nên không hại UE cạnh tranh và cứu được ca rate 5 từ khoảng 186 miss xuống 7. Ở profile burst, loan chuyển 0 PRB. Đây là artifact thứ hai của ns-3, deep_read chỉ nêu artifact 2 PRB. | `competitor_padding.txt`, `competitor_and_gate.json`, bảng D1 |
| "Ở khoảng cách xa MCS thấp hơn nên càng quá tải" (mục 3.5) | Gần như không đúng. Không đặt pathloss model nên ns-3 dùng Friis. MCS 28 chiếm 100% DCI ở 120 m, 99,8% ở 360 m, 84,8% ở 650 m (EPA). TBS trung vị 2.196 B ở cả ba khoảng cách. | M9 |
| "Cho mượn trước khi gói cũ settle làm 8 gói cũ thành trễ" được giữ như quan sát cơ chế (mục 4) | Lặp lại cách trình bày một chiều của bài. Con số 8 đến từ biến thể bật 2 PRB nhàn rỗi từ 210 ms (không mượn của ai), biến thể này cứu 48 gói cũ. Mượn sớm ở 332/340 ms cứu 107/167 và 80/67 gói cũ, làm trễ 0/4 và 0/7. Tác động ròng lên gói cũ là dương rõ. | M1, m2 |
| "Receiver feedback chỉ cho mượn sớm khoảng 3 ms ở trung vị, lúc phần lớn burst đã phát" (mục 3.3) | Đúng nhưng chưa đủ sâu. Vấn đề là cấu trúc chứ không phải độ lớn. Khi gói cũ mới nhất trễ thì cổng receiver trùng expiry, nên ở 18/18 ca rate 5 có cho mượn, lần mượn đầu luôn là 348 ms. Mượn sớm chỉ xảy ra ở ca đã đạt sàn. | C2, D2 |
| Bảng mục 1 ghi fixed 332 "4 gói cũ đảo ở EVA" | Thiếu 1 đảo nhãn UE cạnh tranh ở EVA, thiếu 107/167 gói cũ được cứu, và không nêu rằng ở EPA fixed 332/340 trội Pareto receiver rule trên mọi cột. | C1, `rescore_receiver.json` |

### Deep_read bỏ sót

1. Mẫu số bị thổi phồng. 216/324 ca trùng byte ở mọi arm, 54 ca nữa loan chuyển 0 PRB, chỉ 27 ca mỗi kênh có can thiệp thật, các lần lặp tương quan mạnh (C3).
2. Ba lớp đảo nhãn. Receiver rule làm 12–16 gói của chính luồng bảo vệ phát sau switch thành trễ ở EPA, abstract không nhắc (M2).
3. "Zero competing reversals" gần như theo cấu trúc, UE cạnh tranh burst trễ 74% ở mọi arm (M3).
4. Ba testbed vô tuyến khác nhau mà bài không nói (25 PRB so với 50 PRB) (M6).
5. v07 bỏ so sánh multi-bucket bất lợi nhưng vẫn giữ lời hứa ở `method.tex:117` và bảng codec, phụ lục C dẫn số kiểm của panel đã bỏ (M7). Deep_read có nêu 322 so với 309 trong lịch sử nhưng không chỉ ra việc v07 che nó.
6. Verdict chuyển miền reserve bị để ngầm (EVA 18,3% so với 10%) (M8).
7. Bản vá scheduler đổi hành vi HARQ retx, incumbent tinh chỉnh 3 ms quanh vách TBLER (M12).
8. Kết quả có thể viết từ dữ liệu sẵn có là mệnh đề âm "cổng receiver trùng expiry khi gói cũ mới nhất trễ" và đường đánh đổi theo mốc mượn trên panel dev (D1, D2).

### Phần deep_read nêu mà tôi không kiểm

Mục 3.1 (256 B duyệt 476/550 gần full-input 488/550 ở P7 literature), mục 3.2 (SYS2, 28 cơ hội thiếu sàn do DCI chỉ cấp retransmission), mục 3.6 (SMEC 28.784 mẫu, inference 15–44 ms), audit 0/173.568 của Property 1. Các số này không có trong v07 nên tôi không lần. Khuyến nghị chuyển sang kiểm đòn bẩy trên log SMEC thật là hướng mới, nằm ngoài phạm vi kiểm toán này. Tôi đồng ý với điều kiện "baseline đầy đủ như hệ thật" ở mục 5 và bổ sung rằng baseline phải gồm scheduler xét buffer, không chỉ cấp đủ RBG cuối.

---

## (F) Những gì tôi chưa kiểm được

- Không chạy lại ns-3. Mọi kết luận về cơ chế PHY (vách TBLER ở MCS 28, tác động hoãn HARQ retx) dựa trên log có sẵn và đọc mã, chưa tách riêng bằng thí nghiệm. Mức chắc chắn trung bình.
- Không tính lại từ raw các số của panel reserve (33,0%, 7/96, 11/60), panel block P5, panel P7 và phép đo P6. Tôi chỉ đối chiếu với summary/CSV của dự án (TRACE).
- Không chấm lại panel dev và các panel closed_loop từ raw, chỉ đọc JSON tổng hợp.
- Không chạy lại kiểm TCP/UDP loopback.
- Không kiểm tài liệu trích dẫn với nguồn chính thức (không dùng mạng theo quy định của nhiệm vụ). Các mục arXiv 2026 và NSDI 2026 cần kiểm theo `notes/literature/search_protocol.md` trước khi nộp.
- Không xem trực quan hình `p1_alignment.pdf`.
- Phân tích "lợi ích sẽ mất nếu dùng scheduler xét buffer" là suy luận từ tỷ lệ dùng TBS 48%, chưa có thí nghiệm.
