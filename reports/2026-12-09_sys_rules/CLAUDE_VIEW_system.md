**Người soạn** Claude, 09/12/2026 17:00, khóa trước khi ba agent đọc 5 bài. Tác giả chưa đọc.

# Quan điểm khóa trước của Claude về cách bài hệ thống dựng bài toán

## Quy luật Claude đoán sẽ thấy trong 5 bài (SMEC, QCON, Zipper, EdgeRIC, ARMA)
1. Mở đầu bằng một nghiên cứu đo trên hệ thống thật hoặc trace thật. Nghiên cứu này cho thấy hệ thống hiện hành bỏ lỡ mục tiêu của ứng dụng (SLO, tail latency, FPS) một lượng có số cụ thể.
2. Cái khó đến từ tranh chấp và động lực. Nhiều UE hoặc nhiều ứng dụng tranh tài nguyên chung (PRB, GPU, đường truyền), kênh biến động, và hai tầng không biết thông tin của nhau. Hiếm bài dùng một UE trong mô hình tất định.
3. Thiết kế có 2 tới 4 thành phần, mỗi thành phần trả lời một thách thức nêu ở phần động lực. Ablation bỏ từng thành phần.
4. Hiện thực trên testbed thật (srsRAN, OAI hoặc vRAN thương mại), cộng mô phỏng hoặc trace để mở rộng quy mô.
5. Baseline gồm mặc định của hệ thống thật, 2 tới 4 hệ thống nghiên cứu trước, đôi khi một bản lý tưởng. Metric ở tầng ứng dụng, kèm chi phí và độ trễ của chính bộ điều khiển.

## Điểm yếu Claude thấy ở bài toán hiện tại
- Một UE, mô hình tất định, độ chính xác hint là giả định. Baseline tune tĩnh đã gần oracle nên chỗ cho phương pháp nhỏ.
- Chưa có nghiên cứu đo cho thấy vấn đề có thật. Phương pháp đến sau mô hình.
- Không có tranh chấp tài nguyên giữa nhiều UE hoặc nhiều ứng dụng.

## Hướng làm lại Claude nghiêng về (để so với ba agent)
Nhiều UE XR cùng di chuyển, chia RAN, backhaul và GPU edge. Di trú state, lập lịch và handover tranh chung tài nguyên. Bộ điều khiển kiểu xApp hoặc rApp. Đo trên trace thật (log SMEC, trace QCON) trước, rồi mới thiết kế.
