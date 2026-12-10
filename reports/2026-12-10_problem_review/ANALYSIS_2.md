**Người soạn** Claude, 10/12/2026, theo yêu cầu tác giả đọc thêm nhận xét thứ hai về bài toán Paper 3 (nhận xét do tác giả dán vào). Không chạy thí nghiệm. Số liệu đối chiếu với PDF EdgeWarp và MOSE trong `~/papers/r2/p3loop/S1/`, với repo và với skill. Tác giả chưa duyệt các đề xuất.

# Phân tích nhận xét thứ hai

## Kết luận ngắn
Nhận xét này sâu hơn nhận xét thứ nhất ở ba chỗ.
1. Nó chỉ ra mô hình B được đánh giá ngay tại điểm thiết kế của EdgeWarp.
2. Nó gọi tên một mâu thuẫn nằm trong chính các yêu cầu của tác giả: muốn đóng góp kiểu hệ thống, nhưng làm theo kiểu mô hình toán trước.
3. Các mâu thuẫn trong skill mà nó nêu là có thật.

Bước tiếp theo nó đề xuất (testbed CRIU, K lượt di trú qua link 1 Gb/s) đúng hướng nhưng có hai lỗ. Kết quả theo K đã đoán trước được bằng phép tính. Và CRIU là cơ chế EdgeWarp đã cho thấy không hợp với XR.

## 1. Kiểm dữ kiện
| Nhận định | Kiểm ở | Kết quả |
|---|---|---|
| EdgeWarp đo VM hơn 4 s, container hơn 1,2 s, CRIU hơn 140 ms, CarMap chịu khoảng 20 ms | PDF EdgeWarp, bảng ở §3 và §3.1 | Khớp. Ngân sách 20 ms nằm trong tổng ngân sách 100 ms |
| 23.630 handover trong trace 4G/5G | PDF EdgeWarp | Khớp |
| Downtime trung vị giảm khoảng 14 lần | PDF EdgeWarp, Fig. 8 | PDF ghi "up to 14×", tức mức tối đa. Cần chỉnh chữ "trung vị" |
| Testbed gồm laptop và tám server | PDF EdgeWarp | Khớp |
| MOSE dùng 4 VM OpenStack, Podman và CRIU, link 1 Gb/s, baseline Iterative PreCopy và Cold, lặp 100 lần | PDF MOSE | Khớp (CI 90% qua 100 lần lặp). Ứng dụng di trú là SockPerf và iPerf3, không phải XR |
| MOSE để việc lập lịch nhiều lượt di trú ngoài phạm vi | MOSE §III-C, đã kiểm ngày 09/12 | Khớp |
| Mô hình B hiệu chỉnh từ Table 4 của EdgeWarp, lead 100 ms, hint đúng 97% | `ladder/CALIBRATION.md` dòng 7 và 9 | Khớp. Riêng các cell pilot dùng trọng số Fig. 9 là 0,924 và 0,929 |
| Mọi kết quả lớn đều là bug (2 PRB ns-3, chọn incumbent bất cân xứng) | `INDEX.md` (deep_read, vòng 2) | Khớp |
| Deep_read ngày 08/12 đã ghi "đo trần oracle ngay vòng đầu" | `2026-12-08_huong3_deep_read/REPORT.md` dòng 105 | Khớp |
| Skill 09 nói "kết quả yếu thì thử biến thể khác, không dừng" và "tìm vùng phương pháp mạnh nhất" | `09_method_loop.md` dòng 42 và 45 | Khớp |
| Skill 03 nói chọn regime nơi phương pháp mạnh nhất | `03_experiments.md` dòng 9 | Khớp |
| Nhãn TỐT (20–30%) mâu thuẫn với luật ±0,5 frame | `03_experiments.md` dòng 113, `PLAN.md` dòng 10 và 13 | Khớp. PLAN đã tự ghi xung đột này |
| Skill không có bước chọn loại bài | Toàn bộ skill | Đúng, không có |
| Quy tắc đo trên hai bộ dữ liệu thật | `01_problem.md` dòng 17 | Khớp |
| 11 file, khoảng 23.000 từ | `wc -w` | 22.549 từ, khớp |

## 2. Luận điểm chính: loại đóng góp lệch với loại thực nghiệm
Luận điểm này đúng, và bằng chứng nằm ngay trong skill.
- **Ngày 08/12,** tác giả yêu cầu "đóng góp hệ thống" (`09_method_loop.md`, mục What kind of paper).
- **Cùng ngày,** tác giả yêu cầu "thiết lập mô hình toán học trước" (`03_experiments.md`, mục Model ladder).
- **Ngày 09/12,** tác giả chọn venue chấp nhận đánh giá bằng mô hình và mô phỏng.

Ba yêu cầu này kéo về ba hướng. Pipeline đã đi theo "mô hình trước", nên đóng góp thực tế trở thành một chính sách chạy trong mô hình. Chọn loại bài là quyết định của tác giả (và thầy), AI không tự chọn thay được.

Hai sắc thái cần chỉnh.
- **"Mô hình tự dựng không thể làm bạn bất ngờ" là quá mạnh.** SMR tìm ra hiện tượng thông tin tươi gây hại ngay trong mô hình hai hàng đợi. Nói chính xác hơn, mô hình có thể gây bất ngờ về hệ quả của các giả định, nhưng không cho biết giả định nào là thứ đang hỏng ngoài thực tế. Vì vậy cổng 2 (thất bại đo được) phải đến từ phía thật.
- **"Đấu trên sân nhà đối thủ" là điểm sắc nhất.** Cả nhận xét thứ nhất lẫn ba agent đều không nói tới điểm này. Mô hình B lấy đúng điểm thiết kế của EdgeWarp, nên việc EdgeWarp gần tối ưu ở đó là dễ hiểu. Bài học chung là không đánh giá tại điểm thiết kế của đối thủ, mà gỡ bỏ một giả định của nó (cổng 7). Hướng A gỡ giả định một client của MOSE và một người dùng của EdgeWarp.

## 3. Bước tiếp theo nhận xét đề xuất: testbed hai VM
Hướng đi đúng, nhưng cần sửa ba chỗ.

**Phần đúng.**
- Dự án lần đầu chạm vào hệ thống thật.
- Testbed dùng lại được cho cả A, B và C, và là đúng loại thực nghiệm của MOSE (TNSM).
- Nó sửa một lỗi của DIRECTION_A. Ở đó bước đo thật chỉ "để hiệu chỉnh, không dừng", còn điều kiện dừng lại đặt ở mô hình. Skill đặt cổng 2 (thất bại đo được) trước cổng 4 (headroom), nên nhận xét đúng ở điểm này.

**Sửa 1. Kết quả theo K đã đoán trước được bằng phép tính.** 5,4 MB qua 1 Gb/s mất 43,2 ms. Nếu K người chia đều link thì tất cả xong cùng lúc sau khoảng K × 43,2 ms:

| K | Thời gian xong (ước tính) |
|---|---|
| 2 | khoảng 86 ms |
| 4 | khoảng 173 ms |
| 8 | khoảng 346 ms |

Với lead 100 ms, đường cong gần như chắc chắn vượt ngưỡng từ K = 3. Vì vậy ở 1 Gb/s, phép kiểm này không thể làm hướng A "chết rẻ". Nó chỉ có giá trị khi thỏa hai điều kiện:
- K và dung lượng link phải có nguồn;
- phần lệch khỏi phép tính mới là phát hiện, ví dụ CPU lúc checkpoint, tốc độ trang bẩn, restore nối tiếp ở đích, TCP chia không đều.

Nhận xét có gợi ý viết dự đoán tay trước khi đo, đúng với tinh thần này.

**Sửa 2. CRIU là cơ chế sai cho XR.**
- EdgeWarp đo CRIU hơn 140 ms, vượt ngân sách 20 ms của CarMap ngay cả khi chỉ có một người.
- EdgeWarp tránh CRIU bằng đồng bộ state ở mức ứng dụng.
- Nếu testbed dùng CRIU, đường cong theo K chỉ đo lại CRIU, thứ EdgeWarp đã loại cho XR.

Phải chọn ứng dụng trước, rồi chọn cơ chế chuyển state theo ứng dụng: đồng bộ state mức ứng dụng cho XR, CRIU cho dịch vụ chịu được trễ lớn hơn. Nhận xét có nói "chọn ứng dụng trước" nhưng chưa nối ý đó với CRIU.

**Sửa 3. Thiếu phía GPU và câu hỏi realism.**
- Hướng A có hai tài nguyên chung, còn testbed đề xuất chỉ có link. Vẫn cần đo GPU (VM có L4 hoặc T4, quota đã được duyệt).
- Hai câu hỏi realism vẫn chưa có lời đáp: tần suất handover theo nhóm, và dung lượng thật của link giữa các site. Thiếu chúng, đường cong theo K ở 1 Gb/s chỉ là số của testbed, chưa phải số của triển khai thật.

## 4. Nhận xét về skill
| Ý của nhận xét | Đánh giá | Đề xuất |
|---|---|---|
| Skill thiên về quản lý agent, thiếu cách tìm bài toán từ thực tế | Đúng phần lớn. `01_problem.md` chỉ có bảng so sánh và mục "phenomenon first". Cách "nỗi đau của người vận hành trước" đã thử ở safe_te chưa được ghi vào skill | Thêm một đường "thực tế trước": dựng testbed hoặc đo tối thiểu, thấy điều bất ngờ, hỏi vì sao |
| Mâu thuẫn trong 09 và 03 | Đúng. Còn một mâu thuẫn nhận xét chưa nêu: 03 và 09 nói "mô hình toán trước, testbed chỉ khi cần", trong khi 10 nói thất bại phải đo trên hạ tầng thật | Sửa 09: kết quả yếu thì kiểm cận trước khi thử biến thể. Sửa 03 dòng 9: chỉ chọn regime trong dải có nguồn và sau cổng 4. Đặt thang nhãn theo loại bài và theo luật ±0,5 frame của tác giả |
| Thiếu bước chọn loại bài | Đúng, đây là phần đáng thêm nhất | Bốn loại: cơ chế hoặc hệ thống, tối ưu hoặc thuật toán, mô hình phân tích, nghiên cứu đo. Mỗi loại có kiểu bằng chứng và baseline riêng |
| Không đáp ứng được quy tắc hai bộ dữ liệu thật | Đúng | Cho phép số tự đo trên testbed tính là một nguồn. Phần động lực của bài phải đến từ phía thật |
| Thêm cổng cho chính tác giả | Hợp lý, nhưng chỉ tác giả quyết. SMR từng có cổng tương tự (T05, L-self) và các cổng này để mở rất lâu | Bản nhẹ: trước mỗi bước tốn tiền (testbed, bản đồ), tác giả viết 3–5 câu dự đoán bằng lời của mình. AI không làm thay được |

Luật "mô hình toán trước" trong `03_experiments.md` là lời của tác giả ngày 08/12, nên Claude không tự sửa luật đó.

## 5. Gộp hai nhận xét
- **Nhận xét thứ nhất:** tìm bài toán khó trong một mô hình đơn giản trước.
- **Nhận xét thứ hai:** chạm hệ thống thật trước, chỉ dùng mô hình để chặn trên và quét rộng.

Hai ý này trả lời hai câu hỏi khác nhau.
- **Thất bại có thật và có lớn không** (cổng 2): cần đo trên hệ thống thật.
- **Có khoảng trống quyết định so với luật tham lam không** (cổng 4): cần mô hình.

Thất bại thật mà không có khoảng trống thì lời giải là hiển nhiên (cấp 1 hoặc 2 theo nhận xét thứ nhất). Có khoảng trống mà không có thất bại thật thì khoảng trống đó là sản phẩm của mô hình. Cả hai đều cần, và skill đặt cổng 2 trước cổng 4.

**Thứ tự đề xuất (gộp, chờ duyệt).**
0. **Tác giả chọn loại bài và ứng dụng.** Đề xuất của Claude là bài tối ưu hoặc thuật toán cho thư, hợp với khuôn bài của thầy, kèm testbed nhỏ cho phần động lực. Ứng dụng là một lớp XR có ngân sách trễ có nguồn.
1. **Tra tài liệu và realism (khoảng 2 ngày):**
   - các bài di trú nhiều người dùng khi handover;
   - tần suất handover theo nhóm;
   - dung lượng link giữa các site;
   - cơ chế chuyển state mà ứng dụng đã chọn dùng.
2. **Testbed thật trên GCP (khoảng 2–3 ngày):**
   - tái lập một con số đã công bố của MOSE hoặc EdgeWarp;
   - đo K lượt chuyển state đồng thời, và K luồng suy luận đồng thời trên GPU;
   - ghi dự đoán tay trước khi đo;
   - dừng nếu với K và dung lượng có nguồn, đuôi trễ vẫn nằm trong ngân sách.
3. **Mô hình mức sự kiện, hiệu chỉnh từ bước 2:**
   - bản đồ giai thừa tám góc;
   - baseline luật tham lam;
   - tách headroom thành (a) và (b) như `ANALYSIS.md` §4.2;
   - đo phần ngoại ứng giữa người dùng.
4. **Chỉ thiết kế phương pháp khi đã qua bước 3.**

## 6. Dự đoán (ước lượng chủ quan, ghi để có thể sai)
- Testbed ở 1 Gb/s sẽ cho đường cong gần với phép tính K × 43 ms khi state 5,4 MB. Nếu có lệch lớn, phần lệch đó sẽ nằm ở CPU lúc chụp state và ở hàng đợi GPU đích.
- Nếu dung lượng link giữa các site có nguồn là từ 10 Gb/s trở lên, tranh chấp link chỉ xuất hiện khi nhóm đông hơn khoảng 20 người. Khi đó GPU đích trở thành nguồn khó chính.
- Xác suất chung để hướng A thành một bài toán hoàn chỉnh là khoảng 20%, hạ từ 25% vì baseline tham lam mạnh hơn. Rủi ro lớn nhất vẫn là novelty và realism ở bước 1.
