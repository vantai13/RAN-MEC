**Người soạn** Claude, 10/12/2026, theo yêu cầu tác giả "hiểu và phân tích thật sâu" một nhận xét về bài toán Paper 3 do tác giả dán vào. Không chạy thí nghiệm mới. Mọi số lấy từ file đã lưu, có đường dẫn. Tác giả chưa duyệt các đề xuất ở §7.

# Phân tích nhận xét về bài toán Paper 3 (RAN–MEC)

## Kết luận ngắn
Nhận xét đúng ở chẩn đoán chính, và các con số đều khớp repo. Nhưng phần lớn ý của nó trùng với kế hoạch hướng A đã có trong repo public, nên không tính là xác nhận độc lập. Nó bỏ sót bốn điểm có thể làm bản đồ headroom ra kết quả sai (§4), và có hai chỗ cần chỉnh (§5).

## 1. Kiểm số và dữ kiện
| Nhận định trong nhận xét | Kiểm ở | Kết quả |
|---|---|---|
| L4 cứu 298,33/441 frame (67,65%) | `2026-12-09_p3_restart/CLAUDE_CHECKS.md` dòng 44 và 49 | Khớp (298,328) |
| Headroom tối đa 14,53 frame, bằng 3,29% offered và 4,87% so với L4 | Cận 312,858 trừ 298,328 | Khớp |
| Cận trên vẫn mất 128,14 frame (29,06%) | 441 trừ 312,858 | Khớp |
| Bảng tám hướng đã thử và lý do hạn chế | `INDEX.md`, ROUND_1–3, SYS4, SYS5, P3-math, `methods/M1–M3` | Khớp về ý. M2 mất 0,15–0,64 frame/HO để giảm khoảng 4–8% MB liên site |
| Mô tả SMR và bài ORAN | Letter SMR, `oran-papers/letter_oran/sections` | Khớp |
| 5 MB qua 1 Gb/s mất 40 ms | 5 × 8 / 1000 | Đúng |

**Về tính độc lập.** Repo public `vantai13/RAN-MEC` đã có `2026-12-09_sys_rules/SYNTHESIS.md` và `DIRECTION_A.md` từ 09/12. Các ý chính của nhận xét đều đã nằm trong hai file đó: nhiều UE tranh link liên site và GPU đích, bản đồ headroom theo số UE và tải, ngưỡng sàng 10%, mô hình đơn giản trước rồi mới tăng độ thật. Sự đồng thuận này nhiều khả năng là đọc lại kế hoạch của chính mình, nên không được tính là bằng chứng thêm.

## 2. Ba loại đơn giản
Đồng ý với cách tách. Bằng chứng trong repo như sau.
- **Bài toán quá đơn giản.** Đúng, và đây là nguyên nhân chính. Cả bốn nguồn khó đều vắng: tranh chấp, thông tin bị che, lệch thang thời gian, không gian tìm kiếm lớn (SYNTHESIS §2).
- **Hệ thống thực nghiệm vừa quá chi tiết vừa thiếu thật.** Radio mức slot 0,5 ms nằm trong vòng quyết định, dù quyết định chỉ xảy ra một lần mỗi HO. Phía edge thì chưa đo thật lần nào (GPU, chuyển state).
- **Độ đơn giản của phương pháp không gây ra kết quả xấu.** Cận có chứng nhận chặn mọi phương pháp ở mức +4,9%, nên một phương pháp thông minh hơn cũng không vượt được.

## 3. Kết luận "đòn bẩy nhỏ" vững hơn nhận xét tự nói
Nhận xét dè dặt rằng số chỉ thuộc pilot 6 HO. Thực ra còn ba nguồn khác cho cùng một chiều.
- Trên 60 HO explore của CarMap chính, cả bốn họ bộ chọn đều ngang lựa chọn tĩnh 60/60 (`methods/M1_select/REPORT.md` dòng 96).
- R3A thấy cấu hình tĩnh chọn trên train chỉ cách oracle 0,99 frame (`INDEX.md`, vòng 3).
- Báo cáo đọc sâu ngày 08/12 đếm khoảng 20 vòng đều nằm dưới ngưỡng.

Vậy trong mô hình một người dùng, đòn bẩy nhỏ là kết luận chắc, không riêng gì pilot.

## 4. Bốn điểm nhận xét bỏ sót
### 4.1 Baseline mạnh của cấp 3 là luật tham lam
Ở cấp 3, bài toán giống bài xếp ba lô: chọn ai được di trú khi chỗ có hạn. Với dạng này, luật tham lam đã rất sát tối ưu. Luật đó xếp người dùng theo tỉ lệ lợi ích trên tài nguyên (frame cứu được trên mỗi MB hoặc mỗi GPU-ms), cộng ưu tiên deadline gần.

Nếu bản đồ headroom chỉ so với luật ngưỡng tải theo từng người (B5), headroom sẽ bị thổi phồng, giống lỗi oracle ở safe_te. Cần thêm B5′, là luật tham lam có kiểm soát nhận (admission), tune với cùng công sức.

Lý thuyết xếp ba lô cho một dự đoán. Tham lam sát tối ưu khi mỗi người chỉ chiếm phần nhỏ tài nguyên, và hụt nhiều khi mỗi người chiếm phần lớn, ví dụ 10 người tranh 4 chỗ hoặc state lớn so với link. Vì vậy nếu có headroom thật, nó sẽ nằm ở vùng tài nguyên cục (ít chỗ, mỗi người lớn) và người dùng khác nhau nhiều.

### 4.2 Tách headroom theo mức thông tin
Nhận xét đề nghị so oracle với baseline mạnh nhất, như vậy chưa đủ. Hai bài học cũ cho thấy vì sao.
- **Paper 3, M1:** chọn hồi cứu cho +0,689 frame/HO, nhưng đặc trưng nhân quả lấy lại được 0/60.
- **safe_te Z2:** khoảng 11 điểm headroom đến hoàn toàn từ việc biết trước tương lai. Khi chỉ biết tải đầu phút, phần đó còn dưới 1 điểm.

Mỗi ô của bản đồ vì thế cần hai con số.
- **(a)** Bộ tối ưu chung nhân quả trừ baseline mạnh nhất. Bộ tối ưu này chỉ dùng thông tin có tại lúc quyết định (state, deadline, tải hiện tại, hint). Đây là phần một phương pháp lấy được mà không cần dự báo.
- **(b)** Oracle biết trước trừ (a). Phần này đòi dự báo nên rủi ro cao.

Điểm hấp dẫn của cấp 3 nằm ở (a): cái khó là phối hợp nhiều người với thông tin đã biết, chưa cần đoán tương lai. Nếu (a) nhỏ và chỉ (b) lớn thì ta quay lại đúng bẫy cũ.

### 4.3 Handover theo nhóm có thật không là cổng phải qua trước
Ví dụ cấp 3 giả định 10 UE handover gần như cùng lúc về một site, và reviewer sẽ hỏi chuyện đó xảy ra thường đến đâu. Nếu các lượt di trú không chồng nhau trong thời gian, tranh chấp chỉ còn là tải nền ở site đích. Khi đó bài toán quay về cấp 2, nơi một luật ngưỡng theo tải có thể đã đủ.

Phép tính nhanh với state lớn nhất đã hiệu chỉnh, 5,4 MB (tức 43,2 Mb):

| Link liên site | Thời gian một lượt chuyển | Số người chuyển xong trong 100 ms báo trước |
|---|---|---|
| 1 Gb/s | 43,2 ms | khoảng 2 |
| 10 Gb/s | 4,32 ms | khoảng 23 |

Tranh chấp link chỉ xuất hiện khi có một trong ba điều kiện:
- link cỡ 1 Gb/s (mức testbed của MOSE);
- nhóm trên khoảng 20 người;
- link bị lưu lượng khác chia sẻ.

GPU đích nhiều khả năng mới là tài nguyên nghẽn thật. Trước khi chọn dải quét, cần nguồn cho tần suất HO theo nhóm (tàu, xe buýt, sự kiện) và cho dung lượng link liên site thực tế.

### 4.4 Thang System 0→3 nên đổi thành thiết kế giai thừa
Thêm từng nguồn khó một là ý tốt, nhưng hai nguồn có thể chỉ gây khó khi đi cùng nhau. Chẳng hạn, link chật chỉ quan trọng khi GPU đích đầy buộc phải chọn giữa site đích và site khác. Với thang tuần tự, System 1 có thể ra headroom gần 0, và ta loại nguồn link vì một lý do sai.

Mô hình mức sự kiện chạy rẻ, nên có thể chạy đủ tám góc từ ba yếu tố:
- link chật hay rộng;
- GPU chật hay rộng;
- người dùng giống hay khác nhau.

Chi phí gần bằng chạy theo thang, nhưng thấy được cả tương tác giữa các nguồn. System 0 (tái lập pilot một người) vẫn giữ làm bước kiểm mô hình.

## 5. Hai chỗ cần chỉnh
### 5.1 Chưa chứng minh được 128 frame mất ngay cả với cận trên là do radio
Bảng dưới tách theo cell của pilot v5b ở W200, kỳ vọng theo trọng số Fig. 9, lấy từ `2026-12-09_p3_restart/ladder/pilot_v5b/replay/headroom_main.csv`.

| Cell | Offered | Oracle đạt | Mất ngay cả với oracle | Khoảng T→O |
|---|---|---|---|---|
| CarMap 4,3 MB, UMi 3 km/h | 161 | 76 | 85 (53%) | 3,68 |
| CarMap 2,3 MB, UMi 30 km/h | 107 | 68 | 39 (36%) | 2,57 |
| CarMap 5,4 MB, UMa 60 km/h | 173 | 165,8 | 7,2 (4%) | 5,21 |

Tổng T là 298,328, tổng O là 309,787, khớp với số chung.

Ba điều rút ra từ bảng.
- **Phần mất tập trung ở một cell.** Cell này chiếm 65% số frame mà oracle cũng mất. Mỗi cell lại chỉ có 2 episode.
- **Cổng 3 chưa làm.** Repo chưa tách mất mát theo tầng (uplink, RAN, chuyển, hàng đợi, tính toán). Vì vậy câu "frame mất do gián đoạn vô tuyến trước khi đến MEC" mới là giả thuyết hợp lý, chưa được kiểm.
- **Khoảng T→O lớn nhất nằm ở cell có radio tốt và state lớn nhất.** Điều này gợi ý bài mới nên kiểm tranh chấp phía edge ở nơi radio đã tốt.

### 5.2 Tương tác RAN và MEC có ít bằng chứng hơn nhận xét gợi ý
Nhận xét xếp tương tác giữa hai tầng là phần hợp chủ đề nhất. Nhưng mọi đòn bẩy phía RAN đã thử trong mô hình một người đều nhỏ:
- scheduler biết cutover đạt H_switch 0/592;
- receiver feedback trùng lịch grant;
- giữ handover thích nghi thắng 0/25;
- mức lợi lớn nhất chỉ 0,67 frame mỗi lần.

Kênh tương tác còn đáng thử là để RAN lái một phần người dùng sang cell hoặc site khác khi edge đích đầy, tức hành động "site khác" trong DIRECTION_A. Nhưng cân bằng tải khi handover (MLB, SON) là mảng rất đông, nên phải tra tài liệu trước.

## 6. Câu hỏi khám phá nên viết sắc hơn
Nhận xét hỏi liệu tranh chấp có khiến cơ chế migration hiện tại quyết định kém hay không. Tôi đề nghị đo trực tiếp ngoại ứng. EdgeWarp, MOSE và ReSync đều quyết định cho từng người, và MOSE §III-C ghi rõ bộ lập lịch nhiều lượt di trú nằm ngoài phạm vi của nó. Câu hỏi đo được là

> Khi mỗi người dùng tự chọn cách di trú tốt nhất cho mình, bao nhiêu frame của người khác (người cùng di trú và người đang ở site đích) bị mất vì lựa chọn đó, so với một bộ phối hợp chỉ dùng thông tin có tại lúc quyết định?

Nếu phần ngoại ứng lớn trong vùng tham số có nguồn, đó là lỗi đo được (cổng 2). Nó cũng là câu trả lời cho việc vì sao phương pháp hiện có thất bại, đúng điều nhận xét muốn biết. Nếu phần này nhỏ, hướng A đóng với chi phí thấp. Đây cũng là dạng xung đột mà SMR và bài ORAN đều có: một quyết định tốt cho một bên lại gây hại cho bên khác.

## 7. Đề xuất sửa DIRECTION_A (chờ tác giả duyệt)
1. **Bước 1 tra tài liệu:** giữ nguyên, thêm hai câu hỏi realism là tần suất HO theo nhóm và dung lượng link liên site.
2. **Bước 2:** giữ đo GPU và chuyển state thật trên GCP.
3. **Bước 3:** đổi thành thiết kế giai thừa tám góc như §4.4, có System 0.
   - Baseline thêm B5′ (tham lam có admission), bộ tối ưu chung nhân quả (vét cạn hoặc MILP với N nhỏ) và oracle biết trước.
   - Báo hai con số (a) và (b) ở mỗi ô.
   - Đo riêng phần ngoại ứng như §6.
4. **Chỉ số chính, chỉ số phụ và ngưỡng ghi trước khi chạy.**
   - Chỉ số chính là số frame đúng hạn của mọi người.
   - Chỉ số phụ là người tệ nhất, P99, và frame mất của người đang ở site đích.
   - Ngưỡng 10% trên (a) chỉ là ngưỡng sàng. Nếu dưới ngưỡng thì chẩn đoán nguyên nhân bằng các chỉ số phụ đã khai trước rồi mới đóng, theo yêu cầu "đào sâu một hướng" của tác giả ngày 09/12.
5. **Chưa làm:** phương pháp, RL, twin, radio chi tiết hơn. Nhận xét và skill `10_system_problem.md` đã thống nhất điểm này.

## 8. Dự đoán cập nhật (ước lượng chủ quan, ghi để có thể sai)
- Headroom (a) trên 10% chỉ xuất hiện khi tài nguyên đích cục và người dùng khác nhau nhiều. Khi người dùng giống nhau, luật tham lam sát tối ưu.
- Tranh chấp link chỉ thành nguồn khó ở link cỡ 1 Gb/s hoặc nhóm trên khoảng 20 người. Ở 10 Gb/s với nhóm nhỏ, GPU là nguồn khó duy nhất.
- Xác suất A qua bước 3 giảm từ khoảng 40% xuống khoảng 30%, vì baseline B5′ mạnh hơn B5. Nguyên nhân trượt dễ nhất đổi thành "luật tham lam đã đủ".
