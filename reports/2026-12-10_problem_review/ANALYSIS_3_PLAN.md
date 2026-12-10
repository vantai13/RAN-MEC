**Người soạn** Claude, 10/12/2026. Tác giả yêu cầu đọc nhận xét thứ ba và thứ tư, sửa skill tải về trong Downloads, rồi đưa kế hoạch. Không chạy thí nghiệm. Kế hoạch dưới đây chờ tác giả duyệt.

# Nhận xét thứ ba và thứ tư, bản skill đã sửa, kế hoạch

## 1. Nhận xét thứ ba (người đã viết bản skill `tai-paper.skill`)
Bản này đọc kỹ dữ liệu. Claude kiểm từng dữ kiện mà nó đưa vào skill.

| Dữ kiện | Kiểm ở | Kết quả |
|---|---|---|
| 121/128 frame cận trên không cứu được nằm ở hai cell ngân sách 10 và 15 ms | Cận trên theo cell, `pilot_v5b/replay/headroom_main.csv` | Khớp: 82 + 39, cell 20 ms còn 7,14 |
| Ngân sách tính từ lúc edge phát frame | `ladder/GRID.md` dòng 7 ("budget từ release") | Khớp |
| TR 38.838 định nghĩa PDB từ lúc gói tới gNB | `M2_params/params.yaml` dòng 155–157 chỉ ghi "RAN-side evaluation budget" | Chưa xác nhận chữ "từ lúc tới gNB". Skill đã sửa thành "ngân sách phía RAN" |
| Ở lại nguồn đạt SLO 21.600/21.600 (E_premise) | `E_premise/REPORT.md` dòng 62 và 66 | Số khớp, nhưng E_premise là kịch bản LLM KV-cache, không phải XR. Skill đã ghi rõ |
| ctHO, Pallas, ImpactHO, He et al., PAEO | `E_premise/REPORT.md` dòng 27–31 | Khớp |
| MOSE để lập lịch nhiều lượt di trú ngoài phạm vi ở §IV-C | PDF MOSE, mục IV-C "The MOSE Orchestrator" | Khớp. Ghi chú cũ của Claude viết §III-C là sai |
| v07 "Deadline Protection During RAN–MEC Cutovers", nhóm 2 PRB, tải 0,97 | `2026-12-08_huong3_deep_read/REPORT.md` dòng 9, 66, 70 | Khớp |
| Vùng ngoài gồm state 50 MB và dirty rate 100–500 MB/s | `FACTS.md` | Khớp |
| EdgeWarp ở SEC 2025 | Nhiều báo cáo ghi ACM/IEEE SEC 2025 kèm DOI | Khớp |
| MOSE và ReSync dùng testbed CRIU với link 1 Gb/s | PDF MOSE (1 Gbps), PDF ReSync (testbed MEC nhỏ với CRIU) | MOSE khớp. Chưa tìm thấy tốc độ link của ReSync, skill đã bỏ phần đó |
| SYNTHESIS gọi cell 10 ms là cell "deadline 100 ms" | `SYNTHESIS.md` dòng 32 | Đúng, đây là lỗi của Claude |

Ba ý của nhận xét thứ ba mà hai nhận xét trước chưa có:
- **Sàn mất frame do giả định.** Phần mất frame cận trên cũng không cứu được đến từ đồng hồ tính deadline, chưa chắc do vật lý.
- **Lối thoát (ở lại site cũ).** Ở lại có thể làm tranh chấp biến mất.
- **Cổng 0 bằng tay.** Kiểm lối thoát, tỉ lệ tải trên dung lượng và tần suất sự kiện, trước mọi mô hình.

Lời đính chính của nó cũng đúng: testbed dùng để neo tham số, không phải bước đầu tiên.

## 2. Nhận xét thứ tư (phản biện nhận xét thứ hai)
Tôi đồng ý gần hết. Ba ý được đưa vào skill:
- **Thực nghiệm khám phá khác thực nghiệm đánh giá.** Mục đích của mỗi loại khác nhau, nên cách đọc kết quả âm cũng khác.
- **Cận chỉ phủ tập hành động của nó.** Headroom nhỏ đóng cửa cải thiện chính sách trên các cơ chế có sẵn, nhưng chưa đóng cửa một cơ chế mới. Skill thêm điều kiện là cơ chế đó phải trả lời một thất bại đã đo. Không có điều kiện này, ý trên thành lối thoát cho vòng lặp cũ.
- **So với ngân sách còn lại của frame, không so với toàn bộ deadline.**

Hai chỗ nó nói chưa chuẩn:
- **Thứ tự.** Bảng thứ tự mới của nó đặt testbed lên bước 1. Nhận xét thứ ba và skill mới đặt cổng 0 bằng tay trước, vì cổng 0 rẻ hơn và có thể khép hướng A ngay. Claude theo thứ tự của skill.
- **Testbed CRIU với K = 1, 2, 4, 8 ở 1 Gb/s.** Thí nghiệm này vẫn còn hai lỗ đã nêu ở `ANALYSIS_2.md`. Thứ nhất, kết quả đoán trước được bằng phép tính. Thứ hai, CRIU không đại diện cho ứng dụng XR.

## 3. Bản skill đã sửa
**Vị trí.**
- Thư mục: `C:\Users\VAN TAI\Downloads\tai-paper_sua_1210\tai-paper\`
- Gói: `C:\Users\VAN TAI\Downloads\tai-paper_sua_1210.skill`
- Hai file gốc `tai-paper.skill` và `tai-paper.zip` giữ nguyên.

**Bản gốc.** Bản của người nhận xét dựng trên skill ngày 09/12 của máy này. `tai-paper.zip` trùng với bản đang dùng, chỉ khác dòng description của SKILL.md. Claude giữ toàn bộ thay đổi của người nhận xét: luật 16, phiếu bài toán, bảng loại bài, pattern note, cổng 0, thang độ khó, neo bằng số đo, sửa 03 và 09, bài học trong 08. Claude chỉ sửa thêm ba file.

`10_system_problem.md`:
- Sửa ví dụ E_premise (kịch bản LLM KV-cache) và câu về ngân sách phía RAN.
- Thêm so với ngân sách còn lại, và lối thoát trì hoãn (ở lại rồi chuyển dần từng người).
- Thêm bảng hai loại thực nghiệm (khám phá và đánh giá).
- Thêm đoạn "cận chỉ phủ tập hành động của nó".
- Thang độ khó có thêm:
  - bộ tối ưu chung chỉ dùng thông tin tại lúc quyết định;
  - điều kiện để luật tham lam sát tối ưu;
  - chạy các góc 2^k để thấy tương tác giữa các nguồn khó.
- Mục neo có thêm hai điều:
  - phép đo mà kết quả suy được bằng phép tính chỉ là hiệu chỉnh;
  - chọn ứng dụng trước, rồi mới chọn cơ chế (CRIU hơn 140 ms so với ngân sách 20 ms của CarMap).
- Sửa câu "mô hình không thể phát hiện hiện tượng" (SMR là phản ví dụ).
- Bỏ "1 Gb/s" của ReSync.
- Baseline có thêm lối thoát, và ghi rõ baseline tune trên train hay chọn hồi cứu.
- Thêm hai red flag.

`08_history.md`:
- Sửa bài học 4 (ngân sách phía RAN, lỗi "cell 100 ms" của Claude).
- Thêm bài học 8 (nhận xét bên ngoài phải kiểm, không đếm).

`01_problem.md`:
- Năm câu hỏi sẵn sàng mà phiếu bài toán phải trả lời.
- Thêm hai loại bài là học hoặc dự đoán, và đo hoặc mô tả. Loại thứ hai chỉ làm động lực theo luật 13.
- Ghi bài ORAN thuộc loại chính sách hoặc tối ưu.

## 4. Kế hoạch đề xuất (chờ tác giả duyệt)
### A. Skill
1. Tác giả xem bản sửa trong Downloads.
2. Khi tác giả đồng ý, Claude chép vào `~/research-skills/skills/tai-paper`, giữ dòng description dài của bản đang dùng (Claude Code dùng dòng này để gọi skill). Claude chỉ commit phần tai-paper, dưới tên tác giả. Các thay đổi chưa commit của phiên khác ở 04, 05 và checklist giữ nguyên.
3. Tùy chọn: một agent mới, không biết lịch sử Paper 3, đọc skill rồi xử lý tình huống "kết quả yếu, muốn đổi hướng". Kiểm xem agent có dừng ở cổng 0 và viết pattern note không.

Luật 16 làm chậm tiến độ một cách có chủ ý. Áp dụng hay không là quyết định của tác giả.

### B. Paper 3, hướng A
| Bước | Ai làm | Thời gian | Kết thúc khi |
|---|---|---|---|
| 0. Viết `PROBLEM_CARD.md`, chọn loại bài và ứng dụng | Tác giả viết. Claude chỉ soạn bảng dữ kiện có nguồn để tác giả tra | 1–2 giờ | Tác giả tự trả lời được ba câu tự kiểm |
| 1. Cổng 0 bằng tay (lối thoát kể cả trì hoãn, tỉ lệ K × state / (link × lead), tần suất handover theo nhóm) | Tác giả tính, Claude kiểm và tìm nguồn cho tần suất | Nửa ngày | Lối thoát đủ trong vùng có nguồn thì đóng hướng A |
| 2. Pattern note nếu A đóng | Claude soạn, tác giả đọc | 1 giờ | Tác giả chọn hướng kế tiếp |
| 3. Nếu A qua cổng 0: quét độ nhạy trên mô hình rẻ, neo 2–3 tham số bằng nguồn hoặc testbed (hai VM, cơ chế chuyển state theo ứng dụng, VM GPU đo P99 khi chạy đồng thời) | Codex code, Claude kiểm, tác giả ghi dự đoán tay trước | 3–4 ngày | Tham số nhạy nhất đã có nguồn hoặc số đo |
| 4. Thang độ khó S0–S2 cộng các góc 2^k, baseline đủ, tách headroom theo mức thông tin, đo ngoại ứng | Codex, rà độc lập, Claude kiểm | 3–4 ngày | Headroom trong vùng neo vượt ngưỡng viết trước |
| 5. Phương pháp, chỉ khi đủ điều kiện vào vòng của `09_method_loop.md` | | | |

**Dự đoán của Claude (chủ quan, ghi để có thể sai).**
- Với ứng dụng kiểu AR có SLO khoảng 100 ms, lối thoát "ở lại rồi chuyển dần" gần như chắc chắn đủ, nên hướng A đóng ở bước 1.
- Hướng A chỉ sống khi đủ ba điều kiện:
  - ứng dụng có ngân sách chặt cỡ 20 ms, khiến đường vòng 5–15 ms không vừa;
  - nhóm handover cùng lúc lớn;
  - link giữa các site nhỏ.
- Xác suất A đóng ở bước 1 khoảng 60–70%.
- Nếu A đóng, các lựa chọn cho tác giả:
  - hướng C (báo handover cho bên gửi WebRTC), đi qua cùng các cổng;
  - một cơ chế mới, chỉ khi số đo cho thấy thời gian thật sự mất ở đâu;
  - bàn với thầy để chọn bài toán khác.

**Không làm.** Không mở lại hướng B để sửa đồng hồ deadline. B đã đóng theo cận, và việc sửa chỉ đổi phần sàn. Nếu muốn kiểm, đó sẽ là một bước mới có nhãn. Không chạy gì trước khi có phiếu bài toán, theo luật 16 nếu tác giả áp dụng.
