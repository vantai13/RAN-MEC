# Vòng P3-math, phần 1 · Dựng lại Paper 3 bằng mô hình toán mức slot

Claude điều phối, Codex (M1, M2, M3) và Gemini 4 Neon thực hiện, 08/12/2026 từ 14:58 tới 15:32. Tác giả chưa đọc các file con. Nhãn hướng đi là **ỔN**. Mô hình đã dựng và kiểm xong. Bài toán cũ không còn đòn bẩy khi bỏ artifact. Phép đo quyết định trên NR/XR (E3) chưa chạy.

## 1. Mục tiêu
Làm theo yêu cầu của tác giả lúc khoảng 14:55: dựng bài toán Paper 3 bằng mô phỏng toán trước, giống panel FIFO của bài cũ, tìm chỗ sai và sửa, rồi mới mở rộng sang ns-3, Mininet hoặc stack thật. Câu hỏi đầu tiên là khi không còn artifact của ns-3, quyết định có biết về cutover còn hơn được scheduler tốt nhất của gNB bao nhiêu.

## 2. Đã làm gì
| Việc | Ai | Kết quả | File |
|---|---|---|---|
| Đặc tả bài toán v1 | Claude | Mô hình slot, bốn mức thông tin I0/I1/I2/oracle, oracle MILP, năm phép kiểm V1 tới V5, luật dừng | `PROBLEM_v1.md` |
| Dự đoán trước khi chạy | Claude | Ghi lúc 14:59 | `NOTES_claude.md` |
| Mô hình Python | Codex M1 | Chín module, 10/10 test, V1 tới V5 đạt, E1 và E2 chạy xong | `M1_model/REPORT.md` |
| Tham số có nguồn | Codex M2 | 110 mục, 71 có nguồn, 39 giả định có khoảng nhạy, ba cấu hình NR cho E3 | `M2_params/REPORT.md` |
| Số tham chiếu ns-3 cũ | Codex M3 | 7.452 arm-episode tái phân tích, khớp audit, đường đánh đổi theo mốc mượn | `M3_ns3ref/REPORT.md` |
| Phản biện độc lập | Gemini | 14 điểm, Claude nhận 13, bác 1 | `ws_GC_problem/CRITIQUE.md`, `ws_GC_problem/CLAUDE_CHECK.md` |
| Đặc tả v2 | Claude | Oracle theo biên Pareto, đối chứng không cutover, đo theo frame XR, baseline M-LWDF/EXP, mức chỉ sửa ở edge, cơ chế keyframe và End Marker | `PROBLEM_v2.md` |

## 3. Kết quả
- Mô hình toán tái lập được dấu hiệu của ns-3. UE cạnh tranh dùng 48,27% grant trong mô hình so với 48,18% trong ns-3. Lần mượn thật đầu tiên trùng hết hạn trong 20/20 ca mô hình và 18/18 ca ns-3. Số gói trễ mỗi ca còn khác vì mô hình bỏ MCS động, HARQ và jitter.
- E1 xác nhận lợi ích cũ là do artifact. Ở rate 5 gói/ms, stock RR đạt 2.427/5.940 gói bảo vệ đúng hạn. Mượn từ 332 ms đạt 5.940/5.940. RR có xét buffer và dùng RBG cuối cũng đạt 5.940/5.940 mà không cần mượn.
- E2 với scheduler đã sửa cho thấy mọi policy đạt 100% ở tải danh định tới 1,0. Ở 1,1, scheduler biết deadline (I1) đạt 100% so với 78,52% của MW. Ở 1,2, EDF-drop đạt 10.170/11.170 gói cell (91,05%) và cận oracle là 95,26%. Thông báo kế hoạch release (I2) thêm 0 điểm so với I1. Claude tính lại năm tổng này từ file episode thô, khớp.
- SMEC kém MW khi quá tải 1,2 (62,46% so với 67,91%) vì phục vụ trước các gói đã vô vọng. Chỉ khi có bước bỏ gói thì mới đạt 91%.

## 4. Vấn đề gặp và cách xử lý
1. Ba báo cáo của Codex ghi tác giả là người thực hiện. Claude đã sửa dòng provenance ở cả ba file.
2. Gemini cho rằng công thức SMEC chia cho 0. Code SMEC có số hạng 1e-8 nên không chia 0. Điểm này bị bác.
3. Oracle v1 đếm cả gói ngoài cửa sổ chấm và dùng kích thước đầy đủ cho gói đã phục vụ dở trước t0. Cận vẫn hợp lệ nhưng lỏng hơn cần thiết. Đã đưa vào v2.
4. Codex hết credit lúc 15:31. M4 (tra nguồn cơ chế) và RV_M1 (review độc lập M1) dừng khi chưa ghi file. Đã soạn sẵn lệnh chạy lại `logs/relaunch_after_switch.sh` và brief M5.

## 5. Dự đoán so với kết quả
Dự đoán lúc 14:59 nói khi gỡ artifact thì lợi ích mượn mất phần lớn ở rate 3 và 4. Kết quả thực mạnh hơn dự đoán, vì nó mất toàn bộ ở cả rate 5. Dự đoán I2 thêm vài điểm thì sai ở traffic cũ, vì thực tế I2 thêm 0 điểm. E3 chưa có nên phần dự đoán về NR chưa kiểm được.

## 6. Bài học
- Một mô hình toán nhỏ trả lời trong 30 phút câu mà ns-3 mất hai ngày chưa trả lời được, là bài toán cũ có còn hay không khi scheduler hợp lý. Làm mô hình toán trước là đúng như tác giả đề xuất.
- Phải luôn có scheduler xét buffer và scheduler biết deadline trong nhóm baseline ngay từ đầu.
- Khi quá tải, scheduler ưu tiên theo deadline cần có bước bỏ gói vô vọng. Nếu không, nó kém cả scheduler đơn giản.

## 7. Bước tiếp
1. Khi có tài khoản Codex mới, chạy lại M4 và RV_M1, sau đó M5 dựng v2.
2. E3 trên VM GCP. Dự toán v1 là khoảng 121.000 CPU-giây, tức khoảng 70 phút trên 32 vCPU. v2 có thêm lượt đối chứng nên có thể gấp đôi.
3. Đọc E3 theo luật dừng của v2. Nếu không có đòn bẩy 10 điểm thì chuyển sang hướng certificate như một mô hình what-if.

## 8. Đọc lại sau một tháng
Paper 3 cũ được dựng lại bằng mô hình toán. Lợi ích cũ hoàn toàn do hai artifact của ns-3. Với scheduler hợp lý, bài toán chỉ còn khi cell quá tải, và khi đó scheduler biết deadline kèm bỏ gói đã gần oracle. Câu hỏi còn mở là trên NR với traffic XR, burst keyframe và kênh biến thiên, thông tin cutover có tạo được khoảng 10 điểm hay không.
