# Báo cáo giai đoạn P3-loop vòng 0 · Khảo sát xu hướng và kiểm kiến trúc Paper 3 (08/12/2026)

Người làm: Claude điều phối và tổng hợp. Codex làm ba lane khảo sát S1, S2, S3 theo brief `briefs/S1.md`, `briefs/S2.md`, `briefs/S3.md`. Gemini 4 Neon (xhigh) kiểm kiến trúc theo `G0_arch/BRIEF.md`. Thời gian thực 20:49 tới 21:15. Máy là laptop, không dùng GCP.
Nhãn hướng đi là **ỔN** vì khảo sát đã chỉ ra chỗ đòn bẩy nằm ở thượng nguồn gNB và chọn được ba phương pháp cho vòng 1, nhưng chưa có kết quả mô phỏng nào cho phương pháp mới.

## 1. Mục tiêu giai đoạn
Xem lĩnh vực đang đi về đâu, Paper 3 v07 đang đứng ở đâu, kiến trúc yếu ở thành phần nào, rồi chọn ba phương pháp một thành phần để chạy song song ở vòng 1.

## 2. Đã làm gì
- Claude viết quan điểm riêng trước khi đọc lane nào và băm SHA-256 lúc 20:49 ([CLAUDE_VIEW.md](CLAUDE_VIEW.md), `logs/claude_view.sha256`).
- Ba lane Codex chạy song song từ 20:51 với cùng một codebook ([briefs/COMMON.md](briefs/COMMON.md)). Mỗi lane rà thư viện Windows trước, rồi thư viện WSL, rồi tìm mới.
  - S1 di trú dịch vụ edge và liên tục phiên. [Báo cáo](S1_migration/REPORT.md) · [Xu hướng](S1_migration/TREND.md)
  - S2 phối hợp RAN với ứng dụng và các clause 3GPP Rel-18 và Rel-19 cho XR. [Báo cáo](S2_ran_app/REPORT.md) · [Xu hướng](S2_ran_app/TREND.md)
  - S3 kiểm tra trước khi thay đổi (twin, verifier, xApp gating). [Báo cáo](S3_checkchange/REPORT.md) · [Xu hướng](S3_checkchange/TREND.md)
- Gemini đọc bản sao v07, báo cáo P3-math và thư viện văn bản đã trích sẵn, rồi đề xuất năm thay đổi một thành phần. [Kết quả](G0_arch/gemini_out.md)
- Claude gộp năm nguồn thành [TREND_MAP.md](TREND_MAP.md) và [KILL_LIST.md](KILL_LIST.md), viết brief vòng 1 ([R1_COMMON](briefs/R1_COMMON.md), [R1A](briefs/R1A.md), [R1B](briefs/R1B.md), [R1C](briefs/R1C.md)).

## 3. Kết quả chính
Mọi số dưới đây là khảo sát mô tả trên mẫu giữ lại, không đại diện cho toàn lĩnh vực.

| Lane | Sàng | Giữ | PDF trong `~/papers/r2/p3loop/` | Năm của mẫu giữ |
|---|---|---|---|---|
| S1 | 111 bản ghi trả về, 100 không trùng | 23 bài (20 đọc có mục tiêu, 3 abstract) | 15 | 2022 tới 2026 là 1, 2, 6, 5, 9 |
| S2 | 111 bản ghi, 108 tiêu đề khác nhau | 23 bài (22 đọc theo phần, 1 abstract), thêm 7 tài liệu chuẩn | 21 | 2023 tới 2026 là 3, 8, 5, 7 |
| S3 | 166 bản ghi, 157 công trình | 28 PDF đọc có mục tiêu | 11 | 2023 tới 2026 là 1, 4, 3, 18 |

- Cả năm nguồn cùng chỉ ra rằng mất frame khi cutover nằm ở thượng nguồn gNB. Break khi di trú G3 159 ms làm 160/219 frame hết hạn ngay tại nguồn trong replay của S1, break 7 ms còn 1/219 frame trễ. Hold G4, hold End Marker G6 và bước đường G1 là các nguồn mất còn lại. Hàng đợi RAN không phải nơi mất chính, khớp với giới hạn 0,67 frame mỗi lần cutover của M10.
- Ba hướng được nhiều nguồn cùng đề xuất. Commit theo độ sẵn sàng của trạng thái và theo lịch frame (Claude, S1, S3, Gemini P4). Cầu nối ngân sách còn lại giữa edge và gNB khi hai bên dùng hai clock khác nhau (S1, S2, S3, Gemini P2 và P5, Claude). Kiểm tra what-if trước khi commit (Claude, S2, S3, Gemini P1).
- Kiểm trong code M10 cho thấy scheduler và bộ chấm luôn dùng cùng một deadline (`p3m/traffic.py`, hàm `generate`, dòng 196 tới 216). Trường hợp gNB lập lịch theo PDB tính từ lúc gói tới còn ứng dụng chấm theo deadline tính từ lúc frame phát ra chưa từng được chạy. Theo TS 23.501, PSDB đo từ N6 của PSA UPF nên không gồm thời gian trước UPF (S2 `TREND.md` dòng 45).
- Không bài nào trong các nguồn đã kiểm được xác nhận là theo dõi deadline gốc của một frame XR qua một lần đổi replica có kế hoạch, một lần hold ở thượng nguồn và đường xuống, với kết quả của nhánh cũ, nhánh mới và đối thủ được ghép cặp. Đây là kết luận chưa xác nhận từ các nguồn đã tìm.

## 4. Vấn đề gặp phải và cách xử lý
| Vấn đề | Nguyên nhân | Đã sửa thế nào | Kết quả sau sửa |
|---|---|---|---|
| Gemini lượt 0 dừng sớm | Brief nằm ngoài vùng được cấp quyền đọc | Đưa brief vào workspace và cấp quyền đọc rõ | Lượt 1 chạy được nhưng gặp lỗi khác |
| Gemini lượt 1 và 2 bị từ chối lệnh shell | Chế độ headless tự từ chối lệnh cần xác nhận | Trích sẵn văn bản PDF vào `G0_arch/inputs/`, yêu cầu chỉ dùng công cụ đọc file, chạy plan mode | Lượt 3 hoàn tất, 4.933 từ |
| Cờ bỏ qua quyền của Gemini bị bộ phân loại chặn | Quy tắc an toàn của phiên | Không tìm cách vượt, dùng cấp quyền đọc theo thư mục | Không ảnh hưởng kết quả |
| Lệnh nền ghi PID sai đường dẫn | Chuỗi `&&` cùng `&` đẩy cả chuỗi xuống nền, đường dẫn tương đối hỏng | Dùng đường dẫn tuyệt đối, mỗi job một lệnh nền | Ba job ghi PID đúng |

## 5. Cải thiện đã thử
Không áp dụng ở vòng khảo sát.

## 6. Đánh giá
- Nhãn ỔN. Dự báo của Claude trước vòng 0 là đòn bẩy nằm ở chỗ di trú và hold, khảo sát xác nhận hướng này. Claude chưa dự báo trường hợp hai clock, đây là điểm Gemini và S2 thêm vào.
- Vẫn khớp câu hỏi lõi của Paper 3 là bảo vệ deadline frame XR khi đổi replica giữa RAN và MEC. Thành phần cần sửa chuyển từ scheduler RAN sang bộ điều khiển cutover ở edge và giao diện giữa edge với RAN.
- Chưa có số mô phỏng cho ba phương pháp mới. Rủi ro lớn nhất của từng hướng nằm trong `TREND_MAP.md` mục 3.

## 7. Bài học cho lần sau
- Gemini headless cần đầu vào là văn bản đã trích và lệnh chỉ dùng công cụ đọc file. Đưa cách này vào brief Gemini ngay từ đầu.
- Khóa quan điểm riêng trước khi đọc lane giúp thấy rõ phần nào do nguồn khác thêm vào (trường hợp hai clock).
- Brief khảo sát dùng chung codebook giúp gộp ba lane trong 10 phút.

## 8. Việc tiếp theo
- Vòng 1 đã khởi chạy lúc 21:16 với ba job Codex song song. R1A thử commit theo lịch frame và độ sẵn sàng của trạng thái. R1B thử thẻ ngân sách còn lại giữa edge và gNB khi hai clock khác nhau. R1C thử kiểm tra what-if trước khi commit, bắt đầu bằng phép thử tiền đề. Mỗi job tối đa 4 giờ, luật KEEP, REFORM, KILL ghi trong `briefs/R1_COMMON.md` mục 4 trước khi chạy.
- Sau vòng 1 có review độc lập của Gemini, Claude kiểm cuối, rồi viết `ROUND_1.md`.
- Cần tác giả xem khi rảnh. Các bài trả phí nằm trong `PAYWALLED.md` của từng lane.

## 9. Đọc lại nhanh
Vòng 0 kết luận lỗ hổng của v07 là đặt đòn bẩy ở hàng đợi RAN. Mở [TREND_MAP.md](TREND_MAP.md) trước, rồi ba brief vòng 1. Brief đã băm trong `logs/briefs.sha256`. Lệnh khởi chạy nằm trong `logs/launch_r.sh`, PID trong `logs/pids.txt`.
