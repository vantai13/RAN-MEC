# Phát hiện kiểm toán V_LADDER

Kiểm tra độc lập bởi Codex ngày 09/12/2026 theo brief V_LADDER. Tác giả chưa đọc. Đường dẫn nguồn trong tài liệu tính từ `../ladder_v1_pilot/`. Các thời điểm nguyên trong raw dùng slot 0,5 ms.

## C01 · CRITICAL · Menu oracle bỏ sót một lịch khả thi thắng oracle đã lưu

**Vị trí** `code/p3m/ladder.py:41–42`, `code/p3m/ladder.py:181–192`, `code/p3m/ladder.py:195–228`, `code/p3m/mobility.py:319–326`.

**Bằng chứng** Tại `main_sim100_uma_v3_f90_d15_x10_b1_h100_misc`, seed 88100, raw chọn `L4:3/0` và đạt 62/71 ở W100, 71/80 ở W200. Giữ radio HO tại slot 500, mở copy và commit tại slot 380 khi hint đến, rồi gửi toàn bộ 3 MB qua đường Cold. Kết thúc freeze tại slot 581 và không có RLF. Cùng slot engine cho 63/71 ở W100, 72/80 ở W200, rival vẫn đạt trọn 143/143 và 161/161. Commit sớm 60 ms nằm giữa hai mốc 80 và 40 ms trước HO. Khóa scorer của lịch này cũng vắng trong 112 phương án raw và menu. Phép kiểm dominance chỉ bao phủ menu arm đã đưa vào. Oracle mở rộng cũng cố định một mốc bắt đầu copy cho mỗi hold và chỉ dùng `ep.plan`, nên chưa phủ các lịch khác cùng công thức hoặc mọi tổ hợp với cơ chế của arm.

**Ảnh hưởng** Chỉ thêm lịch trên đã nâng tổng oracle W200 từ 528 lên ít nhất 529/709 và W100 từ 478 lên ít nhất 479/630. W200 headroom so với best published tăng từ 18 lên ít nhất 19 frame trong cùng pilot. Kết luận menu hold/commit hết headroom phụ thuộc vào độ phân giải menu. Phép kiểm trên chưa xác định giá trị cực đại toàn miền.

**Sửa** Xác định tập hành động khả thi và thời điểm biết đích trước khi chạy. Dùng cận solo để tìm cực đại theo slot trên tập đã định nghĩa, hợp với mọi phương án arm và các mốc biên. Nếu dùng lưới thưa, gọi điểm tìm được là cực đại trên menu và báo riêng cận trên hoặc phần chênh chưa chứng nhận.

## M01 · MAJOR · Ngân sách thử cấu hình khác nhau giữa các arm

**Vị trí** `code/p3m/ladder.py:26–39`, `code/runs/ladder.py:93–100`, `code/runs/ladder.py:185–187`.

**Bằng chứng** L0, L1 và L4 có 8 cấu hình mỗi arm, L2 và L3 có 24, REF có 40. Tất cả dùng 10 seed train, cùng tám cặp radio và cùng luật xếp hạng. Tại CarMap 2,30 MB, gộp ứng viên có cùng vector `(met, rival_met)` qua 10 seed train vẫn còn 8 lựa chọn mỗi arm L0/L1/L4, 14 cho L2, 24 cho L3 và 18 cho REF. Raw EMP chọn L0 `(5, 64)` dù chạm cap ở cả hai seed chấm. Kiểm tra không thấy bộ lọc cap dành riêng cho một arm.

**Ảnh hưởng** Số cơ hội chọn điểm có kết quả tốt trên tập train khác nhau giữa các họ. Chênh lệch ảnh hưởng bao nhiêu frame chưa được đo trên các menu cân ngân sách.

**Sửa** Khóa số cấu hình và ngân sách tính mục tiêu ngang nhau cho bảng so sánh chính, với miền knob phù hợp từng họ. Nếu giữ lưới đầy đủ, báo thêm kết quả theo ngân sách chung hoặc theo đường cong số lần thử.

## M02 · MAJOR · Điểm L4 gộp lợi ích của lịch di trú với lợi ích của copy path

**Vị trí** `code/p3m/ladder_calibration.py:18–28`, `code/p3m/ladder_calibration.py:39–59`, `code/p3m/ladder.py:53–56`, `code/p3m/ladder.py:86–89`, `code/p3m/ladder.py:158–166`, `CALIBRATION.md:13–17`.

**Bằng chứng** Cold dùng overhead 24,985 ms và 39,920 MB/s ở 1 Gb/s, WARP dùng 2,670 ms và 52,457 MB/s. Cả hai được fit từ EdgeWarp §6.4.1 Table 4. Tại SimApp 100% dynamic, seed 88100, L1 và L4 `(3, 0)` cùng commit tại slot 500 và gửi 3 MB. WARP đã gửi 0 MB trước HO. Freeze của L1 là 100,5 ms, L4 là 60,0 ms, W200 lần lượt đạt 68 và 71 frame. Tại EMP, cùng seed và cùng cặp radio, cả hai gửi 0,46 MB tại HO. Freeze giảm từ 37,0 xuống 11,5 ms, W200 tăng từ 40 lên 41 frame. EMP Table 5 của nguồn đo 0,04 ms với sync theo key của prototype.

**Ảnh hưởng** Lợi thế vẫn xuất hiện khi lượng static gửi sớm bằng 0. Số frame tăng ở hai ca trên đi cùng khác biệt copy path. Mức đóng góp của lịch hai pha vào tổng W200 chưa được cô lập. Fit CarMap cũng chưa xác nhận được đường xử lý của EMP và SimApp.

**Sửa** Chạy đối chứng ghép cặp với cùng đường copy và cùng cặp radio, gồm reactive dùng WARP và policy hai pha dùng chung path với reactive. Giữ kết quả khác path nếu mục tiêu là so sánh cả hệ thống và ghi rõ tham số fit áp dụng cho profile nào.

## M03 · MAJOR · Payload và FIFO có sổ byte nhưng dùng tài nguyên link theo mô hình riêng

**Vị trí** `code/p3m/mobility.py:305–326`, `code/p3m/mobility.py:357–362`, `code/p3m/coupling.py:182–193`, `code/runs/ladder.py:72–84`, `GRID.md:44`.

**Bằng chứng** State, phần copy dở và byte nhầm đích vào sổ khối lượng. Tại HO, FIFO được chuyển tức thời. Payload remote chịu X ms cố định. Copy state và payload/FIFO không dùng chung hàng đợi hoặc lịch phục vụ. Tại CarMap 5,40 MB main, seed 88100, L2 `(3, 0, 1)` ghi 8,4942 MB state, 745.845 byte payload remote và 66.908 byte FIFO. Mô hình có cả ba lượng byte nhưng không làm chậm copy state khi payload đang truyền hoặc cập nhật độ trễ payload theo tải copy. Cùng episode, L1 có 66.908 byte FIFO và không có payload remote trong W200. Kiểm ép hint sai trên cell này cho L4 `(3, 0)` 2,3058 MB gửi nhầm, tổng 7,7058 MB và Cold fallback 160,5 ms. REF `(3, 0, 80, first)` ghi 5,57964 MB gửi nhầm trong tổng 14,07384 MB.

**Ảnh hưởng** Arm dùng thêm tài nguyên giữa edge site tăng cột MB nhưng có thể giữ nguyên số frame đạt và rival loss so với mô hình có contention. Độ lớn và chiều thay đổi thứ hạng chưa được đo. Airtime RAN vẫn được chia và tính theo slot chung.

**Sửa** Dùng chung ngân sách link cho state, payload và FIFO nếu các lưu lượng dùng chung đường vật lý. Nếu link tách riêng, khóa dung lượng từng đường và mô hình hóa thời gian chuyển FIFO. Lưu thời gian và volume theo từng luồng để kiểm tra các ca chồng lấn và sai đích.

## M04 · MAJOR · Cả tập train, pilot và dải test đã cấu hình đều thiếu hint sai

**Vị trí** `code/p3m/ladder.py:24`, `code/p3m/ladder.py:35–37`, `code/p3m/mobility.py:272–273`, `code/runs/ladder.py:165–177`.

**Bằng chứng** Raw có 0/70 episode train và 0/14 episode pilot mang nhãn hint sai. Mỗi seed dùng một số uniform chung cho mọi cell. Tính riêng bộ sinh hint trên 20 seed 88000 tới 88019 cho maximum 0,810582 tại seed 88000, thấp hơn ngưỡng nhỏ nhất 0,924. Vì vậy cả ba lớp hint đều đúng 20/20 seed test, kể cả khi chạy 791 cell. Kiểm này chỉ tính nhãn, không chạy trace test.

**Ảnh hưởng** Decision run với dải seed hiện tại không đo chi phí fallback sai đích của L4 và REF hoặc ảnh hưởng tương ứng lên headroom. Số cell tăng không làm xuất hiện thêm mẫu hint độc lập. Seed theo code tách giữa train, pilot và test. Lịch sử dùng seed ngoài phạm vi audit lưu trữ vẫn cần xác nhận theo `SEARCH_LOG.md:25–35`.

**Sửa** Khóa thiết kế lấy mẫu hint có đủ ca đúng, sai và trễ trước decision run. Có thể dùng phân tầng với trọng số xác suất theo lớp. Giữ common random numbers giữa arm trong từng episode và công bố số seed hoặc cụm hint độc lập.

## M05 · MAJOR · Xác suất hint ở lead 100 ms được gắn với một HO danh định nhìn trước

**Vị trí** `code/p3m/mobility.py:127–158`, `code/p3m/mobility.py:272–273`, `code/p3m/ladder.py:127–136`, `code/p3m/ladder.py:158–166`, `GRID.md:27–28`, `pilot/edgewarp.txt:559–562` và `pilot/edgewarp.txt:578–594`.

**Bằng chứng** Hint được đặt bằng thời điểm A3 danh định 3 dB/40 ms tìm từ toàn tuyến trừ lead. Kết quả đúng lấy từ một biến Bernoulli tách khỏi radio. Bài nguồn báo xác suất báo đúng trước HO ở mốc 100 ms và phân biệt báo sai với báo đúng nhưng đến trễ. Trong raw main, L4 đã tune có lead thực đúng 100 ms ở 2/10 episode pilot, các ca còn lại là 60 ms. Tại CarMap 5,40 MB, seed train 18008, anchor là slot 488, A3 danh định là 16528 và hint là 16328. Hint có nhãn đúng nhưng đến 7.920 ms sau HO của L4 `(3, 0)` và nằm ngoài horizon replay.

**Ảnh hưởng** `hint_correct` đo nhãn tổng hợp theo seed. Tỷ lệ dự báo đúng và kịp ở lead của HO thực không được tái lập từ Fig. 9. L4, REF và thời điểm chuẩn bị của oracle đều phụ thuộc vào proxy này. Radio, frame arrival, HO và lead thực vẫn biến thiên theo seed. State progress với ghi đều thì xác định được khi biết cell và mốc bắt đầu copy.

**Sửa** Khóa cách tạo hint từ quan sát quá khứ hoặc trace đồng bộ. Lưu riêng sự kiện có hint trước HO, lead thực, nhãn đích và reason fallback. Đối chiếu tỷ lệ đúng và kịp với nguồn theo lead trước khi dùng nhãn miền có neo nguồn để diễn giải hiệu quả predictor.

## M06 · MAJOR · REF thiếu biến thể timer tính từ anchor của S_WAIT_P

**Vị trí** `ARMS.md:19`, `code/p3m/ladder.py:127–136`, `code/p3m/ladder.py:167–169`, `code/p3m/readiness.py:41–54`, `code/p3m/readiness.py:94–99`, `code/p3m/coupling.py:46–61`.

**Bằng chứng** S_WAIT_P trong nguồn gọi `fixed_wait=True`, đặt yêu cầu HO bằng `anchor + wait` và chuẩn bị tại anchor nếu hint chưa đến hoặc sai. REF của ladder đặt yêu cầu HO bằng `min(cap, A3 đã chạy TTT + hold)`. Khi hint chưa tới hoặc sai, copy đúng đích chỉ bắt đầu tại HO. Ví dụ cấu hình train chọn cho REF ở CarMap 2,30 MB là `(3, 40, 0, ready)`. Seed 88100 có anchor slot 500, REF HO tại slot 580, trong khi timer 0 ms tính từ anchor yêu cầu slot 500. REF pilot đạt 62/107 frame W200 ở cell này.

**Ảnh hưởng** REF là một ablation tĩnh riêng. Số 475/709 W200 không đo trực tiếp S_WAIT_P timer và chưa đủ để kết luận hơn đối chứng tĩnh trước đó. Sai khác trigger cũng thay đổi lead, lượng partial copy và airtime.

**Sửa** Thêm đối chứng S_WAIT_P theo đúng timer và quy tắc chuẩn bị của hiện thực được dẫn. Nếu giữ REF hiện tại, mô tả rõ hai mốc bắt đầu và báo riêng các biến thể dưới cùng ngân sách tune.

## M07 · MAJOR · L3 dùng các vòng predump không có chi phí tạo và cài checkpoint riêng

**Vị trí** `code/p3m/ladder.py:103–124`, `code/p3m/ladder.py:152–157`, `code/p3m/migration.py:67–83`, `pilot/mose.txt:325–357`, `pilot/source-mose-07.png`, `ARMS.md:13`.

**Bằng chứng** MOSE §IV.C.3 và Fig. 5 trang 4831 đến 4832 dùng PAM với tham số mô tả xử lý ở hai host. Fig. 6 thể hiện các bước checkpoint, truyền và cài. Code khớp cấu trúc nhánh MD ở mức Cold fallback, PreCopy và chọn tối đa số vòng theo target. Mỗi vòng mô hình chỉ trả thời gian theo MB, với tối thiểu một slot, overhead cố định chỉ trả lúc final stop. Tại CarMap 2,30 MB, seed 88100, `(3, 0, 100)` có 30 predump và `(3, 0, 200)` có 230 predump. Cả hai freeze 25,5 ms. Phương án 230 vòng gửi 2,9436 MB và đạt 17 frame W200. Phương án 30 vòng gửi 2,4721 MB và đạt 18 frame. `ARMS.md` đã ghi đây là bản aggregate và PAM chưa được tái lập.

**Ảnh hưởng** Số vòng tối đa và chi phí đi kèm của L3 trong pilot phụ thuộc mạnh vào mô hình theo byte. Dịch target từ 100 sang 200 ms có thể chủ yếu kéo dài thời gian phục vụ qua đường cũ. Chưa có căn cứ gán 469/709 W200 cho hiệu năng MOSE đầy đủ.

**Sửa** Giữ nhánh quyết định Fig. 5 và hiệu chuẩn chi phí từng vòng hoặc dùng PAM đã xác thực. Ghi số vòng, residual, freeze, tổng thời lượng và tình trạng đạt target. Khi chỉ có mô hình hiện tại, ghi nhãn L3 là biến thể đơn giản theo logic MOSE-MD.

## N01 · MINOR · L2 dùng giới hạn vòng đơn giản của ladder

**Vị trí** `code/p3m/ladder.py:92–100`, `code/p3m/ladder.py:149–151`, `ARMS.md:11`, Clark et al. §4 và §5.4, ReSync §V.C tại `pilot/resync_text.txt:743–751` và `pilot/resync_text.txt:832–836`.

**Bằng chứng** L2 bắt đầu ở HO, chốt sau 1, 2 hoặc 3 lần cài snapshot hoặc khi residual bằng 0. Clark dùng dirty rate để quyết định tăng tốc độ và dừng khi tốc độ tính được vượt maximum hoặc phần còn lại dưới 256 KB. ReSync chọn một vòng sau khi đo bão hòa và đặt trigger chủ động khi cộng handover penalty. Tại CarMap 5,40 MB, seed 88100, L2 `(3, 0)` với 1, 2 và 3 vòng có cùng freeze 102,5 ms và đạt cùng 75 frame W200, trong khi state tăng 8,4942, 11,5884 và 14,6826 MB.

**Ảnh hưởng** Ba giới hạn vòng đã ghi trong đặc tả và hoạt động như code. Kết quả 472/709 áp dụng cho họ reactive giản lược. Chưa kiểm chênh lệch với heuristic đầy đủ của nguồn.

**Sửa** Ghi rõ phạm vi đối chứng reactive chung và vị trí heuristic nguồn. Khi cần so trực tiếp Xen hoặc ReSync, chạy thêm đối chứng theo đúng quy tắc dừng và trigger của nguồn.

## N02 · MINOR · Locator của Cold và MOSE cần sửa

**Vị trí** `ARMS.md:9`, `ARMS.md:13`, `pilot/mose.txt:179–227`, `pilot/mose.txt:315–357`, `pilot/source-mose-07.png`.

**Bằng chứng** Cold được mô tả ở §III trang 4829, phần Preliminaries, và nhánh Migration Designer của Fig. 5 thuộc §IV.C.3. `ARMS.md` trỏ §II.A và §IV.A.3. L1 tại CarMap 2,30 MB seed 88100 với cấu hình tune `(3, 40)` có copy start bằng HO, gửi đủ 2,30 MB và freeze 83 ms. Cơ chế tổng quát dừng, gửi và khôi phục khớp nguồn. Thời gian trong harness đến từ fit EdgeWarp Table 4.

**Ảnh hưởng** Locator sai làm khó kiểm độc lập nguồn. Sửa locator không đổi tổng thực nghiệm. L0 giữ dịch vụ ở edge nguồn và áp dụng đường remote khi UE đã chuyển radio theo `ARMS.md:7`, `code/p3m/ladder.py:144–146` và `code/p3m/mobility.py:357–362`.

**Sửa** Cập nhật đúng vị trí MOSE và ghi rõ locator của EdgeWarp là nguồn thời gian của L1.

## N03 · MINOR · Blocking trung bình có thể che mất episode không di trú

**Vị trí** `code/runs/ladder.py:143–153`, `code/runs/ladder_pilot_ledger.py:39–59`, `REPORT_PILOT.md:69–70`, `pilot/rescored/summary_main.csv`.

**Bằng chứng** Oracle W200 tại CarMap 5,40 MB dùng L0 ở seed 88100 và L4 ở seed 88101. Summary in `episodes=2`, `blocking_ms=62.0`, trung bình riêng một lượt migrate, còn freeze là 31,0 ms trên hai lượt. Ledger gộp thời gian blocking theo các ô có giá trị tổng hợp. Mô tả trong báo cáo pilot nói để NA khi dòng có cả plan giữ edge nguồn.

**Ảnh hưởng** Các tổng frame khớp. Cột blocking có mẫu số ngầm trong dòng trộn và có thể gây hiểu sai khi gộp nhiều cell.

**Sửa** Báo số HO có di trú và tính blocking trên đúng tập đó từ raw. Nếu dùng quy ước NA cho mọi dòng trộn, áp dụng quy ước ở cả summary và ledger.

## N04 · MINOR · Guard miền chính chưa kiểm toàn bộ trục của manifest

**Vị trí** `code/p3m/ladder.py:58–65`, `code/runs/ladder.py:27–43`, `code/runs/ladder.py:237–239`, `code/runs/ladder_rescore.py:69–74`, `GRID.md:19–32`.

**Bằng chứng** `region` kiểm profile, link, lead danh định, old path, burst và ánh xạ accuracy theo nhãn. Nó chưa kiểm các điều kiện về rival, interruption, speed và lớp hint theo tốc độ. Runner và rescorer phân nhóm bằng `panel`. Với manifest đã lưu, cả 5 cell chính và 2 cell sensitivity đều ở đúng nhóm dự kiến. Ví dụ stress CarMap 5,40 MB với 4 rival/site, X 20 ms và interruption 50 ms nằm ngoài tổng 709 frame.

**Ảnh hưởng** Không thấy ô sensitivity lọt vào kết quả chính hiện tại. Với manifest mới, gán nhầm `panel` hoặc đổi tham số ngoài guard có thể làm lọt một ô ngoài miền vào bảng chính.

**Sửa** Kiểm đầy đủ schema miền theo manifest đã khóa, từ chối `panel` và `region` bất nhất, rồi nhóm bảng theo miền đã xác nhận.
