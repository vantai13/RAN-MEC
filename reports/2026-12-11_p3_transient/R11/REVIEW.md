# R11 · Kiểm tra độc lập kết quả P1

**Người thực hiện** Doan Van Tai. Kiểm tra và phân tích có hỗ trợ của Codex, ngày 11/12/2026. **Hoàn tất qua hai phiên.** Phiên 1 khóa quy ước, kiểm checksum, chấm Part A, chọn mẫu, build replay instrumented và tạo raw UL, bảng ô/tile cùng bảng cửa sổ sơ bộ của Part B. Phiên 1 dừng ở giới hạn lượt dùng sau khi tác vụ GPU gặp lỗi ghi CSV và probe chưa xuất kết quả. Phiên 2 giữ các artifact đó, hoàn tất probe, truy nguyên, đối chứng tải, kiểm bằng tay và tái lập R3. [Brief R11](../briefs/R11_review_P1.md) · [Quy ước khóa](CHOICES.md) · [Ghi chú tiếp tục](CLAUDE_NOTE.md)

**Kết quả chính.** Ở 30 FPS, D = 100 ms, B cố định 2 Mbps có **1.099/54.966** miss ở driving và **536/26.726** ở weak-signal. R1 dẫn đầu của P1 có **1.128** và **716** miss ở Q gần 2 Mbps. Ở trần 8 Mbps, B còn cách C+ **1.001** và **2.250** frame, trong khi C+ đạt Q cao hơn. Khi thêm UE mobile ở tải danh định 0,8, miss good tăng **4,165 pp** với send-all + FIFO, **1,100 pp** với send-all + SMEC-style EDF và **0,788 pp** với R1 + EDF. Đối chứng tăng tải bằng một luồng good cho mức tăng tương ứng **0,605**, **0,153** và **0,116 pp**.

**Phạm vi.** Part A giữ bốn recording T-Mobile driving, T-Mobile weak-signal, T-Mobile stationary-good và Verizon stationary-good, lần lượt 54.966, 26.726, 32.168 và 33.444 frame. Trần chính 8 Mbps, với 2/4/8 Mbps cho các lịch đối chiếu tĩnh và hindsight T0. Q là tổng rung danh định của frame đúng hạn chia số frame nguồn, đơn vị Mbps. Tỷ lệ miss bao gồm skip, drop và frame giao muộn hoặc chưa giao đủ. Replay T0 giữ PDO 1.400 B, F = 5 ms và guard 150 ms, với light PDO lúc restart rồi heavy PDO và base UL của epoch đó. Part B là 16 tile driving, dài 120 s hoặc phần cuối trace, 26,836 FPS mỗi UE, D end-to-end = 100 ms, GPU serial. Seed tile P1 20261212. CI 95% percentile với 5.000 lần lấy mẫu, theo block paired 30 s seed 20261211 ở A hoặc theo tile paired seed 20261213 ở B. Đây là biến thiên trong các recording đã đo. CellReplay repo GPL-3.0, SMEC artifact Apache-2.0, hồ sơ dữ liệu riêng của hai nguồn chưa xác nhận giấy phép. Mã SCReAM lưu bản BSD 3-Clause từ nguồn P1. [T0, quy ước replay](../T0/CHOICES.md) · [R9, kiểm replay và miền C](../R9/REVIEW.md) · [P1, dữ liệu và giấy phép](../P1/REPORT.md#dữ-liệu-độ-phủ-và-cách-đọc) · [CellReplay §4.2–4.4](https://www.usenix.org/system/files/nsdi25-sentosa.pdf)

## 1. Toàn vẹn và thời điểm khóa

| Claim | P1 | R11 | Nhãn |
| --- | --- | --- | --- |
| Manifest mã, input và log | SHA-256 hợp lệ | 645/645 qua `sha256sum -c SHA256SUMS` ở scratch P1 | MATCH |
| Manifest raw | SHA-256 hợp lệ | 280/280 qua `sha256sum -c SHA256SUMS` ở raw P1 | MATCH |
| Manifest báo cáo | SHA-256 hợp lệ | 13/14. `codex_last.md: FAILED`. `REPORT.md` và checksum trỏ tới manifest scratch đều khớp | MISMATCH |
| Manifest gate lịch sử | Báo cáo được đổi tên | 4/5 theo đường dẫn gốc, 5/5 khi ánh xạ `REPORT.md` thành `REPORT.gate_stop.md` | MATCH theo tên lưu trữ |
| Khóa P1 trước outcome | Khóa 15:19:25, outcome đầu 15:27 | CHOICES 1/1, mtime khóa 15:19:25.355, raw primary đầu còn lưu 15:27:40.655 (UTC+7) | MATCH theo hồ sơ |
| Sửa R3 sau outcome và giữ cả hai bản | Clamp sample âm trước EWMA, lưu bốn ô cũ và chạy lại bốn ô | Tìm thấy source/CSV/log cũ. Bản gốc 4/4 và bản chỉ thêm clamp 4/4 primary khớp từng byte | MATCH |

Khóa R11 1/1, mtime 17:21:37.736 trước log audit A 17:24. Bản dừng gate có đúng digest lịch sử. Sau khi kiểm trên các đường dẫn gốc, cảnh báo `sha256sum: WARNING: 1 computed checksum did NOT match` xuất hiện một lần cho manifest báo cáo hiện hành và một lần cho manifest gate lịch sử. Đối chiếu mtime cùng artifact còn lưu xác nhận thứ tự trong hồ sơ. [Log toàn vẹn](/home/vantai/papers/r2/p3tr/R11/logs/integrity.resume.log) · [Gate ánh xạ tên](/home/vantai/papers/r2/p3tr/R11/logs/integrity.p1_gate_mapped.log) · [Hồ sơ sửa P1](../P1/RESUME.md) · [Lượt R3 tái lập](/home/vantai/papers/r2/p3tr/R11/raw/r3_recheck.csv)

## 2. Ghép theo chất lượng và đối chứng R1, R2

| Claim | P1 / kiểm tra ban đầu trong brief | R11 | Nhãn |
| --- | --- | --- | --- |
| Driving, best existing theo miss | R1-1000+B 1.128, Q 1,96143 | B2 1.099, Q 1,96001. R1-1000 1.186, Q 1,96052 và A2 1.186, Q 1,95685 | MATCH số đếm |
| Weak-signal, best existing theo miss | R1-1000 716, Q 1,94754 | A2 714, Q 1,94657. B2 536, Q 1,95989, lấn át R1-1000 và +B | MATCH số đếm |
| B2 lấn át best ở cả hai trace | Nhận định ban đầu B2 bắt kịp hoặc hơn ở cùng chất lượng | Driving lệch Q +0,00142 Mbps cho R1, nên B2 thắng theo miss ở Q gần bằng. Weak-signal B2 hơn cả hai chỉ số | MATCH ở Q gần bằng |
| R2 cũng chỉ gửi rung 2 | Nhận định ban đầu dựa trên rung trung bình ở test và hai policy thắng trên control | R2 có Q 2,160 driving, 2,729 weak-signal, 2,723 T-Mobile control và 4,587 Verizon control. R1 thắng ở Verizon mới là lịch Q 2,056 | MISMATCH nếu áp cho cả hai control |
| Policy thích nghi nằm trên Pareto toàn phần | P1 xếp hạng chủ yếu theo miss | 0/4 recording có policy thích nghi trên front. Driving và Verizon chỉ C+. Weak-signal C/C+/C8 hòa. T-Mobile control B/B8 và C/C+/C8 | TÍNH THÊM |

B2 có ít hơn R1 dẫn đầu **29 frame** ở driving, chênh R1 trừ B2 **+0,053 pp** [−0,164; +0,260], và **180 frame** ở weak-signal, **+0,674 pp** [+0,082; +1,684]. Chênh Q lần lượt **+0,00142** [−0,00433; +0,00832] và **−0,01235 Mbps** [−0,03274; +0,00008]. Ghép Q gần nhất theo khóa còn cho thấy R2 cách C2 **466 miss, +0,18619 Mbps** ở driving và **571 miss, +0,74138 Mbps** ở weak-signal. Khoảng cách Q của cặp weak-signal lớn, nên giữ cả ΔQ khi đọc Δmiss. B2→C2 vẫn còn 377 và 373 miss ở hai recording. Với trần 8, B8→C+ giảm **1,821 pp** [0,939; 2,916] và **8,419 pp** [3,063; 14,560], đồng thời tăng Q **0,059** [0,020; 0,102] và **0,364 Mbps** [0,135; 0,625]. Đây là so sánh các lịch ở cùng trần, với Q thực giao được ghi riêng. [Ghép từng policy và CI](/home/vantai/papers/r2/p3tr/R11/raw/pareto.csv) · [So sánh paired và đối chiếu B2](/home/vantai/papers/r2/p3tr/R11/raw/a_paired_contrasts.csv)

Phụ lục chứa bốn bảng với đủ **26 lịch P1 + 9 điểm T0** mỗi recording. R11 tính từ timestamp và rung từng frame P1 và từ histogram đúng hạn từng rung của T0. Với C/C+ bỏ khỏi tập so, những policy thích nghi thực sự nằm trên front là R1-1000+B và R2+B ở driving, R2/R2+B ở weak-signal, và R1-1000/R1-1000+B/R2/R2+B ở Verizon. T-Mobile control chỉ có các lịch B trên front này. N100 ở front weak-signal là tham chiếu now-cast. B theo T0 dùng tick byte đầu trong replay để quyết định drop, khác timer ở biến thể +B. [Ngữ nghĩa B](../T0/CHOICES.md#fifo-theo-mô-tả-cellreplay-trong-paper) · [Mã tính Pareto](/home/vantai/papers/r2/p3tr/R11/audit_a.py:108)

| Link 60 s, 1.796 frame/lịch | Heavy PDO trung bình | R1-1000: miss, rung 2/4/8, Q, target 10 s cuối | R2: miss, rung 2/4/8, Q, target 10 s cuối |
| --- | ---: | --- | --- |
| Hằng 2 PDO/ms, UL/DL base 10/10 ms, light = heavy | 22,400 Mbps | 0, 0/0/1.796, 8,000, 10,909 Mbps | 0, 0/0/1.796, 8,000, 11,967 Mbps |
| T-Mobile stationary-good, đầu trace | 50,152 Mbps | 0, 1.763/31/2, 2,041, 1,801 Mbps | 0, 0/0/1.796, 8,000, 11,277 Mbps |
| Verizon stationary-good, đầu trace | 66,538 Mbps | 0, 870/924/2, 3,036, 1,871 Mbps | 0, 0/0/1.796, 8,000, 11,365 Mbps |

**R1.** Khởi động ở 8. Khi ACK đã về, numerator là byte ACK trong cửa sổ theo tick giao, còn mẫu số là tick có backlog trong cửa sổ dịch theo DL của ACK mới nhất. Hàng có frame trong tick chờ base UL/PDO cũng được tính backlog. Ở T-Mobile, target đã xuống 6,667 Mbps tại release 66 ms, ở Verizon xuống 6,000 Mbps, đủ để ladder cắt 8→4. Về cuối hai đoạn, chia target cho β = 0,9 cho ước lượng 2,001 và 2,079 Mbps, vẫn dưới ngưỡng 4. Vì vậy β góp phần lúc qua ngưỡng, còn khóa ở rung thấp chủ yếu do mẫu số backlog cùng ladder rời rạc. Dưới 2, P1 giữ sàn 2. Mười giây cuối ở hai đoạn có **0%** byte light cho R1-1000. Trên link hằng, cùng estimator và β giữ rung 8 dù mọi byte rơi vào phần được gắn nhãn light, với cùng nhịp PDO như heavy. ThroughputRule dash.js v4.7.4 dùng throughput của các lượt tải media segment đã hoàn tất và hệ số an toàn. R1 chỉ mượn quy tắc chọn representation và margin. Kiểm chẩn đoán trên cùng frame dùng byte chia thời gian first→finish, kể cả hai đầu ở độ phân giải ms, nhân 0,9. Median là **20,000/59,998/30,001 Mbps** theo thứ tự ba đoạn, với **100,0%/94,5%/97,0%** mẫu ≥8. Đây là phép đối chiếu mẫu transfer của trace, còn browser dash.js dùng HTTP timing và history của segment. [P1 estimator](/home/vantai/papers/r2/p3tr/P1/p1.cpp:304) · [Tính backlog và chọn rung](/home/vantai/papers/r2/p3tr/P1/p1.cpp:359) · [ThroughputRule v4.7.4](https://github.com/Dash-Industry-Forum/dash.js/blob/v4.7.4/src/streaming/rules/abr/ThroughputRule.js#L51-L80) · [Các đoạn 60 s](/home/vantai/papers/r2/p3tr/R11/raw/a_controls_60s.csv)

**R2.** Hai đoạn stationary đầu và fixture đều giữ 8. Trên recording đầy đủ, R2 hạ lần đầu tại **130.133 ms** ở T-Mobile, target **11,316→1,635 Mbps**, và **179.600 ms** ở Verizon, **11,233→6,800 Mbps**. Kết thúc cả hai recording, incoming rate trung bình 10 s gần **2,017/2,035 Mbps**, rung đều 2. T-Mobile có **28.264/32.168** frame chọn 2. Verizon có **951/33.444** ở rung 2 và **27.105/33.444** ở rung 4. P1 lấy nhóm với timestamp enqueue, cập nhật theo ACK, và giảm bằng `min(target, 0,85×rate)`; lúc normal cap tăng ở `1,5×rate`. Mức phát 4 cho bound khoảng 6 và mức phát 2 cho khoảng 3. Cả hai nằm dưới rung kế và ngăn hồi phục nếu chỉ có samples từ chính luồng đã giảm, không có probing/pacer trong adapter. GCC-02 §§5.1–5.5 quy định lọc nhóm theo thời điểm gói đi/đến, overuse, AIMD, giới hạn theo rate nhận và dùng pacer ở §4.1. Vì mô hình P1 cấp timestamp theo frame và rate lượng tử hóa, các kết quả này mô tả GCC delay-based adapter của P1. R2 dùng β giảm **0,85**, khác safety factor của R1. [GCC ở P1](/home/vantai/papers/r2/p3tr/P1/p1.cpp:105) · [AIMD và cap](/home/vantai/papers/r2/p3tr/P1/p1.cpp:169) · [GCC-02 §§4–5](https://datatracker.ietf.org/doc/html/draft-ietf-rmcat-gcc-02#section-5) · [Bốn lượt replay control đầy đủ](/home/vantai/papers/r2/p3tr/R11/raw/a_r2_full_controls.csv)

## 3. Vì sao các lịch cố giữ rung cao mất frame

Toàn bộ bảng dưới dùng driving với N = 54.966 và replay nguyên trạng trùng từng byte cho sáu policy chọn mẫu. R11 giữ **30 miss/policy**, PRNG Python Random seed **20261211**, lấy độc lập theo policy, không hoàn lại trong mỗi policy. CSV mẫu ghi target ước lượng tại release hoặc ghi trống với L, rung, backlog trước và sau drop, thời điểm admission/drop, epoch ở release, restart, mốc và byte service light/heavy, kể cả byte trước hạn. R4 có tử số byte service và mẫu số backlog của mẫu gần nhất. R5 có media target, cwnd và ACK rate, tách hàng RTP khỏi hàng link. [Mẫu 180 frame](/home/vantai/papers/r2/p3tr/R11/raw/a_sample_mechanisms_180.csv) · [Số đếm theo epoch](/home/vantai/papers/r2/p3tr/R11/raw/a_loss_epochs.csv) · [Điều kiện lỗi từng frame](/home/vantai/papers/r2/p3tr/R11/raw/a_loss_mechanisms.csv)

| Claim | P1, miss (%) | R11, miss · skip / drop / giao trễ / chưa đủ | Nhãn và cơ chế |
| --- | --- | --- | --- |
| N100 | 25.781 (46,904) | 25.781 · 2.968 / 0 / 22.813 / 0 | MATCH · information model và epoch |
| N10 | 20.253 (36,846) | 20.253 · 5.454 / 0 / 14.799 / 0 | MATCH · information model, epoch và quyết định skip |
| R4-proxy | 7.855 (14,291) | 7.855 · 7.330 / 0 / 525 / 0 | MATCH · proxy pause trên service quan sát |
| R4-proxy+B | 45.731 (83,199) | 45.731 · 817 / 44.903 / 11 / 0 | MATCH · tương tác proxy, stale drop và epoch |
| R5 | 21.638 (39,366) | 21.638 · 0 / 919 / 20.712 / 7 | MATCH · epoch chi phối, discard upstream xuất hiện |
| L | 17.066 (31,048) | 17.066 · 0 / 17.010 / 56 / 0 | MATCH · hành vi latest-frame-only trong brief |
| So tỷ lệ miss với A 8 Mbps | A 1.921 (3,495), các lịch trên cùng R3 thua A | Khớp số miss. Rung gửi trung bình R4-proxy+B **4,591** và R5 **6,334** Mbps, Q **1,253/3,890** | MATCH về miss, MISMATCH nếu coi mọi lịch có chất lượng gần 8 |

- **N100/N10.** Capacity quá khứ lấy từ heavy PDO. Phép thử byte dùng D trọn vẹn và queue byte, trong khi service dùng light tại đầu epoch rồi heavy, vẫn giữ base đã lấy lúc restart. N100 có **22.623/22.813** frame giao trễ mang base >100 ms và **22.800/22.813** giao trễ chỉ dùng heavy. Epoch N100 ID 9274 có base **392 ms** và **20.856** frame vào epoch đều miss. Mẫu N100 frame 11684 tại **389.466 ms** đọc **49,84 Mbps**, chọn rung 8 với **366.663 B** backlog, nhận **0 B** trước deadline và giao **33.333 B heavy** tại **389.860 ms**. Đối với N10, **10.916/14.799** giao trễ mang base >100 ms, **5.039/5.454** skip có backlog, thêm biến động cửa sổ ngắn. Mẫu N100 có 27 ca base > deadline và 3 skip, N10 lần lượt 17 ca base, 8 skip và 5 ca first service trễ khác. Mười ba giao trễ N100 có light và 42 giao trễ N10 có light. Vì vậy đối chiếu heavy-với-light chỉ giải thích một phần trực tiếp của service, còn base bị giữ trong epoch giải thích phần lớn các ca N100. [Ngân sách N](/home/vantai/papers/r2/p3tr/P1/p1.cpp:389) · [Base tại restart](/home/vantai/papers/r2/p3tr/P1/replay.cpp:199)
- **R4-proxy và +B.** R4-proxy bỏ 7.330 release trong pause có backlog, gồm 28/30 ca mẫu. Với +B, frame 10072 ở **335.733 ms** bắt đầu epoch base 135 ms và bị loại tại **335.834 ms**. Khi queue có dịp trống, frame 10076 ở **335.866 ms** mở epoch mới với base **263 ms**, bị drop tại **335.967 ms**. Lịch không +B còn đợi frame 10072 và bắt đầu giao nó tại **335.868 ms**. Ở +B, từ frame 10078 target giảm còn **4,289 Mbps** ở nhánh GCC, pause tắt và không có service mới để thay tín hiệu. Các release tiếp tục cách 33–34 ms, stale drop tại tuổi 101 ms, nên backlog không có khoảng trống đủ F. Từ đó epoch 10076 giữ đến cuối, với **44.889** frame admission đều bị drop trước byte đầu, **0 B light và 0 B heavy**. 44.900/44.903 ca drop có base >100 ms. Trong mẫu +B có 29 drop và 1 skip. GBR-CC gốc dùng freshness của BSR/grant và pause transmission. Việc thay bằng byte vừa giao, tắt pause theo tín hiệu overuse đã nhận và đặt drop ở cấp frame trong replay là các thành phần của proxy làm phát sinh vòng lặp này. [Proxy và timer](/home/vantai/papers/r2/p3tr/P1/p1.cpp:317) · [Chọn epoch và điều kiện service](/home/vantai/papers/r2/p3tr/P1/p1.cpp:385) · [GBR-CC §§4.1.2, 4.2](https://qiangwu769.github.io/papers/sigcomm26-gbr-cc.pdf#page=8)
- **R5.** **19.909/20.712** frame giao trễ có base epoch đầu của frame >100 ms. Bộ phát RTP đi theo cwnd và pacing của mã Ericsson, queue clear ghi được **919** frame, gồm **40** frame đã giao một phần. Mẫu có 25 ca base > deadline, 3 clear và 2 ca first service trễ khác. Lời giải thích của R5 kết hợp admission bởi pacer và base epoch của replay. Pinning epoch gần như xóa hiệu ứng về miss. Hành vi clear queue là hành vi của mã triển khai SCReAM. [Adapter RTP và pacing](/home/vantai/papers/r2/p3tr/P1/scream_adapter.inc:69) · [RFC 8298 §§4.1.2–4.2.2](https://www.rfc-editor.org/rfc/rfc8298.html#section-4.1.2)
- **L.** Cả 17.010 drop đều chưa có byte phục vụ, xảy ra đúng release kế ở tuổi 33–34 ms. Trong mẫu đủ 30/30 là overwrite. T-Mobile driving có epoch base 30 ms chứa **16.137** overwrite, tức base gần chu kỳ release ngay cả trước khi đợi PDO. Điều này theo đúng quy tắc L trong brief. Nguồn Teleop5G mô tả adaptive frame dropping và không đặc tả overwrite như P1. Với các miss đã bắt đầu hoặc giao trễ ngoài những điều kiện định lượng trên, ledger giữ thời điểm và byte thực giao. Tác động của thay riêng từng nguyên nhân ở mỗi frame đó còn bỏ ngỏ. [Overwrite trong P1](/home/vantai/papers/r2/p3tr/P1/p1.cpp:349) · [Teleop5G v1 §§7–9](https://arxiv.org/pdf/2507.20438v1)

Giữ một epoch và chạy heavy ngay từ đầu, đồng thời giữ base của epoch đầu, cho bảng chẩn đoán sau. Đây là can thiệp đồng thời splice và resample base, giữ nguyên policy.

| Miss driving | A | N100 | N10 | R4-proxy | R4-proxy+B | R5 | L |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| P1 / replay nguyên trạng | 1.921 | 25.781 | 20.253 | 7.855 | 45.731 | 21.638 | 17.066 |
| Một epoch, heavy từ đầu | 1.870 | 1.653 | 5.171 | 5.928 | 5.957 | 1.786 | 4.793 |

Các N_w thua B trong **11/16** ô, hòa 1 và thắng 4. Delta miss N trừ B quan sát được ở từng recording dưới đây. Driving N100 mất **24.147** frame vốn đúng hạn ở B, gồm **22.271** giao trễ và **1.876** skip. N10 mất **18.876**, gồm **14.555** giao trễ và **4.321** skip. Ba N tốt hơn B ở weak-signal cứu nhiều giao trễ bằng đổi rung/skip. Toàn bộ phần thua ròng ở hai control gần như do skip, kể cả 15 ca skip có B đúng hạn ở N50 và N100 T-Mobile control. Ở release đầu chưa có history, mỗi N khởi động bằng skip trong phép thử tốc độ hằng. B rà frame theo service FIFO T0, còn N đổi rung, backlog và các epoch tùy quyết định của nó. Hai bước best→N→C+ vì vậy là các chênh giữa lịch, với nhiều yếu tố cùng thay đổi. [Chuyển trạng thái từng frame](/home/vantai/papers/r2/p3tr/R11/raw/a_n_vs_b_crossovers.csv) · [Một epoch](/home/vantai/papers/r2/p3tr/R11/raw/a_heavy_ablation.csv)

| Δ miss N trừ B | N10 | N50 | N100 | N500 |
| --- | ---: | ---: | ---: | ---: |
| T-Mobile driving | +18.562 | +1.409 | +24.090 | +119 |
| T-Mobile weak-signal | +1.761 | −1.293 | −1.382 | −1.226 |
| T-Mobile stationary-good | +95 | +15 | +15 | +17 |
| Verizon stationary-good | +281 | +31 | 0 | −3 |

**Lỗi mã đã xác nhận.** R3 trước sửa đưa spacing âm sau khi trừ grace vào EWMA. Bản patch R11 áp đúng một phép clamp theo upstream lên snapshot trước sửa. P1 hiện hành đã áp clamp. R11 chạy lại đúng bốn ô primary chịu ảnh hưởng và khớp hai chuỗi CSV đã lưu. Probe các lịch còn lại tái lập cơ chế trên theo thiết kế replay đã khóa. [Salsify receiver, dòng 55–83](https://github.com/excamera/alfalfa/blob/23afb288d9ddd1ab35053232e0d9c5cded92f428/src/salsify/salsify-receiver.cc#L55-L83) · [Script patch scratch](/home/vantai/papers/r2/p3tr/R11/recheck_r3.py:17)

| R3 | P1 trước → sau, miss | R11 trước → sau, miss | Q R11 trước → sau, Mbps | Nhãn |
| --- | ---: | ---: | ---: | --- |
| Driving | 5.089 → 17.285 | 5.089 → 17.285 | 7,254 → 5,475 | MATCH |
| Weak-signal | 6.659 → 6.158 | 6.659 → 6.158 | 5,992 → 5,982 | MATCH |
| T-Mobile stationary-good | 53 → 55 | 53 → 55 | 7,98626 → 7,98576 | MATCH |
| Verizon stationary-good | 13 → 13 | 13 → 13 | 7,99629 → 7,99611 | MATCH |

## 4. Các headline và residual của P1

Timestamp release/arrival và rung được chấm độc lập. Ô dạng `miss / tổng rung đúng hạn`. Chia tổng rung cho số frame của mỗi recording để thu Q. [Kết quả headline](/home/vantai/papers/r2/p3tr/R11/raw/headlines.csv) · [Bảng A1 P1](../P1/REPORT.md#bảng-a1--primary-tại-30-fps-trần-8-mbps-d--100-ms)

| Policy | P1 driving | R11 driving | P1 weak-signal | R11 weak-signal | Nhãn |
| --- | ---: | ---: | ---: | ---: | --- |
| A | 1.921 / 424.360 | 1.921 / 424.360 | 5.760 / 167.728 | 5.760 / 167.728 | MATCH |
| B | 1.691 / 426.200 | 1.691 / 426.200 | 2.403 / 194.584 | 2.403 / 194.584 | MATCH |
| R1-1000 | 1.186 / 107.762 | 1.186 / 107.762 | 716 / 52.050 | 716 / 52.050 | MATCH |
| R1-1000+B | 1.128 / 107.812 | 1.128 / 107.812 | 716 / 52.050 | 716 / 52.050 | MATCH |
| R2 | 1.188 / 118.722 | 1.188 / 118.722 | 734 / 72.940 | 734 / 72.940 | MATCH |
| N100 | 25.781 / 233.342 | 25.781 / 233.342 | 1.021 / 200.402 | 1.021 / 200.402 | MATCH |
| N500 | 1.810 / 424.664 | 1.810 / 424.664 | 1.177 / 199.404 | 1.177 / 199.404 | MATCH |
| C | 700 / 429.394 | 700 / 429.394 | 153 / 204.314 | 153 / 204.314 | MATCH |
| C+ | 690 / 429.432 | 690 / 429.432 | 153 / 204.314 | 153 / 204.314 | MATCH |
| Late-send C+ | 7 | 7 | 0 | 0 | MATCH |

C+ giao muộn thêm **0/1** frame ở hai stationary T-Mobile/Verizon, khớp P1. Tám frame giao muộn trên cả bộ có ít nhất một frame đúng hạn tới sau trong cùng epoch. ID driving 9269, 22945, 26089, 32209, 32459, 32737, 33039 và Verizon 20892. Đây là số đếm những frame benchmark chọn cùng bằng chứng dùng chung epoch. [Late-send C+](/home/vantai/papers/r2/p3tr/R11/raw/cplus.csv)

R11 tính cửa sổ heavy PDO tại release theo đúng quy tắc hậu kiểm. Dip là khoảng liên tiếp dưới 8 Mbps. Cột cuối của bộ ba chỉ xét dip ngắn hơn reaction time và dài hơn deadline slack (D trừ base tại release, sàn 0). Ba cột là chỉ dấu có thể giao nhau. [Residual recomputed](/home/vantai/papers/r2/p3tr/R11/raw/residual.csv) · [Quy tắc P1](../P1/CHOICES.md)

| Driving policy | W (ms) | Mẫu số miss | P1, in-dip / zero PDO / slack < dip < reaction | R11, cùng thứ tự | Nhãn |
| --- | ---: | ---: | ---: | ---: | --- |
| R1-1000+B | 10 | 1.128 | 1.025 / 961 / 651 | 1.025 / 961 / 651 | MATCH |
| R1-1000+B | 100 | 1.128 | 1.087 / 918 / 659 | 1.087 / 918 / 659 | MATCH |
| N10 | 10 | 20.253 | 3.877 / 3.459 / 0 | 3.877 / 3.459 / 0 | MATCH |
| N10 | 100 | 20.253 | 1.393 / 921 / 0 | 1.393 / 921 / 0 | MATCH |
| N50 | 10 | 3.100 | 1.855 / 1.675 / 6 | 1.855 / 1.675 / 6 | MATCH |
| N50 | 100 | 3.100 | 1.333 / 921 / 0 | 1.333 / 921 / 0 | MATCH |
| N100 | 10 | 25.781 | 4.175 / 3.636 / 61 | 4.175 / 3.636 / 61 | MATCH |
| N100 | 100 | 25.781 | 1.475 / 921 / 24 | 1.475 / 921 / 24 | MATCH |
| N500 | 10 | 1.810 | 1.458 / 1.252 / 633 | 1.458 / 1.252 / 633 | MATCH |
| N500 | 100 | 1.810 | 1.392 / 921 / 651 | 1.392 / 921 / 651 | MATCH |

## 5. Externality và lịch GPU

R11 đọc arrival từ raw frame P1 và hiện thực lại FIFO, expired-drop và SMEC-style EDF. Khớp **112/112** ô (16 tile × 7 tổ hợp), gồm start/completion, drop/admission, good-only, burst/window, priority và slack. Mean inference **14,905571 ms** từ 7.196 mẫu sau bỏ bốn warm-up. Đối chứng tải bổ sung bản sao good với cùng service draws, dịch release và arrival nửa chu kỳ, **18,632 ms**. Tải dưới đây là số giây service được đưa tới GPU chia số giây tile, trước admission. Send-all good-only/paired/đối chứng đạt **0,39932/0,79871/0,79863**. Với R1 là **0,39927/0,79345/0,79855**. Đây là phép so tại tải gần nhau với phase và workload đã định. Remainder sau đối chứng còn gộp dạng arrival, pha và phân bố deadline của mobile. [Mã chấm GPU](/home/vantai/papers/r2/p3tr/R11/audit_b.py:77) · [Từng ô](/home/vantai/papers/r2/p3tr/R11/raw/edge_verified/edge_tiles.csv) · [Cấu hình tile P1](/home/vantai/papers/r2/p3tr/P1/raw/b_config.csv)

| Tổ hợp | P1 good miss một mình → ghép, Δ pp | R11 good miss một mình → ghép, n = 49.105, Δ pp [CI] | Nhãn | Đối chứng tải, Δ pp [CI] | Phần còn lại, pp [CI] |
| --- | --- | --- | --- | --- | --- |
| Send-all + FIFO | 563→2.608, +4,165 | 563 (1,147%)→2.608 (5,311%), +4,165 [1,674; 7,622] | MATCH | +0,605 [0,267; 1,053] | +3,560 [1,307; 6,753] |
| Send-all + expired-drop | 549→1.231, +1,389 | 549 (1,118%)→1.231 (2,507%), +1,389 [0,421; 2,659] | MATCH | +0,340 [0,102; 0,665] | +1,049 [0,299; 2,044] |
| Send-all + SMEC-style EDF | 871→1.411, +1,100 | 871 (1,774%)→1.411 (2,873%), +1,100 [0,355; 2,120] | MATCH | +0,153 [0,077; 0,238] | +0,947 [0,238; 1,920] |
| R1-1000+B + FIFO | 353→958, +1,232 | 353 (0,719%)→958 (1,951%), +1,232 [0,599; 1,957] | MATCH | +0,393 [0,171; 0,665] | +0,839 [0,314; 1,428] |
| R1-1000+B + expired-drop | 340→771, +0,878 | 340 (0,692%)→771 (1,570%), +0,878 [0,344; 1,520] | MATCH | +0,212 [0,047; 0,443] | +0,666 [0,265; 1,138] |
| R1-1000+B + SMEC-style EDF | 546→933, +0,788 | 546 (1,112%)→933 (1,900%), +0,788 [0,272; 1,458] | MATCH | +0,116 [0,053; 0,191] | +0,672 [0,187; 1,320] |
| L + FIFO | 18.258→18.279, +0,043 | 18.258 (37,182%)→18.279 (37,224%), +0,043 [0,017; 0,070] | MATCH | +0,022 [0,006; 0,043] | +0,020 [−0,014; 0,053] |

Chênh lệch đối chứng tải bằng khoảng **14,5% / 13,9% / 14,7%** hiệu ứng quan sát ở ba tổ hợp chính send-all FIFO, send-all EDF và R1 EDF. Với L, offered load thực chỉ **0,25121→0,44187**, vì nguồn đã bỏ nhiều frame trước GPU. Đối chứng good thứ hai đạt 0,50242, cao hơn cặp mobile của L. [Kết quả đối chứng theo scheduler](/home/vantai/papers/r2/p3tr/R11/raw/edge_verified/edge_summary.csv)

**L + FIFO một mình.** Trong 18.258 miss có **18.213 overwrite** trước byte đầu, **45** frame có E2E vượt 100 ms ngay cả với GPU không phải đợi, **0** do hàng GPU. Với R1 + FIFO, tương ứng **5 / 327 / 21** trên 353 miss. Với L trên tile good 1 (Verizon, 3.216 frame), p05/p50/p95 base UL là **40/40/40 ms**, base DL **19/22/26 ms**, service **14,04/14,80/15,69 ms**. Tổng ba thành phần theo từng frame **72,68/76,77/81,46 ms**, không có hàng nào trên 100 ms theo phép tính base+service. **3.103/3.216** vẫn miss vì overwrite. Ví dụ frame 112 sở hữu base UL **40 ms**, bị xóa ở release kế vào **37 ms** sau release của nó. Chu kỳ nguồn khoảng **37,26 ms**, do đó latest-frame-only có thể loại frame trước lúc nó đủ điều kiện cho PDO đầu tiên. Base DL lấy ở thời điểm hoàn tất tức thì nếu có UL arrival, ở release cộng service nếu đã drop và chỉ dùng để mô tả ngân sách. [Delay budget theo tile](/home/vantai/papers/r2/p3tr/R11/raw/edge_verified/edge_delay_summary.csv) · [Ledger từng frame good](/home/vantai/papers/r2/p3tr/R11/raw/edge_verified/edge_delay.csv)

| Kiểm bằng tay, send-all | P1 | R11 | Nhãn |
| --- | --- | --- | --- |
| Tile 0, burst / good release trong cửa sổ / good FIFO miss trong cửa sổ | 21 / 69 / 18 | 21 / 69 / 18 | MATCH |
| Tile 1, cùng thứ tự | 6 / 28 / 5 | 6 / 28 / 5 | MATCH |
| EDF tile 0, mobile ưu tiên / slack <10 ms / good miss có thể kịp nếu chạy ngay | 0 / 0 / 0 | 0 / 0 / 0 | MATCH |
| EDF tile 5, tile send-all đầu có sự kiện | 1 / 0 / 0 | 1 / 0 / 0 | MATCH |
| EDF toàn driving 0,8, send-all và R1 | 55 / 2 / 0 và 43 / 5 / 1 | 55 / 2 / 0 và 43 / 5 / 1 | MATCH |

Burst là nhóm mobile **không chồng lấn**, ít nhất hai arrival trong **14,905571 ms** tính từ arrival đầu. Cửa sổ 200 ms tính từ **onset burst đến release của good**, gồm hai biên. Tile 0, cụm 1664–1665 đến tại 62.528 và 62.538 ms tạo cửa sổ tới 62.728 ms, chứa good 1678–1682. Cửa sổ kế có trùng ID, nên hợp 21 cửa sổ cho 69 good và 18 FIFO miss, so với 109 và 51 nếu cộng từng nhóm. Tile 1, các cụm onset **104.940** và **104.964 ms** cùng chạm miss 2817–2819. Hợp sáu cửa sổ cho 28 good và năm miss là 2816–2819 và 3072. Tại hai tile, expired-drop và EDF có **0/0** good miss trong cửa sổ dù số release trong cửa sổ giữ 69/28. [Ledger burst và good IDs](/home/vantai/papers/r2/p3tr/R11/raw/edge_verified/edge_burst_ledger.csv) · [So cửa sổ theo scheduler](/home/vantai/papers/r2/p3tr/R11/raw/edge_verified/edge_windows.csv)

Priority tile 5, cặp mobile/good cùng ID theo từng UE **2888** tới **107.685 ms**. Deadline EDF của mobile **107.710**, good **107.724 ms**, nên mobile chạy trước. Mobile E2E due **107.733 ms**, DL đã biết **23 ms**, dự báo GPU **14,685 ms**. Slack dự báo dư **107.733 − 107.685 − 23 − 14,685 = 10,315 ms**, nên ngoài nhóm <10 ms. Good có thể hoàn tất E2E tại **107.720,890 ms** nếu chạy ngay và thực tế hoàn tất tại **107.734,260 ms**, vẫn sớm hơn due **107.746 ms**. Ca này xác nhận một lượt xếp trước và zero good miss theo tiêu chí. 43 lượt R1 EDF là số chạy trước good đang chờ. Năm lượt dưới ngưỡng 10 ms và một good miss là hai thuộc tính đếm riêng. [Priority witness](/home/vantai/papers/r2/p3tr/R11/raw/edge_verified/edge_priority.csv) · [Ngưỡng hậu kiểm và SMEC §5.3](https://www.usenix.org/system/files/nsdi26-zhang-xiao.pdf#page=9)

## Kết luận và các điểm cần sửa trong P1

Ưu tiên sửa bảng tóm tắt. Đặt **B2, B4 và B8** cùng các policy thích nghi theo mặt phẳng miss–Q, chuyển phần trăm gap closed theo miss xuống sau kết quả Pareto và công bố độ lệch Q. Gắn cờ các epoch có base vượt deadline, nhất là epoch **263 ms** với R4-proxy+B. Gọi các chênh best→N→C+ là đối chiếu lịch dưới các mô hình thông tin và service đã định. Trong Part B, đặt ba baseline cạnh nhau gồm một good, hai good lệch pha và good + mobile, rồi báo tỷ lệ miss tuyệt đối của good cạnh externality. Trường hợp L cần ghi số overwrite trước GPU. Manifest báo cáo P1 cần đồng bộ mục `codex_last.md` với artifact được phát hành.

**Phán quyết.** P1 hỗ trợ nhận định còn khoảng cách với hindsight ở chất lượng cao trên **hai replay đã xét**, mạnh hơn ở weak-signal. B8 có Q **7,754/7,281 Mbps** và miss **3,076%/8,991%**, còn C+ có Q **7,813/7,645 Mbps** và miss **1,255%/0,572%**. Ở gần **2 Mbps**, B tĩnh bắt kịp theo sai số ở driving và hơn R1 dẫn đầu ở weak-signal. Kết quả tại mức này cho thấy mức giảm miss P1 gán cho best existing có thể đạt bằng rate tĩnh thấp. Khoảng cách ở trần cao là khoảng cách so với benchmark phụ thuộc epoch và miền lịch của replay. Khả năng thu hồi khoảng cách với policy trên mạng thực, ở cùng chất lượng người dùng và trên nhiều phiên, còn cần phép đo. Phép đo có giá trị nhất là thu đồng bộ grant/BSR, frame release/arrival, epoch hoặc mốc HO/fade và GPU enqueue/start/end trong các lượt **khóa cùng quality target**, rồi ghép cặp theo offered load để kiểm miss và burst.

## Tái lập và thời gian

| Lệnh thực tế | CPU-s | Wall-s | Kết quả |
| --- | ---: | ---: | --- |
| `sha256sum -c` các manifest, phiên 1 | 1,58 | 1,60 | Hai MISMATCH đường dẫn/digest nêu ở phần 1 |
| `python3 -I audit_a.py` | 4,41 | 3,71 | PASS 140 điểm, 18 headline, 10 residual, 180 ID mẫu |
| `bash build.sh` trong `replay_probe` | 10,85 | 11,27 | PASS, build instrumented |
| `python3 -I audit_b.py`, phiên 1 | 47,55 | 46,90 | FAIL ghi CSV sau khi chấm tile, `IndexError: list index out of range` |
| `python3 -I -u probe.py`, phiên 2 | 91,10 | 53,88 | PASS tám policy byte-match, A-online khớp trường service, 21 control, 9 ablation |
| `python3 -I -u audit_b.py`, tiếp tục và lần cuối | 82,85 | 81,53 | PASS 96 ô rồi 112 ô, bổ sung R1 expired-drop |
| `./test_t0 && ./test_p1 ../../P1/inputs/test.down.txt` trong `replay_probe` | 0,19 | 0,19 | PASS 720 ô oracle/floor T0 và 200 ô C/C+, fixture R3 và replay hằng |
| `python3 -I -u recheck_r3.py` | 11,76 | 11,35 | PASS 8/8 ô trước/sau |
| `python3 -I -u diagnostics.py` | 22,76 | 15,43 | PASS B2 ×2, R2 control ×4, telemetry R5 và 180 witness |
| `bash integrity.sh`, phiên 2 | 1,53 | 1,55 | Tái kiểm đủ manifest và ánh xạ báo cáo gate |

Tổng các bước thực nghiệm và kiểm đã đo **274,58 CPU-s / 227,41 wall-s**, phiên 1 **64,39 / 63,48**, phiên 2 **210,19 / 163,93**. Wall-s là tổng từng lệnh có log, gồm các lệnh chạy đồng thời. Probe dang dở ở phiên 1 để lại file thời gian rỗng. Lỗi gọi test ở sai thư mục `bash: line 1: ./test_t0: No such file or directory` đã được xác nhận lại bằng lượt PASS ở thư mục build. Ghi chú phiên 1 lưu thông báo giới hạn `try again at 9:58 PM`. Mỗi bước chạy local dưới 20 phút, với giới hạn tối đa bốn worker.

[Mã và cấu hình fixture](/home/vantai/papers/r2/p3tr/R11) · [Log, lỗi và thời gian](/home/vantai/papers/r2/p3tr/R11/logs) · [Kiểm báo cáo và số đếm](/home/vantai/papers/r2/p3tr/R11/logs/verify_deliverables.log) · [CSV và replay trace mẫu](/home/vantai/papers/r2/p3tr/R11/raw) · [Manifest raw](/home/vantai/papers/r2/p3tr/R11/raw/SHA256SUMS) · [Manifest scratch](/home/vantai/papers/r2/p3tr/R11/SHA256SUMS) · [Manifest báo cáo](SHA256SUMS)

## Phụ lục phần 2 · Bốn bảng miss và Q

★ là Pareto trên toàn tập. ☆ là Pareto khi bỏ C/C+. Hai dấu có thể cùng xuất hiện. Cột lấn át liệt kê các A/B tĩnh có dominance nghiêm ngặt. Δ = policy trừ điểm ghép. Mọi điểm hòa về khoảng cách Q được giữ theo thứ tự tương ứng giữa các cột. CSV giữ độ chính xác đầy đủ và CI 95% theo block 30 s cho các lịch P1.

### tmobile-driving · 54966 frame

| Policy | Miss | Q (Mbps) | Pareto | A/B lấn át | Ghép gần Q | Δ miss | Δ Q (Mbps) |
| --- | ---: | ---: | --- | --- | --- | ---: | ---: |
| A | 1921 | 7,72041 | — | B8 | A8 | +0 | +0,000000 |
| B | 1691 | 7,75388 | ☆ | — | B8 | +0 | +0,000000 |
| C+ | 690 | 7,81268 | ★ | — | C8 | -10 | +0,000691 |
| C | 700 | 7,81199 | — | — | C8 | +0 | +0,000000 |
| L | 17066 | 5,51614 | — | A8 B8 | C4 | +16359 | +1,584361 |
| N10 | 20253 | 5,04013 | — | A8 B8 | C4 | +19546 | +1,108358 |
| N100 | 25781 | 4,24521 | — | A8 B8 | C4 | +25074 | +0,313430 |
| N50 | 3100 | 7,53608 | — | A8 B8 | A8 | +1179 | -0,184332 |
| N500 | 1810 | 7,72594 | — | B8 | A8 | -111 | +0,005531 |
| R1-100+B | 1134 | 1,96099 | — | — | B2 | +35 | +0,000982 |
| R1-100+L | 11837 | 1,56984 | — | A2 B2 A4 B4 A8 B8 | A2 | +10651 | -0,387003 |
| R1-100 | 1201 | 1,97460 | — | — | C2 | +479 | +0,000873 |
| R1-1000+B | 1128 | 1,96143 | ☆ | — | B2 | +29 | +0,001419 |
| R1-1000+L | 11838 | 1,57057 | — | A2 B2 A4 B4 A8 B8 | A2 | +10652 | -0,386275 |
| R1-1000 | 1186 | 1,96052 | — | — | B2 | +87 | +0,000509 |
| R1-500+B | 1128 | 1,96118 | — | — | B2 | +29 | +0,001164 |
| R1-500+L | 11838 | 1,57050 | — | A2 B2 A4 B4 A8 B8 | A2 | +10652 | -0,386348 |
| R1-500 | 1193 | 1,96369 | — | — | B2 | +94 | +0,003675 |
| R2+B | 1130 | 2,16203 | ☆ | — | C2 | +408 | +0,188298 |
| R2+L | 11765 | 1,77124 | — | A2 B2 A4 B4 A8 B8 | A2 | +10579 | -0,185606 |
| R2 | 1188 | 2,15992 | — | — | C2 | +466 | +0,186188 |
| R3 | 17285 | 5,47451 | — | A8 B8 | C4 | +16578 | +1,542736 |
| R4-proxy+B | 45731 | 1,25332 | — | A2 B2 A4 B4 A8 B8 | A2 | +44545 | -0,703526 |
| R4-proxy+L | 53046 | 0,26333 | — | A2 B2 A4 B4 A8 B8 | A2 | +51860 | -1,693520 |
| R4-proxy | 7855 | 6,37463 | — | A8 B8 | A8 | +5934 | -1,345777 |
| R5 | 21638 | 3,88971 | — | A4 B4 A8 B8 | A4 | +20264 | -0,010297 |
| A2 | 1186 | 1,95685 | — | B2 | A2 | +0 | +0,000000 |
| B2 | 1099 | 1,96001 | ☆ | — | B2 | +0 | +0,000000 |
| C2 | 722 | 1,97373 | — | — | C2 | +0 | +0,000000 |
| A4 | 1374 | 3,90001 | — | B4 | A4 | +0 | +0,000000 |
| B4 | 1279 | 3,90692 | ☆ | — | B4 | +0 | +0,000000 |
| C4 | 707 | 3,93178 | — | — | C4 | +0 | +0,000000 |
| A8 | 1921 | 7,72041 | — | B8 | A8 | +0 | +0,000000 |
| B8 | 1691 | 7,75388 | ☆ | — | B8 | +0 | +0,000000 |
| C8 | 700 | 7,81199 | — | — | C8 | +0 | +0,000000 |

### tmobile-weak-signal · 26726 frame

| Policy | Miss | Q (Mbps) | Pareto | A/B lấn át | Ghép gần Q | Δ miss | Δ Q (Mbps) |
| --- | ---: | ---: | --- | --- | --- | ---: | ---: |
| A | 5760 | 6,27584 | — | B8 | A8 | +0 | +0,000000 |
| B | 2403 | 7,28070 | — | — | B8 | +0 | +0,000000 |
| C+ | 153 | 7,64477 | ★ | — | C8 | +0 | +0,000000 |
| C | 153 | 7,64477 | ★ | — | C8 | +0 | +0,000000 |
| L | 7604 | 5,72386 | — | A8 B8 | A8 | +1844 | -0,551972 |
| N10 | 4164 | 6,44735 | — | B8 | A8 | -1596 | +0,171518 |
| N100 | 1021 | 7,49839 | ☆ | — | C8 | +868 | -0,146374 |
| N50 | 1110 | 7,47893 | — | — | C8 | +957 | -0,165831 |
| N500 | 1177 | 7,46105 | — | — | B8 | -1226 | +0,180349 |
| R1-100+B | 764 | 1,94687 | — | B2 | A2 | +50 | +0,000299 |
| R1-100+L | 12985 | 1,02896 | — | A2 B2 A4 B4 A8 B8 | A2 | +12271 | -0,917608 |
| R1-100 | 771 | 1,94777 | — | B2 | A2 | +57 | +0,001197 |
| R1-1000+B | 716 | 1,94754 | — | B2 | A2 | +2 | +0,000973 |
| R1-1000+L | 12980 | 1,02956 | — | A2 B2 A4 B4 A8 B8 | A2 | +12266 | -0,917010 |
| R1-1000 | 716 | 1,94754 | — | B2 | A2 | +2 | +0,000973 |
| R1-500+B | 755 | 1,94866 | — | B2 | A2 | +41 | +0,002095 |
| R1-500+L | 12980 | 1,02956 | — | A2 B2 A4 B4 A8 B8 | A2 | +12266 | -0,917010 |
| R1-500 | 755 | 1,94866 | — | B2 | A2 | +41 | +0,002095 |
| R2+B | 734 | 2,72918 | ☆ | — | C2 | +571 | +0,741375 |
| R2+L | 12839 | 1,13186 | — | A2 B2 A4 B4 A8 B8 | A2 | +12125 | -0,814712 |
| R2 | 734 | 2,72918 | ☆ | — | C2 | +571 | +0,741375 |
| R3 | 6158 | 5,98174 | — | A8 B8 | A8 | +398 | -0,294096 |
| R4-proxy+B | 7723 | 4,61827 | — | A8 B8 | C4 | +7565 | +0,689441 |
| R4-proxy+L | 26261 | 0,11779 | — | A2 B2 A4 B4 A8 B8 | A2 | +25547 | -1,828781 |
| R4-proxy | 7718 | 4,61266 | — | A8 B8 | C4 | +7560 | +0,683828 |
| R5 | 8231 | 4,47691 | — | A8 B8 | C4 | +8073 | +0,548081 |
| A2 | 714 | 1,94657 | — | B2 | A2 | +0 | +0,000000 |
| B2 | 536 | 1,95989 | ☆ | — | B2 | +0 | +0,000000 |
| C2 | 163 | 1,98780 | — | — | C2 | +0 | +0,000000 |
| A4 | 1609 | 3,75919 | — | B4 | A4 | +0 | +0,000000 |
| B4 | 1109 | 3,83402 | — | — | B4 | +0 | +0,000000 |
| C4 | 158 | 3,92883 | — | — | C4 | +0 | +0,000000 |
| A8 | 5760 | 6,27584 | — | B8 | A8 | +0 | +0,000000 |
| B8 | 2403 | 7,28070 | — | — | B8 | +0 | +0,000000 |
| C8 | 153 | 7,64477 | ★ | — | C8 | +0 | +0,000000 |

### tmobile-stationary-good · 32168 frame

| Policy | Miss | Q (Mbps) | Pareto | A/B lấn át | Ghép gần Q | Δ miss | Δ Q (Mbps) |
| --- | ---: | ---: | --- | --- | --- | ---: | ---: |
| A | 52 | 7,98707 | — | B8 | A8 | +0 | +0,000000 |
| B | 45 | 7,98881 | ★☆ | — | B8 | +0 | +0,000000 |
| C+ | 29 | 7,98060 | ★ | — | C8 | +0 | +0,000000 |
| C | 29 | 7,98060 | ★ | — | C8 | +0 | +0,000000 |
| L | 14156 | 4,47948 | — | A8 B8 | C4 | +14126 | +0,484146 |
| N10 | 140 | 7,96413 | — | A8 B8 | C8 | +111 | -0,016476 |
| N100 | 60 | 7,98489 | — | A8 B8 | A8 | +8 | -0,002176 |
| N50 | 60 | 7,98495 | — | A8 B8 | A8 | +8 | -0,002114 |
| N500 | 62 | 7,98458 | — | A8 B8 | A8 | +10 | -0,002487 |
| R1-100+B | 43 | 1,99801 | — | B4 | C2 | +11 | +0,000000 |
| R1-100+L | 14156 | 1,12055 | — | A2 B2 A4 B4 A8 B8 | A2 | +14112 | -0,876710 |
| R1-100 | 44 | 2,00075 | — | B4 | C2 | +12 | +0,002736 |
| R1-1000+B | 43 | 1,99963 | — | B4 | C2 | +11 | +0,001617 |
| R1-1000+L | 14156 | 1,12099 | — | A2 B2 A4 B4 A8 B8 | A2 | +14112 | -0,876275 |
| R1-1000 | 44 | 1,99956 | — | B4 | C2 | +12 | +0,001554 |
| R1-500+B | 43 | 1,99869 | — | B4 | C2 | +11 | +0,000684 |
| R1-500+L | 14156 | 1,12099 | — | A2 B2 A4 B4 A8 B8 | A2 | +14112 | -0,876275 |
| R1-500 | 44 | 1,99863 | — | B4 | C2 | +12 | +0,000622 |
| R2+B | 43 | 2,72345 | — | B4 | C2 | +11 | +0,725441 |
| R2+L | 14156 | 1,13094 | — | A2 B2 A4 B4 A8 B8 | A2 | +14112 | -0,866327 |
| R2 | 46 | 2,72289 | — | B4 B8 | C2 | +14 | +0,724882 |
| R3 | 55 | 7,98576 | — | A8 B8 | A8 | +3 | -0,001306 |
| R4-proxy+B | 3558 | 6,94485 | — | A8 B8 | C8 | +3529 | -1,035750 |
| R4-proxy+L | 28346 | 0,86844 | — | A2 B2 A4 B4 A8 B8 | A2 | +28302 | -1,128824 |
| R4-proxy | 3559 | 6,94460 | — | A8 B8 | C8 | +3530 | -1,035999 |
| R5 | 114 | 6,79358 | — | A8 B8 | C8 | +85 | -1,187018 |
| A2 | 44 | 1,99726 | — | B2 B4 | A2 | +0 | +0,000000 |
| B2 | 43 | 1,99733 | — | B4 | B2 | +0 | +0,000000 |
| C2 | 32 | 1,99801 | — | — | C2 | +0 | +0,000000 |
| A4 | 47 | 3,99416 | — | B4 B8 | A4 | +0 | +0,000000 |
| B4 | 43 | 3,99465 | ☆ | — | B4 | +0 | +0,000000 |
| C4 | 30 | 3,99534 | — | — | C4 | +0 | +0,000000 |
| A8 | 52 | 7,98707 | — | B8 | A8 | +0 | +0,000000 |
| B8 | 45 | 7,98881 | ★☆ | — | B8 | +0 | +0,000000 |
| C8 | 29 | 7,98060 | ★ | — | C8 | +0 | +0,000000 |

### verizon-stationary-good · 33444 frame

| Policy | Miss | Q (Mbps) | Pareto | A/B lấn át | Ghép gần Q | Δ miss | Δ Q (Mbps) |
| --- | ---: | ---: | --- | --- | --- | ---: | ---: |
| A | 6 | 7,99856 | ☆ | — | A8 | +0 | +0,000000 |
| B | 10 | 7,99761 | — | A8 | B8 | +0 | +0,000000 |
| C+ | 1 | 7,99910 | ★ | — | C8 | -1 | +0,000239 |
| C | 2 | 7,99886 | — | — | C8 | +0 | +0,000000 |
| L | 2653 | 7,36539 | — | A8 B8 | B8 | +2643 | -0,632221 |
| N10 | 291 | 7,92603 | — | A8 B8 | B8 | +281 | -0,071582 |
| N100 | 10 | 7,99761 | — | A8 | B8 | +0 | +0,000000 |
| N50 | 41 | 7,98989 | — | A8 B8 | B8 | +31 | -0,007714 |
| N500 | 7 | 7,99833 | — | A8 | A8 | +1 | -0,000239 |
| R1-100+B | 11 | 2,01142 | — | A4 B4 A8 B8 | C2 | +8 | +0,011601 |
| R1-100+L | 32939 | 0,04228 | — | A2 B2 A4 B4 A8 B8 | A2 | +32928 | -1,957063 |
| R1-100 | 11 | 2,01142 | — | A4 B4 A8 B8 | C2 | +8 | +0,011601 |
| R1-1000+B | 1 | 2,05556 | ☆ | — | C2 | -2 | +0,055735 |
| R1-1000+L | 2652 | 1,89690 | — | A2 B2 A4 B4 A8 B8 | A2 | +2641 | -0,102440 |
| R1-1000 | 1 | 2,05556 | ☆ | — | C2 | -2 | +0,055735 |
| R1-500+B | 1 | 2,05520 | — | — | C2 | -2 | +0,055376 |
| R1-500+L | 2652 | 1,88656 | — | A2 B2 A4 B4 A8 B8 | A2 | +2641 | -0,112786 |
| R1-500 | 1 | 2,05520 | — | — | C2 | -2 | +0,055376 |
| R2+B | 2 | 4,58731 | ☆ | — | A4 C4 | +0 / +0 | +0,587549 / +0,587549 |
| R2+L | 2647 | 2,30708 | — | A4 B4 A8 B8 | C2 | +2644 | +0,307260 |
| R2 | 2 | 4,58731 | ☆ | — | A4 C4 | +0 / +0 | +0,587549 / +0,587549 |
| R3 | 13 | 7,99611 | — | A8 B8 | B8 | +3 | -0,001495 |
| R4-proxy+B | 2786 | 7,03540 | — | A8 B8 | B8 | +2776 | -0,962205 |
| R4-proxy+L | 27882 | 1,26576 | — | A2 B2 A4 B4 A8 B8 | A2 | +27871 | -0,733584 |
| R4-proxy | 2786 | 7,03540 | — | A8 B8 | B8 | +2776 | -0,962205 |
| R5 | 36 | 7,80917 | — | A8 B8 | B8 | +26 | -0,188434 |
| A2 | 11 | 1,99934 | — | B2 A4 B4 A8 B8 | A2 | +0 | +0,000000 |
| B2 | 5 | 1,99970 | — | A4 B4 | B2 | +0 | +0,000000 |
| C2 | 3 | 1,99982 | — | A4 | C2 | +0 | +0,000000 |
| A4 | 2 | 3,99976 | — | — | A4 C4 | +0 / +0 | +0,000000 / +0,000000 |
| B4 | 5 | 3,99940 | — | A4 | B4 | +0 | +0,000000 |
| C4 | 2 | 3,99976 | — | — | A4 C4 | +0 / +0 | +0,000000 / +0,000000 |
| A8 | 6 | 7,99856 | ☆ | — | A8 | +0 | +0,000000 |
| B8 | 10 | 7,99761 | — | A8 | B8 | +0 | +0,000000 |
| C8 | 2 | 7,99886 | — | — | C8 | +0 | +0,000000 |

