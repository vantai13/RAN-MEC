# Nguồn của 18 frame trong pilot v1

Codex, 09/12/2026, theo brief L_FIX. Tác giả phụ trách Doan Van Tai.

## Kết quả theo seed và bậc

Đọc lại raw v1 đã lưu. Mỗi dòng là một HO tại W200. Số trong ngoặc là gap so với copy-based oracle, tính bằng frame trên 1 HO. Số đạt của mọi arm trên dòng có chung mẫu số ở cột Offered. L0 đến L2 là giai đoạn 1, L3 là giai đoạn 2 và L4 là giai đoạn 3. Best published lấy arm có tổng cao nhất trong 5 cấu hình đã tune ở mỗi cell. [Raw v1](../ladder_v1_pilot/pilot/replay/raw/) · [Ledger mỗi episode](pilot_v2/v1_headroom_w200.csv).

| Cell | Seed | Offered | L0 | L1 | L2 | L3 | L4 | REF | Best published | Copy-based oracle |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| CarMap 2,30 MB | 88100 | 53 | 10 (11) | 14 (7) | 18 (3) | 18 (3) | 18 (3) | 18 (3) | L2:3/0/1 · 18 (3) | L4:3/0 · 21 |
| CarMap 2,30 MB | 88101 | 54 | 36 (11) | 41 (6) | 45 (2) | 45 (2) | 45 (2) | 44 (3) | L2:3/0/1 · 45 (2) | L4:3/0 · 47 |
| CarMap 4,30 MB | 88100 | 80 | 75 (0) | 64 (11) | 69 (6) | 69 (6) | 72 (3) | 69 (6) | L0:3/0 · 75 (0) | L0:3/0 · 75 |
| CarMap 4,30 MB | 88101 | 81 | 0 (1) | 0 (1) | 0 (1) | 0 (1) | 1 (0) | 0 (1) | L0:3/0 · 0 (1) | L0:4/40 · 1 |
| CarMap 5,40 MB | 88100 | 86 | 83 (1) | 70 (14) | 75 (9) | 70 (14) | 80 (4) | 74 (10) | L4:3/0 · 80 (4) | L0:3/40 · 84 |
| CarMap 5,40 MB | 88101 | 87 | 79 (3) | 72 (10) | 77 (5) | 72 (10) | 82 (0) | 76 (6) | L4:3/0 · 82 (0) | L4:3/0 · 82 |
| EMP 0,46 MB | 88100 | 53 | 1 (40) | 40 (1) | 39 (2) | 39 (2) | 41 (0) | 40 (1) | L4:3/0 · 41 (0) | L4:3/0 · 41 |
| EMP 0,46 MB | 88101 | 54 | 8 (31) | 38 (1) | 37 (2) | 37 (2) | 39 (0) | 38 (1) | L4:3/0 · 39 (0) | L4:3/0 · 39 |
| SimApp 100% | 88100 | 80 | 23 (48) | 63 (8) | 64 (7) | 63 (8) | 71 (0) | 61 (10) | L4:3/0 · 71 (0) | L4:3/0 · 71 |
| SimApp 100% | 88101 | 81 | 31 (36) | 56 (11) | 48 (19) | 56 (11) | 59 (8) | 55 (12) | L4:3/0 · 59 (8) | L4:5/64 · 67 |
| CarMap, link 10 Gb/s | 88100 | 80 | 77 (1) | 68 (10) | 72 (6) | 72 (6) | 76 (2) | 72 (6) | L4:3/40 · 76 (2) | L0:3/40 · 78 |
| CarMap, link 10 Gb/s | 88101 | 81 | 74 (4) | 71 (7) | 74 (4) | 74 (4) | 78 (0) | 73 (5) | L4:3/40 · 78 (0) | L4:3/0 · 78 |
| CarMap, radio stress | 88100 | 86 | 0 (77) | 68 (9) | 61 (16) | 68 (9) | 77 (0) | 67 (10) | L4:3/0 · 77 (0) | L4:3/0 · 77 |
| CarMap, radio stress | 88101 | 87 | 10 (54) | 54 (10) | 47 (17) | 54 (10) | 64 (0) | 55 (9) | L4:3/0 · 64 (0) | L4:3/0 · 64 |

Các mức W200 cộng trong 5 cell chính cũ là L0 346/709, L1 458/709, L2 472/709, L3 469/709, L4 508/709, REF 475/709. Copy-based oracle đạt 528/709. Gap trên 10 HO lần lượt là 18,2, 7,0, 5,6, 5,9, 2,0 và 5,3 frame/HO. Từ best published 510/709, gap còn 18/709, tức 18/10 HO. Hai cell sensitivity thêm 2 frame trong 4 HO, ở cặp link 10 Gb/s. [Ledger các cửa sổ](pilot_v2/aggregate.csv).

## Các ca tạo chênh lệch

Mốc HO tính theo ms từ anchor. Với hai plan khác cả migration và radio, đi qua plan có migration của nghiệm thắng và cặp radio của best published. Đây là phép phân rã theo đường đi dùng các candidate đã chấm trong raw. Thay thứ tự can thiệp có thể đổi phần quy cho mỗi yếu tố.

| Cell và seed | Best published → bước trung gian → copy-based oracle | Diễn giải |
|---|---|---|
| CarMap 2,30 MB, 88100 | 18 → 21 trên 53 | Cùng HO 0, L2 chốt sau một snapshot tại 58 ms, state sẵn sàng 85,5 ms. L4 có 60 ms lead, state sẵn sàng 4,5 ms. Kết thúc freeze sớm hơn và bỏ 192.629 byte payload xuyên site trong pha nguồn còn phục vụ sau HO. |
| CarMap 2,30 MB, 88101 | 45 → 47 trên 54 | Cùng mốc và blocking như seed 88100. L4 bỏ 278.925 byte payload xuyên site so với L2. |
| CarMap 4,30 MB, 88101 | 0 → 1 trên 81 | Cùng L0 và X 2 ms. HO từ 0 sang cap 320 ms. Payload qua đường cũ giảm từ 3.172.117 xuống 1.953.019 byte. Cả radio phục vụ và thời gian chịu X đổi. |
| CarMap 5,40 MB, 88100 | 80 → 83 → 84 trên 86 | Tại HO 0, L0 bỏ freeze 62 ms của L4, giữ ứng dụng tại nguồn và chịu X 10 ms. Đổi L0 sang HO 40 ms thêm 1 frame, chịu X muộn hơn. Nghiệm thắng có 4.823.893 byte payload xuyên site, so với 0 ở L4. |
| SimApp 100%, 88101 | 59 → 67 trên 81 | Cùng L4 với freeze 60 ms và 0 byte payload xuyên site. HO từ 0 tới cap 320 ms dời cả radio interruption và freeze. Lead tăng từ 60 đến 380 ms nhưng blocking tĩnh của v1 giữ nguyên. |
| CarMap link 10 Gb/s, 88100 | 76 → 78 trên 80 | Sensitivity. Cùng HO 40 ms. L0 bỏ freeze 39,5 ms, chấp nhận X 10 ms và 4.452.419 byte payload xuyên site. |

Trong 18 frame ở 5 cell chính cũ, đường đối chiếu này quy 8/18 cho đổi cơ chế ở cùng mốc radio và 10/18 cho đổi mốc radio. Cột byte chỉ là dấu vết cho đường phục vụ. Raw v1 lưu số frame gộp và plan, nên chưa nhận dạng được số frame mất riêng do X khi freeze hoặc radio cũng đổi. Hint đúng ở 14/14 episode pilot và wrong-target MB bằng 0. Có 0/18 frame do fallback sai hint trong mẫu này. Menu hold/commit bổ sung góp 0/18, vì cả 10/10 nghiệm thắng W200 của miền chính và 4/4 của sensitivity đều lấy từ cấu hình arm đã có. [Replay audit](code/runs/ladder_fix_audit.py) · [Dấu vết](pilot_v2/v1_headroom_w200.csv).

## Phần có thể quyết định khi chạy

Best published hồi cứu đạt 510/709. Cấu hình cố định được chọn bằng chính seed chấm đạt 517/709, tương đương 7/18 frame có thể đóng bằng cấu hình tĩnh nếu chọn được đúng điểm từ trước. Chọn cấu hình riêng sau khi biết toàn bộ mỗi seed thêm 11/18. Đây là khả năng hồi cứu của menu. Cấu hình cố định chọn chỉ từ 10 seed train đạt 508/709. Kết quả này không xác nhận lợi ích 7 frame trên pilot.

Kiểm thêm một chính sách dùng dữ liệu có tại sự kiện đầu tiên. Nếu hint tới trước hoặc cùng A3 anchor, dùng cấu hình tốt nhất trên nhóm train tương ứng. Khi A3 tới trước, dùng cấu hình của nhánh còn lại. Nhánh train rỗng dùng điểm train toàn cục. A3 anchor là lần đầu chênh lệch công suất đã lọc vượt ngưỡng danh định. Tính khả thi của nhánh hint trước phụ thuộc UE quan sát được thứ tự sự kiện này và khởi động đúng arm khi hint tới. Chọn trên W200 và cùng tie-break radio/copy như runner. Cả 10/10 HO chính của pilot có hint sớm. Chính sách chọn L4 với A3 3 dB và TTT 0 ms trên cả 5 cell. Kết quả đạt 513/709. CarMap 2,30 MB thu 5 frame, CarMap 4,30 MB mất 2, ba cell còn lại không đổi. Lợi ròng 3/18 frame, còn 15/10 HO cách copy-based oracle. Phép kiểm trên hai seed là hồi cứu ở cấp thiết kế quy tắc, chưa xác nhận tổng quát hóa. [CSV từng episode](pilot_v2/v1_headroom_w200.csv) · [A3 anchor](code/p3m/mobility.py#L112).

Lead đã trôi, RSRP/SINR tới hiện tại và tiến độ copy là quan sát khả dụng. Các mốc ở bảng chỉ ra chỗ có thể xây phép quyết định dựa trên chúng. Số frame sẽ cứu được khi dời HO ở CarMap 4,30 MB và SimApp còn phụ thuộc radio, deadline và hàng đợi sau quyết định. Nghiệm thắng CarMap 5,40 MB ở 88100 và 88101 chọn L0 rồi L4 dù cả hai có hint sớm và đúng. Quy tắc chỉ dùng thứ tự hint và A3 vì vậy không thể tách hai ca. Các bảng hiện có chưa thiết lập số frame tối đa cho chính sách kết hợp quan sát radio và progress. Phần 15/18 còn lại chỉ đạt được bằng hindsight trong các thử nghiệm ở đây. [Định nghĩa và phạm vi copy-based oracle](ARMS.md).
