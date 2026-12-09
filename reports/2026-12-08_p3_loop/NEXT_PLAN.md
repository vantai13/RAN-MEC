# Kế hoạch sau vòng 3 của Paper 3 (09/12/2026)

Claude soạn sau ROUND_3. Chưa chạy gì, chờ tác giả chọn hướng ở ROUND_3 mục 9. Khuyến nghị của Claude là chạy song song hai phép kiểm rẻ (d) và (a), rồi mới quyết (b) hay (c).

## Chuẩn bị chung
- Seed test mới 88000 tới 88009. Claude đã grep toàn thư mục `brainstorm_idea/r2/reports` lúc 09/12 và không thấy số nào trong dải 88000 tới 88099. Seed 38200 tới 38209 đã thấy, 68000 tới 68999 đang để dành.
- Seed train giữ 18000 tới 18009.
- Sửa luật chọn incumbent trước khi chạy. `train_rank` (`code_b/runs/r2a.py` dòng 134 tới 139) phải đối xử như nhau với `cap_fallback` và `wait_cap`.
- Người làm là Codex nếu còn credit, tối đa 3 job cùng lúc (một job cho (d), một cho (a), một review). Nếu Codex hết credit thì Claude làm. Job dài hơn 20 phút chạy trên GCP, xong đưa VM về n2-custom-12-49152 TERMINATED.
- Mỗi phép kiểm có thẻ nhẹ (dự đoán, luật loại) băm trước khi chạy. Có thêm review độc lập và báo cáo giai đoạn.

## Phép kiểm (d), codec có phạt bitrate (khoảng nửa ngày)
1. Lấy đường cong bitrate theo chu kỳ intra refresh từ nguồn đọc được có số trang. Nếu không có thì đo bằng x265 trên vài clip chuẩn (Codex, laptop). Không dùng số tự đặt.
2. Chấm lại 17 cell của R2C với B1 (refresh luôn bật) có trả phạt bitrate, B2 tĩnh có thêm bước QP quanh cutover tune trên train, và oracle.
3. Tách headroom ba tầng trước khi xây phương pháp, gồm tĩnh tốt nhất, tốt nhất theo từng seed và oracle.
4. Luật loại là baseline mạnh nhất cách oracle dưới 0,5 frame ở hơn 2/3 loss cell.

## Phép kiểm (a), bộ lập cấu hình tĩnh không cần tune (khoảng nửa ngày)
1. Claude viết công thức chọn thời gian giữ h và vòng commit từ kích thước state, băng thông, tốc độ bẩn trang, X và fps. Codex code.
2. Baseline công bằng gồm S_WAIT, B2A và S_WAIT_P, mỗi cái được thêm lựa chọn commit sau vòng 1 và tune trên train.
3. Chấm trên seed 88000 tới 88009, gồm cả frame của UE đối thủ. Phép kiểm này cũng là lần xác nhận đầu tiên cho phát hiện phụ của vòng 3 (hơn S_WAIT_P 1,91 frame, mới thấy trên seed đã dùng).
4. Luật loại là thua baseline tune trên train quá 0,5 frame, hoặc đối thủ mất quá 1 pp ở hơn 1/3 loss cell.

## Quyết định sau hai phép kiểm
| (d) | (a) | Bước tiếp |
|---|---|---|
| Đứng | Đứng hoặc chết | Codec có phạt bitrate là phương pháp chính. (a) chỉ thêm vào nếu làm đổi kết quả |
| Chết | Đứng | Bài nhỏ quanh bộ lập tĩnh. Gần prior Ngo và cộng sự GLOBECOM 2020, tác giả xem có đủ cho TNSM không |
| Chết | Chết | (b) chỉ khi có dữ liệu đo cho nhiều UE hoặc tranh chấp edge. Nếu không có thì (c) |

## Việc cần tác giả
- Chọn hướng.
- Nạp credit hoặc đổi tài khoản Codex.
- Tải ReSync TMC 2026 (10.1109/tmc.2026.3716750) qua trường.
