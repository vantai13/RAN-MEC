# Giai đoạn 2. Ba hiện tượng phía người dùng còn chưa được gỡ

**Người soạn** Claude, agent độc lập, 10/12/2026. Chỉ dùng hồ sơ trong `inputs/`, PDF trong `papers/` và vài nguồn web ghi ở cuối. "tr." là số trang PDF vật lý. "TABLE.csv dòng n" tính cả dòng tiêu đề là dòng 1. Số "đọc xấp xỉ" là tôi đọc từ hình, số "ước lượng" hay "tính của tôi" không có trong bài.

**Thứ tự tin.** H1 mạnh nhất vì hậu quả dài gấp vài lần đến hơn mười lần sự kiện gây ra và được ba nhóm đo khác nhau ghi lại. H2 có bằng chứng tốt nhưng tỷ lệ handover xấu chưa có số. H3 có hại kéo dài cả phiên nhưng cơ chế kéo dài mới là giả thuyết từ mã nguồn.

---

## H1. Bitrate và FPS của video tương tác bị kéo thấp hàng chục giây sau một sự cố vô tuyến chỉ dài phần mười giây đến vài giây

**1. Thất bại ở người dùng.**
- WebRTC 1080p60, trần 25 Mbps, trên Verizon, AT&T và T-Mobile ở campus, thành phố, cao tốc. Bitrate trung bình 16,3 Mbps và FPS P01 bằng 1. GeForce Now, Xbox Cloud Gaming và Boosteroid cho mẫu tương tự (QCON tr. 4–5, §3.1–3.2, Hình 3, TABLE.csv dòng 4).
- Trong Hình 4 của QCON, trễ frame vượt 0,3 s trong khoảng 6 s quanh giây 594–600 và 604–605, nhưng FPS dưới 30 kéo dài khoảng 15 s (giây 596–611) và chỉ ổn định ở 60 FPS từ khoảng giây 618 (đọc xấp xỉ, QCON tr. 5).
- Với client libwebrtc có đo nội trạng GCC trên 5G T-Mobile, pha tăng của GCC cần hơn 30 s để đưa target bitrate về mức trước sự cố. Đường phục hồi nhanh chỉ xảy ra ở 1% số bất thường (Domino tr. 12, §6.2).
- WebRTC uplink trên xe chạy qua T-Mobile 5G SA phản ứng chậm khoảng 10 s sau khi throughput PHY rơi rồi hạ target từ 40 xuống 15 Mbps. Trên cùng trace, target lúc thấp hơn lúc cao hơn throughput khả dụng, tác giả quy cho phản hồi RTCP chậm (Teleop5G tr. 11–12, §6, Hình 17–18, TABLE.csv dòng 13).
- Video điều khiển UAV qua LTE đô thị có 1,37 stall mỗi phút với GCC, 0,89 với SCReAM và 0,11 với bitrate tĩnh. Tác giả thấy FPS thấp thường xảy ra đúng lúc bộ điều khiển hạ mạnh target (RemoteUAV tr. 8, §4.2.1, TABLE.csv dòng 14).

**2. Tính kéo dài.** Sự kiện gây ra ngắn. Một lần RLC retransmission cộng 105 ms, RRC release rồi thiết lập lại gián đoạn khoảng 300 ms, mỗi vòng HARQ cộng 10 ms (Domino tr. 10–11, §5.2–5.3). Trong ví dụ của Hình 21, đường truyền bắt đầu hồi sau khoảng 2,8 s (Domino tr. 11, Hình 21). Hậu quả kéo dài khoảng 15–24 s ở QCON Hình 4 trong khi trễ frame vượt 0,3 s chỉ khoảng 6 s (đọc xấp xỉ), và hơn 30 s ở Domino, tức gấp khoảng 3 lần đến hơn 10 lần thời gian sự kiện (tính của tôi). Tập thương mại của Domino có khoảng 5 sự kiện suy giảm mỗi phút cuộc gọi (Domino tr. 2, §1). Nếu chỉ một phần năm số đó làm GCC hạ rate thì khoảng cách giữa hai lần hạ cỡ 60 s, cùng bậc với thời gian hồi, nên phiên gọi ở dưới mức trước sự cố khoảng một nửa thời gian (ước lượng). Hình 8f của Domino cùng hướng, target DL ở cell FDD 15 MHz trải từ 0 đến khoảng 10 Mbps với trung vị khoảng 4 Mbps, trong khi cell TDD 100 MHz tập trung quanh 13–15 Mbps (Domino tr. 5, đọc xấp xỉ). Hình này chưa tách được thiếu dung lượng thật khỏi hồi chậm.

**3. Chuỗi nguyên nhân.**
1. FPS và bitrate thấp vì GCC hạ target theo kiểu nhân rồi tăng chậm. **Đã đo** trong client có instrument (Domino tr. 12, Hình 22).
2. GCC báo overuse từ độ dốc trễ mà nguồn là trễ không do tắc nghẽn ở RAN, gồm HARQ, RLC, RRC, chờ grant UL 5–25 ms, hoặc do cross traffic. **Đã đo** theo timeline chéo lớp (Domino tr. 8–11, §5). Tỷ lệ 42% retransmission, 28% cross traffic, 12% kênh xấu là **kết quả phân loại** của công cụ trên tập trace đã chọn (Domino tr. 2).
3. Riêng trễ trên đường phản hồi RTCP ở uplink cũng đủ làm bộ pushback hạ rate và FPS của chiều kia. **Đã đo** trong một ví dụ (Domino tr. 12–13, §6.3, Hình 23).
4. Hồi chậm là thuộc tính của bộ điều khiển. **Giả thuyết của tôi** từ đọc mã libwebrtc nhánh main. Sau overuse, ước lượng dung lượng được neo vào throughput lúc sự cố, rate tăng kiểu cộng trong khoảng 3σ quanh mốc đó rồi tăng nhân tối đa 8% mỗi giây (`aimd_rate_control.cc` dòng 191–206, 230–268, 342–354, `link_capacity_estimator.cc` dòng 21–31 và 56–62). Probe hồi nhanh sau khi rơi chỉ chạy khi sender đang app-limited hoặc vừa rời trạng thái đó dưới 3 s, rate rơi ít nhất 34%, overuse kết thúc trong 5 s và cách lần probe trước hơn 5 s (`probe_controller.cc` dòng 45–60 và 385–412).
5. Frame đã mã hóa ở rate cũ phải ra ở rate mới nên FPS tụt thêm. **Suy luận của tác giả** RemoteUAV (tr. 8).

**4. Vì sao hệ thống đã có không gỡ được.**
- SMEC coi điều khiển tắc nghẽn đầu cuối là không phù hợp cho app LC (tr. 5, §3.1) và đánh giá với workload bitrate cố định (tr. 10–11, §7.1, Bảng 1). Phản ứng của CCA nằm ngoài mô hình của SMEC.
- QCON tránh kích CCA bằng chân LTE dự phòng và ngưỡng jitter thích nghi (tr. 8–9, §5.3, Eq. 3). Giả định cần NSA EN-DC, LTE còn dư và µApp của nhà mạng trong RIC (L2 REPORT, A1, A3, A4). Thực tế OpZ chủ yếu chạy SA (QCON tr. 4, §3.1), NSA chỉ còn 40% triển khai 5G của T-Mobile năm 2024 (Wheels tr. 9), và LTE DL khi bật DC chỉ mang 0,1–0,4 Mbps (QCON tr. 5, Hình 5). Khi không tập đường nào kịp hạn, QCON chọn tập hoàn tất sớm nhất (tr. 8, §5.3) nên CCA vẫn có thể bị kích. Phần còn lại trên trace là P01 38 và 49 FPS (tr. 11, Bảng 2).
- PAVE sửa trễ không do tắc nghẽn ngay tại RAN qua RIC. L4Span đánh dấu ECN tại RAN cho sender L4S (L4Span tr. 1). OCC dùng thông tin lớp vật lý và đánh giá trên testbed mã nguồn mở. Cả ba cần nhà mạng hoặc quyền đọc PHY. PAVE và OCC tôi chỉ đọc abstract. Chưa tìm thấy trong các nguồn đã kiểm số đo các cách này trên mạng thương mại với app không sửa. Domino chỉ chẩn đoán.

**5. Lối thoát rẻ nhất, tính tay.**
- *Thời gian hồi mặc định.* Rate rơi từ 13 về 2 Mbps. Pha cộng phủ 3σ với σ = √(d × 2.000 kbps), d bị kẹp trong 0,4–2,5 theo mã, tức 85–212 kbps. Tốc độ cộng bằng một gói 1.190 B chia 2 × (RTT + 100 ms), với RTT 50–100 ms (giả định của tôi) là 24–32 kbps mỗi giây, nên pha cộng mất 2,7–8,9 s. Pha nhân từ khoảng 2,2 lên 13 Mbps cần ln(5,9)/ln(1,08) ≈ 23 s. Tổng 26–32 s, cùng bậc với số "hơn 30 s" của Domino.
- *App đặt bitrate tĩnh R.* Sau một lỗ dung lượng dài T_d, backlog R × T_d xả hết trong R × T_d / (C − R). Với R = 13 Mbps, T_d = 2 s (QCON Hình 4) và C = 50–100 Mbps (5G khả dụng ở QCON Hình 6, đọc xấp xỉ), thời gian xả là 0,3–0,7 s. Đủ, và khớp số stall đô thị của RemoteUAV. Ở cell hẹp đông như FDD 15 MHz, dung lượng sau sự cố chỉ quanh mức target (khoảng 4 Mbps, Domino Hình 8f). R = 8 Mbps trên C = 5 Mbps đẩy thêm 3 Mbit mỗi giây vào hàng đợi, trễ tăng khoảng 0,6 s mỗi giây. Ở vùng nông thôn của RemoteUAV, bitrate tĩnh 8 Mbps cũng thua SCReAM 10,5 Mbps (tr. 8). Lối thoát này chỉ đủ ở cell rộng và nhàn.
- *Bật probe sau khi rơi cho mọi sender* (field trial `WebRTC-BweRapidRecoveryExperiment`). Vẫn chỉ phủ overuse ngắn hơn 5 s và không lặp trong 5 s. Đủ cho gián đoạn RRC 300 ms nếu probe thành công, không phủ sự cố khoảng 10 s ở QCON Hình 4 (ước lượng).
- *Nhà mạng mua thêm dung lượng.* Chỉ chạm nhóm cross traffic 28%. Ít nhất 54% trigger thuộc retransmission và kênh xấu vẫn còn (tính từ tỷ lệ Domino tr. 2).

**6. Phép kiểm trong một ngày.** Dataset Domino công khai (CC BY 4.0, L3 REPORT §4) có trạng thái GCC mỗi 50 ms, timestamp gói và PRB/MCS của mọi UE trong cell. Với mỗi overuse, đo T_net là lúc trễ một chiều về dưới P50 trước sự cố cộng 20 ms, T_app là lúc target về 90% mức trước sự cố, và dung lượng khả dụng sau sự cố bằng PRB rảnh nhân hiệu suất phổ theo MCS. Báo phân phối T_app/T_net và phần thời gian phiên mà target dưới 90% trong khi dung lượng khả dụng vượt target ít nhất 1,5 lần. **Bỏ H1** nếu trung vị T_app/T_net dưới 2 hoặc phần thời gian đó dưới 5% ở cả hai cell T-Mobile.

**7. Điều gì sẽ giết nó.** Trace cho thấy rate thấp trùng với dung lượng thật thấp. App thương mại lớn hồi trong vài giây trên cùng điều kiện, ví dụ nhờ CC riêng như Pudica được báo là đã triển khai cho cloud gaming của Tencent (chỉ biết qua kết quả tìm kiếm). PAVE hoặc tính năng tương đương được bật trên RAN thương mại.

---

## H2. Mỗi handover chỉ tốn vài chục ms báo hiệu nhưng app tương tác trên thiết bị một modem mất 0,5–4 s, lặp vài lần mỗi phút khi di chuyển

**1. Thất bại ở người dùng.**
- Video điều khiển UAV qua LTE có playback latency tới 900 ms so với mốc 300 ms, spike bắt đầu khoảng 0,5 s trước handover và kéo dài khoảng 1 s (RemoteUAV tr. 9, §4.2.2). Gián đoạn handover ngoại lệ trên 500 ms, tới 4 s, chủ yếu trên không (tr. 7).
- VR perception offload trong tòa nhà O-RAN có trễ vượt 200 ms mỗi lần handover dù cell tải nhẹ, một ví dụ RTT vượt 1,5 s so với dưới 50 ms (TARMM tr. 3, §3, TABLE.csv dòng 18).
- Teleop trên T-Mobile 5G SA có handover gây trễ từ hàng trăm ms tới vài giây, đôi khi hàng chục giây. Ping-pong trong 15 s làm trễ frame tăng 56–85% (Teleop5G tr. 9–11, TABLE.csv dòng 13), so với yêu cầu 100 ms ở app và 40–45 ms ở mạng (tr. 3, Bảng 1).
- Spike trễ frame khoảng 2 s ở QCON Hình 4 được tác giả gắn với handover hoặc lỗi vô tuyến (QCON tr. 5).

**2. Tính kéo dài.** Báo hiệu handover 5G sang 5G có trung vị 63, 77 và 60 ms ở Verizon, T-Mobile và AT&T năm 2024 (Wheels tr. 9). App bị ảnh hưởng khoảng 1,5 s quanh một handover xấu (RemoteUAV tr. 9), gấp khoảng 20 lần (tính của tôi). Số handover mỗi dặm là 3,86, 2,69 và 2,86 năm 2024, tăng từ 1,2, 1,72 và 1,46 năm 2022 (Wheels tr. 9). Ở 50 km/h là 1,4–2,0 lần mỗi phút, ở 100 km/h là 2,8–4,0 lần mỗi phút (tính của tôi). UAV lên tới 0,7 lần mỗi giây (RemoteUAV tr. 7). **Không có số** cho tỷ lệ handover gây gián đoạn lớn, Teleop5G chỉ ghi không phải lần nào cũng vậy (tr. 9).

**3. Chuỗi nguyên nhân.**
1. Trễ trong cửa sổ 1 s trước handover tăng trung bình 8 lần so với mức thấp nhất, sau handover khoảng 5 lần. **Đã đo tương quan** (RemoteUAV tr. 9, Hình 9).
2. Handover kích khi RSRP đã yếu, RACH lặp kéo dài thực thi, gói dồn ở buffer UE và DU rồi xả thành burst gây nghẽn MAC/RLC tạm thời. **Suy luận của tác giả** TARMM (tr. 2).
3. Ô 5G mid-band nhỏ hơn và cấu hình cho handover 5G sớm hơn làm số handover tăng. **Suy luận của tác giả** từ timing advance (Wheels tr. 9, Hình 8).
4. Sau gián đoạn, CCA hạ rate và H1 nối tiếp. **Đã đo tương quan** (Teleop5G tr. 11).

**4. Vì sao hệ thống đã có không gỡ được.**
- SMEC đánh giá một gNB, app không di chuyển giữa cell, và để ngỏ handover liên gNB vì phải chuyển cả session edge (SMEC tr. 14, §8).
- QCON giữ liên tục nhờ chân LTE của NSA. SA đang thay NSA (Wheels tr. 9) và LTE DL bị nhà mạng hạn chế khi bật DC (QCON tr. 5).
- TARMM đổi quyết định handover tại RAN qua O-RAN trong testbed, P90 cải thiện khoảng 35% và freeze ratio giảm tới 61% (TABLE.csv dòng 18). Cần quyền điều khiển của nhà mạng.
- Nhà mạng đã chỉnh cho handover 5G sớm hơn nhưng số handover mỗi dặm tăng 2 đến 3 lần (Wheels tr. 9). Chưa tìm thấy trong các nguồn đã kiểm số đo app tương ứng với thay đổi này.

**5. Lối thoát rẻ nhất, tính tay.**
- *Playout buffer đủ che một handover xấu*, tức ít nhất 1,5 s. Vượt ngân sách 150–300 ms của điều khiển UAV (RemoteUAV tr. 3) và 100 ms của teleop (Teleop5G tr. 3) từ 5 đến 15 lần. Không đủ.
- *Hạ bitrate.* Không gỡ khoảng dung lượng gần bằng 0 lúc thực thi, chỉ rút ngắn thời gian xả burst.
- *Hai modem trên hai nhà mạng*, dùng được cho xe và UAV. Gọi q là tỷ lệ handover xấu. Phần thời gian bị gián đoạn của một nhà mạng là p = 4 lần/phút × q × 1,5 s / 60 s, với q từ 0,2 đến 1 thì p = 2–10%. Nếu hai nhà mạng độc lập, phần thời gian cả hai cùng xấu là p² = 0,04–1%, giảm 10 đến 50 lần (ước lượng, giả định độc lập chưa kiểm). Đủ cho xe nếu độc lập đúng. Theo hiểu biết của tôi (chưa kiểm nguồn), điện thoại và kính AR phổ thông chỉ dùng một SIM cho dữ liệu tại một thời điểm, nên lối thoát này không tới người dùng phổ thông.

**6. Phép kiểm trong một ngày.** Dataset IMC22 Remote Piloting (mediaTUM, L3 REPORT §4) có log handover của modem và pcap RTP. Chỉ lấy đoạn trên mặt đất, với mỗi handover đo thời gian trễ một chiều vượt hai lần mức nền hoặc vượt 300 ms trong cửa sổ từ 2 s trước đến 5 s sau, ước q và phân phối thời lượng. Dataset ULR-MC5G (hai nhà mạng đo cùng lúc, trễ UL từng gói và serving cell) cho p của từng nhà mạng và phần thời gian cả hai cùng xấu, để kiểm giả định độc lập. **Bỏ H2** nếu q dưới 5% trên mặt đất và thời gian gián đoạn gắn với handover dưới 1% thời gian lái.

**7. Điều gì sẽ giết nó.** DAPS hoặc conditional handover được bật rộng và log cho thấy gián đoạn app quanh handover dưới 100 ms (chưa tìm thấy số đo triển khai trong các nguồn đã kiểm). Gián đoạn chủ yếu đến từ vùng phủ xấu kéo dài chứ không từ thời điểm handover, khi đó đây là bài toán phủ sóng giải bằng đầu tư. Thiết bị tiêu dùng có đa kết nối hai nhà mạng trở nên phổ biến.

---

## H3. Trễ miệng tai của gọi video trên 5G bị đẩy quá 150 ms gần suốt cuộc gọi vì jitter buffer phải che đuôi trễ của RAN, và đặt server ở edge không gỡ được

**1. Thất bại ở người dùng.**
- Trong một cuộc gọi WebRTC 5 phút, jitter buffer video qua 5G phần lớn thời gian nằm trong vùng 150–400 ms, đường dây phần lớn dưới 150 ms (Domino tr. 3, Hình 3, đọc xấp xỉ). ITU coi trễ miệng tai trên 150 ms là ảnh hưởng tương tác và trên 400 ms là không chấp nhận (Domino tr. 3). Trễ một chiều P99 là 352 ms UL và 381 ms DL (Domino tr. 3).
- Trung vị jitter buffer 200–250 ms ở hầu hết luồng trên cả bốn cell, gồm hai cell riêng không có tải thương mại (Domino tr. 5, Hình 8m–p).
- MR remote rendering cần jitter buffer 100–120 ms khi không ưu tiên và 20–30 ms khi ưu tiên slice (DokaMR tr. 10, TABLE.csv dòng 16).
- Relay ở edge cắt RTT từ 102,8 xuống 33,2 ms nhưng trễ đầu cuối WebRTC vẫn 233 ms so với 354,6 ms. Tác giả quy phần còn lại cho xử lý từng frame, không tách riêng jitter buffer (EmpiricalEdge tr. 11, TABLE.csv dòng 24).

**2. Tính kéo dài.** Hại kéo dài cả phiên, sự kiện gây ra là các spike 280–440 ms (Domino tr. 11–12, Hình 20–22) với khoảng 5 sự kiện mỗi phút. Theo mã libwebrtc, phương sai nhiễu trễ frame được làm trơn với trọng số 399/400 mỗi frame và ngưỡng jitter là 2,33σ trừ 30 ms (`video/timing/jitter_estimator.cc` dòng 44–64, 349–392). Ở 30 fps, hằng số thời gian của phương sai khoảng 13 s và của σ khoảng 27 s (tính của tôi). Với sự kiện cách nhau khoảng 12 s, ước lượng jitter khó kịp hạ (giả thuyết).

**3. Chuỗi nguyên nhân.**
1. Trễ miệng tai có cận dưới là trễ một chiều cộng jitter buffer. **Định nghĩa** của Domino (tr. 3).
2. Jitter buffer nở khi trễ dao động và co khi trễ ổn định. **Mô tả của tác giả** (Domino tr. 11, §6.1). Tốc độ co là **giả thuyết của tôi** từ mã ở trên.
3. Dao động đến từ HARQ, RLC, chờ grant UL, RRC và cross traffic. **Đã đo** theo trace (Domino §5, tr. 8–11). Hai cell riêng cũng có trung vị 200–250 ms, gợi ý lập lịch UL và retransmission tự nó đủ gây ra (**suy luận của tôi**).

**4. Vì sao hệ thống đã có không gỡ được.**
- SMEC tính SLO theo request và response, không có playout buffer phía client (SMEC tr. 3, Bảng 1).
- QCON giữ deadline frame tại RAN và tránh kích CCA, không điều khiển bộ đệm ở máy nhận. Thời điểm RLC nhận đủ byte chỉ đại diện cho lúc client phát frame (L2 REPORT §2a, nhận định). Vẫn cần NSA và RIC.
- Ưu tiên slice (DokaMR) và StreamGuard cần cấu hình hoặc sửa gNB, UPF và đánh dấu UL ở UE (TABLE.csv dòng 16 và 23). PAVE cần RIC của nhà mạng (abstract). L4Span báo hiệu hàng đợi RAN, trong khi trễ HARQ, RLC và RRC không phải hàng đợi (L4Span tr. 1, phạm vi là suy luận của tôi).

**5. Lối thoát rẻ nhất, tính tay.**
- *Đặt server ở edge.* Trong setup Domino, peer có dây nằm trên GCP cách campus khoảng 150 dặm (tr. 3). 241 km cáp quang với 5 µs/km cho khoảng 1,2 ms một chiều (ước lượng). Phần jitter buffer thừa so với đường dây cỡ 150 ms (Hình 3, đọc xấp xỉ). Edge gỡ chưa tới 10% phần thừa. Không đủ.
- *App chặn playout delay ở D = 100 ms.* Mỗi sự cố gây frame trễ quá D trong suốt thời lượng của nó, từ 0,3 s với RRC (Domino tr. 11) tới khoảng 2,8 s (Hình 21). Với 5 sự cố mỗi phút, freeze thêm 1,5–14 s mỗi phút, tức 2,5–23% thời gian, so với 2% freeze đang có với buffer thích nghi (Domino tr. 3, Hình 4). Chỉ đủ khi phần lớn sự cố ngắn cỡ RRC (ước lượng).
- *Nhà mạng ưu tiên luồng.* Còn 20–30 ms trong testbed (DokaMR tr. 10). Verizon có slice cho gọi video với gói và thiết bị đủ điều kiện (L2 REPORT A6), chưa thấy số đo jitter buffer.

**6. Phép kiểm trong một ngày.** Dataset Domino có jitter buffer và trễ một chiều mỗi 50 ms trên bốn cell và chiều đường dây. Tính (i) phần thời gian trễ một chiều cộng jitter buffer vượt 150 ms theo cell, (ii) sau mỗi spike cô lập, thời gian jitter buffer về trong 20% mức trước spike, (iii) replay thời điểm đến của frame với playout cố định 50, 100, 150 ms và đếm thời gian freeze. **Bỏ H3** nếu (ii) dưới 2 s, hoặc D = 100 ms chỉ thêm dưới 1% thời gian freeze, hoặc (i) dưới 20% thời gian.

**7. Điều gì sẽ giết nó.** Phần nở của jitter buffer chủ yếu do đồng bộ audio video hoặc pipeline giải mã chứ không do dao động RAN. Slice thương mại đưa jitter buffer về mức đường dây. Bằng chứng QoE cho thấy người gọi không phân biệt 250 ms với 150 ms trong hội thoại thật.

---

## Các hiện tượng đã cân nhắc rồi loại

- **Offload video uplink sụp ở cell đông** (SMEC Dallas-Busy có đợt trượt 737 frame tức 24,57 s, trung vị E2E 1.964 ms, L1 REPORT §5). Sender phát bitrate cố định không có CC. ARMA trong nhà phát 20 Mbps trên UL trung bình 21,4 ± 19,4 Mbps (ARMA tr. 3, Bảng 1, §2.3.1), tức tải bằng khoảng 0,93 dung lượng trung bình. Hình 3 của ARMA có cấu hình app tốt nhất vẫn vi phạm 77% trên tàu (tr. 4), nhưng các cấu hình gộp bitrate với DNN nặng dần nên chưa tách được phần mạng khỏi compute. Lối thoát rẻ là hạ bitrate hoặc số frame, đổi lấy độ chính xác. Phần còn lại là thiếu tài nguyên.
- **Phạt reconnect sau idle** (62/105 lần ở idle 11–20 s cộng khoảng 330 ms, ShinVLM tr. 3–4, TABLE.csv dòng 31). Gói keep-alive dưới 10 s là lối thoát, chính bài ghi truy vấn NTP nền làm reconnect thất thường (tr. 18). Chi phí pin chưa định lượng. RRC release giữa lúc truyền (3–4 lần mỗi phút) chỉ thấy ở một cell (Domino tr. 11).
- **Frame cũ kẹt trong buffer UL sau khi kênh hồi.** App giới hạn 1–2 frame đang bay là chặn được, ở 30 fps tối đa khoảng 67 ms dữ liệu cũ (tính của tôi).
- **Chờ đồng bộ đầu phiên AR nhiều người** (5,6–309 s và trung vị 5,9 s, TABLE.csv dòng 12 và 33). Phần lớn thuộc dịch vụ cloud và TCP, tác giả không quan sát trực tiếp chức năng mạng.
- **Tranh chấp GPU hay CPU ở edge** (SMEC VC trượt 50–90%, TABLE.csv dòng 7, VLM 7B từ 0,83 lên 10,1 s với 10 client, ShinVLM tr. 3). Lối thoát là mua thêm GPU hoặc admission.
- **Trễ input-to-display cloud gaming do pipeline client** (TABLE.csv dòng 32). LoopTailor đã sửa ở app và cloud.
- **Mất gói 100% ở vị trí che chắn** (TABLE.csv dòng 9). TGaming và Nebula vẫn chạy mà không sửa RAN.
- **Spike hàng đợi 5 s ở XR** (TABLE.csv dòng 29). Điểm nghẽn do lab dựng, L4S gỡ trong setup đó.
- **Trễ lệnh sà lan 40 ms so với mục tiêu 35 ms** (TABLE.csv dòng 30). Độ lớn nhỏ.

## Nguồn ngoài workspace và mức đọc

- Mã libwebrtc nhánh main tại commit `71fc712203056e81d11aed22acaa5729517bb125` ngày 10/12/2026, đọc các file đã nêu (https://webrtc.googlesource.com/src/+/refs/heads/main/modules/remote_bitrate_estimator/aimd_rate_control.cc và cùng gốc cho `modules/congestion_controller/goog_cc/link_capacity_estimator.cc`, `probe_controller.cc`, `goog_cc_network_control.cc` dòng 530–536, `video/timing/jitter_estimator.cc`). Mức đọc là đọc mã các hàm liên quan, không chạy.
- PAVE, IEEE INFOCOM 2026, DOI 10.1109/INFOCOM59046.2026.11571323, abstract qua https://api.openalex.org/works/doi:10.1109/INFOCOM59046.2026.11571323. Mức đọc abstract, bản toàn văn cần tác giả tải qua trường.
- OCC, arXiv 2604.22383, abstract qua https://export.arxiv.org/api/query?id_list=2604.22383. Mức đọc abstract.
- Pudica, USENIX NSDI 2024, https://www.usenix.org/conference/nsdi24/presentation/wang-shibo. Chỉ thấy qua kết quả tìm kiếm, chưa đọc.
- Wheels nằm trong `papers/survey/Wheels.pdf`, không phải nguồn ngoài. Tôi chỉ đọc phần handover tr. 8–9.

**Hạn chế.** Các phép đọc là đọc có chọn lọc của AI, số đọc từ hình là xấp xỉ. Phần mã đọc ở một commit nên có thể khác bản libwebrtc trong các app đã đo. Các tính tay dùng giả định RTT, tỷ lệ handover xấu và tính độc lập giữa nhà mạng chưa kiểm. Theo danh sách tác giả trên PDF, Domino (Princeton, Illinois Tech), QCON (SNU, CU Boulder, Purdue) và Teleop5G (Minnesota) là ba nhóm khác nhau, nhưng cả ba đo trên nhà mạng Mỹ nên tính độc lập về mạng có giới hạn. Tác giả của PAVE tôi chưa kiểm. Teleop5G đọc từ bản arXiv 2507.20438v1 trong workspace, số trang có thể khác bản ToN ở TABLE.csv dòng 13.
