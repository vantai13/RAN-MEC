# Báo cáo giai đoạn P3-loop vòng 2 · Ghép handover với edge, chạy song song có fence, cutover biết codec (08 và 09/12/2026)

Người làm: Codex chạy ba job R2A, R2B, R2C theo brief `briefs/R2_COMMON.md`, `briefs/R2A.md`, `briefs/R2B.md`, `briefs/R2C.md` từ 23:08. Workspace Codex hết credit lúc khoảng 23:59 và vẫn hết lúc 00:15. Theo dặn của tác giả trước khi đi ngủ, Claude làm thay phần còn lại. Claude chạy lượt nặng trên GCP, chấm bằng script của chính job, viết phân tích và nhãn, rồi viết báo cáo này. Gemini 4 Neon (xhigh) đang phản biện độc lập cả vòng theo `G2_round2/BRIEF.md`. Tác giả chưa đọc.
Nhãn hướng đi là **ỔN** cho R2A (tín hiệu thật và lớn nhưng hẹp, chưa đạt luật §5), **TỆ** cho R2B và R2C (KILL). Đính chính lúc 01:50 sau R3A-b cho thấy phần lớn gain của R2A so với incumbent do luật chọn incumbent bất cân xứng, baseline B2 có sẵn đạt ngang (xem mục 6 và `ROUND_3.md`).

## 1. Mục tiêu giai đoạn
Thử ba thành phần mới theo luật chung đã sửa sau vòng 1 (cohort cố định neo ở mốc mà không arm nào dời được, một control chung cho mỗi cell và seed, lọc tải đạt được, tra closest prior trước). R2A giữ handover vô tuyến (CHO hoặc LTM) cho tới khi state ở edge khớp lịch frame, để handover và commit của edge xảy ra cùng lúc. R2B cho nguồn và đích chạy song song có giới hạn, với epoch fence theo deadline. R2C cho encoder ở replica đích biết trạng thái codec, chấm theo frame giải mã được.

## 2. Đã làm gì
- Codex chạy ba job từ 23:08 tới khi hết credit lúc khoảng 23:59. R2A đã xong phép thử tiền đề và code các arm, R2B đã xong tiền đề và đang chạy hai sweep cơ chế, R2C đang chạy method-train cục bộ (100/180 cặp cell và seed).
- Claude chạy trên VM n2-highcpu-32 từ 00:08 tới 00:30. R2A chạy lượt slot đầy đủ cho 316 cell (11 shard × 3 worker). R2C chạy lại toàn bộ method-train và method-test với tên file mới, vì runner chỉ resume được premise-train. Checksum hai phía khớp, danh sách SHA-256 trước khi chấm ở `gcp_r2/raw_before_scoring.sha256`. VM đã trả về n2-custom-12-49152 và tắt.
- Chấm bằng script của job, không sửa code, lưới hay ngưỡng. Phân tích thêm của Claude ở các file `claude_*` (script `gcp_r2/analyze_r2a.py`).
- R2B chỉ chấm phần sweep hold đã có (9 cell) bằng `runs.r2b_score` của job.
- Claude viết và băm quan điểm vòng 3 trước khi đọc phản biện ([CLAUDE_VIEW_R3.md](CLAUDE_VIEW_R3.md), `logs/claude_view.sha256`).
- Tra closest prior cho ghép handover với di trú. Có bốn lượt tìm. Hai query arXiv ("conditional handover service migration edge computing" và "dual active protocol stack handover edge application migration") trả về 0 kết quả. Query đa nguồn "joint handover and service migration XR edge deadline" trả về 16 kết quả, Semantic Scholar lỗi 429. Query "edge-aware handover target cell selection to avoid service migration MEC" trả về 16 kết quả. Ba bài gần nhất mới ở mức metadata là Guo và Peng (IEEE IoT J 2023, 10.1109/jiot.2023.3279842), Liang và cộng sự (TWC 2021, 10.1109/twc.2021.3070974) và Wang và cộng sự (TNET 2019, 10.1109/tnet.2019.2916577). Chủ đề ghép handover với di trú đã đông, nên đóng góp phải nằm ở mức frame và deadline. Điều này chưa xác nhận từ các nguồn đã kiểm.

## 3. Kết quả chính
Mọi số dùng frame mỗi lần cutover. Loss cell là cell mà baseline mạnh nhất đã tune (incumbent) mất ít nhất 0,5 frame so với control.

| Job | Thành phần | Nhãn | Số quyết định | Nguồn |
|---|---|---|---|---|
| R2A | Giữ handover theo độ sẵn sàng của edge | REFORM hẹp | Theo control chính, 59 loss cell ở W100, giữ 6 (10,2%), giữ và thắng thêm B3S 3. Theo control radio-matched với cell có ít nhất 5 seed test, 87 loss cell, giữ 14 (16,1%). Không cách đọc nào đạt một phần ba | [R2A REPORT](R2A_coupling/REPORT.md), `R2A_coupling/results/claude_gcp2_methods_scored/claude_r2a_summary.md` |
| R2B | Chạy song song có epoch fence | KILL | 9/9 loss cell có OR gain dưới 0,5 ở mọi ngân sách. Fence chỉ sửa phần mà takeover sớm tự gây ra khi có hold | [R2B REPORT](R2B_dualexec/REPORT.md) |
| R2C | Cutover biết codec | KILL | Incumbent B1 (IR luôn bật) chỉ mất khoảng 0,94 frame, phương pháp mất 5,8 tới 6,9. Gain −4,84 ở W100 và −5,92 ở W200. Đạt luật ở 1/17 và 2/17 cell | [R2C REPORT](R2C_codec/REPORT.md), `R2C_codec/results/claude_final_v3c_summary.txt` |

**Chi tiết R2A.** Cả 10 loss cell UMa theo control chính đều là 50 MB qua 1 Gb/s ở 90 fps. Ở đó phương pháp thắng incumbent 6,4 tới 19,9 frame với CI dưới dương, và thắng đồng bộ tĩnh kiểu Ngo (B3S) 8,4 tới 23,1 frame với CI dương ở 7/10 cell. Bốn cell trượt luật vì dịch vụ XR đối thủ giảm 1,42 tới 3,92 điểm phần trăm. Phân tích hậu kiểm trên seed 28000 cho thấy oracle giữ handover lâu hơn phương pháp (trung bình 189 so với 126 ms ở 50 MB, 1 Gb/s), và phương pháp dừng vì `wait_cap` ở 199/343 cặp. Phép tính mô tả của Claude (`R2A_coupling/results/claude_gcp2_methods_scored/claude_net_frames.txt`, không phải tiêu chí) cho thấy trên 10 loss cell đó phương pháp được thêm 13,88 frame bảo vệ và làm đối thủ mất 3,42 frame, ròng +10,45, dương ở 10/10 cell. Trên toàn bộ 216 cell có ít nhất 5 seed, ròng gần 0 (−0,01). Đòn bẩy vì vậy là thời gian giữ UE trên cell A, giới hạn bởi an toàn radio và chi phí airtime của đối thủ.

## 4. Vấn đề gặp phải và cách xử lý
| Vấn đề | Nguyên nhân | Đã sửa thế nào | Kết quả sau sửa |
|---|---|---|---|
| Ba job dừng lúc khoảng 23:59 | Workspace Codex hết credit, vẫn hết lúc 00:15 | Claude làm thay theo dặn của tác giả, ghi rõ phần nào do Claude làm trong từng REPORT | Ba job có nhãn |
| R2A lượt GCP đầu dừng ngay | Pipeline không export `R1A_M10_INPUTS`, nên `p3m/config.py` không tìm thấy params.yaml (KeyError 'regimes') | Viết `gcp_r2/pipeline2.sh` có export và tên output mới, giữ log lần đầu | 12/12 test qua trên VM, 11/11 shard thoát mã 0 |
| Pipeline lần đầu sẽ tắt VM khi R2C chưa xong | Tiến trình cha chờ R2A đã hỏng rồi poweroff | Dừng tiến trình cha theo PID 2269, pipeline2 chờ PID 2326 của R2C | R2C chạy xong rồi VM mới tắt |
| `r2c_score` lỗi ở dòng in cuối | Kiểu int64 không ghi được ra JSON, sau khi đã ghi đủ bảy CSV | Không sửa script, giữ log lỗi, tính lại tóm tắt từ CSV | Tóm tắt ở `claude_final_v3c_summary.txt` |
| R2C method-train dừng ở 100/180 | Hết credit giữa chừng, runner không resume được bước này | Chạy lại toàn bộ trên GCP với tên mới, giữ file partial | Hai bước thoát mã 0 |
| Hai sweep cơ chế R2B dừng | Hết credit | Chấm phần hold đã có (9 cell), không chấm replay (1 cell) | Nhãn KILL dựa vào tiền đề, cơ chế chỉ là mô tả |
| Ghi nhầm PID của Gemini | `$!` trả PID của shell bọc ngoài | Lấy PID thật 302124 bằng ps, ghi đính chính vào `logs/pids.txt` | Còn đúng một lượt Gemini |

## 5. Cải thiện đã thử
- R2A dùng thêm control radio-matched (lịch vô tuyến của incumbent với edge luôn sẵn sàng) để tách chi phí của việc đổi edge khỏi chi phí vô tuyến. Thêm phép đọc chặt hơn yêu cầu thắng cả B3S.
- R2A phân tích oracle với phương pháp theo lý do dừng để tìm đòn bẩy, dẫn tới đề xuất R3A.
- R2B chấm phần sweep hold có sẵn để xem fence có thêm gì không. Fence thêm tối đa 1,0 frame ở hold 10 ms, nhưng chính M1 mất 0,84 tới 0,94 frame ở mức hold đó.

## 6. Đánh giá
- R2A là tín hiệu lớn nhất từ đầu vòng lặp, và nó vượt cả closest prior ở vùng copy dài. Nhưng vùng đó hẹp (10/216 cell UMa theo control chính) và có chi phí cho đối thủ. Vì vậy chưa đạt luật §5 ở bất kỳ cách đọc nào.
- UMi gần như không có thông tin (1 seed test mỗi cell). Đây là hạn chế của định nghĩa tải, chưa phải bằng chứng về phương pháp.
- R2B và R2C đều chết ở tiền đề hoặc ở baseline mạnh. R2C cho thấy IR luôn bật đã xoá phần lớn tổn thất codec, nên không còn chỗ cho phương pháp.

## 7. Bài học cho lần sau
- Pipeline GCP phải export đủ biến môi trường mà code đọc khi import. Chạy một shard thử trên VM trước khi chạy cả lượt.
- Khi tiến trình cha có lệnh poweroff ở cuối, kiểm tra nó chờ đúng tiến trình còn sống.
- Khi credit Codex có thể hết giữa chừng, runner nên ghi checkpoint cho mọi bước dài, không chỉ bước đầu.
- Ở bài toán nhiều mục tiêu, tính cả số frame ròng (bảo vệ cộng đối thủ) để thấy trade-off, nhưng chỉ làm mô tả, không đổi luật giữ.

## 8. Việc tiếp theo
- Vòng 3 đã chạy R3A (giữ handover có ngân sách airtime cho đối thủ) trên seed mới 38200 tới 38209, thẻ dự đoán ở [R3A_rivalhold/CARD.md](R3A_rivalhold/CARD.md). Kết quả và nhãn sẽ ghi trong `ROUND_3.md`.
- Đọc và kiểm phản biện G2 của Gemini (`G2_round2/gemini_out.md`).
- Cần tác giả xem khi rảnh. Tác giả chọn có giữ hướng giữ handover hay không nếu R3A cũng không đạt.

## 9. Đọc lại nhanh
Vòng 2 loại R2B và R2C. R2A giữ handover tới khi edge đích sẵn sàng cho gain lớn (6 tới 20 frame mỗi cutover, hơn cả đồng bộ tĩnh kiểu Ngo) nhưng chỉ ở vùng copy dài (50 MB qua 1 Gb/s) trên UMa, và làm đối thủ mất airtime. Vòng 3 thử đưa ngân sách airtime của đối thủ vào điều kiện giữ.

## 10. Đính chính sau R3A-b (09/12/2026, khoảng 01:50)
Ở 10 loss cell UMa của R2A, baseline B2 (TTT kéo dài, vốn trong nhóm incumbent) hơn incumbent 13,18 frame, ngang M_SAFE (13,0). B2 không thành incumbent vì `train_rank` xếp "natural" lên đầu, mà B2 hay chạm giới hạn 320 ms và bị gắn `cap_fallback`, còn M_SAFE chạm cùng giới hạn lại được gắn `wait_cap`. Phần lớn gain 6,4 tới 19,9 frame mà mục 3 ghi là do luật chọn này. Kết luận "tín hiệu lớn nhất từ đầu vòng lặp" ở mục 6 vì vậy không còn đúng với vai trò một phương pháp. Đòn bẩy thật là cấu hình tĩnh (giữ UE trên cell A lâu, copy từ lúc vào A3, commit tách rời). Chi tiết ở [R3A_rivalhold/REPORT.md](R3A_rivalhold/REPORT.md).
